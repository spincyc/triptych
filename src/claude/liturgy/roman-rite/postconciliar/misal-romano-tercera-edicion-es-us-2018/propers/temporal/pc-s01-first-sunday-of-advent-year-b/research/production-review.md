# Production record — `PC-S01-B` (es-US, Claude edition)

## Author-study, proper-study v22, run `a376c3d1b764965d`, iteration 0

Written by the author-study stage on 13 December 2026 from the reviewed
research records (`research/scope.md`, `research/interpretations.md`,
`research/renderings.toml`, `propers/verified.md`, `research/context.md`;
research review iteration 2: PASS). The English counterpart's
`publication.toml` and `proper-components.toml` were read for architecture
only; none of its prose, generated pages or evaluation records was opened.

### Actual scope

- `publication.toml`: `[document] type = "proper-study-v1"` with the Spanish
  `[document.main]` fields and the counterpart's body and apparatus order. The
  concise and homily editions are left to the stages that write them.
- `proper-components.toml`: schema 2, `orientation-v4`, rights-limited
  appointed-text mode, the counterpart's component keys, kinds, regions and
  order, future concise and homily components, and three lanes
  (`rend-the-heavens`, `watch-at-the-door`, `clay-and-faithful-potter`).
  Bellarmine is not in any lane, as `research/interpretations.md` records;
  Cyril of Alexandria, the Athanasian *Expositiones* and Bernard are added
  where the Spanish research uses them.
- Sections, all in Spanish: opening and twelve-row map
  (`sections/00-apertura.tex`); the appointed texts with the twelve
  `proper-<key>` anchors, Torres Amat for Scripture and Latin incipit with a
  Spanish description for the orations, Preface, antiphons and blessing
  (`05-textos.tex`); each text in its setting (`10-cada-texto.tex`); three
  interpretations, each with its own four senses (`20-rasgar-los-cielos.tex`,
  `30-velar-a-la-puerta.tex`, `40-barro-y-alfarero.tex`); the comparison
  (`50-comparacion.tex`); the liturgical resolution appendix
  (`85-resolucion-liturgica.tex`); the scope appendix and the Referencias
  (`90-aparato.tex`).
- `main.tex` and `generated/scriptural-date-location.tex` were written by
  `tools/tpt document-types refresh`, not by hand.
- `generation-metadata.tex` and `web-edition.toml` were created.

### Substantive word count

Counted on the study's own Spanish prose, with block and inline quotations,
Latin, URLs and markup removed (the reading the Spanish screens use): about
8,700 words in the body (opening to comparison) and about 1,700 in the two
appendices, 10,400 in all. With the quoted Spanish witnesses the body is about
11,800 words. No print proof was made at this stage, so no page count is
recorded.

### Source limits as printed

- No Spanish text of the *Misal Romano* or the *Leccionario* is reproduced;
  the readings are cited by number with the USCCB readings page linked.
  The Torres Amat notice stands in the opening, before the first quotation
  of Scripture, and again in the scope appendix.
- Every block quotation is a `spanishwitness` with a `renderings.toml` key;
  own renderings say «traducción propia del latín» or «del griego». The BAC
  Augustine is quoted inline only, in short passages with translator and
  locus.
- The son of man of Psalm 79 (80) and the petition *converte nos* are
  presented as the Latin's and the Hebrew's, not the Spanish psalm's; Bede's
  *potestatem* as a reading of the Latin; Jerome's join at Isaiah 64:7
  (Vulgate) as the one join between appointed texts that an author makes.
- Jerome on Isaiah 64:8: the Wikisource witness reads *fondere*, the PL 24
  text *fundere*; the study renders *fundere* and says so in the scope
  appendix (research advisory RES-010 concerns the same reading in the
  renderings note).
- The Markan observation in `10-cada-texto.tex` is presented as a textual
  observation no cited author makes. As corrected at iteration 4 against the
  registered Clementine Mark (the binding's artifact, whose loci list only
  13:32-37; the Passion verses were read in the same file): the verbal links
  are *invenit eos dormientes* (14:37, 40) against *inveniat vos dormientes*
  (13:36), *gallus iterum cantavit* (14:72) against *galli cantu* (13:35),
  and *mane* (15:1); at 14:17 the Vulgate has *vespere* where 13:35 has
  *sero*, so the evening is given as a correspondence of hour with different
  Latin words, not as a verbal echo.
- Aquinas on Isaiah 63–64 and 1 Corinthians 1 was re-read at its Corpus
  Thomisticum pages, whose fetched bytes matched the registered hashes;
  Jerome on Isaiah and Matthew, Gregory, Bede, Bernard 1, 3 and Cyril of
  Alexandria 5.6.1 were re-read in the registered texts. The other own
  renderings rest on the clauses recorded and reviewed in `renderings.toml`.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research` with
  presentation, format, authority and orientation-v4 requirements, source
  mode: passed.
- Content preflight, research edition: references-used,
  identifiers-resolve, bindings-valid, restricted-not-reproduced,
  relation-coverage, structural-meta-labels, house-voice, section-references,
  spanish-verb-forms, english-leakage, citation-format, quotation-sources,
  chronology-record-current, chronology-annotations-current,
  chronology-claims-supported and provenance-matches-run passed.
  `unquoted-not-quoted` reports «the leaf prints no References section»: it
  looks only for an English `References` heading and does not read the
  `Referencias` heading the Spanish edition must use (a checker defect,
  reported to the run; the leaf declares no source unquoted).
- `tools/document-schema check` (source and content phases): its only error
  is the absent `synthesis.tex`, which the derive-synthesis stage writes.
- Web-edition probe: converted, with the twelve `proper-<key>` anchors in the
  output.
- The shared format contract requires the English sense labels
  `Literal.`, `Allegorical.`, `Moral.`, `Anagogical.` in every `fourSenses`
  block, so the Spanish study prints them in English (reported to the run).

## Author-study, proper-study v22, run `a376c3d1b764965d`, iteration 1

Reentry on the study preflight's one blocking finding
(`GATE-COMPONENT-CONTRACT`): after the component check was corrected to
require each publication language's own labels, the interpretation
`rend-the-heavens` failed because its four senses still carried the English
labels.

### Actual scope

- In the three interpretations (`sections/20-rasgar-los-cielos.tex`,
  `30-velar-a-la-puerta.tex`, `40-barro-y-alfarero.tex`) the four-senses
  labels now read `Literal.`, `Alegórico.`, `Moral.`, `Anagógico.`, as the
  Spanish guidance and the Catechism (CEC 115–117) name them. No other
  sentence, quotation, record or manifest changed. The last bullet of the
  iteration 0 checks above (English labels required) no longer describes the
  leaf.
- Substantive word count and source limits are as recorded for iteration 0.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research` with
  presentation, format, authority and orientation-v4 requirements, source
  mode: passed.
- Content preflight, research edition: every check of the study preflight,
  `unquoted-not-quoted` included, passed, and `provenance-matches-run`
  matched this run.
- `tools/document-schema check` (source and content phases): its only error
  is still the absent `synthesis.tex`, which the derive-synthesis stage
  writes.
- Web-edition probe: converted, with the Spanish sense labels in the output.

## Author-study, proper-study v22, run `a376c3d1b764965d`, iteration 2

Reentry on the study review's five blocking findings (STU-001 to STU-005)
and its advisories (STU-006 to STU-013). Only study-owned sections and this
record changed; no research record, rendering, binding or manifest was
edited.

### Actual scope

- STU-001: each interpretation now gives every appointed element at least a
  clause where its argument uses it. *Rend the heavens*: the Entrance
  antiphon (with the Athanasian *Expositiones* on Ps 24, 2, which say the
  psalmist *perhaps* foresees the Incarnation) and the prayer over the
  offerings. *Watch at the door*: the acclamation (beside Gregory's second
  and third watches, *Hom.* 13, 5, the Lord's *longanimitatis patientia*),
  the prayer over the offerings and the solemn blessing (beside Augustine
  and Aquinas on death and judgment), the Communion antiphon (beside Bede on
  the gift before the work) and the prayer after Communion (beside Gregory's
  first watch). *Clay and faithful potter*: the acclamation (Augustine 84, 9:
  the one shown mercy cannot be proud), the Preface (its *audemus
  exspectare* beside Jerome's *audemus preces fundere* on Is 64, 8), the
  prayer after Communion and the solemn blessing.
- STU-002: the allegorical sense of the third interpretation now gives
  Augustine 79, 4 (the face veiled with the cloud of the flesh, paraphrased
  from the Latin of the verified passage) and Aquinas on 1 Cor 1, 9 (fellowship
  with the Son now *per similitudinem gratiae*, re-read at the Corpus
  Thomisticum page, whose bytes matched the registered hash), both also
  developed in the body; creature and creator moved to the literal sense;
  Bede's *potestas* left out of the senses.
- STU-003: the opening summary credits each author only with his own
  clause; the second coming in the first interpretation is Cyril of
  Jerusalem's; the moral sense keeps Augustine's three verbs on 79, 2 without
  the frame he does not state.
- STU-004: the compiler-intention disclaimers, evidence-class labels,
  negative results told as searches, cross-references and the staged
  antithesis were removed from the whole study, and the inferences they hid
  are stated plainly (the Passion night after Mk 13, 35; the same Lord in
  Isaiah and Mark; conversion beginning in God).
- STU-005: the first reading is described as three pieces in both places,
  without verse counts; Torres Amat on Ps 79 (80), 4 is said to translate the
  Clementine *ostende faciem tuam*.
- Advisories cleared: the comparison of the second and third
  interpretations restated from the texts (STU-006); the vigilance-and-prayer
  section and the Collect paragraph of the first interpretation each state
  their point (STU-007); Bede's departing master developed once and the
  Collect sentence no longer repeated in every moral sense (STU-008);
  register (STU-009); the Ep. 199, 2 cut marked (STU-010); inline own
  renderings marked at their place (STU-011); References cite editions,
  with the Septuagint and Greek of 1 Cor 1 named as those of the
  commentaries read (STU-012); OLM 93, Psalm 143 (144) and the psalm-title
  sentence (STU-013).

### Substantive word count

Counted as at iteration 0: about 9,000 words in the body and about 1,700 in
the two appendices. No print proof was made, so no page count is recorded.

### Source limits as printed

As recorded for iteration 0, with these changes: Augustine 84, 9 and 79, 4
(second half) are paraphrased from the verified Latin, not quoted, because
the BAC Spanish page could not be re-read at this stage; the Ep. 199, 2
quotation ends with a marked cut.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research` with
  presentation, format, authority and orientation-v4 requirements, source
  mode: passed.
- Content preflight, research edition: every check of the study preflight
  passed, and `provenance-matches-run` matched this run.
- Web-edition probe: converted.

## Author-study, proper-study v22, run `a376c3d1b764965d`, iteration 3

Reentry on the study review's two blocking findings (STU-014, STU-015) and
its advisories (STU-016 to STU-019). Only study-owned sections and this record
changed; no research record, rendering, binding or manifest was edited.

### Actual scope

- STU-014: Jerome on Is 64:8 (Vulgate) is credited only with his own ground,
  God's clemency and the people's sonship, the clay giving them nothing to
  plead; the appeal to God as maker is Cyril's alone. Repaired in the opening,
  in the third interpretation's comparison of the two, in its Preface
  sentence and in its moral sense. The rendering now keeps *Tu enim pater
  noster es, qui dignatus es dicere: Filius primogenitus meus Israel* (re-read
  in the registered book 17 wikitext; the word is Ex 4:22, which the study
  names) in place of the earlier cut. The number slip is corrected.
- STU-015: in the second interpretation the Communion antiphon, the
  acclamation, the Collect, the prayer after Communion, the prayer over the
  offerings and the command to watch each keep a plain clause saying what
  their own text says. Bede's order is no longer given to the antiphon,
  Gregory's watches are no longer equated with the acclamation's mercy, the
  Collect's likeness to Gregory is given as a shared word (*operibus*,
  *operando*), the conditional gloss on the prayer over the offerings is
  gone, and the prayer that the Vulgate joins to watching in Mark 13:33 is
  credited to the Vulgate, not to the proclaimed command. The same sweep
  corrected the Preface sentences (a purpose clause, not a promise), Aquinas's
  *sine crimine* (his gloss on the Vulgate word, not on the Spanish
  adjective), the moral sense's credit to Aquinas, and, in the first
  interpretation, the prayer over the offerings.
- Advisories: STU-016 (a)–(i) corrected at their witnesses (the Nova Vulgata
  and Clementine punctuation of Is 64:4/5; Jerome's *de authenticis libris…
  non verbum ex verbo*; *et salvabimur* amplified by Torres Amat; *apokálypsis*
  against the Spanish *manifestación*; Is 64:4; GIRM 61; *vigilias*; the
  italic additions of the 1884 print as the scan collation lists them, with
  *¿Por qué* left out because it stands in 63:15; the *Expositiones*' own
  setting of Ps 24). STU-017: the apparatus and the note on Ps 79:15 name the
  printed witnesses and the reading adopted. STU-018: own renderings use
  *ustedes* forms. STU-019: the closing subsection of the comparison is
  removed, and the comparison ends on the three accounts of Is 63:17.
- Not changed, outside this stage's ownership: `propers/verified.md`
  findings 3 and 4 carry the wording STU-016 (b) and (c) correct in the study;
  they are for the next research reentry.

### Substantive word count

Counted as at iteration 0: about 9,000 words in the body and about 1,700 in
the two appendices. No print proof was made, so no page count is recorded.

### Source limits as printed

As recorded for iterations 0 and 2.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research` with
  presentation, format, authority and orientation-v4 requirements, source
  mode, es-US with the research handoff: passed.
- Content preflight, research edition: every check passed, including
  `spanish-verb-forms`, `english-leakage`, `citation-format` and
  `quotation-sources`; `provenance-matches-run` matched this run.
- `tools/document-schema check` (content phase): its only error is still the
  absent `synthesis.tex`, which the derive-synthesis stage writes.
- Web-edition probe: converted, with the twelve `proper-<key>` anchors.

## Author-study, proper-study v22, run `a376c3d1b764965d`, iteration 4

Reentry on the study review's one blocking finding (STU-020) and its
advisories (STU-021 to STU-026). Only study-owned sections and this record
changed; no research record, rendering, binding or manifest was edited.

### Actual scope

- STU-020: the Passion paragraph of `10-cada-texto.tex` was re-read against
  the registered Clementine Mark (13:35-36; 14:17, 37, 40, 41, 68, 72; 15:1).
  It no longer says that words of the passage reappear at 14:17: the evening
  is a correspondence of hour (*vespere* at 14:17, *sero* at 13:35). The
  verbal links kept are *invenit eos dormientes* (14:37, 40) against
  *inveniat vos dormientes* (13:36), *gallus iterum cantavit* (14:72) and
  *mane* (15:1); the third coming is cited at 14:41 without the Latin phrase
  of 14:37, 40. The sentence now has governing verbs. The source-limits note
  above was corrected to match. The paragraph's closing sentence no longer
  restates its opening.
- Advisories: STU-021, Cyril of Jerusalem is credited with the two comings
  of *Catechesis* 15, 1, and the link to Isaiah's prayer is stated as the
  study's own reading. STU-022, the prayer over the offerings keeps one clause
  in each of the first two interpretations, each attached to a point the
  section makes and worded differently (beside Chrysostom on the revelation
  present now and manifest later; in the anagogical sense beside the last day
  of each and of the world), in place of the one sentence repeated in both;
  in the second interpretation the acclamation is a clause attached to the
  Gospel, and the Preface sentence is shortened to its word *vigilantes* and
  dropped from the anagogical sense; in the third the solemn blessing is
  attached to the Collect's petition for the will as a gift, its words
  checked against the registered *Missale Romanum* (*In praesentis vitae
  stadio… in fide stabiles, spe gaudentes, et in caritate efficaces*).
  STU-023, Is 63:19b (Vulgate 64:1) and Is 64:7 (Vulgate 64:8) are given with
  both numbers in the comparison, the third interpretation and the scope
  appendix. STU-024, the Preface reads *in suae gloria maiestatis*, checked
  in the registered *Missale Romanum* (bytes matching its recorded SHA-256),
  where the prayer over the offerings was also re-read (*quod nostrae
  devotioni concedis effici temporali, tuae nobis fiat praemium redemptionis
  aeternae*) and the description of that prayer rewritten; *iustis operibus*
  and *servat operando* are given as words of one root; Jerome's *quasi die
  alia judicandi sint* is rendered «como si al día siguiente», re-read in the
  registered PL 26 text. STU-025, the scope appendix no longer describes the
  chronology appendix's generation, and the sentence on the Spanish
  *Bendicional* says that the Advent wreath blessing is therefore not
  treated (research records whether that book carries the rite as an
  unverified lead, so the study does not say it does). STU-026, the GIRM 61
  sentence and the two restating sentences were removed.

### Substantive word count

Counted as at iteration 0: about 9,000 words in the body and about 1,700 in
the two appendices. No print proof was made, so no page count is recorded.

### Source limits as printed

As recorded for iterations 0 and 2, with the Markan note corrected above.


### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research` with
  presentation, format, authority and orientation-v4 requirements, source
  mode, es-US with the research handoff: passed.
- Content preflight, research edition: every check passed, including
  `spanish-verb-forms`, `english-leakage`, `citation-format` and
  `quotation-sources`; `provenance-matches-run` matched this run.
- `tools/document-schema check` (content phase): its only error is still the
  absent `synthesis.tex`, which the derive-synthesis stage writes.
- Web-edition probe: converted, with the twelve `proper-<key>` anchors.

## Derive-synthesis, iteration 0

### Scope

The concise study (`synthesis.tex`) was derived from the expansive study as
it stood after study-review-3, and from nothing else: every claim, attribution
and rendering in it is the study's, and the block quotations carry the
study's own labels and renderings keys. `[document.synthesis]` was added to
`publication.toml` (opening: inventory and overview; body: themes, a page
break, commentary and apparatus), and `tools/tpt document-types refresh`
wrote `synthesis.tex` and `generated/scriptural-date-location-page.tex`.
The five authored components are under `sections/concise/`.

The corrections a compression could undo were carried as the study states
them: STU-003 (each clause of the overview and the themes' closing paragraph
credits only the author who states it), STU-005 (the Vulgate refrain as the
text Jerome quotes), STU-014 (Cyril of Alexandria's appeal to God as maker),
STU-016 (Is 64:2b's perfect, Jerome's paraphrase relation not used, «por tu
misericordia» not attributed to the reading, *apokálypsis* against the
Leccionario's «manifestación»), STU-020 (the Passion hours without claiming
the same Latin word), STU-021 (the application of Cyril of Jerusalem to
Isaiah stated as the study's inference), STU-024 (*in suae gloria
maiestatis*; «al día siguiente») and STU-031 (Jerome's two readings of the
petition, «o bien»). Where `propers/verified.md` findings 3 and 4 differ from
the study under STU-016(b)(c), the study was followed.

### Substantive word count

Own Spanish prose, LaTeX markup and comments excluded: about 6,550 words in
the opening, themes and commentary (inventory 390, overview 220, themes
1,630, commentary 4,290, of which about 680 are the twelve block quotations
carried from the study), and about 1,000 in the scope appendix (515) and the
Referencias (475). Page 2 is generated.

### Source limits as printed

As in the study, condensed in the scope appendix: the Spanish of the
Leccionario known from the conference's daily-readings page, without a
printed copy; Jerome and Chrysostom on Matthew and Gregory on Luke reaching
Mark through Bede; Bede's *potestas* and Thomas's *sine crimine* as Vulgate
words absent from the proclaimed text; Cyril of Alexandria on the Septuagint;
the Athanasian *Expositiones* as support only; the *fundere* reading in
Jerome on Is 64:7 (Vulgate 64:8).

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition synthesis` with
  presentation, format, authority, orientation and orientation-v4
  requirements, source mode: passed.
- Content preflight, synthesis edition: `references-used`,
  `identifiers-resolve`, `bindings-valid`, `restricted-not-reproduced`,
  `relation-coverage`, `unquoted-not-quoted`, `structural-meta-labels`,
  `house-voice`, `section-references`, `spanish-verb-forms`,
  `english-leakage`, `citation-format`, `quotation-sources` (twelve block
  quotations, every one naming a recorded rendering), the three chronology
  checks and `provenance-matches-run`: all passed.
- `tools/document-schema check` (content phase): its only error is the
  absent `homily.tex`, which this stage does not write.
- Pagination: a local pdfTeX calibration, not a proof, placed the inventory
  and the four overview rows on page 1, the date-and-location page on page
  2, the themes on pages 3–4 and the start of the commentary on page 5, with
  the scope appendix on page 11 and the colophon on page 12. The local TeX
  installation could not write a PDF (its font map is unreadable and the
  Latin Modern Type 1 fonts are unavailable to it), so font expansion was
  turned off for that run; the reviewed full study fails the same way here.

## Derive-synthesis, iteration 1

### Scope

Reentry on the synthesis review's one blocking finding (SYN-001) and its
advisories (SYN-002 to SYN-005). Only the concise components, the generation
record and this record changed; the expansive study, the research records,
the renderings and the manifests were not edited, and nothing was drawn from
outside the expansive study and its research.

- SYN-001: the developed commentary was recomposed around the questions where
  the interpretations read the same text, in place of the expansive study's
  three sections in their order. The first subsection treats the first
  reading as both interpretations hear it: the first hears the answered plea
  in the past tense of 64, 2b, the third hears confession and the appeal to
  the Father and potter in 64, 4-7, and the proclaimed Spanish keeps the past
  tense and renders 64, 4 causally, so both stand; Jerome, Thomas and Cyril of
  Alexandria on 64, 2b and on 64, 4 are compared there. The Gospel's man gone
  abroad (Gregory, Bede) is read by the first and second interpretations in
  one place. The Preface subsection sets side by side the two comings by
  their form (first, with Cyril of Jerusalem and Chrysostom), *vigilantes*
  (second) and *audemus exspectare* beside Jerome's *audemus preces fundere*
  (third). The Collect subsection sets side by side the coming it runs toward
  (first), *iustis operibus* beside Gregory's *servat operando* (second) and
  the will asked as a gift (third), and states how the second and third
  correct a mishearing of each other, from `research/interpretations.md`
  (Comparison); the Communion antiphon follows, read by the first (Bernard)
  and the third (Augustine; the *Expositiones*). The questions of God's part
  in the people's straying (63, 17), the ground of hope and the hidden hour
  stay single. Every author comparison and qualification of iteration 0 was
  kept: Jerome, Thomas and Cyril on 64, 2b and 63, 17; Jerome and Thomas
  against Cyril on 64, 4; Jerome against Cyril on the clay; Augustine with
  Bede; Bede's *potestatem* as the Latin's word; Gregory's watches as Luke's;
  *sine crimine* as the Vulgate's word; the Vulgate's *orate* absent from the
  proclaimed text. The closing paragraph that restated the anagogical
  answers, the Catechism n. 672 sentence, Augustine on Ps 24, 10 and two of
  Thomas's citations (Cant 3, 4; 1 Jn 1, 8) were dropped; their points stand elsewhere or are not needed for a comparison.
  The corrections a recomposition could undo were checked against the
  study's review results and kept: STU-003, STU-005, STU-014, STU-016,
  STU-020, STU-021, STU-024 and STU-031 (Jerome gives two readings of the
  petition of 63, 17, «o bien»; the expansive study's own sentence on that
  point, the subject of advisory STU-031, was not edited here).
- SYN-002: the *Expositiones* are named in the body as those «que se
  conservan bajo el nombre de san Atanasio».
- SYN-003: *Super Psalmos* was removed from the Aquinas entry of the
  Referencias.
- SYN-004: the map row, the themes page and the commentary describe the
  Prayer after Communion alike: it asks that the mysteries profit the
  faithful and says that through them God teaches them (*iam nunc
  instituis*). The study's sections 20 and 30 still describe a petition; the
  study is outside this stage's owner and was not edited.
- SYN-005: the antithesis closer on prayer was folded into one clause, the
  apparatus statement about Jerome's link left to the scope appendix, the
  paragraph on Augustine's psalm ends with his words, and «Agustín y Beda se
  completan».

### Substantive word count

Own Spanish prose, LaTeX markup and comments excluded: about 6,570 words in
the opening, themes and commentary (inventory 390, overview 220, themes
1,640, commentary 4,310, of which about 680 are the twelve block quotations
carried from the study), and about 975 in the scope appendix and the
Referencias. Page 2 is generated.

### Source limits as printed

As recorded for iteration 0.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition synthesis` with
  presentation, format, authority, orientation and orientation-v4
  requirements, source mode: passed.
- Content preflight, synthesis edition: `references-used`,
  `identifiers-resolve`, `bindings-valid`, `restricted-not-reproduced`,
  `relation-coverage`, `unquoted-not-quoted`, `structural-meta-labels`,
  `house-voice`, `section-references`, `spanish-verb-forms`,
  `english-leakage`, `citation-format`, `quotation-sources`, the three
  chronology checks and `provenance-matches-run`: all passed.
- `tools/document-schema check` (content phase): its only error is the
  absent `homily.tex`, which this stage does not write.
- Pagination: a local pdfTeX calibration in draft mode, not a proof, with
  font expansion off as at iteration 0, placed the inventory and the four
  overview rows on page 1, the date-and-location page on page 2, the themes
  on pages 3–4 and the start of the commentary on page 5, the scope appendix
  on page 11 and the end of the colophon on page 12.

## Author-study, proper-study v22, run `a376c3d1b764965d`, iteration 5

Reentry on the synthesis review's one blocking finding routed to the study
(SYN-007). Only study-owned sections and this record changed; no research
record, rendering, binding or manifest was edited, and the concise study was
not touched (it is re-derived by the derive-synthesis stage).

### Actual scope

- SYN-007: the closing paragraph of the vigilance subsection in
  `30-velar-a-la-puerta.tex` now says that the promise to invoke the name
  (Ps 79 (80), 19) is the wording of the Latin and Hebrew psalm, gives Torres
  Amat's «é invocaremos tu Nombre» as such, and says that the psalm sung in
  Spanish keeps the promise not to depart from God but promises to praise him
  in place of invoking his name. The closing contrast now names the people of
  the Latin psalm. The sung psalm was compared, without reproduction, with the
  USCCB Spanish readings page for 29 November 2026, fetched again for this
  check (54,942 bytes, SHA-256 `de3b4b47…`, the state the Spanish rights
  record verified; nothing of it is retained).
- The same pattern was swept through the whole expansive study: every
  sentence describing what the assembly hears was compared with that page.
  Instances repaired: the first reading's 63, 19b is described with mountains
  that tremble, with the melting given to the Vulgate and Torres Amat
  (`10-cada-texto.tex`); in 64, 4 remembering God in his ways is given to the
  Hebrew and the Vulgate, with the *Leccionario*'s mention of the
  commandments described (`10-cada-texto.tex`); in 64, 6 the reading is
  described as no one rising to seek shelter in God, with rousing oneself to
  take hold of him given to the Hebrew (`10-cada-texto.tex`,
  `30-velar-a-la-puerta.tex`, and the second interpretation's literal sense);
  the shepherd of Israel is placed among the cherubim rather than seated upon
  them, the Latin and Torres Amat wording (map table in `00-apertura.tex`,
  `20-rasgar-los-cielos.tex`); the proclaimed 64, 2b is described as a past
  recollection without quoting «bajaste», the study's rendering of the Hebrew
  (`20-rasgar-los-cielos.tex` literal sense, `50-comparacion.tex`); the
  *Leccionario*'s word for 1 Cor 1, 7 is noted beside the Greek «revelación»
  (`10-cada-texto.tex`); Augustine's last verses of Ps 79 and the face the
  people ask to see are tied to the Latin psalm (`40-barro-y-alfarero.tex`).
- Advisories SYN-006 and SYN-008 to SYN-010 point into the concise study,
  which this stage does not edit; the expansive study still quotes the
  *Catecismo* (n. 672), so its own reference stands.

### Substantive word count

Unchanged in substance: about 9,000 words in the body and about 1,700 in the
two appendices. No print proof was made, so no page count is recorded.

### Source limits as printed

As recorded for iterations 0, 2 and 4.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition research` with
  presentation, format, authority and orientation-v4 requirements, source
  mode, es-US with the research handoff: passed.
- Content preflight, research edition: every check passed, including
  `spanish-verb-forms`, `english-leakage`, `citation-format` and
  `quotation-sources`; `provenance-matches-run` matched this run.
- `tools/document-schema check` (content phase): its only error is the
  absent `homily.tex`, which a later stage writes.
- Web-edition probe: converted, with the twelve `proper-<key>` anchors.

## Derive-synthesis, iteration 2

### Scope

Reentry after author-study iteration 5 revised the expansive study on the
synthesis review's finding SYN-007 and swept its descriptions of what the
assembly hears. The concise study was brought into line with the study as it
now stands. Only the concise components, the generation record and this
record changed; the expansive study, the research records, the renderings and
the manifests were not edited, and nothing was drawn from outside the
expansive study and its research.

- SYN-007 as the study now states it: the promise to invoke the name
  (Ps 79 (80), 19) is given to the Latin and Hebrew psalm, with Torres Amat's
  «é invocaremos tu Nombre», and the psalm sung in Spanish is described as
  promising not to depart from God and to praise him; Augustine's words on the
  last verses (79, 14) and on the face (79, 4) are tied to the Latin psalm.
- The study's sweep, followed where the concise depended on it: Is 64, 6 is
  described with the reading's no one rising to seek shelter in God, in place
  of the Hebrew's rousing oneself to take hold of him; the shepherd of Israel
  is among the cherubim and asked to show himself, not seated on them; the
  «bajaste» stays the study's rendering of the Hebrew perfect, while the
  overview, the themes and the commentary name Jerome's and Thomas's word as
  the Vulgate's «descendiste»; the melting mountains are the Vulgate's.
- Advisories: SYN-006 (the Catecismo note and reference removed, since the
  concise body no longer quotes it), SYN-008 (the Communion antiphon under its
  own heading), SYN-009 (Chrysostom's *apokálypsis* tied to the second coming;
  Augustine on Ps 84, 9 tied to the acclamation's petition for salvation),
  SYN-010 (*íncipit* in the scope note, the map note in plain words; no
  «tampoco» without a negation; the themes credit only the Collect with asking
  for the will to go out to Christ). STU-032's practice was followed in the
  concise: Thomas's comments on Is 64, 5 and 64, 6 carry the Vulgate numbers.
- Brought to what the study supports: Thomas's three explanations of
  *descendisti* are no longer labelled by the senses (the study does not label
  them); the second interpretation's reading of *iustis operibus* with
  Gregory is stated as that interpretation's, not as what the Collect asks;
  the paragraph where the second and third interpretations meet at the
  Collect now states their two starting points as the study's comparison
  does, without having each correct the other.
- The corrections a recomposition could undo were checked against their
  review results and kept: STU-003, STU-005, STU-014, STU-016, STU-020,
  STU-021, STU-024, STU-031, SYN-001 (the interpretations still meet at the
  first reading, the Gospel's man gone abroad, the Preface, the Collect and
  now the Communion antiphon under its own heading) and SYN-007.

### Substantive word count

Own Spanish prose, LaTeX markup and comments excluded: about 6,630 words in
the opening, themes and commentary (inventory 390, overview 220, themes
1,650, commentary 4,370, of which about 680 are the twelve block quotations
carried from the study), and about 955 in the scope appendix and the
Referencias. Page 2 is generated.

### Source limits as printed

As recorded for iteration 0.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition synthesis` with
  presentation, format, authority, orientation and orientation-v4
  requirements, source mode, both alone and with es-US and the research
  handoff: passed.
- Content preflight, synthesis edition: `references-used` (24 entries),
  `identifiers-resolve`, `bindings-valid`, `restricted-not-reproduced`,
  `relation-coverage`, `unquoted-not-quoted`, `structural-meta-labels`,
  `house-voice`, `section-references`, `spanish-verb-forms`,
  `english-leakage`, `citation-format`, `quotation-sources` (twelve block
  quotations, every one naming a recorded rendering), the three chronology
  checks and `provenance-matches-run`: all passed.
- `tools/document-schema check` (content phase): its only error is the
  absent `homily.tex`, which this stage does not write.
- No print proof was made at this iteration; the themes changed by a few
  words and the commentary by one heading and about sixty words.

## Derive-homily, iteration 0

### Scope

The homily was written natively in Spanish from the reviewed expansive study
(study review iteration 4: PASS) and the reviewed concise study (synthesis
review iteration 2: PASS), and from nothing else: every attribution and
quotation in it is the studies', and each quotation keeps the wording of the
study's own rendering, of the BAC translation the study quotes or of the
Torres Amat study text. `[document.homily]` was added to `publication.toml`
with the counterpart's regions and closing (the spoken component in `homily`,
the terminal note in `apparatus`, `closing = "body-colophon"`), and
`tools/tpt document-types refresh` wrote `homily.tex`. The two components
already declared in `proper-components.toml` were written:
`sections/homily/10-homilia.tex` and `sections/homily/90-nota.tex`. The
counterpart's `publication.toml` and `proper-components.toml` were read for
architecture only; none of its sections, generated pages or evaluation records
was opened. The expansive study, the concise study, the research records, the
renderings and the manifests' components and lanes were not edited.

The argument takes its question from the third interpretation
(`clay-and-faithful-potter`): on what a people that confesses it has no justice
of its own rests its hope. It joins to it the second interpretation's command
to watch given to all (`watch-at-the-door`) and, from the first
(`rend-the-heavens`), only the past-tense descent that Jerome hears as the
answered plea, Thomas's preference for the Exodus by the letter, the Preface's
two comings and Bede's master gone abroad. The research's comparison records
the relation used: the command to watch could be heard as the servants
securing their own readiness, the Collect asks the will itself as a gift and
God keeps them to the end, and the task given each servant keeps the gift from
passivity.

The corrections a homily could undo were checked against their review results
and kept: STU-003 (each Father credited with his own clause only), STU-005
(Jerome's psalm petition said to be the Latin he read), STU-014 (Jerome's plea
rests on God's clemency and on sonship, the clay giving no argument; Cyril of
Alexandria's appeal to the maker is not used), STU-016 (no Pauline paraphrase
claim, no «por tu misericordia», the Leccionario's manifestation kept),
STU-020 (the Passion's hours, not the same Latin words, and no count of the
sleeping disciples), STU-021 (Cyril of Jerusalem not used; the repetition of
Isaiah's cry toward the second coming said in the preacher's voice), STU-024
(Jerome's «al día siguiente»), STU-031 (Jerome's alternative reading of the
petition not used) and SYN-007 (nothing said of a sung promise to invoke the
name; the response is said only to ask something like Jerome's petition).

### The change the texts make

The Gospel's command, «á todos lo digo: Velad», heard alone, asks for a
readiness the hearers must supply. Set beside it, Isaiah's people confess that
no one calls on God's name, and the disciples sleep through the very hours the
parable names. The decisive textual details are the end of the reading as
proclaimed, the confession of sin followed without transition by «tú eres
nuestro Padre … nosotros somos el barro», read with Jerome on Is 64, 8 Vulgate
(«Si consideramos nuestros méritos, hay que desesperar»; they dare because
they are sons); Paul's «Dios … es fiel» to a church he is about to rebuke, with
Chrysostom and Thomas; and the Collect's opening *Da … hanc … voluntatem*,
which asks for the will to run to Christ and not only for the kingdom. The
speech states the result as what the texts say: the command stands, and the
will to obey it is asked of a faithful God. Replacing the readings with
unrelated ones removes the confession, the past-tense descent, the master and
his porter, the night watches and Paul's «fiel»; the argument does not survive
the substitution.

### Spoken word count and pace

1,363 words in the spoken body, counted as whitespace-separated words with
comments and `\bigskip` removed: about ten and a half minutes at 130 words a
minute and about eleven and a half at 120, inside the 1,300–1,700 words the
Spanish fragment gives for 10–12 minutes. This is arithmetic on the count; no
delivery was timed. The final text was read through in full, silently, for
sense, sentence length and ease of speech; it was not read aloud.

### Text control

Scripture is quoted only from Torres Amat (Is 64, 1; Is 64, 8; Mc 13, 37),
and the speech says at the first quotation that its words differ from those
proclaimed. The orations and the Preface are described from the Latin of the
*Missale Romanum*; their Spanish was not consulted and is not reproduced. To
keep the descriptions of the readings and psalm clear of the proclaimed
wording, the conference's daily-readings page for 29 November 2026 was read
on 13 December 2026, outside the checkout and without retaining it, and each
description in the speech was compared with it. Wordings close to it were
avoided before the speech was written (the time of the coming, the clause on
the Corinthians' gifts, the end of 1 Cor 1, 8, the Isaiah leaves, the master's
instructions). The only word of the
proclaimed text the speech repeats as a quotation is «descendiste», which is
also the Vulgate word Jerome comments on. The first half of Is 64, 8 is nearly
the same in Torres Amat and the Leccionario; it is quoted as Torres Amat, with
Torres Amat's own ending, and the note says so.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content --edition homily` with
  presentation, format, authority, orientation and orientation-v4
  requirements, source mode: passed.
- Content preflight, homily edition: `references-used` (10 entries),
  `identifiers-resolve`, `bindings-valid`, `restricted-not-reproduced`,
  `relation-coverage`, `unquoted-not-quoted`, `structural-meta-labels`,
  `house-voice`, `section-references`, `spanish-verb-forms`,
  `english-leakage`, `citation-format`, `quotation-sources` (no block
  quotation), the three chronology checks and `provenance-matches-run`: all
  passed.
- `tools/document-schema check`: 0 source schema errors.
- No print proof was made.

### Reported for the homily reviewer

- `src/common/propers-homily.tex` sets the homily environment's running head
  to the English `Homily`, and `src/common/propers-language-es-us.tex` does
  not restate it, so a printed export of this Spanish homily would carry an
  English running head. Both are shared files this stage may not edit.

## Derive-homily, iteration 1

### Scope

Reentry on the homily review's one blocking finding (HOM-001) and its
advisories (HOM-002 to HOM-008). The spoken body
(`sections/homily/10-homilia.tex`) and the terminal note
(`sections/homily/90-nota.tex`) changed; `tools/tpt document-types refresh`
left `homily.tex` unchanged. This record was sealed to that stage, so the
stage did not write this section: it was added afterwards by a record-only
repair, from the stage's own report, and it changes nothing in the homily.

- HOM-001: the opening now says that the first reading takes three pieces of
  Isaiah's long supplication (Is 63, 16b-17. 19b; 64, 2b-7, checked against
  the citation of the conference's registered readings page), and that the
  lament for the sanctuary lies in verses the reading omits, with the cry
  immediately after them. It no longer calls the reading the end of the
  supplication or places the lament before the passage. The stage did not
  read the sealed study and research files; the repair rests on the finding's
  quotations of the study and on the registered *Leccionario* citation.
- Advisories: HOM-002 (a), the first introduction of Torres Amat is split,
  the cry first and the translation second; (b), Mc 13, 37 is given in the
  preacher's own words in place of the *vosotros* quotation, and the label at
  Is 64, 8 is shortened to «en aquella antigua traducción». HOM-003, the
  signpost before the response is deleted. HOM-004, the Collect is described
  with its verb of merit, and the Preface's first coming as «se humilló hasta
  tomar nuestra carne». HOM-005 (a), Jerome's paraphrase names «el pueblo»;
  (b), «no en ellos mismos» resolves the referent, and the 57-word sentence
  about Paul is split. HOM-006, the Passion paragraph ends at Pilate, and the
  early «El Señor que bajó una vez ha de volver» is cut. HOM-007, one sentence
  ties Jerome's daring to the Preface's Latin daring to await, without the
  Spanish of the *Misal*. HOM-008, the note gives the count without the
  counting method.
- The note now gives the spoken count below, describes Mc 13, 37 as
  paraphrased, lists only Is 64, 1. 8 under Torres Amat, and records the
  Preface pairing and the merit inference as the homily's own. The first
  sentence of the iteration 0 text control above, which lists Mc 13, 37 among
  the Torres Amat quotations, no longer describes the homily.

### Spoken word count and pace

1,398 words in the spoken body, counted as at iteration 0 (whitespace-separated
words with comments and `\bigskip` removed) and recounted when this section
was added; it is the figure the note gives. That is about ten and three
quarter minutes at 130 words a minute and a little over eleven and a half at
120, inside the 1,300–1,700 words the Spanish fragment gives for 10–12
minutes. This is arithmetic on the count; no delivery was timed. It
supersedes the 1,363 words recorded above for the iteration 0 text.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- Content preflight, homily edition and the whole leaf: passed.

## Author-study, proper-study v22, run `a376c3d1b764965d`, iteration 6

Reentry after the artifact gates (iteration 0) found the study and synthesis
review seals stale. A change to the shared print templates alone had caused
it: `common/propers-format` gained a running-head label for the homily
(`\tptlabelhomily`), `common/propers-language-es-us` set it to «Homilía», and
the homily-only `common/propers-homily` used it. The stage carried the stale
study review as its one finding and made no text change. The study loads the
first two templates but neither its entrypoint nor any of its sections uses
that label or the running head, so its output, content and anchors are as
reviewed. No section, research record, rendering, binding, manifest or
generation record was edited. This record was sealed to that stage, which
did not write this section: it was added afterwards, at installation, from
the stage's own report, and it changes nothing in the study.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check --phase content` with presentation,
  format, authority, orientation and orientation-v4 requirements: passed.
- Content preflight, every check (among them `spanish-verb-forms`,
  `english-leakage`, `citation-format`, `quotation-sources` and
  `provenance-matches-run` with this run's header): passed.
- Web-edition probe of the study: passed.

Study review iteration 5 then reviewed the unchanged study under the current
templates and passed it, with three advisories (STU-032, STU-034, STU-035).

## Derive-synthesis, iteration 3

### Scope

Reentry on the same stale seal, after study review iteration 5. The stage
made no text change. `synthesis.tex` loads `common/propers-format` and
`common/propers-language-es-us`, in the order the renewal needs, and never
loads `common/propers-homily`, so the new label leaves the concise study's
source, rendering and labels as they were. Its files
(`sections/concise/01-inventario`, `02-panorama`, `04-temas`,
`10-comentario`, `90-aparato`, `synthesis.tex`, the generated page 2 and the
synthesis table of `publication.toml`) were unchanged since synthesis review
iteration 2. No file was written; the standing advisories SYN-011 and SYN-012
were not acted on. This section was added afterwards, at installation, from
the stage's own report.

### Checks run at this stage

- `tools/tpt document-types refresh --check`: current.
- Content preflight, synthesis edition, every check (and
  `provenance-matches-run` with this run's header): passed.
- `check-proper-components --phase content --edition synthesis` and
  `check-generation-metadata`: passed.
- No print proof was made.

Synthesis review iteration 3 then reviewed the unchanged concise study and
passed it, with four advisories (SYN-301 to SYN-304).

## Derive-homily, iteration 2

### Scope

Reentry in the dependent chain after the artifact gates found the study and
synthesis review seals stale, which a change to shared print templates alone
had caused. The expansive and concise studies passed review again without
change (study review iteration 5, synthesis review iteration 3), so the
argument the homily draws from them stands, and the stage found no defect in
the homily that would need a repair. It carried no blocking finding. It did
clear the five advisories of homily review iteration 1, each by a contained
edit to `sections/homily/10-homilia.tex` or `sections/homily/90-nota.tex`.
`tools/tpt document-types refresh` left `homily.tex` unchanged. The expansive
study, the concise study, the research records, the renderings and the
manifests were not edited. The passages the edits rest on were re-read in the
studies: the third interpretation whole, Thomas's three explanations of the
«descendiste» in the first, Bede's transcription of Gregory in the second and
in the concise commentary, and the description of the Collect.

- HOM-001: the translator's name is no longer spoken. The speech still says,
  at the first quotation, that it comes from an old Spanish translation worded
  differently from the reading heard, and the note names Torres Amat and now
  says what the speech states. Gregory's sentence is introduced as Bede's
  addition in Gregory's words («Y añade, con palabras de san Gregorio Magno»),
  without the account of how Bede compiled it; the note keeps the record that
  Bede transcribes it.
- HOM-002: the sentence on Jerome's psalm petition is split in two, the first
  naming the verse he comments on and the second the petition he puts in the
  people's mouth. The sentence on the Preface now reads «En el latín del
  Prefacio de hoy, la Iglesia usa ese mismo verbo: nosotros, que velamos, nos
  atrevemos…», keeping «ya ahora» for *nunc* and the Latin qualification.
- HOM-003: the faithful, not the will, are now the subject of meriting the
  kingdom («con ella los fieles han de merecer el reino»), as the Collect's
  *mereantur* has it. The doctrine that the merit is itself the fruit of God's
  gift is kept as the homily's own inference.
- HOM-004: the note now credits Thomas with what the speech gives him: the
  Exodus as the explanation of the «descendiste» that is better by the letter,
  and the descent into the Virgin's womb, which he also admits. It no longer
  says the speech gives his three explanations.
- HOM-005: the two calques in the note are rewritten («Son relaciones propias
  de la homilía … que ningún autor establece»; «se cita en la versión de Torres
  Amat, con el final que le es propio»).

### The change the texts make

Unchanged from iteration 0: the command to watch, heard beside Isaiah's
confession and the disciples' sleep in the Passion, is given to people who
fail; their hope rests on God's clemency and fidelity (Jerome on Is 64, 8
Vulgate; 1 Cor 1, 8-9 with Chrysostom and Thomas), and the Collect's *Da …
hanc … voluntatem* asks God for the will to obey it.

### Spoken word count and pace

1,391 words in the spoken body, counted as at iterations 0 and 1
(whitespace-separated words with comments and `\bigskip` removed); the note
gives this figure. That is about ten and three quarter minutes at 130 words a
minute and a little over eleven and a half at 120, inside the 1,300–1,700
words the Spanish fragment gives for 10–12 minutes. This is arithmetic on the
count; no delivery was timed. The changed sentences were re-read in place,
silently, for sense and ease of speech; nothing was read aloud. The figure
supersedes the 1,398 words recorded for iteration 1.

### Checks run at this stage

- `tools/tpt document-types refresh` and `--check`: current; `homily.tex`
  unchanged.
- `scripts/_proper_study.py check --phase content --edition homily` with
  presentation, format, authority, orientation and orientation-v4
  requirements, source mode: passed.
- Content preflight, homily edition (every check, and
  `provenance-matches-run` with this run's header): passed. Content
  preflight, whole leaf: passed.
- No print proof was made.

## Derive-homily, iteration 3

### Scope

Reentry on the homily review's one blocking finding (HOM-010) and its three
advisories (HOM-011 to HOM-013). The spoken body
(`sections/homily/10-homilia.tex`) and the terminal note
(`sections/homily/90-nota.tex`) changed; `tools/tpt document-types refresh`
left `homily.tex` unchanged. The expansive study, the concise study, the
research records, the renderings and the manifests were not edited. Nothing
else in the speech was reopened.

- HOM-010: the note's sentence on reading claimed a full re-reading of the
  present text that no record supported: the full silent read-through recorded
  above was of the iteration 0 text, iteration 1 records no reading, and
  iteration 2 records only that the changed sentences were re-read in place.
  After this iteration's edits the whole present spoken body was re-read,
  silently, from start to finish, for sense, sentence length and ease of
  speech (recorded below). The note now states that check and no other: «El
  texto se releyó entero, en silencio, para comprobar el sentido, la longitud
  de las frases y la facilidad de dicción; no se leyó en voz alta.» The
  unidiomatic «por escrito» is gone.
- HOM-011: the note's run-in heading «Relación con las interpretaciones
  revisadas» now reads «Relación con el estudio completo».
- HOM-012: the signpost «la Iglesia pidió algo que ahora se entiende mejor» is
  cut; the Collect paragraph now opens «La oración colecta, al comienzo de esta
  misa, empieza en latín con la palabra «Da»…».
- HOM-013: Jerome is credited with the «we» he wrote. Before the edit, his
  comment on Is 64, 7 (Vulgate) was re-read in the registered book-17 wikitext
  of the Migne reprint (`…2026-12-02-wikisource-migne.book-17-wikitext-e75c7efe`,
  SHA-256 recomputed and matching the artifact record), lemma «Vers. 7»,
  Vallarsi p. 764: *Nos autem, quia avertit Dominus faciem suam a nobis …
  invocemus nomen ejus … atque dicemus, Ostende faciem tuam, et salvi erimus*,
  set against his own gloss on the verse, *nullus inventus est qui invocaret
  nomen tuum*. The speech now says that Jerome teaches that we, by contrast,
  must call on the
  Lord's name and say to him with the psalm, as he read it in Latin, «Muestra
  tu rostro, y seremos salvos»; the next sentence keeps, in the preacher's
  voice, only that today's psalm asked something like it after the same
  reading. The confession Jerome sets between the two (Ps 31 (32), 5) and the
  Lord's answer from Is 44, 22 are not spoken, as the study's own rendering
  omits them. The note's list now reads «la petición del salmo que pone en
  boca de quienes invocan el nombre del Señor cuando Dios esconde su rostro».
  The study sentences that use the people's-mouth phrase are sealed to this
  stage and were not edited; they are reported below.

### The change the texts make

Unchanged from iteration 0.

### Spoken word count and pace

1,389 words in the spoken body, counted as at iterations 0 to 2
(whitespace-separated words with comments and `\bigskip` removed); the note
gives this figure. That is about ten and three quarter minutes at 130 words a
minute and a little over eleven and a half at 120, inside the 1,300–1,700
words the Spanish fragment gives for 10–12 minutes. This is arithmetic on the
count; no delivery was timed. After this iteration's edits the whole spoken
body was re-read silently, start to finish, for sense, sentence length and
ease of speech; nothing was read aloud. The figure supersedes the 1,391 words
recorded for iteration 2.

### Checks run at this stage

- `tools/tpt document-types refresh` and `--check`: current; `homily.tex`
  unchanged.
- `scripts/_proper_study.py check --phase content --edition homily` with
  presentation, format, authority, orientation and orientation-v4
  requirements, source mode: passed.
- Content preflight, homily edition (every check, and
  `provenance-matches-run` with this run's header): passed. Content
  preflight, whole leaf: passed.
- No print proof was made.

### Reported for the homily reviewer

- The expansive study's sentence at `sections/40-barro-y-alfarero.tex`
  («La frase que Jerónimo pone en boca del pueblo…») and the concise study's
  at `sections/concise/10-comentario.tex` («Lo que Jerónimo pone en boca del
  pueblo…») describe Jerome's petition on Is 64, 7 (Vulgate) as put in the
  people's mouth, where Jerome gives it to «nos», those who call on the name
  (HOM-013). Both studies are sealed to this stage and were not edited.

## Reviews and gates recorded by the engine

These are the engine's results for run `a376c3d1b764965d` when installation began. Each SHA-256
was computed again from the result file submitted for that packet. The terminal publication gates
had not run. The run's status lists every gate transition: the scope gate and every research,
synthesis and homily preflight passed; study preflight 0 failed (the component contract's Spanish
sense labels, repaired at author-study iteration 1) and every later study preflight passed;
artifact gates 0 failed and returned the run to author-study, and artifact gates 1 passed.

| Stage, iteration | Result | Findings and observations | Result SHA-256 |
| --- | --- | --- | --- |
| research-review 0 | CHANGES_REQUIRED | blocking RES-001 to RES-003; advisory RES-004 to RES-006; 5 observations | `618dead5668f3b110a7306a7766120d4f436a55d5ac0624f61b5555e0d117d92` |
| research-review 1 | CHANGES_REQUIRED | blocking RES-007, RES-008; advisory RES-009; 4 observations | `9ac288438261969a20e8c3cc10c1ad27bc9c0a585c29eadd4fbeea1e097623a0` |
| research-review 2 | PASS | advisory RES-010; 3 observations | `540de8e5b96e35d27c5b9f027ca2c27f82877011a3889e8d18a762c7e018f25b` |
| study-review 0 | CHANGES_REQUIRED | blocking STU-001 to STU-005; advisory STU-006 to STU-013; 3 observations | `667bd1bab68b079e0d1b79efddda019425f99aedb93e187e7bdca98104821638` |
| study-review 1 | CHANGES_REQUIRED | blocking STU-014, STU-015; advisory STU-016 to STU-019; 1 observation | `edcd86a1a48a3cf8b6d475e029e91492cb9df09fbf8c8c662b6e25f77868bde9` |
| study-review 2 | CHANGES_REQUIRED | blocking STU-020; advisory STU-021 to STU-026; 3 observations | `376f5730d633a862865323f3f084393637a923c1642766a59d641bc050d2e0b8` |
| study-review 3 | PASS | advisory STU-027 to STU-031; 8 observations | `b64719cdf2a723b76abf93234f35510aac09c1eab3a1b7ae6bb88d7ecf86f856` |
| synthesis-review 0 | CHANGES_REQUIRED | blocking SYN-001; advisory SYN-002 to SYN-005; 1 observation | `8a6ebe957b9fcb7f9151a03c85004fc9309d85b4397bccd9eb83526eaa826ead` |
| synthesis-review 1 | CHANGES_REQUIRED | blocking SYN-007 (routed to the study); advisory SYN-006, SYN-008 to SYN-010; 3 observations | `116d3cc5e6b419a71f6e9c152e19045d75b368fcd7ab46ef551f2613870e25b6` |
| study-review 4 | PASS | advisory STU-032, STU-033; 6 observations | `989ecda99edbfc368c0a49fe6b2849874353f2f7fe342662015893c1e231eaff` |
| synthesis-review 2 | PASS | advisory SYN-011, SYN-012; 4 observations | `aa03415cf06b1f3748ceab5ed27ca6e9796533f834aad974c301259b2063d4a6` |
| homily-review 0 | CHANGES_REQUIRED | blocking HOM-001; advisory HOM-002 to HOM-008 | `6f10942b027c17f77bf745f4af662cb58f895071a78d1310211611d5bfb66d30` |
| homily-review 1 | PASS | advisory HOM-001 to HOM-005 (ids reused by that review); 1 observation | `9e041c0e4095e33b013d653e68a35cfda60158064f95c80cd5ecc923b821e326` |
| study-review 5 | PASS | advisory STU-032, STU-034, STU-035; 6 observations | `cd172492da1ab4e93ff42eb77d418b440d82f44d01ff2d7e7c8cb8066a79ee24` |
| synthesis-review 3 | PASS | advisory SYN-301 to SYN-304; 2 observations | `b4f455f247c73bdf62e4f50ecfd2111187eec56fd4184a879323cc5f1bc1f511` |
| homily-review 2 | CHANGES_REQUIRED | blocking HOM-010; advisory HOM-011 to HOM-013; 2 observations | `b9f7d19bc8dff025b2daab8279bfeebb86246d47bd35a76b90e49e693e65e846` |
| homily-review 3 | PASS | advisory HOM-014; 1 observation | `21e44bdb0a58587d63d13b1d7cba9d982221c5f2429cee6d45d34dcac8e96fe5` |
| generate-web 0 | PASS | none | `d555b5287d62672754be5e959d0ffcbe9d4591c5bfb3359afacb02740750cedf` |
| web-review 0 | PASS | advisory WEB-001; 3 observations | `5a8ae8d20724981970a192839fffa24491642fff08eeaea1b7b2ea8d14446de0` |

Study reviews 4 and 5, synthesis review 3 and homily reviews 2 and 3 followed the run's two
returns to author-study: on SYN-007, and after artifact gates 0. Two of the web review's
observations concern the shared chronology generator (the Isaiah row's unlabelled Vulgate
numbering and the Psalm 79 setting's cross-reference to an entry without one). The advisories and
observations of the passing reviews are in `evaluations/blocking-findings-v1.toml`.

## Install-publication, iteration 0

Recorded 13 December 2026 in the same run by a fresh Claude Code harness subagent (dispatched
reasoning effort high). No finding was forwarded. No prose, evidence record, component manifest or
entrypoint was changed.

- **Review closure.** The research, study, synthesis, homily and web seals were computed again with
  the pipeline's own commands. No input of the research, study, synthesis or homily seal has
  changed since the leaf checkpoint. The web seal also covers five files of the site's web tooling
  (`Makefile`, `tools/web-edition`, `scripts/_publication_reader.py`, `scripts/_site_chrome.py`,
  `scripts/_site_parity.py`) that the language-switch and Spanish-notice commits after the
  checkpoint changed; the conversion they produce is unchanged (below). The publication gates verify
  each seal against the accepted review.
- **Web conversion.** A new conversion of the study is byte-identical to the reviewed one, SHA-256
  `c9736e0088f7c7625a9c800131fae6c6a8841813680cc189aa9489c2b1429acd`.
- **Release records.** One for each output (study, `-synthesis`, `-homily`), status `alpha`, under the
  standing `perpetual-public-repository-2026` authorization. Each derives its catalog,
  `es/library/novus-ordo-liturgy.md`, from its edition-locale.
- **Catalog.** The Claude cell of the First Sunday of Advent row in `es/library/novus-ordo-liturgy.md`
  now reads «Año B: Estudio completo · Síntesis · Homilía», linking the three Spanish web readers in
  place of the planned tag and the link to the English edition, and the page carries this
  provider's marker. No PDF is linked. The other providers' cells and the English catalog are
  unchanged. The link to the English edition went with the planned tag because the site's
  language-parity check accepts a link to another language's edition only beside that tag.
- **Web inspection.** `web-edition.toml` records web-review 0 as the study reader's inspection. The
  synthesis and homily readers are converter-verified only.
- **Checks.** The publication-phase source check with every presentation contract and the
  conversion check of the three readers pass.
- **The refusal.** The first attempt closed this record before the source inventory, the browser
  products and the release bindings were to be refreshed, because the leaf's files are inputs to
  them. The inventory tool then refused the Claude inventory refresh: it held the recorded es-US
  edition-proper owner, whose two roots are the edition's existing directories, to the owner's full
  four-root definition. Installation stopped there, with nothing refreshed.
- **The first fix.** The inventory tool was then corrected so that a refresh admits a later
  locale's first shared root; the five review seals were the same before and after the correction.
  A second fresh Claude Code harness subagent (dispatched reasoning effort high) resumed this
  iteration. It checked the writes above against the packet and the owning tools and kept them, and
  added the sections for author-study iteration 6 and derive-synthesis iteration 3 above from those
  stages' own reports. It then refreshed the Claude source inventory, recorded the browser products
  from two cold builds, and re-recorded the release bindings for this installation's paths alone.
- **The second refusal.** `tools/tpt public-alpha check` for this document then reported
  `expected one catalog link, found 0` for the study, `-synthesis` and `-homily`. The tool read a
  catalog's edition links with a pattern that allowed at most one `../`, which fits `library/`; the
  Spanish catalog sits in `es/library/` and links `../../web/claude/…`, so none of its three links
  was found. Installation stopped there.
- **The second fix and the completion.** The tool's pattern was then corrected to accept a link from
  any depth; the five review seals again matched the accepted reviews after the correction. A third
  fresh Claude Code harness subagent (dispatched reasoning effort high) completed this iteration. It
  checked the writes above against the packet and the owning tools and kept them. With this record
  closed, the Claude source inventory was refreshed, classified and checked against its review; the
  browser products were recorded from two cold builds and checked; the release bindings were
  re-recorded for this installation's paths, then refreshed in full to adopt the site sources that
  the language-switch, Spanish-notice and tool-correction commits had changed, and checked; and
  `tools/tpt public-alpha check` for this document, the document-library checks and
  `tools/tpt web-edition check` for this leaf passed. The terminal publication gates run after this
  stage.
