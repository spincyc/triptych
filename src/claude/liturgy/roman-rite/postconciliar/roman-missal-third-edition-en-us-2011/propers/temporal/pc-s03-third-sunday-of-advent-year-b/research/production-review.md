# Production and review record

## Author-study, iteration 0

Authored 3 December 2026 in `proper-study` v20, run `6ebc2e3cd4749e63`, seeded
at commit `5c718c1d43676be2fbd6a5d98492b5bf1e546dec`, by `claude-opus-5-5` in a
fresh Claude Code harness subagent (dispatched reasoning effort high). The study
is *The Third Sunday of Advent, Year B*, formula `PC-S03-B`, for 13 December
2026. No prior or carried finding was forwarded to the stage. No research record
was changed.

### What the study contains

- **Opening** (`sections/00-opening.tex`): John's denials, the standing notice on
  the study English, the three questions and a map of the twelve appointed texts.
- **Appointed texts** (`sections/05-appointed-texts.tex`): Douay–Rheims
  (Challoner) at every Scripture text, with unappointed words in brackets; Latin
  incipit and description for the prayers, Preface and blessing; the
  Lectionary-Latin and United States differences of `propers/verified.md`. One
  `proper-<key>` label stands at each of the twelve keys.
- **Each text in its setting** (`sections/10-texts-in-setting.tex`): the books'
  rules for Advent, the three *Ordo* titles, literary context, and the history of
  the chants and prayers (owner findings 4–9).
- **Three interpretations**, under the lane keys of `research/interpretations.md`,
  each with its own difficulty and four senses: `one-voice`,
  `unknown-in-your-midst`, `before-the-judge`.
- **Comparison**, generated date appendix, liturgical resolution, scope and
  References.

### Bounds observed

- Cyril of Jerusalem prays that the candidates may say Isaiah 61:10; he does not
  yet give it to them. Only *Catechesis* 3.2 is used.
- Only Augustine is credited with Christ's speaking in the Church's "I". Jerome's
  bridegroom and bride are kept apart from his.
- On the year and the day each author has his own clause. Bede's order is the one
  followed. Jerome's application of the vengeance to the Jewish people is set aside,
  and the scope appendix says so.
- Preface II carries no argument.
- The second interpretation's difficulty uses John 1:31, which is not read at this
  Mass. The answer first built on it was the study's own; iteration 1 replaced it with
  Chrysostom's and Augustine's.
- No approved United States English is reproduced. The descriptions of the prayers
  were written away from it.
- Fathers read in English translation are reported, not quoted.

### Source limits

The Aquinas pages on Isaiah and 1 Thessalonians are restricted web texts and were
not read again at this stage; they are reported as the reviewed research gives
them. The Latin of Jerome, Augustine, Ambrose, Gregory, Bede, Bernard and Rupert
was read again in the tracked texts. Rupert and Lapide were read in machine text of
printed editions.

### Checks

- Every Latin passage quoted from a Father, and every Douay–Rheims block and
  quotation, was compared mechanically with the tracked texts.
- `tools/tpt document-types refresh --check`: current.
- `scripts/_proper_study.py check` (content phase, research edition, source mode,
  all presentation contracts), `check-proper-components`,
  `check-content-preflight` (with `provenance-matches-run`) and
  `check-generation-metadata`: pass.
- `document-schema check` reports one error: the companion `synthesis.tex` does not
  exist yet. A later stage writes it.
- Web probe: converted, with all twelve `proper-<key>` anchors.
- Author proof in scratch (not a print review): 24 pages, no overfull boxes.

## Author-study, iteration 1

Revised 3 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), against the first cold study
review: six blocking findings and nine advisories. No research evidence record was
changed.

### Findings repaired

- **STU-01.** The question whether Christ's hiddenness left anyone an excuse is answered
  from Chrysostom, *In Ioh.* 16, and Augustine, *Tract.* 4.1. John 1:31 stays, with
  Matthew 3:14 beside it and Chrysostom's solution from *In Ioh.* 17. Chrysostom's
  polemic against the Jewish people is not repeated.
- **STU-02.** Augustine's invitation in *En. in Ps.* 74.4 is to make the psalm's words
  one's own. Its extension to Isaiah 61:10 is stated once, as an inference.
- **STU-03.** The authors' differences about the year and the day stand beside the claim,
  with what each changes. The interpretation follows Bede. Ambrose's and Origen's views
  moved there from the scope appendix.
- **STU-04.** The sandal row is gone. The closing paragraphs name each disagreement the
  interpretations use and say what it means for them. *In Ioh.* 17 and Theodoret on 5:23
  were added to the References.
- **STU-05.** Bernard's first and last comings are open and the middle one is hidden. The
  link to John 1:26 is the study's.
- **STU-06.** The staged questions and restating endings the finding lists were rewritten
  or cut, with three more of the kind found in the first and third interpretations.

The advisories STU-07 to STU-15 were also cleared.

### Sources read again for the repair

Chrysostom, *In Ioh.* 6, 16 and 17 and *In Phil.* 14; Augustine, *En. in Ps.* 74.4,
*Tract.* 4.1, 4.2 and 4.9 and *Serm.* 171 and 293; Jerome on Isaiah 61:1–3 and 61:10–11;
Bede on Luke 4:16–21; Cyril of Alexandria on Luke 4:18–21; Ambrose, *In Lucam* IV.45;
Origen, *Hom. in Luc.* 32 (opening); Theodoret on 1 Thessalonians 5:20–24; Bernard's two
extracts; Lapide on Luke 4:19 and Wilson's account of the margins of Ottoboni 313, both in
machine text. Aquinas on Isaiah and 1 Thessalonians was not read again: the pages are
restricted, and he is reported as the reviewed research gives him.

### Extent and checks

- About 8,100 words of exposition, of which about 5,500 are in the three interpretations.
  The printed appointed texts and the appendices are not counted.
- `tools/tpt document-types refresh --check`, the content-phase source and component
  check, the web conversion and every `check-content-preflight` check of the study
  preflight: pass.
- No print proof was made at this iteration.

## Author-study, iteration 2

Revised 3 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), against the second cold study
review: two blocking findings and eight advisories. No research evidence record was
changed.

- **STU-16.** The third interpretation names the Alleluia verse where it quotes Luke 4:21,
  and says that the verse comes from the scene in which Jesus reads Isaiah.
- **STU-17.** Bede's comment on Luke 4:19 is cited from his second book, where the
  transcription of PL 92 has it.
- **Advisories STU-18 to STU-25** were cleared with changes of a sentence or two each.

Read again for the repair: Bede on Luke 4:18–19; Aquinas on Isaiah 61, from the registered
page, which matched its recorded hash; Cyril of Alexandria on Luke 4:18–21; Augustine,
*Tract.* 2.8 and 4.1 and *Serm.* 293.5; findings 1–10 of the shared formulary record.

The extent is unchanged, at about 8,100 words of exposition. The document-type check, the
content-phase source and component check, the web conversion and every
`check-content-preflight` check of the study preflight pass. No print proof was made, and
this revision has not been reviewed.

## Derive-synthesis, iteration 0

Written 4 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), from the expansive study as its third cold review
accepted it. No prior or carried finding was forwarded. No study section, research evidence
record or component manifest was changed.

### What the concise study contains

- **Opening**: the twelve appointed texts in order, the four overview senses, and the generated
  Scriptural Date and Location page.
- **Themes and Movement**: the texts in the order of the Mass, ending on the three questions.
- **Three Interpretations Compared**: six places at which the interpretations meet. They are who
  can sing Isaiah 61:10; the names John refuses; why Christ came low; the year and the day; living
  until the day (1 Thessalonians 5:19–24); and the Communion Antiphon. A table gives each
  interpretation's own four senses.
- A scope note and References.

### Bounds observed

- The first interpretation is headed *The Clothes She Was Given*, because the study's title for it,
  *One Voice*, names Augustine's view, on which it does not depend (STU-28). The scope note gives
  both titles. STU-26, STU-27 and STU-29 are not carried over either.
- Disagreements kept: who speaks in Isaiah 61:10; the year of favour and the day of vengeance;
  which coming Isaiah 35:4 means; the *spirit* of 1 Thessalonians 5:23.
- Links that no author makes are stated in the commentary's own voice.
- The difficulty over John 1:31 and Matthew 3:14, and the history of the prayers and chants, stay
  in the study.

### Extent and checks

- Substantive words, counted on the author proof's text: page 1, 534; Themes and Movement, 1,627;
  commentary with its table, 3,231; about 5,390 in all.
- Read again while compressing: Augustine, *Tract.* 2.7–8 and 4.1–7, *En. in Ps.* 74.4 and *Serm.* 171,
  288 and 293; Gregory, *Hom. in Ev.* 7; Jerome on Isaiah 35 and 61; Chrysostom on John (6 and 16),
  Philippians (14) and 1 Thessalonians (11); Cyril of Alexandria on Luke 4:18–19; Cyril of Jerusalem,
  *Cat.* 3.2; Gregory of Nyssa; Ambrose, *Ep.* 63; Bede on Luke 4:16–21; Bernard 5.1. Latin and
  Douay–Rheims quotations were compared mechanically with the study's.
- `tools/tpt document-types refresh --check`, the content-phase source and component check, every
  `check-content-preflight` check of this edition and `check-metadata`: pass.
- `document-schema check` reports one error: `homily.tex` does not exist yet.
- Author proof in scratch (not a print review): 10 pages, no overfull boxes; inventory and overview
  on page 1, dates on 2, themes on 3–4, commentary from 5.

## Derive-synthesis, iteration 1

Revised 4 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), against the first cold synthesis review: three
blocking findings and four advisories. No study section, research evidence record or component
manifest was changed.

- **SYN-01.** The commentary no longer numbers the interpretations. They are named where the
  reader needs to know whose answer a text supports, and elsewhere the content is stated without a
  label. Augustine's two points about Christ's lowliness now stand in separate paragraphs, each with
  the interpretation that uses it. Transitions that pointed at the plan of the study were rewritten.
- **SYN-02.** The closing contrast about the last things is replaced by the comparison in the
  accepted study: what the three share, and why the Lord's nearness is a joy in each.
- **SYN-03.** The response is identified as the middle of verse 10 and translated, and the verb it
  shares with Luke 1:47 is given in Latin and English.
- **Advisories SYN-04 to SYN-07** were cleared. Ambrose on Luke IV.45 and Origen's Homily 32, with
  the sentence that used them, are gone from this edition and remain in the study.

The wording was checked against the accepted study, its appointed texts and `propers/verified.md`.
No Father's text was opened again.

Substantive words, counted on the author proof's text: page 1, 534; Themes and Movement, about 1,650;
commentary with its table, about 3,235; about 5,420 in all. Every check of the synthesis preflight
and the generation-metadata check pass. Author proof in scratch (not a print review): 10 pages, no
overfull boxes, with each page role in its place. This revision has not been reviewed.

## Derive-homily, iteration 0

Written 4 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), from the two accepted studies. No prior or carried
finding was forwarded. No study section, research evidence record or component manifest was
changed. The stage wrote `sections/homily/10-homily.tex`, `sections/homily/90-note.tex` and the
`[document.homily]` declaration; `homily.tex` is generated.

- **Argument.** The first interpretation (`one-voice`), for an adult parish assembly. Chrysostom on
  Philippians 4:4 comes from the third, and Christ unrecognized at the altar from the second.
- **What changes for the listener, and the textual detail that changes it.** "Rejoice always" sounds
  like a demand to feel or deserve something. Isaiah 61:10 gives the reason for the joy as a garment
  that God has put on the singer. John, asked "What sayest thou of thyself?" (John 1:22), claims
  nothing, and at John 3:29 his joy is in hearing the bridegroom.
- **Outside the studies' prose.** John 3:26–30 is quoted and told from the Douay–Rheims. The research
  record lists John 3:25–30 as read context, and Gregory quotes John 3:29 at the place cited. The
  sentence on confession states the Church's teaching. The response, and the link between the
  bridegroom's voice and the first speaker in Isaiah, are the homily's own.
- **Not inherited.** STU-26 to STU-29 and SYN-08 to SYN-12. The homily does not say who the
  bridegroom of Isaiah 61:10 is, and it leaves the day of vengeance to the studies.
- **The response beside recent ones in the series.** The First Sunday of Advent asks for confession and
  the Second for a word of comfort to someone else. This one is a morning thanksgiving for baptism, in
  Isaiah's words.
- **Sources read again.** Jerome on Isaiah 61:1–3 and 61:10–11; Cyril of Jerusalem, *Catechesis* 3.1–2;
  Gregory the Great, *Hom. in Ev.* 7.1–3; Chrysostom, *In Phil.* 14 and the end of *In 1 Thess.* 11;
  the Douay–Rheims of John 1 and 3 and Isaiah 61. Every Scripture quotation was compared
  mechanically with the tracked Douay–Rheims.
- **Length.** 1,321 spoken words: an estimated 10.2 to 11 minutes at 130 to 120 words a minute. The text
  was read through silently for sense. It was not spoken aloud or timed.
- **Checks.** The document-type check, the content-phase source and component check, every
  `check-content-preflight` check of the homily preflight, the schema check and the
  generation-metadata check: pass. The homily also converted for the web in a scratch probe;
  `web-edition check` refuses this leaf until it has a release record. Author proof in scratch (not a print
  review): 3 pages, the rights notice on the last with the References.

## Derive-homily, iteration 1

Revised 4 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), against the first cold homily review: three blocking
findings and three advisories. No study section, research evidence record or component manifest was
changed.

- **HOM-01.** Gregory's explanation of the sandal is gone from the speech and the References. John
  3:26–29 is told straight through, and the next paragraph says why John is glad and compares his
  joy with the Church's joy in her robe. John 3:27 is the decisive detail: nobody can receive
  anything unless it is given to him from heaven. It is spoken to the listener who hesitates to say
  that he is dressed in justice.
- **HOM-02.** Those baptized as adults did not earn the robe either. Cyril's own clarification at the
  end of *Catechesis* 3.2 follows his call to wash the robes. Grave sin takes the robe away, and
  Christ gives it again in confession.
- **HOM-03.** The speech says what the Church sings and asks, and no longer describes the Missal or
  the Lectionary.
- **Advisories HOM-04 to HOM-06** were cleared. The words to people in mourning rest on the garment
  of Isaiah 61:3. John's question is repeated in plain words before the morning response. The
  ending speaks the Communion Antiphon's encouragement to the listeners.

Read again for the repair: Cyril of Jerusalem, *Catechesis* 3.1–2; Gregory the Great, *Hom. in Ev.*
7.3; the opening of Chrysostom, *In Phil.* 14; Jerome on Isaiah 61:10; the Douay–Rheims of John
3:22–30, Isaiah 61 and Isaiah 35:3–4.

The speech has 1,349 words: an estimated 10.4 to 11.2 minutes at 130 to 120 words a minute. It was
read through silently for sense, and was not spoken aloud or timed.

Every check of the homily preflight and the generation-metadata check pass, and every Scripture
quotation was compared mechanically with the tracked Douay–Rheims. No print proof was made, and this
revision has not been reviewed.

## Build-artifacts, iteration 0

Validated 4 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). No finding was forwarded. No prose, evidence record,
manifest or entrypoint was changed; only this section was added.

- **Schema and owning gates.** `document-schema check --phase content --run-gates`: one document,
  three outputs, no errors; the generation-metadata, component and content-preflight gates pass.
- **Source outputs.** The artifacts-phase source check with every presentation contract passes, and
  the three entrypoints and the date pages are what the document type generates.
- **Review closure.** The research, study, synthesis and homily seals, computed again, equal those of
  the accepted reviews.
- **Source identities** (`document-schema identities`, SHA-256):
  - content `f03bb5d8e6dca1055c7e6aab4ecfa2245bfe48a0946f77dc20ae8e97291e452d`
  - evidence `284e7e235c6eb4a9a8a3e0fb11d4fe8fe19c86b364fe0b37f385f68030bf286b`
  - study output `207607319476b7e9c7c5b43fe3eaa60bfa80354aa73463133e98a13dc6eaa4b7`
  - synthesis output `7d1ff4e0d6affb5624b2c23856efb0584c157d60998e17e5fe5b6c607fb62fc6`
  - homily output `b7a65e267f0070c0712f58d69687af274505ebfe29ea2aad528f0e35a94e45e9`
- **Repository source checks.** All pass except the Claude publication inventory, which does not yet
  record this leaf or the changed edition registry files; installation updates it.
- **Print.** No export was requested. No PDF was built or inspected.

## Reviews and gates recorded by the engine

These are the engine's recorded results for run `6ebc2e3cd4749e63` when installation began. Each
SHA-256 was computed again from the run's result file. The terminal publication gates had not run.
The scope gate and every research, study, synthesis and homily preflight passed.

| Stage, iteration | Result | Findings and observations | Result SHA-256 |
| --- | --- | --- | --- |
| research-review 0 | CHANGES_REQUIRED | 9 blocking, 4 advisory, 2 observations | `9f8b03ce7b3d9263608c6ce31b6934a30a1330e8c9019c6d2501f518ff1f263c` |
| research-review 1 | PASS | 3 advisory, 2 observations | `035d67b1dbb988b40ec9b2b6219a913c664e77bf8b8a235a1d411a977bb4c5a1` |
| study-review 0 | CHANGES_REQUIRED | blocking STU-01 to STU-06; advisory STU-07 to STU-15 | `d55a4c7875844c6ec5b3a3bf87b796a04b19a17ff3daa0fb5e3268933750384d` |
| study-review 1 | CHANGES_REQUIRED | blocking STU-16, STU-17; advisory STU-18 to STU-25 | `250f59ddede9f2245c96d530bb22f9cba47ea98c4069228d1f6773a0e260e91b` |
| study-review 2 | PASS | advisory STU-26 to STU-29 | `74f4b8b9d94a091bf8f6c051eb9d33dd820dbbffab6df72b0e0656d6a0aadfb2` |
| synthesis-review 0 | CHANGES_REQUIRED | blocking SYN-01 to SYN-03; advisory SYN-04 to SYN-07 | `c438240898ab5b26ae85b21501bee61c692abbdea538a1e172c059017a017547` |
| synthesis-review 1 | PASS | advisory SYN-08 to SYN-12 | `b18f8be38a24771105cecb632631dd9afa47246848b65fc0347be56c203dd49f` |
| homily-review 0 | CHANGES_REQUIRED | blocking HOM-01 to HOM-03; advisory HOM-04 to HOM-06 | `87dbffc88df26ed45404496547f5b7293585dbc143288419da6886fda0e3e5da` |
| homily-review 1 | PASS | advisory HOM-07 to HOM-09 | `62b97c52e5a0ae64109ee32f458faba025c906977fed142689b3acc1aa75828c` |
| build-artifacts 0 | PASS | none | `acf6107b8985c3c6f57a0f98d6a9bd4eaf33b98df97cb4dfb8ade3a827dc610f` |
| artifact-gates 0 | PASS | none | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web 0 | PASS | none | `9e8469f697941ef7fe6450284438bd587988ff1f950d45556a994ccd1de42e92` |
| web-review 0 | PASS | advisory WEB-01, WEB-02; 1 observation | `da123b5ce703ee5826b74cc0164922a7190e58954f86891ac952a2fce8c5da71` |

WEB-01 and the web review's observation concern the shared chronology generator. The advisories and
observations of the passing reviews are in `evaluations/blocking-findings-v1.toml`.

## Install-publication, iteration 0

Recorded 4 December 2026 in the same run by `claude-opus-5-5` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). No finding was forwarded. No prose, evidence record,
component manifest or entrypoint was changed.

- **Review closure.** The research, study, synthesis, homily and web seals, computed again with the
  pipeline's own commands, equal those of the accepted reviews.
- **Web conversion.** A new conversion of the study is byte-identical to the reviewed one, SHA-256
  `987da597e6abda4bfb74d8044de8ba0ad0c3c393adb3319f64f6c1426fff7624`.
- **Release records.** One for each output (study, `-synthesis`, `-homily`), status `alpha`, under the
  standing `perpetual-public-repository-2026` authorization.
- **Catalog.** The Claude cell of the Third Sunday of Advent row in `library/novus-ordo-liturgy.md`
  links the three Year B web readers, and the page has this provider's marker. No PDF is linked.
- **Web inspection.** `web-edition.toml` records web-review 0 as the study reader's inspection. The
  synthesis and homily readers are converter-verified only.
- **Checks.** The publication-phase source check with every presentation contract, the web
  declaration check, the conversion check of the three readers and the content schema check pass.
- This record was closed before the source inventory, the browser products and the release bindings
  were refreshed, because the leaf's files are inputs to them.
