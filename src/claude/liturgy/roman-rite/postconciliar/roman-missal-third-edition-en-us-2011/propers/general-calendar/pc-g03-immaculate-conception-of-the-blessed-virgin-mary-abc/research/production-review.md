# Production and review record: the Immaculate Conception of the Blessed Virgin Mary (`PC-G03-ABC`)

Completed production and review facts for this leaf, by stage. Research
findings are in [`scope.md`](scope.md); interpretation reasoning is in
[`interpretations.md`](interpretations.md).

## Expansive study: proper-study `0b5aaace6f7454a3`, author-study, iteration 0 (2026-12-09)

**Written.** The research edition from the `proper-study-v1` document type:
`publication.toml` (`[document]`, `[document.main]` with seven body and three
apparatus components), the schema-2 `proper-components.toml`, `web-edition.toml`
(eligible), `generation-metadata.tex`, and ten section files under `sections/`.
`main.tex` and `generated/scriptural-date-location.tex` were produced by
`tools/tpt document-types refresh`, not by hand.

**Scope of the study.**

- Opening on the feast's question, with a twelve-row map of the appointed texts.
- The texts: Douay–Rheims (Challoner) for every Scripture, labelled as a
  public-domain study translation at the first quotation and in the scope
  appendix, with the four divergences stated at their verses (Gn 3:15, Eph 1:6,
  Lk 1:28, Lk 1:35). The Collect, Prayer over the Offerings, Preface, Prayer
  after Communion and solemn blessing by Latin opening words and original
  description. One `\label{proper-<key>}` per element key, twelve in all.
- The texts one by one, in liturgical order.
- Three interpretations, each with its own four senses, following
  `interpretations.md` Readings 1–3: `new-eve-enmity`,
  `full-of-grace-redemption`, `church-without-spot`.
- A short comparison, then the generated Scriptural Date and Location appendix,
  liturgical resolution (branch table), scope and qualifications, and
  References (32 entries).

**Substantive word count.** About 11,900 words in the opening, the texts
section (excluding the Douay–Rheims passages, about 830 words), the
text-by-text section, the three interpretations and the comparison. The
appendices add about 1,700 words. This is above the 6,000–10,000-word planning
range; the excess is in the first two interpretations, which set out the
textual history of Gn 3:15b and the Bernard–Aquinas objection with the
Fathers' own words. A scratch pdfLaTeX build of the research edition, made
outside the print tooling with a placeholder revision stamp, set 27 pages with
no TeX errors and no overfull boxes. It is not a print proof.

**Source limits carried into the study.**

- No Father read is cited as teaching the 1854 definition. The Eve–Mary
  comparison (Irenaeus, Justin, Jerome, Bede, Chrysologus) is placed at the
  Annunciation; the step to Mary's conception is attributed to *Ineffabilis
  Deus*. Chrysologus's *cui est in utero pignorata cum fieret* is given as a
  claim of belonging only; Mita's inference is attributed to Mita. The research
  review's advisories RES-017 ("when she was being formed") and RES-018 (no
  statement that Chrysologus alone speaks of her beginning) are followed.
- Jerome on Gn 3:15 is cited for the verb only; the pronoun is settled by the
  Hebrew and the *Ordo* rubric. Bernard's *ipsa* is presented as a devotional
  development, not the proclaimed sense.
- Bernard (Letter 174) and Aquinas (III q. 27 aa. 1–2) are given as real
  disagreement; Bede's cleansing at Lk 1:35 is kept apart from their argument.
  The Augustine–Jerome difference on Eph 1:4 is stated.
- Ambrose's "first to draw the fruit of salvation" (II.17) is extended to
  Mary's conception only as a marked step beyond his words.
- Origen, the pseudo-Bede homily and Alcuin are not used in the study.
- Jerome on Ephesians and on Malachi (licensed texts) are quoted in short Latin
  phrases only. Augustine, *De natura et gratia* 42, is cited for actual sins
  only.
- The history of the orations and antiphons was not studied, and the study
  makes no claim about it.

**Checks run on the final sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the research content check of
`scripts/_proper_study.py` with presentation, format, authority and
orientation-v4 requirements; `tools/tpt web-edition` conversion to the run's
author-study web probe (twelve `proper-*` anchors, each once);
`tools/check-web-edition`; and the content-preflight checks references-used,
identifiers-resolve, bindings-valid, relation-coverage, unquoted-not-quoted,
structural-meta-labels, house-voice, section-references,
chronology-record-current, chronology-annotations-current,
chronology-claims-supported and provenance-matches-run.

**Checks not passed, with cause.**

- `restricted-not-reproduced` refuses the research binding of the ICEL
  antiphonary artifact with role `translation-control`, because that artifact
  is registered restricted. The binding's own context says no English wording
  was retained, and the study prints none. The role is a research-owned record
  and was not changed at this stage; it is reported for routing upstream.
- `tools/document-schema check --phase content` reports that `synthesis.tex`
  does not yet exist. The synthesis and homily components are declared for the
  later stages that write them.

**Not done.** No print proof, no rendered inspection of the web probe, and no
review of the study. Those belong to later stages.

## Expansive study: proper-study `0b5aaace6f7454a3`, author-study, iteration 1 (2026-12-09)

**Revised.** The study-owned findings of the iteration-0 study review
(STU-003 to STU-007), and the study passages that rested on the research
corrected for STU-002, which the research review then accepted. Section files
changed: `00-opening.tex`, `10-appointed-texts.tex`, `20-element-by-element.tex`,
`30-new-eve-enmity.tex`, `40-full-of-grace-redemption.tex`,
`50-church-without-spot.tex`, `60-comparison.tex`, `90-scope.tex` and
`95-references.tex`. The manifests and generated files are unchanged.

- **Attribution (STU-003).** Bernard's "prudent and humble Eve" is given as
  said to Adam (*Missus est* II.3). His Mary crushes the serpent's head by
  refusing its suggestions (II.4); conquering "through her Son" is given to
  Challoner and the bull. Mita's inference is reported by an unsigned note of
  the PL 52 edition. The redemption objection is Aquinas's alone; Bernard's
  Letter 174 is given from sections 2 and 5–7 (existence before holiness,
  concupiscence in conception, holy conception reserved to Christ), quoted from
  Eales. Jerome's bridegroom-as-the-perfect and Augustine's two psalm comments
  are given as the study's inference where they are applied to the antiphons.
- **Chrysostom on Eph 1:4 (STU-002, study side).** The study now quotes his
  own answer with the "approved" sentence, the opening clause on "pains" and
  "good works", and "of both", and sets the three answers of Augustine, Jerome
  and Chrysostom side by side. The principle that God's choice makes holy is
  Augustine's alone. Chrysostom's ἐχαρίτωσεν gloss stays, and the anagogical
  sense gives his reasoning on Eph 1:6 in his own order ("abide therein", then
  the kindling of love), as advisory RES-021 asks.
- **Closing roll calls (STU-004).** The three "other texts" endings are
  removed. Augustine on Ps 97, Jerome on Mal 4:3, the Preface, the entrance
  antiphon, the Prayer after Communion and the solemn blessing now stand where
  each interpretation's argument uses them; the solemn blessing is left to the
  text-by-text section in the second and third.
- **Maxims, warnings and refrains (STU-005, STU-006).** Paragraph-closing
  maxims, instructions to preachers and the comparison's "danger" sentences
  are replaced by the plain statement or the inference. The healing and
  preservation antithesis stands once, at the Prayer after Communion in the
  text-by-text section.
- **References (STU-007).** Every patristic entry names its edition and, for
  English, its translator. The United States Missal of 2011, which was not
  read, is no longer listed; the ICEL antiphonary of 2010 is listed for the
  antiphons' headings and citations only, and the scope appendix says the same
  (advisory STU-012).
- **Advisories cleared in passing.** STU-008 (Christ excepted), STU-009 (the
  Greek verb named; the Vulgate's adjective), STU-010, STU-011 (the Preface's
  last clause reported indirectly), STU-013 (the comparison sets out where the
  interpretations meet at Gn 3:20, Is 61:10 and the Prayer after Communion),
  STU-015, RES-021 (study side) and RES-023 (the Preface's purpose kept apart
  from the Collect's ground). The study no longer says that Jerome leaves the
  sun of justice unnamed (RES-022, study side).

**Substantive word count.** About 12,300 words on the same measure as
iteration 0. The appendices add about 1,800 words.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` with presentation, format, authority and
orientation-v4 requirements; `tools/tpt web-edition` conversion to the run's
author-study web probe for this iteration (twelve `proper-*` anchors, each
once); `tools/check-web-edition`; and the content-preflight checks
references-used, identifiers-resolve, bindings-valid, relation-coverage,
unquoted-not-quoted, structural-meta-labels, house-voice, section-references,
chronology-record-current, chronology-annotations-current,
chronology-claims-supported, restricted-not-reproduced and
provenance-matches-run. A scratch pdfLaTeX build with a placeholder revision
stamp set 27 pages with no TeX errors and no overfull boxes; it is not a print
proof.

**Checks not passed, with cause.**

- The research-phase check of `scripts/_proper_study.py` stops on a missing
  tracked source payload, the Gregory the Great EPUB under
  `src/sources/works/gregory-the-great/homiliae-in-evangelia/`, which is a
  research-owned context binding and is reported for routing upstream.
- `tools/document-schema check` reports that `synthesis.tex` does not yet
  exist, as at iteration 0.

## Expansive study: proper-study `0b5aaace6f7454a3`, author-study, iteration 2 (2026-12-09)

**Revised.** The four blocking findings of the iteration-1 study review
(STU-003, STU-016, STU-017, STU-018) and, in the same files, the advisories
STU-011, STU-013 and STU-019 to STU-023. Section files changed:
`00-opening.tex`, `10-appointed-texts.tex`, `20-element-by-element.tex`,
`30-new-eve-enmity.tex`, `40-full-of-grace-redemption.tex`,
`50-church-without-spot.tex` and `60-comparison.tex`. The manifests, research
records and generated files are unchanged.

- **The Doctors' objections (STU-003).** The comparison gives Aquinas the
  objection that one never stained would not have needed Christ as Saviour,
  and Bernard the argument that holy conception belonged to Christ alone.
- **Jerome on Eph 1:4 (STU-016).** Section 40 now gives Jerome's own terms:
  the election pertains to God's foreknowledge, and the chosen were not chosen
  for a holiness they already had (PL 26, as `scope.md` §5 item 4 and
  `interpretations.md` record). The comparison no longer restates the three
  Fathers' answers on the verse, so the misstatement there is removed with
  them.
- **Say it once (STU-017).** The sentences paraphrasing Ambrose II.8,
  Chrysologus Sermon 140, Jerome's *immaculatus* and Ambrose II.7 are cut;
  the summary paragraph of the three answers on Eph 1:4 is replaced by one
  sentence saying why Augustine's bears on Mary's preservation. Each Father's
  answer is stated in its own paragraph and compared there once.
- **The "already complete" refrain (STU-018).** Removed from the anagogical
  senses of the first and second interpretations and from section 50, except
  once, in the third interpretation's section on Ephesians 5:27, where it is
  marked as the study's inference from the Preface and the Collect. The second
  interpretation's allegorical and anagogical senses now follow
  `interpretations.md` (Augustine, *De praedestinatione sanctorum* 36 and 37,
  bound in binding 58; Chrysostom on Eph 1:6), and the application of
  Eph 1:4 and 1:6 to Mary is marked as the study's own.
- **Advisories.** Bernard's question on grace before existence, Letter 174
  section 6, is quoted (Eales, read in the tracked text), and the place where
  the definition parts from his two refused answers is stated (STU-023). The
  locators of Augustine's feminine lemma and Bede's sun of justice are
  corrected (STU-022; the Augustine binding's loci were not widened, so the
  lemma is no longer quoted from II.1.2). The plan sentences (STU-020), the
  text-agency sentences of section 30 (STU-019), the comparison's restatement
  of each interpretation and its table row of Fathers (STU-013, STU-021), and
  the second description of the Preface (STU-011) are revised.

**Substantive word count.** About 11,900 words on the same measure as
iteration 0. The appendices are unchanged at about 1,800 words.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` for the research edition with presentation,
format, authority and orientation-v4 requirements;
`tools/check-proper-components` (content phase); `tools/tpt web-edition`
conversion to the run's author-study web probe for this iteration (twelve
`proper-*` anchors, each once); `tools/check-web-edition`; and every
content-preflight check for the research edition, with provenance-matches-run.
A scratch pdfLaTeX build with a placeholder revision stamp set 27 pages with no
TeX errors and no overfull boxes; it is not a print proof.

**Checks not passed, with cause.** `tools/document-schema check` reports that
`synthesis.tex` does not yet exist, as at iterations 0 and 1.

## Expansive study: proper-study `0b5aaace6f7454a3`, author-study, iteration 3 (2026-12-09)

**Revised.** The blocking finding of the iteration-2 study review (STU-024)
and, in the same files, the advisories STU-025 to STU-029. Section files
changed: `00-opening.tex`, `30-new-eve-enmity.tex`,
`40-full-of-grace-redemption.tex`, `50-church-without-spot.tex` and
`60-comparison.tex`. The manifests, research records and generated files are
unchanged.

- **The second reading in the first interpretation (STU-024).** Section 30 now
  gives Ephesians 1:4 a clause where the prayers are read with Gn 3:15: Paul
  blesses God, who chose us in Christ before the foundation of the world. The
  clause says that Paul speaks of all who are in Christ and does not mention
  Adam or the fall; the link to Genesis 3 (the choice made before the fall the
  first reading tells) is stated as an inference, credited neither to Paul nor
  to a Father, as `interpretations.md` Reading 1 records it (editorial
  proposal). The verse is given no Marian sense there.
- **Advisories.** The optional solemn blessing has a clause in the second and
  third interpretations (STU-025). The entrance antiphon, the blessing beside
  Jerome, the Collect's dwelling beside Ps 86:2, Bede on "blessed among
  women" beside Ambrose's type, and the Preface's purpose beside Ambrose II.17
  now state their connections (STU-026). The inferences of sections 40 and 50
  are marked by their own wording, and the negatives name the Fathers quoted;
  "gloss" and "joins" are replaced (STU-027). Jerome's healing of the penitent
  is kept in the inference on Malachi (STU-028). The opening and the
  comparison table give Aquinas's objection its object, her preservation, and
  keep Bernard as writing against the feast (STU-029).

**Substantive word count.** About 12,100 words on the same measure as
iteration 0. The appendices are unchanged at about 1,800 words.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` for the research edition with presentation,
format, authority and orientation-v4 requirements;
`tools/check-proper-components` (content phase); `tools/tpt web-edition`
conversion to the run's author-study web probe for this iteration (twelve
`proper-*` anchors, each once); `tools/check-web-edition`; and every
content-preflight check for the research edition, with provenance-matches-run.
A scratch pdfLaTeX build with a placeholder revision stamp set 27 pages with no
TeX errors and no overfull boxes; it is not a print proof.

**Checks not passed, with cause.** `tools/document-schema check` reports that
`synthesis.tex` does not yet exist, as at iterations 0 to 2.

## Expansive study: proper-study `0b5aaace6f7454a3`, author-study, iteration 4 (2026-12-09)

**Revised.** The blocking finding of the iteration-3 study review (STU-030)
and, in the same files, the advisories STU-031 and STU-032. Section files
changed: `20-element-by-element.tex`, `30-new-eve-enmity.tex`,
`40-full-of-grace-redemption.tex` and `50-church-without-spot.tex`. The
manifests, research records and generated files are unchanged.

- **Marking the study's own steps (STU-030).** The fronted clauses of reading
  or hearing one text with another are replaced across the study, not only at
  the cited lines: each step is now a plain sentence in the study's voice, or
  is marked by an ordinary connective, and none is credited to a text or a
  Father. The sentence in section 50 restating Augustine on the two psalms and
  the sentence restating Bede on Malachi are cut. The one marker the review
  left standing, the "short step" in section 40, keeps its wording without the
  clause before it. The entrance antiphon sentence of the text-by-text section
  loses its fronted participle in the same sweep.
- **Advisories.** The second interpretation's allegorical sense says what the
  Collect says and draws the identification with Paul's grace once, as the
  study's own (STU-031). The third interpretation's answer to its difficulty
  is stated as the study's: Mary is the first of the city's citizens, not a
  replacement for the city (STU-032).

**Substantive word count.** About 12,000 words on the same measure as
iteration 0. The appendices are unchanged at about 1,800 words.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` for the research edition with presentation,
format, authority and orientation-v4 requirements;
`tools/check-proper-components` (content phase); `tools/tpt web-edition`
conversion to the run's author-study web probe for this iteration (twelve
`proper-*` anchors, each once); `tools/check-web-edition`; and every
content-preflight check for the research edition, with provenance-matches-run.
No scratch PDF build was made at this iteration.

**Checks not passed, with cause.** `tools/document-schema check` reports that
`synthesis.tex` does not yet exist, as at iterations 0 to 3.

## Expansive study: proper-study `0b5aaace6f7454a3`, author-study, iteration 5 (2026-12-09)

**Revised.** The blocking finding of the synthesis review that routed to the
study (SYN-001, which also clears the standing advisory STU-034). One section
file changed: `40-full-of-grace-redemption.tex`. The manifests, research
records, generated files and the concise study are unchanged.

- **The rule and its exceptions (SYN-001).** The opening paragraph of the
  Bernard–Aquinas subsection no longer says, in the study's voice, that every
  child of Adam but Christ is born into the condition of Genesis 3. It now says
  that the descendants of the first parents are conceived in that condition,
  that Christ was conceived free of it, and that the prayers say God kept Mary
  alone of the rest from it. The question is placed at conception, as in the
  definition, the Collect and the Prayer after Communion, and Bernard's premise
  is left to Bernard.

**Substantive word count.** About 12,000 words on the same measure as
iteration 0. The appendices are unchanged at about 1,800 words.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` for the research edition with presentation,
format, authority and orientation-v4 requirements;
`tools/check-proper-components` (content phase); `tools/tpt web-edition`
conversion to the run's author-study web probe for this iteration (twelve
`proper-*` anchors, each once); `tools/check-web-edition`; and every
content-preflight check for the research edition, with provenance-matches-run.
No scratch PDF build was made at this iteration.

**Checks not passed, with cause.** `tools/document-schema check` reports that
`homily.tex` does not yet exist; the concise study's draft is in the working
tree and the homily is not yet derived.

## Concise study: proper-study `0b5aaace6f7454a3`, derive-synthesis, iteration 0 (2026-12-09)

**Written.** The concise study from the accepted expansive study (study review
iteration 4, PASS): `[document.synthesis]` in `publication.toml` (metadata
fields; `opening` region with the `inventory` and `overview` components; `body`
region with `themes`, a page break, `commentary` and `synthesis-apparatus`),
and five section files under `synthesis/`. `synthesis.tex` and
`generated/scriptural-date-location-page.tex` were produced by
`tools/tpt document-types refresh`, not by hand. `proper-components.toml` is
unchanged: its synthesis-only components and the `chronology-page` component
with both chronology references were already declared.

**Scope of the concise study.**

- Page 1: the twelve appointed texts in the shared `properinventory` form,
  grouped by part of the Mass, with the solemn blessing marked optional and its
  alternative named; then the four overview rows in `conciseoverview`.
- Page 2: the generated Scriptural Date and Location page.
- Pages 3–4: The Propers: Themes and Movement, in the order of the Mass, with
  the study-translation notice at the first Scripture quotation.
- From page 5: four sections organized by question, not by interpretation:
  the woman of Gn 3:15 (pronoun and verb, the three readers of the feminine,
  the Eve–Mary comparison, Gn 3:20 given to Mary by Chrysologus and to the
  Church by Bede, Chrysologus's "pledged in the womb" and Mita's inference, the
  bull's argument); "full of grace" and Eph 1:4–6 (the three answers of
  Augustine, Chrysostom and Jerome kept as a real disagreement, and the three
  interpretations' different inferences from the verse); the Bernard–Aquinas
  objection, Bede's cleansing at the Annunciation, and the prayers' account of
  preservation as redemption; the two antiphons (Jerome, Augustine, Ambrose's
  type, Bede and Jerome on Malachi), with the entrance antiphon and the sun of
  justice compared across all three interpretations; and the Prayer after
  Communion and the moral and anagogical senses compared.
- Terminal apparatus: Appendix: Scope and Qualifications (celebration and
  edition, the study-translation notice with the Gn 3:15 and Lk 1:28
  differences, the prayers described and not reproduced, source and rights
  limits, connections between texts as drawn from each Father's own passage),
  References (29 entries, every one cited in the concise prose), and the
  type's revision and rights colophon.

**Precision carried from the study's standing advisories.** The concise prose
does not repeat the study sentences that STU-033 to STU-036 report. It makes no
claim about Augustine and Genesis on Ps 97 (STU-033). The redemption question
says that the descendants of the first parents are conceived in their
condition, that Christ was conceived free of it, and that the prayers say God
kept Mary alone of the rest from it (STU-034). Each limit on the Fathers is
stated once, at the claim it bounds (STU-035). The difficulty of the Communion
antiphon is stated as the texts raise it, without an imagined objector or a
question of lawfulness (STU-036). The research advisories are also respected:
Chrysostom's 1:6 reasoning is given in his order (RES-021); Jerome is not said
to leave the sun of justice unnamed (RES-022); and the Preface's reason, a
worthy Mother for the Son, is kept apart from the Collect's ground, the Son's
foreseen death (RES-023). The study's comparison sentence that the first and
third interpretations "rest chiefly on the Lectionary and the antiphons" is not
carried over, because the third also rests on the Preface; the concise study
says which texts each interpretation rests on. No new source or claim was
added; every attribution and quotation was checked against the study's text.

**Substantive word count.** About 5,900 words: about 530 on page 1 (inventory
and overview), about 1,390 in Themes and Movement and about 4,000 in the
developed commentary. The apparatus adds about 860 words.

**Checks run on the final sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the synthesis content check of
`scripts/_proper_study.py` with presentation, format, authority, orientation
and orientation-v4 requirements; `tools/check-proper-components --phase content
--edition synthesis`; every synthesis content-preflight check of the
`synthesis-preflight` gate (references-used, identifiers-resolve,
bindings-valid, restricted-not-reproduced, relation-coverage,
unquoted-not-quoted, structural-meta-labels, house-voice, section-references,
chronology-record-current, chronology-annotations-current,
chronology-claims-supported and provenance-matches-run); conversion of the
synthesis companion reader from `synthesis.tex` with the converter's own
edition selection and audits; and `tools/check-web-edition` for the leaf. A
scratch pdfLaTeX build with a placeholder revision stamp, outside the print
tooling, set 11 pages with no TeX errors, no overfull boxes and settled
references. Its auxiliary file placed the inventory and overview markers on
page 1, the chronology markers on page 2, themes from page 3 to page 4 and the
commentary start on page 5, and the colophon on the final page with the
References. It is not a print proof.

**Checks not passed, with cause.** `tools/document-schema check` and the
all-editions component and web-edition checks stop on the missing
`homily.tex`, which the homily stage writes.

**Not done.** No print export, no rendered inspection of the web reader, and
no review of the concise study. The contribution record in
`generation-metadata.tex` is unchanged: this stage ran with the same model,
effort and client as the declared contribution, and the rule against an exact
duplicate declaration applies.

## Concise study: proper-study `0b5aaace6f7454a3`, derive-synthesis, iteration 1 (2026-12-09)

**Revised.** The two blocking findings of the synthesis review that routed to
the concise study (SYN-002 and SYN-003). Two section files changed:
`synthesis/20-commentary.tex` and `synthesis/10-themes.tex`. The manifests,
the generated files, the expansive study and the research records are
unchanged.

- **The three interpretations introduced (SYN-002).** The commentary now
  opens with a short section, "Three Interpretations and Their Questions",
  which carries the `commentary:start` marker. It names each interpretation
  by its order, says which text it begins from, the question it asks, the
  texts it rests on and what it finds (Mary as the new Eve and the fall
  reversed; preservation as redemption given in advance, against the
  difficulty Aquinas raised and Bernard's opposition to the feast; Mary as
  the beginning of the Church). It then names the three section headings that
  take up those questions in the same order. The Gn 3:20 paragraph now says
  "the first" and "the third" interpretation, so the interpretations are
  called by the same ordinal names throughout. The arguments of the
  commentary are unchanged. Every element of the introduction is taken from
  the study's opening, lane introductions and comparison table.
- **Attributions restored (SYN-003).** (a) Themes, Annunciation paragraph:
  the bull is no longer said to make Justin's and Irenaeus's reading of
  Gn 3:15 its own. It now reports that "the Fathers and writers of the
  Church" saw the Redeemer and his Mother designated together in the verse,
  and concludes from the "eternal enmity" that she was never under the
  serpent's power. Checked in the Murphy 1855 English, the Gn 3:15
  paragraph. (b) Commentary, the prayers' account of preservation: Augustine
  is said to call the psalm's salvation Christ himself, and the sentence now
  adds that he does not speak of Mary there and that the link to the
  Collect's foreseen death is drawn from the prayer, as in the study.
  Checked in the Latin of *Enarrationes in Psalmos* 97.2 (*Notum fecit
  Dominus salutare suum. Ipsa dextera, ipsum brachium, ipsum salutare Dominus
  noster Jesus Christus*).

**Substantive word count.** About 6,300 words on this iteration's count:
about 560 on page 1 (unchanged), about 1,410 in Themes and Movement and about
4,350 in the developed commentary, of which about 290 are the new
introduction. The apparatus is unchanged.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the synthesis content check of
`scripts/_proper_study.py` with presentation, format, authority, orientation
and orientation-v4 requirements; `tools/check-proper-components --phase
content --edition synthesis`, also with the scratch build's auxiliary file;
every synthesis content-preflight check, with provenance-matches-run; and
`tools/check-web-edition` for the leaf. A scratch pdfLaTeX build with a
placeholder revision stamp, outside the print tooling, set 12 pages with no
TeX errors and no overfull boxes. Its auxiliary file placed the inventory and
overview markers on page 1, the chronology markers on page 2, themes from
page 3 to page 4 and the commentary start on page 5. It is not a print proof.

**Not done.** No print export, no rendered inspection of the web reader, and
no review of the revised concise study. The contribution record in
`generation-metadata.tex` is unchanged, for the reason given at iteration 0.

## Concise study: proper-study `0b5aaace6f7454a3`, derive-synthesis, iteration 2 (2026-12-09)

**Revised.** The one blocking finding of the synthesis review that routed to
the concise study (SYN-007), with four of the standing advisories. Three
section files changed: `synthesis/20-commentary.tex`,
`synthesis/10-themes.tex` and `synthesis/05-overview.tex`. The manifests, the
generated files, the expansive study and the research records are unchanged.

- **Self-description removed (SYN-007).** In "Three Interpretations and Their
  Questions" the opening sentences about "the pages that follow" and the
  paragraph listing the next three section titles, the comparison method and
  the last section's subject were deleted; the section now opens with the
  first interpretation and keeps its three paragraphs unchanged. The section
  headings are unchanged. The closing paragraph of the commentary keeps only
  the sentence on what the three interpretations agree about; the three
  sentences repeating what each "rests on" and "finds" were cut. No argument
  of the commentary changed.
- **Advisories cleared.** SYN-004: the overview's Literal row now says that
  the antiphons take Isaiah's words of Zion and the psalm's praise of the
  city of God and sing them of Mary. SYN-005: the entrance-antiphon paragraph
  now opens on how each interpretation reads the clothed speaker; the
  sentence on Bede's sun in the second interpretation now says that it speaks
  of grace received at the Annunciation, not at her conception, as the
  study's second interpretation says; the chiastic sentence closing the
  Prayer after Communion paragraph of the themes pages was cut. SYN-008: the
  Ephesians 5:27 phrase in the themes pages' Preface paragraph is no longer
  in quotation marks. SYN-006 was left: the study gives no date or
  description of either Vulgate edition from which a gloss could be derived.

**Substantive word count.** About 6,150 words on this iteration's count:
about 570 on page 1, about 1,400 in Themes and Movement and about 4,190 in
the developed commentary. The apparatus is unchanged.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the synthesis content check of
`scripts/_proper_study.py` with presentation, format, authority, orientation
and orientation-v4 requirements; `tools/check-proper-components --phase
content --edition synthesis`, also with the scratch build's auxiliary file;
every synthesis content-preflight check, with provenance-matches-run; and
`tools/check-web-edition` for the leaf. A scratch pdfLaTeX build with a
placeholder revision stamp, outside the print tooling, set 12 pages with no
TeX errors and no overfull boxes. Its auxiliary file placed the inventory and
overview markers on page 1, the chronology markers on page 2, themes from
page 3 to page 4 and the commentary start on page 5. It is not a print proof.

**Not done.** No print export, no rendered inspection of the web reader, and
no review of the revised concise study. The contribution record in
`generation-metadata.tex` is unchanged, for the reason given at iteration 0.

## Homily: proper-study `0b5aaace6f7454a3`, derive-homily, iteration 0 (2026-12-09)

**Written.** By `claude-opus-5-5` in a fresh Claude Code subagent (packet
effort high), from the reviewed expansive study (study review iteration 5,
PASS) and the reviewed concise study (synthesis review iteration 2, PASS). No
prior, carried or advisory finding was forwarded in the packet. Written:
`[document.homily]` in `publication.toml` (metadata fields, the `homily`
region with the `homily` component and the `apparatus` region with the
`homily-apparatus` component, closing `body-colophon`), `homily/10-homily.tex`
and `homily/90-note.tex`. `homily.tex` was produced by `tools/tpt
document-types refresh`, not by hand. `proper-components.toml` already
declared both homily components and is unchanged; no study or concise
section, research evidence record or chronology file was changed. The
contribution record in `generation-metadata.tex` is unchanged: this stage ran
with the same model, effort and client as the declared contribution.

- **Argument.** The second interpretation, *Full of Grace and Chosen Before
  the World*, joined with the first, *The Woman at Enmity with the Serpent*,
  for Genesis 3:15 and the Eve and Mary comparison; from the third only the
  Preface's beginning of the Church with Eph 5:27. The concise study relates
  the first two as compatible: both make the preservation God's act, and only
  the second takes up the Doctors' objection. Sequence: the feast is not the
  conception the Gospel announces; the scene of Gn 3:9-15 and God's "I will
  put enmities"; the pronoun of 3:15b (Hebrew, Douay-Rheims, the reading as
  proclaimed, the *Ordo* rubric); Irenaeus on the seed (V.21.1) and Augustine
  on the psalm's holy arm (*En. in Ps.* 97.1); Mary's place in 3:15a and the
  bull's *with him and through him*; Justin (*Dial.* 100) and Irenaeus
  (III.22.4) on the two virgins; the greeting and the consent (Lk 1:28, 38);
  the bull's step from the eternal enmity to the first instant; Bernard
  (Letter 174) and Aquinas (III q. 27 a. 2 and ad 2); the Collect's
  *praevisa* and the Prayer over the Offerings; Eph 1:4 (*immaculati*) and
  1:6 (*echaritōsen*, shared with Lk 1:28), with Chrysostom (*Hom. in Eph.*
  1) and Augustine (*De praed. sanct.* 36); the Preface with Eph 5:27; the
  Collect's petition and the Prayer after Communion; Jerome's Rom 16:20 on Gn
  3:15; the altar.
- **What changes for the listener, and the textual detail that changes it.**
  The familiar difficulty is twofold: the feast is easily taken for the
  conception announced in the Gospel, and Aquinas asked whether one never
  touched by original sin needed a Saviour. The details that change it are
  God's first person in Gn 3:15a, *ponam*, "I will put enmities", which makes
  the enmity God's act and gives Mary her place in that half of the verse,
  and the Collect's *praevisa*, which names as the cause of the preservation
  a death that came after it. With Eph 1:4 and 1:6, the listener hears Mary's
  preservation as redemption by the cross given before the cross, and her
  holiness as what God chose every one of the baptized for, healed in them by
  the same death. The argument does not survive replacing the readings: it
  turns on Gn 3:15a, Lk 1:28, Eph 1:4 and 1:6 and the Collect.
- **Attribution kept to each witness.** The comparison of disobedience and
  obedience is credited to Justin and Irenaeus only; Jerome's Letter 22 and
  Bede are not used (SYN-009). Ambrose is not used (STU-039, SYN-010). The
  rubric on 15b is reported in the note with its verb, *interpretari*, and the
  speech says that the Church "understands" the line by the Hebrew (SYN-011).
  The speech tells only the man's "I hid myself" (v. 10) and puts the
  doctrine of original sin in its own sentences, not in Genesis (STU-037).
  The Preface is credited only with the worthy Mother and the beginning of
  the Church, not with the cause of the preservation (RES-023). Chrysostom's
  account of the praise of grace is not used (RES-021); only his 1:6 gloss
  and image are. The connection of the psalm with Genesis, the inference from
  the eternal enmity to the first instant, the pairing of Lk 1:28 with Eph
  1:6, the application of Eph 1:4 and 5:27 to Mary, and the statement that to
  be kept from the stain by Christ's death is to be saved by him are named in
  the note as the homily's or the studies' own. In the last of these the
  speech states the inference in its own voice and does not credit it to the
  Collect.
- **The response beside recent ones in the series.** The Claude homilies for
  the Second and Fourth Sundays of Advent, Year B, ask for a word of comfort to
  one who grieves over his sins and for the Lord to scatter the rival that
  claims a seat in the heart. This one asks
  the listener, before Communion, to name to God the wound he knows best and
  to ask Mary's prayers that the Sacrament heal it. It grows from the Collect's
  petition for cleansing through her intercession and the Prayer after
  Communion's petition for the healing of the wounds of the fault from which
  she was kept, and it is said once.
- **Sources read for this stage.** Every Douay-Rheims quotation was compared
  mechanically with the tracked Challoner text (Gn 3:9, 10, 15; Ps 97:1; Lk
  1:28, 38; Eph 1:4, 6; Rom 16:20). Read in tracked texts: Justin, *Dial.*
  100, and Irenaeus III.22.4 and V.21.1 (ANF I, CCEL text); Augustine, *De
  praed. sanct.* 36 (NPNF I.5); Chrysostom, *Hom. in Eph.* 1 on 1:6 (NPNF
  I.13); Augustine, *En. in Ps.* 97.1, Latin; Jerome, *Quaest. hebr. in Gen.*
  on 3:15, Latin; Bernard, Letter 174, sections 5-8 (Eales); Aquinas, *ST* III
  q. 27 a. 2, body and replies 1-3 (English Dominican text); Pius IX,
  *Ineffabilis Deus*, the Gn 3:15 paragraph and the definition (Murphy 1855
  English OCR). The Missal prayers were described from the studies'
  descriptions; the shared owner's record was not reread at this stage.
- **Length.** 1,476 spoken words: an estimated 11.4 to 12.3 minutes at 130 to
  120 words a minute; 84 sentences, averaging about 18 words, the longest 30.
  The text was read through silently for sense and for one hearing. It was not
  spoken aloud or timed, and it has not been reviewed.
- **Upstream observations for the homily reviewer.** None new. The standing
  advisories STU-037, STU-038, STU-039, SYN-006, SYN-009, SYN-010 and SYN-011
  remain in the studies as recorded; the homily depends on none of them.
- **Checks run (2026-12-09).** Passed: `tools/tpt document-types refresh
  --check`; `scripts/_proper_study.py check`, content phase, homily edition,
  source mode, date 2026-12-08, with the presentation, format, authority,
  orientation and orientation-v4 requirements; every `check-content-preflight`
  check of the homily edition, including `references-used`, `house-voice`,
  `section-references` and `provenance-matches-run`; `document-schema check
  --phase content --run-gates` (no errors, three outputs);
  `check-generation-metadata`; `check-proper-components --phase content
  --edition homily`; `check-web-edition`. An author proof built with
  `tools/print-document` into scratch (not a print review) set 4 pages, the
  speech in two columns on pages 1-2, the note and References on pages 3-4
  with the colophon on page 4, with no overfull boxes or undefined
  references.

## Homily: proper-study `0b5aaace6f7454a3`, derive-homily, iteration 1 (2026-12-09)

**Revised.** By `claude-opus-5-5` in a fresh Claude Code subagent (packet
effort high), after homily review iteration 0 (CHANGES_REQUIRED: one blocking
finding, HOM-001, and six advisories, HOM-002 to HOM-007). Changed:
`homily/10-homily.tex` and `homily/90-note.tex` only. `homily.tex` was
refreshed with `tools/tpt document-types refresh` and is unchanged;
`publication.toml`, `proper-components.toml`, the studies and the research
records are unchanged. The contribution record in `generation-metadata.tex` is
unchanged, as at iteration 0.

- **HOM-001 (blocking), repaired.** The step from Genesis 3:15 to the first
  instant now has a premise that reaches it: the bull calls the enmity
  eternal, an eternal enmity has no break in it, and God announced it in Eden
  long before Mary was born; so there was no moment of her life, not even the
  first, when she stood on the serpent's side. This is the position Bernard
  and Thomas, reported next, deny. The note now records that step as the
  speech states it and says that the studies draw the same conclusion from the
  bull's "eternal enmity", taken as complete and never interrupted.
- **Advisories cleared.** HOM-002: Augustine's point on Eph 1:4 is given in
  plain words with its antecedent (God chose us not because he saw that we
  would be holy but to make us holy, by his grace), checked against *De
  praed. sanct.* 36 (NPNF I.5). HOM-003: Jerome on Gn 3:15 with Rom 16:20 now
  has its own paragraph after Augustine on the psalm, with his reason, from
  the Latin, that our steps too are hindered by the serpent; the last paragraph
  keeps to the Collect's dwelling and the altar. HOM-004: the response keeps
  the wound and the sin apart ("the weakness that draws you back to the same
  sin"). HOM-005: the Collect is reported in three places in the speech's own
  construction from the Latin (*dignum Filio tuo habitaculum praeparasti*;
  *ex morte eiusdem Filii tui praevisa*; *nos quoque mundos eius
  intercessione ad te pervenire*), and, on the same rule, the Prayer after
  Communion (*illius in nobis culpae vulnera reparent*) and the Preface's
  clause on the Church as the Son's bride are now described in separate
  sentences of the speech's own order rather than in a clause-for-clause
  sequence. The Latin of the Collect and the Prayer after Communion was read
  in the shared postconciliar propers record, the Preface in the study's
  description; the approved English was not consulted. HOM-006: the note's list is headed
  "What each author says", and Bernard's locus is Letter 174, sections 2 and
  5-8, read again in the Eales text (the Jeremiah and John the Baptist
  comparison is in section 2, sanctification in the womb after conception in
  section 6). HOM-007: the note's paragraph on the familiar difficulty is
  reduced to one sentence naming the three texts the argument depends on; the
  audit entry for iteration 0 keeps the change and the textual detail.
- **Length.** 1,537 spoken words by a count that strips TeX comments and
  commands: an estimated 11.8 to 12.8 minutes at 130 to 120 words a minute;
  89 sentences, averaging about 17 words, the longest 30. Read through
  silently for sense and for one hearing; not spoken aloud or timed, and not
  yet reviewed.
- **Checks run (2026-12-09).** Passed: `tools/tpt document-types refresh
  --check`; `scripts/_proper_study.py check`, content phase, homily edition,
  source mode, date 2026-12-08, with the presentation, format, authority,
  orientation and orientation-v4 requirements; every `check-content-preflight`
  check of the homily edition, and `provenance-matches-run`; `document-schema
  check --phase content --run-gates` (no errors, three outputs);
  `check-generation-metadata`; `check-proper-components --phase content
  --edition homily`; `check-web-edition`. An author proof built with
  `tools/print-document` into scratch (not a print review) set 4 pages with no
  overfull boxes or undefined references.

## Expansive study: proper-study `0b5aaace6f7454a3`, author-study, iteration 6 (2026-12-09)

**Revised.** The blocking finding of the web review that routed to the study
(WEB-001) and, in the same file, the advisory WEB-002. Section files changed:
`30-new-eve-enmity.tex`, `40-full-of-grace-redemption.tex`,
`50-church-without-spot.tex` and `60-comparison.tex`. The manifests, research
records, generated files, the concise study and the homily are unchanged.

- **One limit said once (WEB-001).** The limit that the Fathers quoted do not
  speak of Mary's conception, or do not apply a verse to her, now stands only
  where silence would mislead: the opening; the bull's conclusion from the
  enmity, with the five Fathers who compared Eve and Mary; the step from
  Ephesians 1:4 to Mary in the second interpretation, marked once by "neither
  Paul's nor any Father's"; the communion antiphon's application, stated once
  as the liturgy's own; and Bede's "when she conceived the Lord". Bede's
  cleansing at the Annunciation, Ambrose's "first" and Mita's inference from
  Chrysologus keep their limits beside those claims. The restatements are cut
  across the study, not only at the cited lines: Augustine on Ps 97 with
  Genesis, the close of the Eve–Mary comparison, Chrysologus's sentence,
  Augustine's moral reading of the feminine, the Fathers and the two uses of
  the verb, the close of the Fathers on the fullness of grace, Augustine on
  the psalm's salvation, the second interpretation's allegorical sense, the
  third interpretation's opening sentence on the antiphon texts, "Here a
  Father does speak of Mary", the Ephesians 5 inference, and the comparison's
  first clause on the readings. Where a sentence was cut the paragraph says
  what the Father reads, and the study's own steps are marked by "so", "if"
  and "yet". No inference is moved to a Father or a text.
- **Advisory cleared.** The communion antiphon's difficulty is stated as the
  texts raise it, without an imagined questioner or a question of lawfulness
  (WEB-002).

**Substantive word count.** About 11,850 words on the same measure as
iteration 0. The appendices are unchanged at about 1,800 words.

**Checks run on the revised sources (2026-12-09).** Passed:
`tools/tpt document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` for the research edition with presentation,
format, authority and orientation-v4 requirements;
`tools/check-proper-components` (content phase); every content-preflight
check for the research edition, with provenance-matches-run; `tools/tpt
web-edition` conversion to the run's author-study web probe for this
iteration (twelve `proper-*` anchors, each once); `tools/check-web-edition`;
and `tools/document-schema check --phase content --run-gates` (no errors,
three outputs). No scratch PDF build was made at this iteration. The
canonical web edition is not regenerated by this stage.

## Concise study: proper-study `0b5aaace6f7454a3`, derive-synthesis, iteration 3 (2026-12-09)

**Revised to follow the expansive study.** The study's iteration 6 states once,
where silence would mislead, the limit that the Fathers quoted do not speak of
Mary's conception or apply a verse to her (WEB-001), and states the communion
antiphon's difficulty without an imagined questioner (WEB-002). The concise
study carried four restatements of the same limit that the study cut, and one
statement of it in a different place from the study's. One file changed,
`synthesis/20-commentary.tex`; the manifests, the generated files, the other
concise components, the expansive study, the homily and the research records
are unchanged.

- Cut, as in the study: "The sentence says nothing of the serpent or of sin"
  after Chrysologus's "pledged in the womb" (Mita's inference keeps its limit
  beside it); "the Fathers quoted here comment on each verse apart" after the
  one verb of Luke 1:28 and Ephesians 1:6; and "He does not speak of Mary
  there" after Augustine on Psalm 97 (98), which now reads "The Son he names
  is the Son whose foreseen death, in the Collect, preserved her."
- Moved, as in the study: the lead sentence of "Zion's Praise Sung of Mary",
  "In their own commentaries the Fathers read both texts of the Church", is
  cut, since Jerome's and Augustine's readings follow at once; the limit now
  stands once at the communion antiphon's application: "the application to
  her is the liturgy's own". The question that follows is the third
  interpretation's own and is worked out in the next paragraph, as before.
- Kept, as the study keeps them: the opening statement in Themes and
  Movement; "These Fathers speak of the Annunciation" before the bull's
  conclusion; Chrysologus and the bull; the step from Ephesians 1:4 to Mary
  ("none of these Fathers applies the verse to Mary");
  Bede's cleansing at the Annunciation; Ambrose's "first"; and Bede's "when she
  conceived the Lord". No claim, source or attribution was added, and no
  inference moved to a Father or a text.

**Substantive word count.** About 6,120 words on the iteration 2 count: page 1
and Themes and Movement unchanged, the developed commentary about 30 words
shorter. The apparatus is unchanged.

**Checks run on the revised sources (2026-12-09).** Passed: `tools/tpt
document-types refresh --check`; the synthesis content check of
`scripts/_proper_study.py` with presentation, format, authority, orientation
and orientation-v4 requirements; `tools/check-proper-components --phase
content --edition synthesis`, also with the scratch build's auxiliary file;
every synthesis content-preflight check, with provenance-matches-run;
`tools/check-web-edition` for the leaf; `tools/document-schema check --phase
content --run-gates` (no errors, three outputs); and conversion of the concise
reader from `synthesis.tex` through the converter's edition selection, into
scratch. A scratch pdfLaTeX build with a placeholder revision stamp, outside
the print tooling, set 12 pages with no TeX errors and no overfull boxes. Its
auxiliary file placed the inventory and overview markers on page 1, the
chronology markers on page 2, themes from page 3 to page 4 and the commentary
start on page 5. It is not a print proof.

**Checks not passed, with cause.** `tools/web-edition check --leaf` stops
before converting because the publication has no alpha or hold disposition.

**Not done.** No print export, no rendered inspection of the web reader, and
no review of the revised concise study. The contribution record in
`generation-metadata.tex` is unchanged, for the reason given at iteration 0.

## Homily: proper-study `0b5aaace6f7454a3`, derive-homily, iteration 2 (2026-12-09)

**Aligned with the revised study.** By `claude-opus-5-5` in a fresh Claude
Code subagent (packet effort high), after the study's iteration 6 (WEB-001,
WEB-002) and the concise study's iteration 3. No prior, carried or advisory
finding was forwarded in the packet. One file changed, `homily/90-note.tex`;
the spoken text, `publication.toml`, `proper-components.toml`, `homily.tex`,
the studies and the research records are unchanged. The contribution record
in `generation-metadata.tex` is unchanged, as at iteration 0.

- **The speech.** It states the limit twice, each where the study keeps it:
  "None of today's readings speaks of Mary's conception" in the opening, and
  "These Fathers speak of the Annunciation" before the bull's step from the
  eternal enmity to the first instant. It carries none of the restatements the
  study cut, and its other steps are spoken in the preacher's own voice
  without a disclaimer. Nothing in it is changed.
- **The note.** Two restatements matching the ones the study and the concise
  study cut are removed: "without connecting the psalm with Genesis or with
  Mary" after Augustine on Psalm 97 (98):1, and "which the Fathers cited
  comment on apart" after Gabriel's greeting set beside Ephesians 1:6. Both
  connections remain in the note's list of what is the homily's or the
  studies' own and no Father makes, so no inference is moved to a Father.
  "Though Paul says `us'" stays with Ephesians 1:4, where the study keeps the
  limit.
- **Length.** Unchanged: 1,537 spoken words, an estimated 11.8 to 12.8
  minutes at 130 to 120 words a minute. Not spoken aloud or timed, and the
  revised note has not been reviewed.

**Checks run (2026-12-09).** Passed: `tools/tpt document-types refresh
--check`; `scripts/_proper_study.py check`, content phase, homily edition,
source mode, date 2026-12-08, with the presentation, format, authority,
orientation and orientation-v4 requirements; every `check-content-preflight`
check of the homily edition, and `provenance-matches-run`; `check-proper-components
--phase content --edition homily`; `document-schema check --phase content
--run-gates` (no errors, three outputs); `check-generation-metadata`;
`check-web-edition`. No scratch print build was made at this iteration.

## Install-publication: proper-study `0b5aaace6f7454a3`, install-publication, iteration 0 (2026-12-09)

Recorded by `claude-opus-5-5` in a fresh Claude Code subagent (packet effort
high). No prior, carried or advisory finding was forwarded. No prose, evidence
record, component manifest, entrypoint or generation record was changed.

**Completed reviews.** From the run's engine state. The SHA-256 is that of the
accepting result. Every one of the run's 72 recorded result files still has its
recorded hash, and the five review seals, recomputed in source mode with the
pipeline's own seal commands before this stage's edits, equal the inputs the
accepting reviews sealed.

| Review | Iterations and dispositions | Accepting result SHA-256 |
| --- | --- | --- |
| Research review | 0 changes required; 1 changes required; 2 pass; 3 changes required; 4 pass | `0088b236dd84ced35ac56b04477f23db77abb1228862a6fa5d03989f4d66a7a8` |
| Study review | 0 changes required (routed to research); 1, 2 and 3 changes required; 4 pass; 5 pass; 6 pass | `18afeadcc0b35a45dc8109f2698bf6ffc562405c74963a957b91e90b0ea88d58` |
| Synthesis review | 0 changes required (routed to the study); 1 changes required; 2 pass; 3 pass | `40a2955c74760610c923dccdb5305c1712b18959b9e53a536348702d8e17057d` |
| Homily review | 0 changes required; 1 pass; 2 pass | `1eb588648c4fa64c9eb816069428cfbbe915e46db78494b558f8eb50b20f13b0` |
| Artifact gates | 0 pass; 1 pass | `8d6a7c139b783c8489d67a5012f7cc8e3099b15e615f90603c523961611646cd` |
| Web review | 0 changes required (routed to the study); 1 pass | `cec09e7b3fd55e4845e50640519d24efd63fc892082af661cbf2c19cc489a970` |

Research reviews 3 and 4 re-reviewed the research after the host's role
correction of the ICEL antiphonary binding (commit `02c3e42393`), which study
review 0 found had left the accepted research seal stale; review 4 passed. Study review 5 judged the SYN-001
repair, and study review 6 the WEB-001 repair; synthesis review 3 and homily
review 2 judged the companions brought into line after it, and web review 1
passed the repaired conversion. The engine holds one accepted finding, RES-016,
from research review.

**Web edition.** A fresh conversion of the study from current sources is
byte-identical to the reviewed one (SHA-256
`7d22a31102f5959013fc25947c101bb6f328b2b13902a1ec335bd55e3b6d57fd`, as in
`research/web-artifact.json`). The derived revision stamps from committed
sources are 2026-12-10T02:40:24Z (study), 2026-12-10T02:58:27Z (concise study)
and 2026-12-10T03:13:48Z (homily). `web-edition.toml` records web review 1 as
the study reader's inspection. No review of the synthesis and homily
conversions ran, so those readers are converter-verified only.

**Release records and catalog.** `make add-publication` created the three
release records (study, `-synthesis`, `-homily`), each `alpha` under
`perpetual-public-repository-2026`. In `library/novus-ordo-liturgy.md`, the
Claude cell of the PC-G03 row under "Solemnities never celebrated on a Sunday",
until now `Planned`, links the three readers, and the page has one `claude:`
marker for the leaf, GPT being the primary provider. The row's ChatGPT and
Gemini cells are unchanged; no other row or marker changed. No PDF was built or
linked.

**Checks run before the shared records were refreshed.** `tools/tpt
web-edition check --leaf`: three readers convert with every fidelity audit.
`scripts/_proper_study.py check`, publication phase, with the options of the
publication gate: passed. `make check-web-editions`: passed.

**Shared records.** The Claude publication inventory, its classification
review, the browser-product descriptor and the release bindings are refreshed
after this entry is written, because some of them bind this file. The stage's
result reports their outcomes.

**Standing findings.** No blocking finding stands. The advisories and
observations of the passing reviews are in
`evaluations/blocking-findings-v1.toml`.

**Print.** No export was requested. No PDF was built or inspected.

## Expansive study: proper-study `b9ee489b4bb28f17`, author-study, iteration 0 (2026-12-10)

**Revised.** This run carries the maintainer's request of 10 December 2026 to
repair the advisories recorded by run `0b5aaace6f7454a3`. No blocking, carried
or advisory finding was forwarded in the packet; the study's share of the
handoff's advisories was repaired from the revised research. Each source
behind a changed sentence was reread in its registered text before the
sentence changed. Section files changed: `10-appointed-texts.tex`,
`30-new-eve-enmity.tex`, `40-full-of-grace-redemption.tex`,
`50-church-without-spot.tex`, `60-comparison.tex` and `95-references.tex`.
`generation-metadata.tex` now states this run and adds this revision's
contribution. The manifests, research records, generated files, the concise
study and the homily are unchanged.

- **Original sin and the first reading (STU-037).** The objection of Bernard
  and Aquinas now opens with what the reading tells: the man says that he hid
  himself and admits that he ate of the tree (Gn 3:10, 12). The transmission
  of original sin to the first parents' descendants stands in its own
  sentence, as the Church's teaching.
- **The comparison's closing paragraph (STU-038).** The sentence assigning
  the first and third interpretations to the Lectionary and the antiphons, and
  the second to the prayers, disagreed with the table and is cut. The
  paragraph begins with Aquinas's objection.
- **Ambrose on Mary's pondering (STU-039).** The study now gives Ambrose's
  two reasons as he gives them on Lk 1:29 (*Expositio in Lucam* II.8,
  passage `luke-1-28-29`): she pondered with modesty, because she trembled,
  and with prudence, because she wondered at the new form of blessing.
- **Eve and Mary credited by clause (STU-040).** The close of the Annunciation
  comparison and the allegorical sense of the first interpretation now credit
  faith and obedience to Justin and Irenaeus, life through a woman against
  death through a woman to Jerome (Letter 22.21, NPNF II.6) and Bede (Hom.
  I.1, PL 94), and the mother of the living by grace to Chrysologus. Both were
  reread.
- **Bede's sun of justice said once (STU-041).** The full quotation stays in
  the third interpretation. In the second it is one clause keeping the
  communion antiphon.
- **The holy arm (STU-042).** "Augustine's holy arm" now reads "The holy arm,
  for Augustine, and the seed of the woman, for Irenaeus".
- **The rubric's verb (synthesis-review observation).** The first
  interpretation now says that the *Ordo* directs that the half-verse be
  interpreted according to the Hebrew truth, as the account of the appointed
  texts does.
- **Jerome on the sun of justice (from research RES-022).** The third
  interpretation now reports Jerome on Mal 3:1–2 (PL 25, unit 3.2, read in the
  bound text): the Lord who comes to his temple, the Church, is the judge of
  truth, the Son of Jn 5:22, "who is the sun of justice, and in whose wings is
  healing". Its allegorical sense names Jerome beside Bede. Bede remains the
  only Father joining the sun to Mary. The References entry now cites
  Malachi 3:1–2.
- **The *Nova Vulgata* (the study's share of SYN-006).** At its first use the
  study now says in one clause that it is the revised Latin Vulgate that John
  Paul II promulgated in 1979 chiefly for use in the liturgy, from
  *Scripturarum thesaurus* as `scope.md` §4 records it. No wording of that
  restricted text is reproduced. The References add the constitution.
- **Checked and left unchanged.** Research RES-021 (Chrysostom's order on Eph
  1:6) and RES-023 (the Collect's ground and the Preface's purpose) needed no
  study change: the study's anagogical sense already follows Chrysostom's
  order, and the study nowhere credits the Preface with the Collect's ground.
  The synthesis and homily advisories (SYN-006, SYN-009 to SYN-012, HOM-008)
  belong to their own stages.

**Substantive word count.** About 12,000 words on the same measure as
iteration 0 of the first run. The appendices are about 1,800 words.

**Checks run on the revised sources (2026-12-10).** Passed: `tools/tpt
document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` for the research edition with presentation,
format, authority, orientation and orientation-v4 requirements; the
content-preflight checks references-used, identifiers-resolve,
bindings-valid, relation-coverage, unquoted-not-quoted,
structural-meta-labels, house-voice, section-references, the three
chronology checks and provenance-matches-run; `tools/tpt web-edition`
conversion to the run's author-study web probe for this iteration (twelve
`proper-*` anchors, each once); and `tools/check-web-edition` for this leaf.
At first restricted-not-reproduced failed, on the research's binding of the
Holy See's English of *Scripturarum thesaurus* in the role
`translation-control`, which that check reads as a declaration that the
study's English is that restricted text's words. The study quotes none of it.
The binding is research's record and the study stage did not edit it. Before
the study's second pass the driver changed that binding's role to
`bibliographic`, the role of its Latin, and re-pinned its disposition row; the
change makes the accepted research review stale for that binding, and a new
independent research review is required. On the second pass
(2026-12-10) every check above was run again on the unchanged study and
passed, restricted-not-reproduced included (95 bound sources, 17 restricted,
none reproduced), with a fresh web-edition conversion to that iteration's
probe. No study text changed on that pass. No PDF was built. The canonical web
edition is not regenerated by this stage.

## Expansive study: proper-study `b9ee489b4bb28f17`, author-study, iteration 2 (2026-12-10)

**Revised.** Study review 0 of this run returned one blocking finding,
STU-043, owned by research, and four advisories. Research re-entered,
repaired STU-043 and the research side of STU-044 to STU-046, and passed a
new independent research review. This pass forwarded no blocking, carried or
advisory finding; it carries the study's share of the review's advisories
from the revised research. Section files changed:
`30-new-eve-enmity.tex`, `40-full-of-grace-redemption.tex` and
`50-church-without-spot.tex`. The manifests, research records, generated
files, generation metadata, the concise study and the homily are unchanged.

- **Two quotations made whole (STU-044).** Bede on Gn 3:15 (*In principium
  Genesis* 1.74, binding 35) now reads "drives away the snares and venomous
  persuasions of the devil, detected at their very beginning", keeping the
  *suasiones venenosas* on which the next paragraph's "as for Augustine and
  Bede" rests. Jerome on Eph 1:4 (binding 59) now reads "Little children are
  immaculate, because, whole in body, they have committed no sin, and yet not
  holy", rendering *integro corpore*.
- **Jerome's own proof from Galatians (STU-045).** The third interpretation
  now says that Jerome proves the baptismal robe of Is 61:10 from Paul
  (Gal 3:27), as his commentary does (*Quotquot enim in Christo baptizati
  sumus, induimur Christo*; binding 61), instead of presenting the verse as
  the study's own parallel. The Douay–Rheims wording of the verse is
  unchanged.
- **A negative scoped to the evidence (STU-047).** The "short step" in the
  second interpretation is now "one taken neither by Paul nor by any Father
  read here".
- **Left to research.** STU-046 (John 5:22 in the Douay–Rheims John binding)
  was repaired in the research re-entry and needed no study change. Research
  review's advisory RES-024 (`context.md`, the psalm-division bullet) is
  research's record and was not touched.

**Substantive word count.** About 12,000 words on the same measure as
iteration 0 of the first run; the pass adds about ten words. The appendices
are unchanged at about 1,800 words.

**Checks run on the revised sources (2026-12-10).** Passed: `tools/tpt
document-types refresh --check`; the content-phase check of
`scripts/_proper_study.py` for the research edition with presentation,
format, authority, orientation and orientation-v4 requirements; the
content-preflight checks references-used, identifiers-resolve,
bindings-valid, restricted-not-reproduced, relation-coverage,
unquoted-not-quoted, structural-meta-labels, house-voice, section-references,
the three chronology checks and provenance-matches-run; `tools/tpt
web-edition` conversion to the run's author-study web probe for this
iteration (twelve `proper-*` anchors, each once); and `tools/check-web-edition`
for this leaf. No PDF was built. The canonical web edition is not regenerated
by this stage.

## Concise study: proper-study `b9ee489b4bb28f17`, derive-synthesis, iteration 0 (2026-12-10)

**Revised.** The concise study is brought into line with the expansive study as
revised and accepted in this run (study review iteration 1, PASS), and the
synthesis advisories in the research handoff are repaired. No blocking,
carried or advisory finding was forwarded in the packet. Every changed
quotation or attribution was checked against the accepted study and, where
named below, against the registered passage text. Five section files changed:
`synthesis/00-inventory.tex`, `synthesis/05-overview.tex`,
`synthesis/10-themes.tex`, `synthesis/20-commentary.tex` and
`synthesis/90-references.tex`. `publication.toml` and `proper-components.toml`
are unchanged. `tools/tpt document-types refresh` reported `synthesis.tex` and
the generated page 2 current. The study, the homily and the research records
are unchanged.

- **The *Nova Vulgata* (SYN-006).** The page-1 inventory cell for the
  Communion antiphon now gives only Psalm 87 (86):3 and Malachi 4:2. At the
  first use in the commentary the *Nova Vulgata* is now "the revised Latin
  Vulgate that John Paul II promulgated in 1979", as the study says. The
  References add *Scripturarum thesaurus*, as the study's do, and the
  *Nova Vulgata* entry now names Genesis only, the one book the concise study
  cites from it.
- **Eve and Mary credited by clause (SYN-009).** The overview's Allegorical row
  now credits Justin with Mary's faith set against Eve's disobedience,
  Irenaeus with the obedience that loosed what disobedience had bound, Jerome
  and Bede with death through Eve and life through Mary, and Chrysologus with
  the mother of the living by grace, following the study's revised allegorical
  sense.
- **Whose virginity and motherhood (SYN-010).** Ambrose's "A virgin conceived
  us of the Spirit" is now introduced "Then, of the Church". Checked in
  *Expositio in Lucam* II.7 (passage `luke-1-26-27`, line 7): *quia est
  Ecclesiae typus, quae est immaculata, sed nupta. Concepit nos virgo de
  Spiritu*.
- **The rubric's verb (SYN-011).** Themes and Movement now says that the rubric
  directs that the half-verse be interpreted according to the Hebrew truth.
- **Ambrose's "first" (SYN-012).** The sentence now keeps the study's subject
  and qualification: "The definition takes his 'first' back to her own
  conception, a step beyond his words though in the direction of his thought."
- **Original sin and the first reading (synthesis-review observation; the
  concise match of STU-037).** The redemption paragraph now tells what the
  reading tells, that the man says he hid himself and admits that he ate of
  the tree, and gives the transmission of original sin its own sentence, as
  the Church's teaching.
- **Matched to the study's other repairs of this run.** Bede, *In principium
  Genesis* 1.74, now reads "the snares and venomous persuasions of the devil"
  (*insidias diaboli et suasiones venenosas*), and Jerome on Ephesians 1:4
  "because, whole in body, they have committed no sin" (*integro corpore*);
  both checked in the passage texts (STU-044). Jerome is credited with his own
  proof of the baptismal robe from Galatians 3:27 (STU-045). The commentary
  now reports Jerome on Malachi 3:1–2: the Lord who comes to his temple, the
  Church, is the Son to whom the Father has given all judgment, "who is the
  sun of justice, and in whose wings is healing" (checked in PL 25, unit 3.2:
  *qui judex est veritatis*, *ad templum suum, id est, Ecclesiam*, *qui est sol
  justitiae, et in cujus pennis est sanitas*); the References cite Malachi
  3:1–2 with 4:2–3. The Communion antiphon's second clause is now said to
  give a reason for Mary's glory, not the city's, as the study review's
  STU-049 asks of the study.
- **The Collect's ground kept to the Collect (RES-023).** The overview's
  Literal row said that "the prayers" give the Son's foreseen death as the
  ground of Mary's preservation. It now says that the prayers say God kept her
  from every stain of original sin, and the Collect that he did so because of
  the Son's death, foreseen.
- **Checked and left unchanged.** Chrysostom on Eph 1:6 already stands in his
  order (RES-021). Ambrose on Mary's wonder at the greeting (STU-039) is not
  reported in the concise study as the cause of her trouble. The concise
  study's opening sentence that the Fathers who read these texts of Mary speak
  of her obedience, her singular grace and her likeness to the Church names no
  author and is left; the study's STU-048 concerns a sentence that names
  seven. The overview's Allegorical row keeps Bede alone for the sun of
  justice; Jerome's naming of it is in the commentary. HOM-008 belongs to the
  homily stage.

**Substantive word count.** About 6,190 words: about 575 on page 1 (inventory
and overview), about 1,390 in Themes and Movement and about 4,225 in the
developed commentary. The apparatus adds about 890 words.

**Checks run on the revised sources (2026-12-10).** Passed: `tools/tpt
document-types refresh --check`; the synthesis content check of
`scripts/_proper_study.py` with presentation, format, authority, orientation
and orientation-v4 requirements; `tools/check-proper-components --phase
content --edition synthesis`, also with the scratch build's auxiliary file;
every synthesis content-preflight check of the `synthesis-preflight` gate,
with provenance-matches-run; `tools/check-web-edition` for the leaf;
`tools/document-schema check --phase content --run-gates` (no errors, three
outputs); and conversion of the concise reader from `synthesis.tex` through
the converter's edition selection, into scratch. A scratch pdfLaTeX build with
a placeholder revision stamp, outside the print tooling, set 12 pages with no
TeX errors and no overfull boxes. Its auxiliary file placed the inventory and
overview markers on page 1, the chronology markers on page 2, themes from page
3 to page 4 and the commentary start on page 5. It is not a print proof.

**Not done.** No print export, no rendered inspection of the web reader, and
no review of the revised concise study. The contribution record in
`generation-metadata.tex` now names this revision of the concise study beside
the study's, in the one declaration for this run's model, effort and client.

## Homily: proper-study `b9ee489b4bb28f17`, derive-homily, iteration 0 (2026-12-10)

**Revised.** By `claude-opus-5-5` in a fresh Claude Code subagent (packet
effort high), after the study and the concise study were revised in this run.
No blocking, carried or advisory finding was forwarded in the packet; the
research handoff names one homily advisory, HOM-008. Changed:
`homily/10-homily.tex` and `homily/90-note.tex`, and the contribution record
in `generation-metadata.tex`, whose declaration for this run now names the
homily beside the two studies. `tools/tpt document-types refresh` reported
`homily.tex` current; `publication.toml`, `proper-components.toml`, the
studies and the evidence records are unchanged.

- **The step from Eve to Mary taught before it is used (HOM-008).** The
  paragraph after Jerome on Romans 16:20 now says that in the first reading
  the woman is Eve, whom Adam names at its end "because she was the mother of
  all the living" (Gn 3:20, compared with the tracked Challoner text); that
  the offspring who wins the war is Christ, and his mother is Mary; and that
  Pius IX wrote that the Fathers saw the Redeemer and his Mother pointed out
  together in God's words to the serpent, with the enmity of both against it.
  Only then does it say that Mary's place is in the first half of the verse.
  The report of the Fathers is moved there from the later paragraph, which
  now begins "Justin and Irenaeus set Eve beside Mary as she was at the
  Annunciation" and proceeds from the eternal enmity alone, so that nothing
  is said twice. The bull's sentence was read again in the 1855 English
  (the Gn 3:15 paragraph: "clearly and openly pointed out the merciful
  Redeemer ... his Most Blessed Mother, the Virgin Mary, was designated, and
  at the same time that the enmity of both against the serpent was signally
  expressed"). The note lists the reasoning from the victor to his mother as
  the homily's own and says that the bull reports only that the Fathers saw
  her designated there; Gn 3:20 is added to the texts quoted, the loci and
  the References.
- **The speech checked against this run's other repairs.** It credits the
  comparison of Eve's disobedience and Mary's obedience to Justin and Irenaeus
  only and does not use Jerome's Letter 22, Bede or Chrysologus (STU-040,
  SYN-009); it tells only the man's "I hid myself" and gives original sin its
  own sentences in the preacher's voice (STU-037); it credits the Collect, not
  the Preface, with the Son's foreseen death and the Preface only with the
  beginning of the Church and the bride without spot (RES-023); it uses
  Chrysostom only for his gloss on 1:6 and the leper (RES-021); it does not
  use Ambrose or Jerome on Malachi (STU-039, RES-022); and the note keeps the
  rubric's verb "interpreted" (SYN-011). No change was needed for these.
- **What changes for the listener, and the textual detail.** Unchanged from
  the first run: God's first person in Gn 3:15a, "I will put enmities", and
  the Collect's *praevisa*.
- **Length.** 1,577 spoken words by the count that strips TeX comments and
  commands: an estimated 12.1 to 13.1 minutes at 130 to 120 words a minute;
  91 sentences, averaging about 17 words, the longest 30. Read through
  silently for sense and for one hearing; not spoken aloud or timed, and not
  yet reviewed.

**Checks run (2026-12-10).** Passed: `tools/tpt document-types refresh
--check --leaf`; `scripts/_proper_study.py check`, content phase, homily
edition, source mode, date 2026-12-08, with the presentation, format,
authority, orientation and orientation-v4 requirements; every
`check-content-preflight` check of the homily edition, and
`provenance-matches-run` for this run; `document-schema check --phase content
--run-gates` (no errors, three outputs); `check-generation-metadata`;
`check-proper-components --phase content --edition homily`;
`check-web-edition`. An author proof built with `tools/print-document` into
scratch (not a print review) set 4 pages, the speech on pages 1-2 and the
note and References on pages 3-4, with no overfull boxes or undefined
references.

## Install-publication: proper-study `b9ee489b4bb28f17`, install-publication, iteration 0 (2026-12-10)

Recorded by `claude-opus-5-5` in a fresh Claude Code subagent (packet effort
high). No prior, carried or advisory finding was forwarded. No prose, evidence
record, component manifest, entrypoint or generation record was changed. The
leaf was installed by run `0b5aaace6f7454a3`; this revision run refreshes that
installation and creates no new wiring.

**Completed reviews.** From the run's engine state. The SHA-256 is that of the
accepting result. Every one of the run's 28 recorded result files still has its
recorded hash, and the five review seals, recomputed in source mode with the
pipeline's own seal commands, equal the inputs the accepting reviews sealed;
the web seal was recomputed again after this stage's inspection record and
still matched.

| Review | Iterations and dispositions | Accepting result SHA-256 |
| --- | --- | --- |
| Research review | 0 pass; 1 pass | `cee245737c8c882157cf5fcd9c4bfb835bcd6dc76642636747e8ae3d14b0b57e` |
| Study review | 0 changes required (routed to research); 1 pass | `96b09abbaba6d8a12663820f1014121a0d93ccc545c49e2a99100b20283a41b6` |
| Synthesis review | 0 pass | `069e7e880066ca451f5f002dc7bf7f8efcd1f11bfdceeb60536943b509f69bb0` |
| Homily review | 0 pass | `1aab2fa0445838de6da4895a190cfcb5e3758a83acf92b4ed72e726c9a659e05` |
| Artifact gates | 0 pass | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| Web review | 0 pass | `70a3a9424907ebe4d9d998246a4934999a7aac46f23844eeb19ec08a71110e1d` |

Study review 0 routed STU-043 to research; research review 1 judged the
repaired research and study review 1 the study written from it. The engine
holds no accepted finding from this run.

**Web edition.** A fresh conversion of the study from current sources is
byte-identical to the reviewed one (SHA-256
`9cdf410b5c07642b2f3df429c51670e24614e90900670ceb9d210ced19cf8f32`, as in
`research/web-artifact.json`). The derived revision stamp from committed
sources, as generate-web reported it for all three editions, is
2026-12-11T02:57:47Z. `web-edition.toml` now records this run's web review 0
as the study reader's inspection, replacing the first run's record. No review
of the synthesis and homily conversions ran, so those readers remain
converter-verified only.

**Release records and catalog.** The three release records (study,
`-synthesis`, `-homily`) from the first run's installation are correct and
unchanged: each `alpha` under `perpetual-public-repository-2026`. In
`library/novus-ordo-liturgy.md` the Claude cell of the PC-G03 row already links
the three readers and the page keeps its one `claude:` marker for the leaf; no
catalog row or marker changed. No PDF was built or linked.

**Checks run before the shared records were refreshed.** `tools/tpt
web-edition check --leaf`: three readers convert with every fidelity audit.
`scripts/_proper_study.py check`, publication phase, with the options of the
publication gate: passed. `tools/check-web-edition` for the leaf and `make
check-web-editions` for Claude: passed.

**Shared records.** The Claude publication inventory, the browser-product
descriptor and the release bindings are refreshed after this entry is written,
because some of them bind this file. The stage's result reports their outcomes.

**Standing findings.** No blocking finding stands. The five advisories and
seven observations of the passing reviews are in
`evaluations/blocking-findings-v1.toml`.

**Print.** No export was requested. No PDF was built or inspected.
