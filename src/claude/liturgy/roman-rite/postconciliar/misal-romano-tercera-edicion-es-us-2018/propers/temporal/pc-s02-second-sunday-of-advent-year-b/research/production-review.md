# Production and review record

## Author-study, iteration 0

Authored 13 December 2026 in `proper-study` v22, run `d021b7e0f3afa090`,
seeded at commit `5418aa425577cd5e87cca0daa2b3dcdeca0bb67e`, by
`claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched reasoning
effort high). The study is *II Domingo de Adviento, ciclo B*, formula
`PC-S02-B`, under the *Misal Romano*, tercera edición (es-US), and
*Leccionario* no. 5, for 6 December 2026, written natively in Spanish for an
adult Hispanic parish assembly in the United States. No prior, carried or
advisory finding was forwarded to the stage. No research record was changed.

### What the study contains

- **Opening** (`sections/00-apertura.tex`): the Sunday's question (what it is to
  prepare a way for one who comes, what belongs to man and what to God, how one
  waits for one who seems not to come), the three readings in one paragraph,
  the study-text notice in brief, and a `maptable` of the twelve appointed
  texts.
- **Appointed texts** (`sections/05-textos.tex`): the full Torres Amat notice
  (public-domain study text, not the proclaimed text; the *Leccionario* governs;
  the translator's italic additions kept in italics); Torres Amat at every
  Scripture text and at the identified sources of both antiphons (Is 30, 19.
  29-30; Bar 5, 5; 4, 36), labelled as sources and never as the antiphons; Latin
  incipit and Spanish description for the Collect, Prayer over the Offerings,
  Preface, Prayer after Communion and solemn blessing. One `proper-<key>` label
  at each of the twelve keys. Is 40, 10 is printed as the print reads it
  («Hé aquí que viene…», RES-008). The omitted Is 40, 6-8 and Lc 3, 5 are
  marked by an ellipsis. The psalm is printed vv. 8-14 with the response,
  the sung strophes, the unsung line (9c) and the Torres Amat dash explained,
  and the Spanish division stated as unverified.
- **Each text in its setting** (`sections/10-cada-texto.tex`): *Praenotanda*
  67 and 93 and Universal Norms 39 for what the books say; the literary context
  of each text; every collation point of `research/scope.md` section 2 that
  bears on an argument (Is 40, 1. 2. 3. 4. 5. 9. 10-11; Is 30, 19 and the
  Torres Amat glosses at 30, 29; Sal 84, 9 *in me* and 14 *praeibit*;
  2 Pe 3, 10 *invenientur* and 12 *properantes*; Mc 1, 2 and 1, 4; the
  Communion antiphon's *surge* and relative clause).
- **Three interpretations**, under the lane keys and order of the counterpart's
  architecture and `research/interpretations.md`, each with its difficulty and
  its own four senses: `voice-before-the-word` (difficulty: Mc 1, 4 against
  1, 8); `comfort-my-people` (difficulty: Is 40, 2 *duplicia* and the *Nova
  Vulgata*'s *expiata*); `patience-and-the-day` (difficulty: the delay and the
  axe already at the root; *invenientur* against *exurentur*).
- **Comparison** (`sections/50-comparacion.tex`): a `comparisontable` of seven
  rows and two paragraphs on what the readings share and where they part (the
  real disagreement of Jerome and Gregory on Lc 3, 6 named as such).
- Generated date appendix; **liturgical resolution**
  (`sections/85-resolucion-liturgica.tex`, a `properinventory` with Spanish
  heads in place of the English-headed `branchtable`); **scope appendix and
  Referencias** (`sections/90-alcance-y-referencias.tex`).
- Publication declaration, schema-2 component manifest (`orientation-v4`,
  `rights-limited`), `format.tex`, `web-edition.toml` (eligible, no inspection
  recorded) and the generation record's contribution line.

### Bounds observed

- Every non-Scripture quotation is an own rendering under a label naming
  «traducción propia del latín» (or «del griego» for Cyril), from a key of
  `research/renderings.toml` and within the extent its note fixes. No published
  Spanish translation of any author is quoted or named.
- Bede is credited as his own only at Mc 1, 8; his comments on Mc 1, 3-4 are
  credited to Gregory, and his second answer at Mc 1, 2 to Augustine, *De
  consensu* III, 7, 30.
- Rupert and Honorius are used only for the two antiphons the earlier Roman Mass
  shares with this one; Rupert's *patientiam praedicat* and the old Collect
  *Excita* are not used.
- Augustine's *in me* and *praeibit* are given as his text; his reading of
  Ps 84, 14 rests also on *ponet in via gressus suos*. *De civitate Dei* XX is
  used for the day only, and the conflagration of the works is not attributed
  to the *Leccionario*'s Latin.
- Every join between the Missal's shared texts and the Year B readings is stated
  as the study's own (the Collect's *festinantes* beside 2 Pe 3, 12 as a verbal
  observation only). Ambrose's *bonus cultor* is not identified with Christ,
  which the extent read does not say. The *expiata* of Is 40, 2 is set beside
  Augustine's *En. in Ps.* 84, 13 as the study's juxtaposition.
- In the first interpretation, conversion as man's act is qualified by
  Augustine's *En. in Ps.* 84, 8 (conversion itself is God's gift), read in
  the bound Latin text.
- The acclamation's chronology row is described in the scope appendix as dating
  John's preaching, not the acclamation.
- No *Misal* or *Leccionario* Spanish is reproduced; the USCCB Spanish readings
  page was not approached; the Spanish IGMR, the BAC Augustine and augustinus.it
  were not used.

### Size

About 11,700 words of the study's own Spanish from the opening through the
comparison, counted on the web probe's Markdown outside block quotations
(headings and the map table included), and about 2,500 words of quotation
(Torres Amat and own renderings). The terminal appendices and Referencias add
about 2,100 words. The figure is above the profile's 6,000–10,000 planning
range, which is stated for English; Spanish prose of the same content runs
longer.

### Checks run at this stage

All from the repository root, one at a time:

- `tools/tpt document-types refresh` (wrote `main.tex` and
  `generated/scriptural-date-location.tex`) and `--check`: current.
- `scripts/_proper_study.py check … --phase content --edition research
  --require-presentation --require-format --require-authority
  --require-orientation --require-orientation-v4 --mode source`: pass.
- `check-content-preflight`, research edition: `spanish-verb-forms`,
  `english-leakage`, `citation-format`, `quotation-sources`, `house-voice`,
  `structural-meta-labels`, `section-references`, `references-used`,
  `identifiers-resolve`, `bindings-valid`, `restricted-not-reproduced`,
  `relation-coverage`, `chronology-record-current`,
  `chronology-annotations-current`, `chronology-claims-supported` and
  `provenance-matches-run`: pass.
- `unquoted-not-quoted`: first failed with "the leaf prints no References
  section", because the check read only the English heading. After the
  checks were changed to read Spanish leaves (commit `513aab6c69`, made by the
  production's driver), it passes: no source is declared unquoted.
- `tools/tpt web-edition` into the run's author-study probe root: converts.
  The first attempt failed in pandoc on a `longtable` inside a `{\small …}`
  group in the resolution appendix; the group was closed before the table and
  the conversion then succeeded.

### Four-senses labels

The first draft printed the English sense labels, which were then the only
ones the component contract accepted. After the contract was changed to
require each language's labels (commit `513aab6c69`), the three sense lists
were relabelled `Literal`, `Alegórico`, `Moral` and `Anagógico`, as the
Spanish text of the Catechism names them (CEC 115-117). `main.tex` was
regenerated, the component contract and `check-proper-components` (scope and
content phases) pass, and every content preflight listed above was re-run
and passes. The web probe was re-run afterwards.

### Matters for the reviewers

- The generated date appendix says that its table and evidence are presented in
  English for now; that text is the generator's.

## Author-study, iteration 1

Repaired 13 December 2026 in `proper-study` v22, run `d021b7e0f3afa090`
(workflow digest `26fd63bbfbd4…`, seed commit `5418aa425577…`), stage
`author-study`, iteration 1, by `claude-opus-5-5` in a fresh Claude Code
harness subagent (dispatched reasoning effort high). The packet forwarded six
blocking findings of the first cold study review (STU-001 to STU-006) and
seven advisories (STU-007 to STU-013). No research record was changed.

### Blocking findings

- **STU-001 (process narration).** Removed from the body every sentence that
  reported what the study had not checked (the Collect's, the Prayer over the
  Offerings' and the Prayer after Communion's earlier history; the Spanish
  psalter's division and the Spanish acclamation), the disclaimer about the
  Preface's antecedents, and every label of the study's own connections
  («la establecen estas páginas», «se establece aquí», «relación propuesta
  aquí», «se ofrece como observación», «Aplicarlo así al rito es ya una
  inferencia», «esta interpretación toma como eje», «son lecturas que esta
  interpretación propone», the Jerome-Gregory-Ambrose «distribución de
  tareas»). Each connection is now stated with its basis visible (the shared
  word, the shared verse, the order of the letter's sentence) or marked as an
  inference in ordinary words. The negative on Baruch is stated as a finding,
  with Theodoret named as an ecclesiastical writer; the scope appendix now
  says that the negatives on the orations, the Preface, the blessing and
  Baruch 4-5 concern the works read, and no longer says that every editorial
  connection is labelled where it appears.
- **STU-002 (closing roll calls).** The closing lists of all three
  interpretations are gone. First interpretation: Jerome's fulfilment of «toda
  carne» at the Jordan moved into «Lo que la voz no puede dar», after Mc 1, 8,
  with Mc 1, 9; 2 Pe 3, 9 given one clause beside Ambrose's «obra del
  hombre»; Bar 5, 7 not repeated; the Communion antiphon carried by the
  anagogical sense. Second: the Prayer over the Offerings placed beside Cyril's
  merciful father in the section on Is 40, 2; the Prayer after Communion in the
  shepherd paragraph; the Collect's *consortes* beside «Hé ahí á vuestro
  Dios»; the sentence on what the orations were not written for deleted.
  Third: the chiasmus of authors replaced; the Communion antiphon's future
  *veniet* placed in the paragraph on human waiting; the blessing placed beside
  the Preface's two comings. The comparison now ends on the disagreement of
  Jerome and Gregory over Lc 3, 6.
- **STU-003 (the double of Is 40, 2).** The section was rewritten from
  Jerome's text (*In Is.* XI on 40:1-2, PL 24, bound passage 11.40.1, re-read
  for this repair): the remission rests on the punishment received from the
  Lord's hand; Lc 12, 47 for the double; *nec idem est solvi peccata atque
  dimitti*, with the paralytic of Mt 9, 2; sins loosed because purged by
  punishment; Babylon and Rome historically. Cyril (III.4.19, re-read in the
  bound Greek) and Aquinas (Parma 14, c. 40, re-read in the bound OCR) are
  taught as answers to the same objection, which both raise from Nahum 1:9.
  The consequence is stated: the comfort announces the end of a punishment
  that came from the Lord's hand. Augustine's *En. in Ps.* 84, 13 is kept as a
  Christian way of hearing the *Nova Vulgata*'s *expiata*, sung in the same
  Mass, not as filling a gap in the oracle. The comparison no longer cites
  Jerome for a pardon owed nothing to punishment.
- **STU-004 (lectura).** «Lectura» now names only the readings of the Mass;
  interpretations are «interpretaciones» or «explicaciones», and textual
  variants «formas del texto».
- **STU-005 (texts credited with inferences).** «lo confirma», «responde»,
  «completa la figura», «dice lo mismo», «se corresponden», «hablan de lo
  mismo» and «reconoce lo mismo» were replaced by what each text says, or by a
  named Father's reading (Jerome on Is 40, 11). Gregory is no longer paired
  with the jussive: he read a future in Luke and still made the levelling the
  hearer's work.
- **STU-006 (readings link).** The bishops' Spanish readings page for the
  date is linked in the standing notice of «Los textos de la Misa» and in the
  scope appendix where the *Leccionario*, n. 5, is named. Its text was not
  read or compared.

### Advisories cleared in passing

STU-007 (the map gives the orations, antiphons, Preface and blessing in
reported speech); STU-008 (Honorius and Rupert cited for the antiphons only in
the body); STU-009 in part (Cyril III, 4, 19 and 22 and Aquinas c. 40 cited in
the second interpretation); STU-010 (the Preface's «humildad y fortaleza» line
deleted; Cyril's point stated once; «Más adelante, en el versículo 27»; the
resolution row relabelled «Salmo responsorial»); STU-011 in part (the
hastening of 2 Pe 3, 12 developed from the letter's own sentence, without a
Father's answer, which the research does not hold); STU-012 (Jn 14, 23 moved
to the moral sense); STU-013 (the three closers named).

### Size

About 11,760 words of the study's own Spanish from the opening through the
comparison, counted on the web probe's Markdown outside block quotations, and
about 2,500 words of quotation; the terminal appendices and Referencias add
about 2,100 words. No block quotation was added or removed (45 renderings).

### Checks run at this stage

One at a time, from the repository root: `check-content-preflight` on the
research edition (every check, including `spanish-verb-forms`,
`english-leakage`, `citation-format`, `quotation-sources`, `house-voice`,
`references-used`, `restricted-not-reproduced` and `unquoted-not-quoted`) and
`provenance-matches-run` with this run's header: pass. The proper-study
content check with the presentation, format, authority and orientation-v4
requirements, and `check-proper-components` in the scope and content phases:
pass. `tools/tpt document-types refresh --check`: current. `tools/tpt
web-edition` into the run's author-study iteration-1 probe root: converts, and
the readings link renders as a link.

## Author-study, iteration 2

Repaired 13 December 2026 in `proper-study` v22, run `d021b7e0f3afa090`
(workflow digest `26fd63bbfbd4…`, seed commit `5418aa425577…`), stage
`author-study`, iteration 2, by `claude-opus-5-5` in a fresh Claude Code
harness subagent (dispatched reasoning effort high). The packet forwarded one
blocking finding of the second cold study review (STU-014) and three
advisories (STU-015 to STU-017). No research record was changed.

### Blocking finding

- **STU-014 (the Spanish *Leccionario* and the *Nova Vulgata*).** The study no
  longer says that the Spanish *Leccionario* translates the *Nova Vulgata*, or
  what the *Leccionario*'s Spanish says, or what the assembly hears. The
  *Nova Vulgata* is named as the Latin of the readings according to the
  *Ordo lectionum Missae* (*Praenotanda* 119, as `research/scope.md`
  section 2 records) in the notice of «Los textos de la Misa», once at the
  head of the collation list of the first reading, once in the second
  interpretation where *expiata* is discussed, and in the scope appendix;
  elsewhere it is named without a gloss. Instances changed: 05 (notice); 10
  («La lectura omite los versículos 6-8»; the head of the collation list); 20
  (Augustine's *praeibit* now set against the *ambulabit* of both Latin
  editions); 30 (vv. 1 and 2; the paragraph on *expiata* and the sentence
  after Augustine on Ps 84, 13, which now joins his explanation to the Latin
  word, not to a Spanish word said to be heard); 40 (*invenientur* and v. 14);
  90 (the statement of the readings' Latin; Augustine's forms set against the
  *Nova Vulgata*). The scope appendix now also says that the Spanish words of
  the readings are not given and that the words commented are those of the
  *Nova Vulgata* or of another named text, and its rights paragraph no longer
  says that phrases of the *Misal*'s or the *Leccionario*'s Spanish are
  given. The Communion antiphon's future is called the Latin verb's (40).

### Advisories cleared in passing

STU-015: the Collect, the Prayer over the Offerings, the Preface and the
Prayer after Communion in «Los textos de la Misa» are described in the third
person at the level of the opening map, without the prayers' first person or
their full run of clauses. STU-016: Gregory's reading of the valleys
(*Hom. in Ev.* 20, 3, re-read in the bound text: the humble filled with grace
by the word preached, the proud brought low) restated in the first
interpretation; Isaiah's valley «alzado» (*exaltetur*, *exaltabitur*) in 10
and 20, with Luke's *implebitur* named as Luke's; Augustine's lemma *Audiam
quid loquetur in me* and his explanation of the title *filiis Core* (84, 2,
re-read in the bound text) in 10, with 84, 2 and 10 added to the reference
entry. STU-017: the pointers to the study's own arrangement removed in 10
(Honorius and Rupert; Jerome and Gregory on Lc 3, 6; Bede and the third
interpretation) and in 40; the comparison keeps its statement.

### Size

About 11,760 words of the study's own Spanish from the opening through the
comparison, counted on the web probe's Markdown outside block quotations, and
about 2,500 words of quotation. No block quotation was added or removed (45
renderings).

### Checks run at this stage

One at a time, from the repository root: `tools/tpt document-types refresh
--check`: current. `check-content-preflight` on the research edition (every
check, including `spanish-verb-forms`, `english-leakage`, `citation-format`,
`quotation-sources`, `house-voice`, `references-used`,
`restricted-not-reproduced` and `unquoted-not-quoted`) and
`provenance-matches-run` with this run's header: pass. The proper-study
content check with the presentation, format, authority and orientation-v4
requirements, and `check-proper-components` in the scope and content phases:
pass. `tools/tpt web-edition` into the run's author-study iteration-2 probe
root: converts.

## Author-study, iteration 3

Repaired 13 December 2026 in `proper-study` v22, run `d021b7e0f3afa090`
(workflow digest `26fd63bbfbd4…`, seed commit `5418aa425577…`), stage
`author-study`, iteration 3, by `claude-opus-5-5` in a fresh Claude Code
harness subagent (dispatched reasoning effort high). The packet forwarded one
blocking finding of the third cold study review (STU-018) and six advisories
(STU-015, STU-017, STU-019 to STU-022). No research record was changed.

### Blocking finding

- **STU-018 (the acclamation and the Preface in the second interpretation).**
  The acclamation now enters where Jerome sends the apostles up the mountain
  to preach to all flesh that is to see the salvation of God (*In Is.* XI on
  40, 9, re-read in the bound passage: *ad praedicationem omnis carnis quae
  visura sit salutare Dei*). The study says, in its own voice, that these are
  the words of Isaiah 40, 5 according to the Septuagint (Jerome's own LXX
  lemma at 40, 3-5, re-read), that Luke ends his citation with them (Lc 3, 6),
  that the acclamation sings them, and that its Latin word *salutare* is the
  one with which the responsorial psalm asks for God's salvation. The Preface
  now enters after Jerome's two comings and his shepherd of v. 11: it gives
  thanks for the first coming in the humility of the flesh assumed, in which
  Christ *dispositionis antiquae munus implevit* and opened the way of eternal
  salvation. That phrase was read in the Latin of the 2002 *Missale Romanum*
  (the registered PDF, SHA-256 `0b458944…`, Preface I of Advent), and it is
  the contribution `research/interpretations.md` gives this interpretation.
  The humility/majesty pair, which the first and third interpretations
  already draw from the Preface, is not repeated as the point. Neither link is
  credited to Jerome.

### Advisories cleared in passing

STU-015: the solemn blessing in «Los textos de la Misa» is described in one
sentence at the level of the map. STU-017: the label and the pointer at the
end of the Gospel paragraph in «Cada texto en su lugar» removed; the question
is asked and Gregory and Bede named as asking it. STU-019: the two own
renderings in *vosotros* forms (Jerome on Is 40, 9-10; Bede on 2 Pe 3, 15) put
into the *ustedes* forms. STU-020: the scope appendix says only that the
pre-reform Mass had another Collect and other readings, and that Honorius
and Rupert are cited for the two antiphons it also sang. STU-021: each
verdict is now given once. Honorius on *ad salvandas gentes* and on the
Communion antiphon, Theodoret's Passion and Cassiodorus stay in the second
interpretation and leave «Cada texto en su lugar»; Torres Amat's note on
2 Pe 3, 15 stays in the third interpretation and leaves «Cada texto en su
lugar». In «Las naciones consoladas», Jerome's explanation of the names Zion
(watchtower) and Jerusalem (vision of peace) and of the weeping turned to joy
(*In Is.* IX on 30, 19, re-read in the bound passage) replaces the repeated
verdict, and Theodoret's reason for Jerusalem's new name in Bar 5, 4
(`research/scope.md` section 3.10) replaces his one-line verdict. The
sentences that restated Bede's quotations on Mc 1, 8 and 2 Pe 3, 15 were cut
or shortened. STU-022: Aquinas is cited as *In Isaiam prophetam expositio*,
c. 40, in the body, the block-quotation label and Referencias; loci added for
Jerome on Is 40, 3-5 and Augustine, *En. in Ps.* 84, 9. The Theodoret entry in
Referencias now gives the loci read, Bar 4, 36; 5, 3-7.

### Size

About 11,620 words of the study's own Spanish from the opening through the
comparison, counted on the web probe's Markdown outside block quotations
(the iteration-2 probe gives 11,642 by the same count), and about 2,340 words
of quotation. No block quotation was added or removed (45 renderings).

### Checks run at this stage

One at a time, from the repository root: `tools/tpt document-types refresh
--check`: current. `check-content-preflight` on the research edition (every
check) and `provenance-matches-run` with this run's header: pass. The
proper-study content check with the presentation, format, authority and
orientation-v4 requirements: pass. `check-proper-components` in the scope
phase and, for the research edition, in the content phase: pass. Run without
`--edition`, the content phase reports the not yet written `synthesis.tex`.
`tools/tpt web-edition` into the run's author-study iteration-3 probe root:
converts.

## Author-study, iteration 4

Repaired 13 December 2026 in `proper-study` v22, run `d021b7e0f3afa090`
(workflow digest `26fd63bbfbd4…`, seed commit `5418aa425577…`), stage
`author-study`, iteration 4, by `claude-opus-5-5` in a fresh Claude Code
harness subagent (dispatched reasoning effort high). The packet forwarded one
blocking finding of the fourth cold study review (STU-023) and four
advisories (STU-021, STU-024 to STU-026). No research record was changed.

### Blocking finding

- **STU-023 (Theodoret on Bar 5, 7).** The sentence in «Cada texto en su
  lugar» that made the levelled mountains the nations without fruit of
  godliness now says that, for Theodoret, the high mountains brought low are
  the Babylonians God overthrew. This was read in the verified passage
  (PG 81, locus 105.3, physical line 366), which keeps «ὑψηλοῖς Βαδυλωνίους
  κατέλυσε» although the OCR has lost the words before it. The nations
  without fruit, whom Theodoret calls the woods of v. 8 «τροπικῶς», are not
  mentioned, and neither are the valleys, whose explanation the transcription
  does not keep legibly. No other passage of the study gives the mountains a
  reading. The Theodoret entry in Referencias, Bar 4, 36; 5, 3-7, still
  matches what the body uses (4, 36 and 5, 5-6 for the return, 5, 4 in the
  second interpretation, 5, 7 here). `research/scope.md` section 3.10 still
  records the misreading, which is a research defect left for the reviewer.

### Advisories cleared in passing

STU-021: Rupert's reading of the Entrance antiphon is given only in the third
interpretation (the four senses keep their one-line summary); the sentence
restating Gregory's vices and the one restating Bede on the daily baptism
were cut; Honorius's contrast of this Sunday's office, the calling of the
Gentiles, with the first Sunday's, the calling of the Jews, is stated from
*Gemma animae* IV, 100 (PL 172 OCR, re-read), and his reading of the
Communion antiphon is set inside that contrast. STU-024: the body gives
Augustine's locus as *Enarrationes in Psalmos* 84, 11 and Cassiodorus's as
*Expositio psalmorum* on Sal 84 (85), 11. STU-025: the two difficulties in
the first and third interpretations are stated directly. STU-026: the
Collect's *consortes* follows Jerome and the Preface.

### Size

About 11,620 words of the study's own Spanish from the opening through the
comparison, counted on the web probe's Markdown outside block quotations
(11,619 on this iteration's probe, 11,623 on the iteration-3 probe by the
same count), and about 2,340 words of quotation. No block quotation was added
or removed (45 renderings).

### Checks run at this stage

One at a time, from the repository root: `tools/tpt document-types refresh
--check`: current. `check-content-preflight` on the research edition (every
check) and `provenance-matches-run` with this run's header: pass. The
proper-study content check with the presentation, format, authority and
orientation-v4 requirements: pass. `check-proper-components` in the scope
phase and, for the research edition, in the content phase: pass.
`tools/tpt web-edition` into the run's author-study iteration-4 probe root:
converts.
