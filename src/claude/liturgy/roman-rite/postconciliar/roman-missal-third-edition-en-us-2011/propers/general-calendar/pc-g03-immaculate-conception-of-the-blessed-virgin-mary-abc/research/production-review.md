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
