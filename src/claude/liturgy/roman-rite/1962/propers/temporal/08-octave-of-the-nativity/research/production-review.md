# Production review

Run `929f8f74a4c63973`, workflow `proper-study` v26. This record covers the expansive study
(stage `author-study`, iterations 0 to 3), the concise study (stage `derive-synthesis`, iterations
0 to 2) and the homily (stage `derive-homily`, iterations 0 and 1), all of 30 December 2026. Each iteration was done by Claude Opus 5.6 (`claude-opus-5-6`) in the
Claude Code harness, in a fresh session; iterations 1, 2 and 3 of the expansive study and iterations 1
and 2 of the concise study repaired it after a review, and iteration 1 of the homily repaired the homily. The sections down to "Limits" concern the
expansive study, "Concise study" and its repairs the concise study, and "Homily" and its repairs the homily,
"Source validation" the stage `build-artifacts`, and "Publication" the stage `install-publication`.

## Scope

- Document: the expansive study of the Mass of the Octave Day of the Nativity, 1962 Missale
  Romanum, for Friday 1 January 2027, in English (en-US), for an adult parish assembly.
- Appointed texts: all twelve, in Latin, each with English. Of the Preface and the
  *Communicantes* only the part proper to the Nativity is printed.
- Interpretations: three (`eighth-day-cleansing`, `name-and-counsel`, `two-appearings`), each
  covering the whole Mass, with four senses.
- Substantive length: about 9,100 words after the third repair (8,650 after the second), counted by script in the converted web text from the
  opening through the comparison, with the map and the comparison table, and without the
  appointed texts, the notes, the date and location appendix, the scope appendix or the
  References.

## Repairs in iteration 1

- STU-01: the last sentence of every paragraph was read, and those that only closed the paragraph
  with a flourish were deleted or replaced by a plain statement.
- STU-02: the reports of named authors were compared with the bound sources, and dropped
  qualifications, conditions and comparisons were restored. Besides the places in the finding,
  this changed reports of Ambrose, Athanasius, Augustine, Bede, Bellarmine, Chrysostom, Cyril on
  Luke, Gregory of Nyssa, Guéranger, Jerome on Titus, Rupert and Aquinas.
- STU-03: Lasance's "evermore" alone is called his addition. `propers/verified.md` line 472 still
  has the error and was left for its owner.
- The six advisories (STU-04 to STU-09) were also taken up.

## Repairs in iteration 2

- STU-10: every sentence of the opening, the settings, the interpretations and the comparison that
  joins two texts, or a text and an author, was read. Links that the study makes are now said in its
  own voice, in the places named and in others found by the same reading. The scope appendix lists
  them by interpretation. Two links are credited to the author who makes them: Guéranger, on the
  Offertory, and Athanasius, whose passage explains the opening words of Hebrews.
- STU-11: the verse Ps 88:11 and the other Mass are gone from the third interpretation; the
  qualification of Rupert is one clause of the scope appendix. Verses of the chants' psalms and of
  Hebrews 1 that this Mass does not sing (Ps 97:1b, 3a and 9, Ps 88:15b, Heb 1:4) were also taken
  out of the interpretations. Isa 9:7 stays, as the review's own wording has it.
- The advisories STU-12 to STU-14 were taken up, and other sentences that only announced an effect
  were removed.

## Repairs in iteration 3

- STU-15: the third interpretation now says that the Offertory stops in the middle of Ps 88:15, gives
  the words that follow, and shows that Augustine and Bellarmine both explain the sung words by them;
  Bellarmine's reasons for his sense of justice are given. The note on this in the scope appendix was
  removed. The same test was applied to the other authors in the three interpretations. In four more
  places an author explains a sung verse from words of the psalm that the Mass leaves out, and the body
  now gives those words in a sentence: Bellarmine from Ps 97:1b, Augustine from Ps 88:6 and from Ps
  97:3a, Cassiodorus from Ps 97:9. This supersedes, for these verses, what is said of STU-11 above.
  Missing reasons were added from the bound sources for Cyril (on the ransom from the Law, on 1 Cor 7:19,
  on baptism and the eighth day, on the shoulder), Aquinas (on what circumcision gave, on the figure
  fulfilled in the Passion, on Titus 2:13), Ambrose (on the eighth day), Jerome (on the shoulder),
  Augustine (on the new canticle) and Bernard (on baptism, and on the names in Isaias).
- STU-16: the eight staged questions are plain statements. Three more places of the kind were changed:
  Bede on the name, Aquinas's "several answers", and the question about the throne. In the opening the
  question about the child's parents, which the study did not take up, was replaced.
- The advisories STU-17 to STU-21 were taken up.

## Whose English is quoted

`scope.md` 12 says that the Nicene and Post-Nicene Fathers' English is to be paraphrased, while
`interpretations.md` quotes it. This study follows one rule: that English is never quoted.

- Quoted from a published translation: Cyril on Luke (Payne Smith), Bernard's three sermons on
  the Circumcision (1921 Dublin), Bellarmine (O'Sullivan, 1866), Guéranger (Shepherd, 1868)
  and Schuster (Levelis-Marke, 1924); Scripture from the Douay-Rheims; the prayers and two
  chants from Lasance.
- Rendered for this study from the bound Latin or Greek, and marked so in the notes: Ambrose,
  Ambrosiaster, Aquinas (*ST* III q. 37, on Titus, on Hebrews), Augustine, Bede, Bernard's
  fourth Nativity sermon and *Super Missus est* III.14, Chrysostom, Jerome and Rupert.
- Paraphrased only: Albert, Athanasius, Cassiodorus, Cyril on Isaias, Cyril of Jerusalem,
  Gregory of Nyssa, Leo, Theophylact, Aquinas on Isaias and *ST* III q. 70 a. 4.

## Source limits

- Athanasius, Cyril of Jerusalem and Gregory of Nyssa rest on the Nicene and Post-Nicene
  English, not on the Greek. Gregory was used within what `scope.md` 4 and 8.2 record of him.
- Bellarmine was read in O'Sullivan's abridged English, not in the Latin.
- Aquinas on Isaias and on Hebrews was used within what `interpretations.md` and `scope.md`
  record; the restricted texts were not opened in this stage.
- Leo *Sermon* 22.2 rests on the optical text of PL 54 and is paraphrased.
- Theophylact is cited once, and the scope appendix states the doubt about his standing.
- Links between texts that no author makes are listed in the scope appendix.

## Checks

- The Latin of the appointed texts was taken by script from `propers/verified.md`, and Lasance's
  English was compared with it by script.
- Every phrase in quotation marks was looked for by script in the library text of the Douay-Rheims,
  Lasance, Bernard 1921, Payne Smith, O'Sullivan, Guéranger and Schuster. Those not found are
  this study's own renderings; they were compared by eye with the Latin or Greek, except the two
  phrases from Aquinas on Hebrews, compared with the Latin quoted in `interpretations.md`.
- In iteration 0 the three interpretations and the comparison were read through once in the
  converted web text. In iteration 1 all the repaired interpretations were reread in the LaTeX
  source, and the opening, the settings and the comparison in the converted web text. In iteration 2 the changed
  sections were reread in the LaTeX source.
- In iteration 1 the reports of Aquinas on Hebrews and on Isaias and of Leo's *Sermon* 29.3 were
  compared with the research record, not with the source.
- In iteration 2 the changed reports of Athanasius (*Discourses* I.55), Augustine (on Ps 88:15 and
  97:3), Bellarmine (on Ps 97:1 and 3), Bernard, Cassiodorus, Cyril on Luke, Guéranger and Rupert were
  compared again with the library text.
- In iteration 3 the reports of Ambrose, Aquinas (on Titus, *ST* III q. 37 and q. 70 a. 4), Augustine (on Pss 88 and
  97), Bede (both works), Bellarmine, Bernard (on the Circumcision), Cassiodorus, Cyril (on Luke and on Isaias) and Jerome (on Isaias and Titus) that
  were changed, or that stand beside a change, were compared with the library text; Cyril on Isaias was
  read in the registered English. The three interpretations and the comparison were then read through once in
  the LaTeX source.
- In all four iterations the generated documents were refreshed, and the component contract, the
  content preflight, the run-provenance check and the web conversion probe passed. The document
  schema check exits 2 because `synthesis.tex` is not yet written.

## Limits

- No PDF was built, no print page was inspected, and the web page was not viewed in a browser.
- The generated date and location appendix was not edited, and it was not reviewed as prose.

## Concise study

Written in stage `derive-synthesis`, iteration 0, on 30 December 2026 by Claude Opus 5.6 from the
accepted expansive study, with no new source and no new claim that rests on evidence. The expansive
study and the research records were not changed.

- Words, without notes and markup: inventory 362, overview 265, themes 1,217 (with 4 notes), commentary 4,396 (with
  56 notes), appendix and references 844.
- The commentary is arranged by questions that run across the Mass, and the three interpretations are
  heard together in each: why the child took the remedy, how the Son is a messenger, what has come and
  for whom, the name and the great God, what the rite did and promised, the throne, and the waiting.
- Order corrected against the source: Ambrose (*In Lucam* II.55-56) speaks of the birth at the law
  about first-born sons, a little after he asks who the child is, and not at once.
- Left to the expansive study: Cardinal Schuster, Rupert, Gregory of Nyssa, Cyril of Jerusalem, Leo
  *Sermons* 22.2 and 29.3, Chrysostom on Hebrews, Aquinas on Isaias and *ST* III q. 37 a. 2, some
  details of the Introit's wording and of Lasance's English, and Bede's figure of Josue.
- The chief links that no author makes are named in the appendix. The concise study adds none to those of the
  expansive study.

Checks made in this stage:

- Every phrase in quotation marks was looked for by script in the expansive study. All were found
  except one sentence of Bernard's fourth Nativity sermon, which the expansive study prints in two
  pieces; it was compared by eye.
- Every statement was compared by eye with the sentence of the expansive study it comes from.
- These were compared with the library text before writing: Ambrose; Cyril on Luke; Bede (both works);
  Bernard on the Circumcision and *Super Missus est* III.14; Augustine on Ps 97 and on Ps 88, sermon
  1.12 and 1.15; Bellarmine; Aquinas on Titus and *ST* III q. 37 a. 1; Jerome (both works);
  Chrysostom on John; Cassiodorus; Guéranger p. 424. The other reports rest on the
  accepted study.
- The documents were refreshed. The component contract, the content preflight (leaf and concise
  edition) and the other checks named in the stage's result passed. The document schema check still
  exits 2, now only because `homily.tex` is not yet written.
- A disposable proof was typeset outside the source tree to count pages. It has 13: twelve of the
  study, and one more because the generated date and location page runs over onto a second sheet.
  That page was not altered, and so the themes stand on pages 4-5 and the commentary begins on
  page 6. No print edition was built, and the web page was not viewed in a browser.

### Repairs in iteration 1 of the concise study

Made in stage `derive-synthesis`, iteration 1, on 30 December 2026 by Claude Opus 5.6 in a fresh session,
after the first review of the concise study. The expansive study was not changed.

- SYN-002: five sentences that said what an author was not speaking of are gone. In their place the
  study draws each link in its own voice: Leo's use of the Gradual's verse now follows directly; Titus 2:14
  and Luke 2:21 are joined because both are heard in this Mass; the humility, obedience and blood of the
  eighth day, Jerome's sentence on waiting, and Bede's words beside the Postcommunion are each brought in
  by "we" or "us". The list of the study's own links in the appendix stands as it was. The
  rest of the concise study was read for the same habit; the sentence saying what the Collect
  "does not explain" was the one other place, and was rewritten.
- SYN-001: the circumcision and the Introit's prophecy are named where the subject was missing. The same
  reading found "that gift", without an antecedent, at Titus 2:14, and it was replaced.
- SYN-003: the second appearing is explained where Chrysostom is first cited for it, with a note.
- SYN-005: PL and PG are spelled out at first use, and the Nicene and Post-Nicene Fathers are named in full.
- SYN-004 concerns the expansive study and was left.
- Compared again with the library text: Chrysostom on Titus 5.1, Theophylact on Titus 2:14, Cyril on
  Luke (Sermon III), Bellarmine on Ps 97:1, Jerome on Titus 2:13, Bede's homily I.11 on the name, and Aquinas
  on Titus 2:14. Leo's *Sermon* 33.5 was compared with the research record only.
- Words now, without notes and markup, by the change from the figures above: themes about 1,225 (4 notes),
  commentary about 4,385 (57 notes), appendix and references about 850. Inventory and overview are unchanged.
- The documents were refreshed and nothing generated changed. The component contract, the content preflight
  (leaf, concise and research editions), the run-provenance check and the web conversion of the canonical study and of the concise study passed.
  The document schema check still exits 2, only because `homily.tex` is not yet written. A disposable proof
  typeset outside the source tree has 13 pages, placed as before. Neither its pages nor the web page was looked at.

### Repairs in iteration 2 of the concise study

Made in stage `derive-synthesis`, iteration 2, on 30 December 2026 by Claude Opus 5.6 in a fresh session,
after the second review of the concise study. The expansive study and the research evidence were not changed.

- SYN-006: in `generation-metadata.tex` the declaration for author-study iterations 1 and 2 now stands with
  the other declaration of the same model and qualifiers. None was reworded; one was added for this iteration.
- SYN-007: the Literal row of the overview names the Offertory's psalm.
- SYN-008: the appendix lists the chief links by interpretation, in sentences that name the texts joined.
- SYN-009: 37 passages of the commentary, "The throne" above all, are retold in fresh sentences. By script,
  words in runs of twelve or more identical with the expansive study went from 66 to 37 per cent, and the
  longest run from 174 words to 34. All 57 notes are unchanged, and every quotation has the same words.
- SYN-010: the opening of this record is brought up to date.
- Each changed sentence was compared once with the expansive study. The reports of Augustine and Bellarmine
  on Ps 88:15 and of Cassiodorus on Ps 97 were compared also with the research record. The library texts were
  not opened again.
- Words of the commentary now, by the same script: 4,477 (4,404 before), without notes and markup.
- `check-generation-metadata`, the component contract (scope, and content for the concise edition), the
  content preflight (leaf and concise edition), the run-provenance check, the web-edition declaration check
  and the web conversion of both studies passed; the generated documents are current. No page was typeset, so
  the page count above is that of the text before this repair, and the web page was not looked at.

## Homily

Written in stage `derive-homily`, iteration 0, on 30 December 2026 by Claude Opus 5.6 in a fresh session, from
the two accepted studies. Neither study and none of the research evidence was changed.

- Components: the spoken text and a terminal note with References, in `sections/homily/`. The entry point
  `homily.tex` is generated from `publication.toml`.
- Audience: an adult parish assembly, after the Gospel, on Friday 1 January 2027.
- Spoken words: 1,414 after the repair below (1,449 before it), counted by script. At 120 to 130 words a minute that is an estimate of 11 to 12 minutes. There
  was no timed or audible delivery; the text was read through for sense and for words that mislead the ear, and
  "rite" is avoided because it sounds like "right".
- Argument: the first interpretation (`eighth-day-cleansing`), ending where it meets the third, at the
  resurrection and the coming that Titus 2:13 looks for. The name, from the second, comes in only with Bernard's
  question about the two things done to one child.
- Decisive textual detail: Luke 2:21 puts the circumcision and the name Jesus in one sentence, the remedy for sinners
  and the name of the one who saves them. With it stand "given to us" in the Introit and "gave himself for us"
  in the Epistle. What this changes for the listener, on a day of resolutions, is where amendment starts: the
  cleansing began with what the child took on himself for us, was given in baptism, and is asked of God again at the altar. The daily
  examination comes after it.
- Texts used: Gospel, Introit, Collect, Epistle, Gradual, Secret, Postcommunion. The Alleluia, Offertory, Preface,
  *Communicantes* and Communion are not mentioned.
- Difference kept: the authors do not agree on what circumcision did under the Law. The speech gives Bede's account
  with his exception, that heaven was not yet open, and says that other saints explain it differently; the note says how
  Cyril and Aquinas do.
- Response: a short evening examination by the senses that Bede goes through. Sacramental confession is named
  as what must come before Communion for anyone conscious of grave sin.
- Beyond the study: Bernard's reason for the giving of the name on that day (*Second Sermon* 3), which
  `interpretations.md` records, and a sentence of Cyril's Sermon III on what baptism cuts away. The teaching on Communion and
  confession is cited in the note from the *Catechism of the Council of Trent* (Donovan), read in the library's optical text;
  that edition is registered in the library but has no row in `source-bindings.toml`, which this stage does not own.
- Read in the library text and compared with the speech by eye: Bede's homily I.11 (PL 94, optical text), the passages of
  Bernard's three sermons (1921), Cyril's Sermon III, and the *Catechism of the Council of Trent*. Ambrose, Aquinas and
  Theophylact, named only in the note, rest on the accepted study and `interpretations.md`.
- Every quotation was looked for by script in the appointed texts of the expansive study or in the text of the edition cited.
- The documents were refreshed. The document schema check, which now finds all three outputs, the generation-metadata
  check, the component contract, the content preflight (leaf and homily edition), the run-provenance check and the
  web-edition declaration check passed. The web conversion of the canonical study and that of the homily completed.
- A disposable proof typeset outside the source tree has four pages, the speech on the first two; they were looked at once, at small
  size. No print edition was built, and the web page was not viewed in a browser.

### Repairs in iteration 1 of the homily

Made in stage `derive-homily`, iteration 1, on 30 December 2026 by Claude Opus 5.6 in a fresh session, after the
first review of the homily. The studies and the research evidence were not changed.

- HOM-001: "the first instalment" is the 1921 translator's phrase, and it is gone with the payment built on it. The
  speech now reports Bernard's sentence from the Latin (PL 183:136). Every other report of Bernard and Cyril was compared
  with the original. Two more rested on the translation and were changed: Bernard's sick man, whose ailing part is "too
  tender" and who has a poultice only in the English, is told from the Latin, which speaks of cautery; and Cyril says that the
  circumcision Christ gives is given above all (*málista*) in baptism, and not that the two are simply the same. The two
  short quotations of Bernard's first sermon agree with the Latin.
- HOM-002: the child's age is said once. The sentences that repeated the one before are cut, at the end of the paragraphs
  on Bernard, on the cross and on Communion, and in the conclusion.
- HOM-003: the evening examination is the preacher's suggestion. Bede supplies only the order of the parts of the body. The
  comparison of the six ages with the working days of a week, which Bede does not make there, is also gone.
- HOM-004 to HOM-010, as they concern the homily: the beginning of the work of salvation stays in Bernard's mouth;
  the example is the kidneys and the leg, so that "Head" is first heard of Christ; Bernard is named four times in
  three paragraphs; the sentence on who was in the house is cut; the seventh age is that of the souls at rest; Bede's words on
  the healing of all our sicknesses lead from confession to the eighth day; the note gives *Second Sermon* 3 and *Third Sermon* 3.
- Left to their owners: HOM-011 (a binding for the *Catechism of the Council of Trent*) and HOM-012 with the study part of HOM-010.
- Read again in the library text: Bede's homily I.11 (PL 94), Bernard's three sermons in Latin (PL 183) and in English at the
  passages used, and Cyril's Sermon III in Greek (PG 72) and English. No page image was opened.
- The generated documents are current. The generation-metadata check, the component contract (scope, and content for the homily),
  the content preflight (leaf and homily edition), the run-provenance check, the document schema check and the web-edition declaration
  check passed, and the web conversion of the homily completed. No proof was typeset, and the web page was not viewed.

## Source validation

Stage `build-artifacts`, iteration 0, on 30 December 2026 by Claude Opus 5.6 in a fresh session, after the reviews had
accepted the research, the two studies and the homily. Only this record was changed.

- Schema: `tools/document-schema check --phase content --run-gates` finds one document, three outputs and no error. Its
  gates for generation metadata, proper components and content preflight pass (266 bindings; 61 References entries, all used).
- Outputs: the artifacts-phase source check for 1 January 2027 passes with the presentation, format, authority and
  orientation requirements. The entry points and the date pages are what `proper-study-v1` generates, and the provenance of
  each output matches the run.
- Review closure: every file of the guide that the homily review read is unchanged. Since the reviews of the two studies only
  `generation-metadata.tex`, `publication.toml` and this record have changed among the files they read, and since the
  research review only `main.tex`. The seals themselves are compared by the next gate.
- Source identities (`tools/document-schema identities`):

| Identity | Inputs | SHA-256 |
| --- | ---: | --- |
| content | 31 | `fd47bee8110354f15f70711e8804900a7663932d6e244601f56f95ecb908ec22` |
| evidence | 721 | `79bdc1367a60d462a2b93b2c2ffae1fd2ab61f8ea6d5398364c9aa7845b0135a` |
| render | 1,871 | `56cc03db440288e52ca3240322c10cf4d1f2f74a338d1d60e1c6ceb0920a2bc0` |
| study output | 2,579 | `67ecec8eb4e4002cedf4b82b86996ba2b412f9cc4e7a5f970d52fd2f2d096326` |
| concise output | 2,579 | `e515cbad3e738faa857dd68ea745b1e1e80cc8882e8c10b455416fc2c567ccbd` |
| homily output | 2,579 | `02b5d5dbf02007787d077517f1892728fcdf49c7eb3a8c007f986db9b1e1ddce` |

- Disposable proofs: no print edition was asked for. The three outputs were typeset with `tools/print-document` outside the
  source tree, and every page was looked at once as an image: 26 pages of the study, 14 of the concise study, 4 of the
  homily. The logs show no overfull or underfull box and no undefined reference, and all fonts are embedded. Nothing is cut off or overlaps.
- The concise study would not pass the gates of a print edition. It has 14 pages where 10 to 12 are allowed. The generated date
  table runs over from page 2 to page 3, with one row and the notes there, so that the themes stand on pages 4-5 and the
  commentary begins on page 6. The study's 26 pages are within its limits.
- Text faults seen and left to their owners: both studies quote "the first instalment of His immaculate Blood" from the 1921
  English and build on it (`sections/20-eighth-day-cleansing.tex` lines 106, 117 and 180; `sections/concise/10-commentary.tex`
  lines 242 and 249). Bernard's Latin (*Second Sermon* 3, PL 183:136) says only that the child was shedding that blood for us, and
  the note of the homily calls the phrase the translator's. The concise study cites the sentence as section 2; the
  Latin has it in section 3, and the numbering of the English was not checked.
- Not done: the strict build of the whole source library, which belongs to the next gate, and any view of the web page.

## Publication

Stage `install-publication`, iteration 0, on 30 December 2026 by Claude Opus 5.6 in a fresh session. No finding was handed to
it. It changed no sentence of the three texts, and no research record but this one. The guide is wired into the catalogue in this
checkout; it was not deployed from here.

- Reviews: the results are those in the run's own state. The hash is the start of the SHA-256 of the last result.

| Review | Iterations | Last result |
| --- | --- | --- |
| Research | 0 changes required; 1 pass | `92b3908d249b9544` |
| Expansive study | 0, 1 and 2 changes required; 3 pass | `780b22a243ae4c70` |
| Concise study | 0 and 1 changes required; 2 pass | `fdbb1e004038f668` |
| Homily | 0 changes required; 1 pass | `147ee0c8ec745195` |
| Source checks before the web page (program gate) | 0 pass | `97af5c9c6c70bfc4` |
| Web page of the expansive study | 0 pass | `983270a6775736dc` |

- Review closure: before anything was edited, the inputs of the five reviews were computed again. Each set equals the one the run
  recorded when it sent out the review that passed.
- Web page: before anything was edited, the expansive study was converted again. The result is the reviewed page byte for byte,
  SHA-256 `3be3dbbf57d6a8fcad50689b3c36ad1cbbe4bc8b346dba6649e477cd603aa86e`, as in `research/web-artifact.json`.
  `web-edition.toml` records the passed review as its inspection. This stage read the review's disposition and hash, and not its
  text; the coordinator added from the review how the page was viewed and at what widths. The web pages of the concise study and the homily have had
  no web review; only the converter's checks cover them.
- Release records: one each for the study, the concise study and the homily, made with `tools/release-bindings
  add-publication` and set to the status `alpha` under the standing authorization `perpetual-public-repository-2026`.
- Catalogue: in `library/traditional-latin-mass.md` the Claude cell of row 08, until now `Planned`, links the three web pages, and
  the page has one publication marker for this guide in Claude's name. In `es/library/traditional-latin-mass.md` the Claude
  cell of the same row stays planned (`Previsto`) and links the English study. No other cell, row or marker was changed.
- Findings that did not block are in `evaluations/blocking-findings-v1.toml`. This stage did not open that file. The text faults
  listed under "Source validation" were left as they are, because a reviewed text may not change here.
- Checks in this checkout: the publication-phase check for 1 January 2027, the document-library check, the web conversion of all three
  outputs with every fidelity check, the document schema check, the release bindings, the web-edition declaration and
  the comparison of the Spanish catalogue with the English one passed.
- The public-release check stops here, first because the browser data are not built, and then, with the data of another checkout of
  this repository, at Claude's unfinished Nativity guide (`06-nativity-of-the-lord`). It passed with those data in a private view of the
  checkout in which the five unfinished Claude guides were hidden. No other guide was changed.
- Print: no print edition was asked for, and no PDF was built or inspected in this stage.
- Not done: the publication gate itself, the browser data, `make check-sources`, and the build and checks of the whole site.
