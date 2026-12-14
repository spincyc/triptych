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

## Author-study, run afcf740e1cc0fab3, iteration 0

Revised 13 December 2026 in `proper-study` v22, run `afcf740e1cc0fab3`
(workflow digest `26fd63bbfbd4…`, seed commit `00bcf8e75357…`), stage
`author-study`, iteration 0, by `claude-opus-5-5` in a fresh Claude Code
harness subagent (dispatched reasoning effort high). The study was opened
from the one committed by run `d021b7e0f3afa090` and checked against this
run's research records, accepted at research review iteration 2. Where the
records support the earlier study it was kept. The standing findings of that
run's fifth study review (STU-027 blocking; STU-028 to STU-030 advisory) were
decided on the evidence. No research record was changed.

### Changes the research records required

- **Jerome, *Tractatus in Marci evangelium* I (Morin, pp. 319-328).** The
  homily is now used where the records place it, read on the registered
  page images (leaves 0331-0333 and 0337 fetched again; each SHA-256 matches
  its artifact id). In «Cada texto en su lugar», on Mc 1, 1, *Initium
  evangelii, finis legis est* (p. 319); on Mc 1, 2, his third explanation of
  Isaiah's name (pp. 319-320), placed between his two in the commentary on
  Matthew and Bede's two. In the first interpretation, John the voice and
  the Lord *sermo*, *servus praecedit dominum* (p. 319), and *Ego, qui
  visibilis sum, do aquam visibilem* (p. 324) beside Gregory, Ambrose and
  Cyril. In «Lo que la voz no puede dar», a paragraph of its own: *illud
  datum est in paenitentia, hoc in gratia*, then *Ibi paenitentia
  tribuitur, ibi venia: hic victoria* (p. 321), which on its face gives
  John's baptism the pardon Gregory denies it; *vera remissio peccatorum in
  Xpisti sanguine est, in Trinitatis mysterio* (p. 325), close to Gregory on
  where the true remission lies; the *quasi praevium quoddam* clause with
  its subject unnamed and the reading of other witnesses (FL *praelium …
  et*) that calls nothing forerunner. The homily is not counted with
  Gregory, Bede and Ambrose, the witnesses are not called unanimous, and the
  homily is not said to be silent on remission (scope section 4, item 4;
  bindings 94 and 99). The four senses of the first interpretation name it
  in the allegorical sense. Referencias gains the entry, and the scope
  appendix and the rights paragraph name Morin's edition, with the authorship
  resting on his restoration.
- **Augustine, *En. in Ps.* 84, 11** is given with his whole list: the land
  where the prophet was born, from which Christ was first preached, the
  apostles, the prophets, the patriarchs, the temple, Abraham's seed and the
  Virgin Mary who bore Christ.
- **Augustine, *En. in Ps.* 84, 9** in the third interpretation now says
  what he says: we still pray «danos tu salvación» because God gave Christ as
  man and will give him as God; we are sons in hope; Rom 8, 25 is Paul's; and
  what is awaited with patience is to see what we believe.
- **Gregory, Hom. 7, 3 and 20, 4** are now used: the mind John's baptism
  did not wash with pardon; John himself a valley, else not filled with the
  Spirit of grace. Gregory's own question in 7, 3 (why does he baptize who
  does not forgive sins by baptism) replaces the earlier statement that
  Gregory and Bede ask the study's question. The Gregory entry in
  Referencias now reads 7, 1-3 and 20, 2-4, 7 and 10.
- **The four senses of the first interpretation** follow
  `research/interpretations.md`: Bede's daily baptism in the Spirit and the
  teachers who still cry (Jerome) are in the moral sense; the anagogical
  sense rests on Gregory's two forerunners (7, 1); the allegorical sense
  keeps Jerome's desert of the pagan peoples.
- **Theodoret on Bar 5, 3-4**: the names belong to the Jerusalem of his own
  day, made bright and famous by the saving Passion; Referencias cites PG 81,
  cols. 777-780, the page images the records now rely on.

### Standing findings

- **STU-027 (blocking).** Every instance was rewritten so that no Father
  answers a question he was not asked or asks one he did not ask, and each
  comparison is stated once as the study's. Section 20: Gregory «explica» why
  the Baptist calls himself voice, by what his hearers know of their own
  speech; the study's question about what way men can open to God is gone
  («Para san Gregorio, ese camino va hacia el corazón»); Augustine's
  *Justitia illa est quae est in confessione peccatorum* is given as a
  statement; «Según él» for Gregory on Luke; «Gregorio y Ambrosio dividen,
  pues, del mismo modo»; the question «¿Quién hace ese trabajo?» and «dos
  respuestas» are gone, and the Fathers are said not to put the work in the
  same hands; Cyril «atribuye el trabajo a Cristo»; the closing sentence says
  Ambrose's distinction «permite tener juntas las dos explicaciones».
  Section 40: the question about Peter's patience is gone; Gregory and
  Ambrose are said to comment the axe in Luke and to speak there of
  patience; the link to Peter is stated as the study's reading, with the
  axe already placed and the one year asked. In passing, the same pattern was
  removed from the opening (two sentences) and from the last paragraph of the
  comparison («explicación» for «respuesta»).
- **STU-028 (advisory).** Cyril reads the Septuagint's ewes with young; the
  sentence gives them as believers from Israel who through the teaching of
  the Law and the preaching of the prophets already carried the word about
  Christ (PG 70, 3.4.22).
- **STU-029 (advisory).** The verdict sentence after Gregory in section 20
  and the paradox closer in section 40 were deleted; the evangelizas
  paragraph in section 30 ends on the shared root of Marcos's title.
- **STU-030 (advisory).** The second interpretation gives Mc 1, 8 a sentence,
  as the study's reading beside Jerome and Cyril, and 2 Pe 3, 13 a paragraph
  with Bede on that verse (the crown of justice according to each one's
  contest); its anagogical sense names Bede.

### Also changed

The Aquinas rendering in section 20 begins «Preparen», the ustedes form.
Nested quotation marks inside three own renderings are now « ».

### Size

About 12,180 words of the study's own Spanish from the opening through the
comparison, counted on this run's web probe Markdown outside block
quotations, and about 2,400 words of quotation. By the same count the
committed study of run `d021b7e0f3afa090` (its iteration-4 probe) has about
11,320 (the 11,620 recorded there came from a slightly different count). No
block quotation was added or removed (45 renderings).

### Checks run at this stage

One at a time, from the repository root: `tools/tpt document-types refresh`:
current. `check-content-preflight` on the research edition (every check) and
`provenance-matches-run` with this run's header: pass. The proper-study
content check with the presentation, format, authority and orientation-v4
requirements and language es-US: pass. `check-proper-components` in the
scope phase and, for the research edition, in the content phase: pass.
`tools/tpt web-edition` into the run's author-study iteration-0 probe root:
converts.

### Research defects left for the reviewer

Three research-review advisories stand in the records: RES-013 (the
homily's own p. 321 parallel of John and his baptism as forerunners is not
reported as such), RES-014 (the provenance of Morin's siglum χ is not
stated) and RES-015 (a miscount of shared authors in the comparison of
`research/interpretations.md`). The study does not depend on them: it
quotes the p. 321 parallel itself and calls the witnesses only «los testigos
que cita el editor».

## Author-study, run afcf740e1cc0fab3, iteration 1

Run `afcf740e1cc0fab3` of `proper-study` v22 (workflow digest
`26fd63bbfbd4…`, seed commit `00bcf8e75357…`), stage `author-study`,
iteration 1, by `claude-opus-5-5` in a fresh Claude Code harness subagent
(dispatched reasoning effort high). A repair of the study for the four
blocking findings of this run's first cold study review (STU-031 to
STU-034). No research record was changed, and no source was read again: the
repairs rest on the research records as accepted at research review
iteration 2.

### Blocking findings

- **STU-031 (Jerome's homily on Mark at Mc 1, 4).** The paragraph on the
  homily is now two. The first keeps p. 321 as it was (*illud … hoc in
  gratia*; *Ibi paenitentia tribuitur, ibi venia: hic victoria*). The second
  gives p. 325, ll. 16-20, in order and in the study's own Spanish, as
  `scope.md` section 3.7 transcribes it: Jesus, who had no sin, is baptized
  as a sinner, which is great mercy; in the Lord's baptism all sins are
  forgiven; this is as a kind of forerunner of the Saviour's baptism (the
  subject left unexpressed, as in the Latin); the true remission of sins is
  in Christ's blood, in the mystery of the Trinity. It then says that the
  homily does not say whether the Lord's baptism is the one Jesus receives
  from John or the one he gives, and so does not say what it calls a
  forerunner, and keeps the conclusion: close to Gregory on where the true
  remission is, the *venia* of p. 321 neither withdrawn nor defined. The
  reading of F and L (*praelium … et* for *praevium … est*) is now in the
  scope appendix, in the paragraph on the cited authors, as Morin's
  apparatus gives it; the body no longer speaks of the editor's witnesses.
  The sigla are reported without saying what manuscripts they are, since
  Morin's account of the witnesses was not read (`scope.md` section 3.7).
- **STU-032 (the Communion antiphon in the first interpretation).** In «Quién
  allana el camino», after Cyril, a paragraph gives the antiphon's words
  (Jerusalem stands on the height and looks at the joy that comes to her from
  her God) and the two verses of Baruch that follow its first verse: the Lord
  brings back her children, and God has decreed to bring low every mountain
  and fill the valleys so that Israel may walk (Bar 5, 6-7, checked in the
  registered Torres Amat text). It says that the antiphon does not sing
  verse 7, and states as the study's own comparison that in Baruch's chapter
  the one who levels the way is God, as in Cyril. No Father is credited with
  the link and the antiphon is given no further role.
- **STU-033 (paragraphs ending one sentence late).** All eleven listed
  closers were cut or replaced: 10 (Prayer after Communion) ends on the
  Collect's two petitions; 20 (Preface and Entrance antiphon) ends on the
  antiphon's voice; 20 (Gregory 7, 2) goes from the quotation to Jn 14, 23
  and the vices that close the door; 20 (Augustine) ends on Mc 1, 5; 20
  (Gregory and Ambrose) passes from their division to 2 Pe 3, 9; 30 (Gregory
  7, 2) ends on Gregory; 30 (the double) ends on Jerome's two causes; 30
  (Entrance antiphon) states the link, *in laetitia cordis vestri*; 40
  (Rupert) ends on *Venite, benedicti*; 40 (the axe and the fig tree) ends on
  the granted time that has an end; 40 (Augustine 84, 9) ends on the
  Communion antiphon's *quae veniet*. Three more closers of the same kind
  were cut: 20 «Juan solo puede anunciar porque antes ha oído»; 30 «El
  mandato … pasa así, en Jerónimo, a la Iglesia para el mundo»; and the
  paraphrase of Augustine's «danos a tu Cristo» just after the quotation.
- **STU-034 (one formula for the study's own links).** The thirteen listed
  instances and one more in the opening («Leídos uno junto a otro») were
  rewritten so that each link says why one text bears on the other: the
  Preface's humility seen in the herald who goes before the Word; the
  Spirit in whom Jerome and Cyril see the comfort fulfilled is the Spirit
  with which, in Mc 1, 8, the one who comes will baptize; the sacrifice
  Augustine names is the one by which, in the Church's faith, sins are
  expiated; those who say the Prayer after Communion have just been fed,
  like the shepherd's flock; Augustine and Jerome see Christ in the psalm's
  petition and in Isaiah's coming God; the Communion antiphon is sung while
  the faithful come to receive; Gregory and Ambrose comment on Luke, not on
  2 Peter, and describe the same granted time; the day is hastened by what
  God waits for in 2 Pe 3, 9, because the letter joins hastening to
  holiness; the letter's reason, that all this is to be dissolved, holds
  for the two prayers about earthly things. The three leads no longer
  share a skeleton or make «la Misa» the subject of their thesis; the
  first ends on what the one who comes does, the second states its thesis
  from Is 40, 1, the third opens on the scoffers' question and takes the
  Preface's two comings as the Preface's own words.

### Advisories cleared in passing

STU-035: the opening no longer tours the book; the sentences announcing the
comparison, the texts and the last appendix are gone, and the Torres Amat
notice stays. STU-037: the comparison row is «Qué precede al perdón», with
each cell matching the prose beneath the table, and the first row is «Texto
de partida». STU-038: «Algo antes, en II, 67» for Ambrose; «habla de los dos
precursores de las dos venidas» for Gregory 7, 1; the blessing's «tres
invocaciones nombran»; «tres partes» for the first reading. Not cleared:
STU-036 (the first interpretation's anagogical sense still rests on
Gregory 7, 1, as `research/interpretations.md` gives it, whose fullest home
is the third interpretation) and STU-039 (the inline Latin quotations from
the homily on Mark, Gregory, Jerome and Bede still have no key in
`research/renderings.toml`, a research-owned record; the new p. 325 passage
is given in the study's own words and adds no quotation).

### Size

About 11,980 words of the study's own Spanish from the opening through the
comparison, counted on this iteration's web probe Markdown outside block
quotations by the same count that gave about 12,180 at iteration 0, and
about 2,400 words of quotation. No block quotation was added or removed (45
renderings).

### Checks run at this stage

One at a time, from the repository root: `tools/tpt document-types refresh`:
current. `check-content-preflight` on the research edition (every check) and
`provenance-matches-run` with this run's header: pass. The proper-study
content check with the presentation, format, authority and orientation-v4
requirements and language es-US: pass. `check-proper-components` in the
scope phase and, for the research edition, in the content phase: pass.
`tools/tpt web-edition` into the run's author-study iteration-1 probe root:
converts.

## Derive-synthesis, run afcf740e1cc0fab3, iteration 0

The concise study was derived natively in Spanish from the accepted expansive
study (`main.tex` and its components, unchanged) and the reviewed research
records, also unchanged. The packet carried no prior, carried or advisory
findings, so no dispositions are owed. The counterpart's concise architecture
is kept: the same component keys, kinds and order, an `opening` region of the
inventory and the overview, and a `body` region of the themes, a page break,
the commentary and the apparatus.

### What the concise study contains

- `[document.synthesis]` in `publication.toml`: metadata, regions, and
  components placed by key. `synthesis.tex` and
  `generated/scriptural-date-location-page.tex` were written by
  `tools/tpt document-types refresh`, not by hand.
- `sections/sintesis/01-inventario.tex`: the map of the Mass in twelve rows,
  with orations by Latin incipit and a description from the Latin, and readings
  by the Latin *Ordo* limits and *Leccionario* n. 5.
- `sections/sintesis/02-panorama.tex`: exactly four overview rows, Literal,
  Alegórico, Moral and Anagógico.
- `sections/sintesis/04-temas.tex`: the thesis, then the themes in the order
  of the Mass under five headings. The one Torres Amat quotation (Mc 1, 3)
  carries the study-text notice.
- `sections/sintesis/10-comentario.tex`: the three interpretations compared
  across six questions (who John is; what comes before forgiveness; who makes
  the way level; when all flesh sees the salvation of God; the people of Sion
  and Jerusalem on high; how one waits for the one who delays), with the
  authors interleaved, then a four-column table of the four senses of each
  interpretation. Eleven block quotations, each from a key in
  `research/renderings.toml` and given exactly as in the expansive study.
- `sections/sintesis/90-aparato.tex`: the scope and sources note (options,
  texts not reproduced, the uncollated Spanish readings page and the unverified
  psalm division, the Torres Amat notice, author notes, chronology, rights),
  then `\section*{Referencias}` listing only the sources and loci cited in the
  concise text.
- `proper-components.toml`: the concise components' `references` now name
  what each one draws on (`research/renderings.toml` for the commentary;
  `propers/verified.md` and `research/scope.md` for the themes;
  `research/context.md` and `research/source-bindings.toml` for the
  apparatus). Mode membership is unchanged and truthful: the six concise
  components are `synthesis` only.
- `generation-metadata.tex`: one contribution line with this packet's header,
  without a timestamp.

### Bounds observed

- The study's advisories are not carried over. STU-036: the first
  interpretation's anagogical sense rests on Jerome's «ver la gloria del Señor
  y la salvación de Dios» and Jn 14, 23, not Gregory 7, 1. STU-039: no inline
  Latin quotation from a Father; the Fathers are quoted only in keyed block
  quotations or paraphrased. STU-040: Honorius and Rupert are cited only for
  the two antiphons the earlier Mass shared, with no contrast of Sundays and
  no office name. STU-041: the prayer over the offerings, the Preface and the
  Augustine *praeibit* point are described once, in plain words. STU-042:
  Aquinas is paraphrased, and Ambrose's rule and Gregory's statement on John's
  baptism are set side by side without crediting either with the other's
  formula.
- No Missal or *Leccionario* Spanish is reproduced. The USCCB Spanish
  readings page was not read; its address is printed. No source record was
  added, and nothing names the Spanish IGMR, augustinus.it, the USCCB
  *Lecturas* pages or the BAC Augustine editions. The four Athanasius
  sentences of the Lc 3, 4-6 catena are not used. Is 40, 10 is not quoted
  from Torres Amat.
- Own renderings use *ustedes* (Jerome on Is 40, 9); Torres Amat keeps its
  own forms (Mc 1, 8).
- The study's own links are marked as its own: the *expiata* link through
  Augustine 84, 13; the reading of the prayer over the offerings in each
  interpretation; the people at the Communion as Baruch's gathered children.

### Size

Twelve pages in an author-side pdfLaTeX build in the stage's scratch area,
using a placeholder revision stamp marked as uncommitted sources. This is not
a print proof. Page 1 holds the title, map and overview; page 2 is the
generated date-and-location page; the themes run over pages 3 and 4; the
commentary starts on page 5; the apparatus and *Referencias* end on page 12.
The zref markers in that build fall on those pages. About 6,540 words of the
concise study's own Spanish outside block quotations, counted on the five
authored components with the TeX commands removed (inventory 320, overview
230, themes 1,410, commentary 3,680, apparatus 900), plus about 330 words of
block quotation. `tools/tpt web-edition` converts the leaf, but its Markdown
is the expansive edition, so the count was not taken from it.

### Checks run at this stage

These were run one at a time from the repository root.

- `tools/tpt document-types refresh --leaf …`, then `--check`: current.
- `scripts/_proper_study.py check` (content phase, synthesis edition, with
  every presentation, format, authority, orientation and orientation-v4
  requirement, source mode): pass.
- `check-content-preflight --edition synthesis`: every check passed
  (references-used, identifiers-resolve, bindings-valid,
  restricted-not-reproduced, relation-coverage, unquoted-not-quoted,
  structural-meta-labels, house-voice, section-references, spanish-verb-forms,
  english-leakage, citation-format, quotation-sources,
  chronology-record-current, chronology-annotations-current,
  chronology-claims-supported), and so did provenance-matches-run with this
  run's header.
- `check-proper-components`, scope and content phases, for both the synthesis
  and research editions: valid. The artifacts phase passed against the scratch
  build.
- `--list-synthesis` selects this leaf.

### Matters for the reviewers

- The generated date-and-location page notes that its rows are, for now, in
  English. That text comes from the projection, not from this stage.
- The commentary condenses the expansive study's argument on Jerome's
  *Tractatus* (pp. 321, 325) to three claims: he grants John's baptism
  *venia*; he leaves unclear which baptism of the Lord he means; and he places
  true forgiveness in Christ's blood. The apparatus keeps the F and L
  variants at p. 325.

## Derive-synthesis, run afcf740e1cc0fab3, iteration 1

A repair of the concise study for the two blocking findings of this run's
first cold synthesis review. The expansive study and the research records are
unchanged; no source record was added.

### Blocking findings

- SYN-001, repaired. The scope note (`sections/sintesis/90-aparato.tex`) now
  says only that Honorius of Autun and Rupert of Deutz are cited for what they
  say of the entrance and Communion antiphons. No sentence of the concise
  study's components mentions the Mass they commented on, its collect or
  readings, or that it sang these chants (searched for «reforma», «anterior»,
  «aquella Misa», «otra colecta», «otras lecturas»). The expansive study's
  single clause in its scope appendix is untouched.
- SYN-002, repaired. In «Quién allana el camino»
  (`sections/sintesis/10-comentario.tex`) each Father keeps his own verb:
  Gregory, on Luke 3, 5, *omnis vallis implebitur*, as the registered
  Wikisource text of *Homiliae in Evangelia* 20, 3 reads; Jerome, on Isaiah
  40, 4, *exaltabitur*, as his lemma in the registered PL 24 passage 11.40.3
  reads. The *Nova Vulgata*'s *exaltetur* is placed in Isaiah. The other
  places where the concise study names a Father's wording (Augustine's
  «irá delante», Jerome's and Cyril's text of Is 40, 2, Jerome's *salutare
  Dei* at Is 40, 5 and 40, 9, Augustine's *exurentur*) were checked against
  the research rows and, for Jerome, the passage records; none credits a
  Father with another's word.

### Advisories cleared in the same files

- SYN-004: the entrance antiphon's verses are described as Isaiah 30, 19 and
  30, 30 say them, the joy of the heart is assigned to verse 29, and
  *ad salvandas gentes* is named as the antiphon's addition.
- SYN-005: only *salutare Dei* is said to be absent from the first reading's
  Latin.
- SYN-006: the page-1 row of the Prayer after Communion gives both petitions
  from the Latin.
- SYN-007: Gregory's homily is named beside Luke 14, 11.
- SYN-008: the themes page says what *humilitatis* qualifies (*precibus* and
  *hostiis*).
- SYN-009: Jerome on Is 30, 18 and Bede on the thousand years are left to the
  commentary; the commentary no longer restates the *expiata*/*dimissa*
  contrast, the Is 30, 18 sentence or Bede's reason for the delay, and builds
  on them (who read which word; Bede's appeal to Revelation 6, 11). The
  commentary's sentence on Honorius and the Gentiles was shortened so that it
  does not repeat the reworded themes sentence.
- SYN-003 was left as it stands. The concise table's anagogical sense of the
  first interpretation follows study-review advisory STU-036, which the brief
  for this stage says not to undo, and Gregory's «toda carne lo verá en el
  juicio» stays under Anagógico in the concise table. The two documents still
  differ there; the study's rows are its owner's to settle at a re-entry.

### Size

About 6,817 words of the concise study's own Spanish outside block
quotations, counted on the five authored components with comments and TeX
commands removed (inventory 349, overview 232, themes 1,418, commentary
3,857, apparatus 961), plus 326 words of block quotation. This count strips
TeX differently from iteration 0's figure (6,540); the repair itself changed
the text by a few dozen words net. No block quotation was added or removed
(11). No print build was made at this iteration.

### Checks run at this stage

Run one at a time from the repository root.

- `tools/tpt document-types refresh --check --leaf …`: current.
- `scripts/_proper_study.py check` (content phase, synthesis edition, with
  every presentation, format, authority, orientation and orientation-v4
  requirement, source mode): pass.
- `check-content-preflight --edition synthesis`: every check passed
  (references-used, identifiers-resolve, bindings-valid,
  restricted-not-reproduced, relation-coverage, unquoted-not-quoted,
  structural-meta-labels, house-voice, section-references, spanish-verb-forms,
  english-leakage, citation-format, quotation-sources,
  chronology-record-current, chronology-annotations-current,
  chronology-claims-supported), and so did provenance-matches-run with this
  run's header.
- `check-proper-components`, scope and content phases, synthesis edition:
  valid. `--list-synthesis` selects this leaf.

### Matters for the reviewers

- The expansive study, not edited here, still says at
  `sections/10-cada-texto.tex` lines 158-160 that the first reading's Latin
  lacks «toda carne verá la salvación de Dios» (SYN-005), and its four senses
  differ from the concise table as SYN-003 describes.
- Jerome's commentary on Is 40, 3-5 gives both his own version
  (*exaltabitur*) and the Septuagint's (*implebitur*), and his exposition
  speaks of *impletio vallium*. The concise sentence states his lemma, as the
  study does.

## Derive-homily, run afcf740e1cc0fab3, iteration 0

### What was written

- `sections/homilia/10-homilia.tex` (component `homily-body`): the spoken
  homily in Spanish (es-US), addressed to *ustedes*, for a U.S. Hispanic adult
  parish assembly on 6 December 2026. It is plain paragraphs with no headings.
- `sections/homilia/90-nota.tex` (component `homily-note`): the terminal note
  (the Mass and assembly, the relation to the study, one disagreement, the
  texts and the preacher's own links, length) and `Referencias`.
- `[document.homily]` in `publication.toml`, with Spanish metadata, closing
  `body-colophon`, the `homily` region holding `homily-body` and the
  `apparatus` region holding `homily-note`. `homily.tex` was generated by
  `tools/tpt document-types refresh` and was not written by hand.
- `proper-components.toml`: the two homily components' `references` now name
  `research/renderings.toml` (both) and `research/context.md` and
  `research/source-bindings.toml` (note). Their modes were already `homily`.
- A derive-homily line in `generation-metadata.tex`.

### Argument and relation to the interpretations

The homily follows the first interpretation (the voice before the Word). It
starts from the difficulty in Mc 1, 4 and 1, 8: John preaches a baptism for
the forgiveness of sins, yet he says that only the one coming after him
baptizes with the Holy Spirit. Gregory (*Hom. in Ev.* 20, 2; 7, 3) resolves
it: John preached that forgiveness because he could not give it. Jerome's
*Tractatus* is reported in one sentence as speaking differently, with both
p. 321 and p. 325 kept together. The way is prepared in the heart (Gregory
7, 2), by becoming a valley (20, 3-4 on Lc 3, 5, with Lc 14, 11 and John's
sandal), and by confession (Augustine, *En. Ps.* 84, 16, with *praeibit*
named in the note). Ambrose II, 79 separates man's work of penance from God's
gift, which leads into the prayer over the offerings.

From the second interpretation it adds Jerome on Is 40, 1-2 (the cause of
comfort is forgiveness) and on Is 40, 9-11 (the God who comes is Christ, the
good shepherd), joining Isaiah's comfort to the forgiveness John preached.
From the third interpretation it adds 2 Pe 3, 3-4. 9 with the first Advent
preface: the time between the comings is God's patience awaiting conversion.

The single response comes from that argument and is said once: before
Christmas, seek the sacrament of reconciliation, where the confession made at
the Jordan and Christ's forgiveness come together. The close joins Augustine
84, 9 to the Communion antiphon (Bar 5, 5; 4, 36) and ends without a maxim.
The homily does not enter the point where the first and third
interpretations contradict each other on Is 40, 5 / Lc 3, 6. The note says
so.

### The decisive textual detail

The verb in Mc 1, 4 (and Lc 3, 3): John *preached* a baptism for the
forgiveness of sins. Read with Gregory (*quia dare non poterat,
praedicabat*), it changes how the hearer understands both John and the
sacrament they are asked to seek.

### Bounds observed

- Three quotations from the Fathers, each from a keyed rendering in
  `renderings.toml`, given inline:
  - augustine-enps-84-16-confitere, in full;
  - ambrose-lc-2-79-opus-hominis, in full;
  - augustine-enps-84-9-da-nobis-christum, as a contiguous excerpt.
- Everything else from the Fathers is paraphrased.
- Scripture is described in the preacher's words. No sentence is offered as
  the proclaimed *Leccionario* Spanish, which was not read or compared.
- The orations are described from the 2002 Latin without the *Misal*'s
  Spanish wording.
- Carried defects avoided:
  - no Honorius (STU-040);
  - no claim that Gregory and Ambrose divide alike (STU-042(2));
  - no Aquinas;
  - no Theodoret;
  - no unkeyed inline quotation (STU-039);
  - no Is 40, 5 claim about the Nova Vulgata.
- The Is 40, 10 Torres Amat form is not used because the homily quotes no
  Torres Amat.
- No Athanasius material is attributed to Cyril, and no Cyril is used.
- No invented anecdote, clerical identity, refrain, rhetorical
  question-and-answer, or roll call of the propers.

### Size

- The spoken body has 1,382 words.
- At 120 to 130 words a minute that is about 10.6 to 11.5 minutes. This is
  estimated from the count; the homily was not read aloud or timed.
- The terminal note has about 1,040 words, including the references.

### Checks run at this stage

Run one at a time from the repository root, after confirming free memory.

- `tools/tpt document-types refresh --check --leaf …`: current.
- `scripts/_proper_study.py check` (content phase, homily edition, with every
  presentation, format, authority, orientation and orientation-v4
  requirement, source mode): pass.
- `check-content-preflight --edition homily`: every check passed:
  references-used, identifiers-resolve, bindings-valid,
  restricted-not-reproduced, relation-coverage, unquoted-not-quoted,
  structural-meta-labels, house-voice, section-references,
  spanish-verb-forms, english-leakage, citation-format, quotation-sources,
  chronology-record-current, chronology-annotations-current and
  chronology-claims-supported. provenance-matches-run also passed with this
  run's header.
- `check-proper-components`, content phase, homily edition: valid.
  `--list-homily` selects this leaf.
- `check-generation-metadata` for this leaf: valid.
- Trial `pdflatex` outside the repository (no make target):
  - The document typeset to four pages with no TeX error and no overfull
    box.
  - The run then stopped while embedding fonts, because this host has no
    generated `pdftex.map`.
  - That compile used a placeholder revision stamp and disabled microtype
    expansion, so it is not the release build.

### Matters for the reviewers

- Upstream, not edited here:
  - `sections/10-cada-texto.tex` still states the Is 40, 5 Latin imprecisely
    (SYN-005).
  - The study's four senses differ from the concise table, as SYN-003
    describes.
  - The study advisories STU-039 to STU-042 stand.
- Gregory's sentence on the vices that close the heart and Jerome's gloss on
  «hablar al corazón» are paraphrased from the study's report of them. The
  Gn 34 example is omitted.

## Install-publication, run afcf740e1cc0fab3, iteration 0

### Reviews this installation rests on

The engine's recorded results for this run, as its state lists them:

- research review: CHANGES_REQUIRED at iterations 0 and 1, PASS at
  iteration 2;
- study review: CHANGES_REQUIRED at iteration 0, PASS at iteration 1;
- synthesis review: CHANGES_REQUIRED at iteration 0, PASS at iteration 1;
- homily review: PASS at iteration 0;
- artifact gates: PASS at iteration 0;
- web review: PASS at iteration 0, with one advisory (WEB-001) and no
  blocking finding, on the canonical study's conversion with SHA-256
  `6598c8d5863483bb4bedc8b8a41bd000af00fc34e97178bee3c3a3c0921552f0`
  (`research/web-artifact.json`).

The synthesis and homily readers were not reviewed as conversions of their
own and remain converter-verified. No PDF was built, exported or installed.

### Validation before publishing

Run one at a time from the repository root, after confirming free memory.

- The accepted review seals of the five reviews (research, study, synthesis,
  homily, web) were recomputed from the current tree in source mode: each
  matches. No source or evidence closure has changed since review.
- `tools/document-schema check`, content phase, for this leaf: one document,
  three outputs, no content schema error.
- `tools/tpt document-types refresh --check --leaf …`: current.
- `tools/web-edition` reconverted the canonical study from current sources
  with every fidelity audit (exit 0). The fresh conversion has the reviewed
  SHA-256 above, byte for byte, and carries no uncommitted-sources stamp.

### What this stage wrote

- `web-edition.toml`: the web review recorded as the study reader's
  inspection (`inspected`, `inspected_by`, `inspection`). These three fields
  are excluded from the leaf's identities, so recording them leaves the
  review seals as they were.
- Three alpha release records, under the standing
  `perpetual-public-repository-2026` authorization, made with
  `tools/tpt release-bindings add-publication`: the study, `-synthesis` and
  `-homily`. Each derives its catalog, `es/library/novus-ordo-liturgy.md`.
- The Spanish catalog: the Claude cell of the «Segundo Domingo de
  Adviento» row now reads `Año B: [Estudio completo](…) · [Síntesis](…) ·
  [Homilía](…)`, linking the three readers relative to `es/library/`. Its
  «Previsto · [en inglés]» link was removed, as the language-parity rule
  requires. One `claude:`-prefixed publication marker was added above the
  Sunday table; ChatGPT is the manifest's primary provider. No other cell
  or row, and nothing in the English catalog, was changed.
- The Claude source inventory, refreshed with `tools/tpt source-inventory
  refresh --audited-on 2026-12-13`. This leaf's classification was set from
  an audit of its source bindings and records: finding-aid,
  historical-primary, institutional-current, liturgical, patristic,
  repository-internal, scholastic, scripture and secondary. It has no
  magisterial category because no magisterial text is quoted.
  `classify` and `check` then passed (86 publications, 3,824 source-surface
  files, 7 owners).
- `tools/tpt web-edition check --leaf …`: three reader outputs converted
  with every fidelity audit, no figures (exit 0).

The browser-product record and check, the scoped and the full
release-binding refreshes, and the final seal comparison follow at this
stage. Their exact commands and outcomes are in the stage's result in the
run directory. They are not written here because this file is an input of
the browser products, so editing it after recording would make the
products stale.
