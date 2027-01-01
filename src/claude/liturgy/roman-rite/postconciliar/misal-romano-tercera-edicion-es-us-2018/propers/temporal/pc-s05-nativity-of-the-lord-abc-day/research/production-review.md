# Production and review record

## Author-study, iteration 0

Authored 31 December 2026 in `proper-study` v26, run `cff531388314c3e3`, seeded at
commit `95a9f5f1a5`, by `claude-opus-5-6` in a fresh Claude Code harness subagent
(dispatched reasoning effort high). The study is the *Natividad del Señor, Misa del día*,
formula `PC-S05-ABC-DAY`, under the *Misal Romano*, tercera edición (es-US), and
*Leccionario* no. 16, for 25 December 2026. It was written in Spanish from the start for an
adult in a Hispanic parish in the United States. No finding was carried into the stage. No
research record was changed.

### What the study contains

- **Opening** (`sections/00-apertura.tex`): the Mass, its three questions and a `maptable`
  of the appointed texts.
- **Appointed texts** (`sections/05-textos.tex`): Torres Amat at each reading and at the
  source verse of the Entrance antiphon; Latin incipit and Spanish description for each
  prayer, the three Prefaces, the *Communicantes* and the blessing; one `proper-<key>` label
  for each of the fourteen keys; the differences of wording from the page read at Mass, by
  single words.
- **Each text in its setting** (`sections/10-cada-texto.tex`).
- **Three interpretations**, with the keys of `research/interpretations.md` and each with its
  own four senses: `word-seen`, `child-king`, `born-of-god`. A table kept outside the
  repository shows a place for each of the fourteen keys in each of the three.
- **Comparison** (`sections/50-comparacion.tex`): a table of nine rows and five paragraphs.
- Generated date appendix, liturgical resolution with the fifteen branches of
  `research/context.md`, scope appendix and *Referencias*.
- `publication.toml`, `proper-components.toml` (schema 2), `format.tex`,
  `generation-metadata.tex` and `web-edition.toml` (eligible, reviewed 2026-12-31).

### Word count

By a script that strips the TeX commands and counts words of letters only, sections 00 to 50:
11,277 words without block quotations and 13,708 with them. The texts of the Mass and their
descriptions (`05-textos.tex`) account for 1,387 and 2,381 of these; without them the exposition
has 9,890 words. The appendices are not counted.

### Bounds observed

- The four advisories of the research review govern the text. Nothing is attributed to
  Chrysostom on Jn 1:16. The Communion antiphon is described from the Latin and is not said to
  be on the page of readings. Chrysostom's image of the prisoners is told whole, and the one who
  goes out is not called the king. The italics of Is 9:6 are as the record gives them.
- Statements about tense and person at Is 52:8 and 10, Ps 97:3 and Jn 1:13 name the text they
  belong to.
- Bede is not named for the birth in time (Heb 1:5) without his later *Retractatio*.
- The passages quoted stand beside words against the Jews in Jerome, Cyril of Alexandria, Leo,
  Gregory of Nazianzus and Chrysostom. The scope appendix says so and gives Catechism 597 and
  839-840.
- Nothing of the Spanish *Misal* or *Leccionario* is reproduced. A script compared the study
  with the page of readings (fetched once, HTTP 200) for runs of six words. What it finds is
  titles, the page's own notice of the *Leccionarios*, Torres Amat where he has the same
  words, and a few short phrases of six words.

### Source limits

The Spanish *Misal* and the printed Mexican *Leccionario* were not read. Irenaeus III, 19, 2 was
read in English, and in Latin at the words of Jn 1:13 only; one sentence reports it, unquoted. No
author read explains today's Collect, Prayer over the Offerings or solemn blessing.

### Trial TeX

A disposable run outside the repository gave 35 pages, with no overfull line and no undefined
reference. It stops at the end for want of the revision stamp, which only the build supplies. It
is not a print proof; none was made. The last paragraph of the comparison stands alone on a page.

### Owed

- The research records still need the corrections of the research review: Chrysostom on Jn 1:16
  in `scope.md`; the wording about three places on the page in `interpretations.md`
  (`word-seen`, Limits) and `scope.md`; the second half of the image of the prisoners in
  `interpretations.md` and in the note of `crisostomo-hb-3-rey-sale`; the date in the note of
  `ta-is-9-6`.
- The generated chronology table and its annotations are in English.

### Checks on this text

Exit 0: `document-types refresh --check`, the research-edition component check in source mode,
`check-generation-metadata`, the seventeen content preflights that the study gate names (the four
Spanish ones and `provenance-matches-run` included) and the trial web conversion.
`document-schema check` exits 2 for one reason: it looks for `synthesis.tex`, which a later stage
writes.

## Author-study, iteration 1

Repair of 31 December 2026, in the same run, by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). It answers the eight blocking findings and the seven
advisories of the first study review. The plan of the study, its three interpretations and its
labels are unchanged. No research record was changed.

### What was repaired

- **Of which text an author speaks.** Every report of *hoy* now says whether the author speaks of
  the psalm or of its citation in the letter. Bellarmine finds three literal senses in the psalm
  and admits only the eternal birth in Heb 1:5. The table has the two apart.
- **The biblical languages.** Every statement about the Hebrew, Greek and Latin was tested against
  the registered verses. Corrected: the verb of Jn 1:11-12, which is repeated in the Spanish of
  the Mass, in Torres Amat and in the Clementine, but not in the Greek nor in the *Nova Vulgata*
  (*receperunt … acceperunt*); the names of Is 9:6, given now as the Clementine divides them; and
  the Greek of Heb 1:2.
- **The Catechism.** Its twenty-one paragraphs, Benedict XVI's homily and *Directorio homilético*
  115-117 were compared again with pages whose hash matches the record. Corrected: nos. 526 and
  1165; no. 460 is now told with its own strong words.
- **Standing.** The censure of Theodoret (553) and the date of Theophylact stand once, in the scope
  appendix. No cell of the table rests on an ecclesiastical writer.
- **Quotations.** Nine quotations broke a sentence of the study. Eight are now short quotations in
  the line, with their source and translation; the ninth stands after a finished sentence.
- **Comparison.** The false opposition of Augustine and the third Preface is gone, and the open
  question of *hoy* is named. Isaiah *will see* and the psalm *has seen* are told apart.
- **Words and voice.** The opening, single words, the solemn blessing as wishes to the faithful,
  the notes of method in the body, and the descriptions of the acclamation and the blessing, which
  are shorter.

### Word count

By a new script of the same kind as the first, which gives slightly other figures, sections 00 to 50 have
11,297 words without block quotations and 12,831 with them. The same script gives 11,199 and 12,846 for the
text of iteration 0. The first figure is larger because eight quotations moved into the prose; the
text as a whole did not grow.

### Owed

- What iteration 0 lists as owed is still owed.
- `research/scope.md`, the row *Which birth is today in Heb 1:5?*, blurs Bellarmine's distinction,
  which `research/interpretations.md` has right.
- `research/renderings.toml` has no entry for Bede, *Nullus seipsum despiciat*, nor for Leo,
  *Sermo* 26, 5. The study now gives both without quotation marks.

## Author-study, iteration 2

Repair of 31 December 2026, in the same run, by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). It answers the two blocking findings and the six
advisories of the second study review. The plan, the three interpretations, the labels and the
comparison table are unchanged. No research record was changed.

### What was repaired

- **Comparison.** Its prose now names the three points on which the authors differ, as the table
  does, and says how the interpretations complete one another. The opposition of *espectáculo*
  and *rey* is gone, as are the sentence repeated on the Catechism and the pairing of Augustine
  with Preface III. In Chrysostom's image the king is the Father, so the Son is called the heir
  who goes out, not the king.
- **The text of Jn 1:13-14.** Read again in the SBL and Byzantine Greek, the Clementine, the *Nova
  Vulgata*, Torres Amat and the page of the Mass (fetched once, HTTP 200). *Flesh* is in both verses
  in the first five; *hombre* is in both on the page, in two senses. The plural of verse 13 is
  said of these texts only. Statements about the response and *victoria* now name the
  *Leccionario*, and the lost image of the tent is said of the Vulgate and the page.
- **The Catechism on Ps 2:7.** Nos. 445 and 653 were read on vatican.va. No. 653 now stands where
  Hilary's explanation is weighed.
- **Places of the texts.** The Communion antiphon stands beside Augustine on the same verse
  (*Enarratio* 97, 3), Preface II beside the bringing-in, and the blessing beside the messenger's
  peace. The third interpretation no longer uses Prefaces I and II.
- **Single sentences.** Christ was king as God from always; only God has divine life of himself;
  the price that Augustine calls great is named by the study; the prayer after Communion asks the
  Father, and not the Son, for immortality. Two observations told more than once have one home.

### Word count

By a script of the same kind as the earlier ones, sections 00 to 50 have 11,319 words without block
quotations and 13,509 with them. The same script gives 11,314 and 13,504 for the text of iteration 1.

### Owed

- What iterations 0 and 1 list as owed is still owed.

### Checks on this text

Exit 0: `document-types refresh --check`, the research-edition component check in source mode,
`check-generation-metadata`, the seventeen content preflights that the study gate names, the trial web
conversion and `git diff --check`. `document-schema check` exits 2 for the one reason that iteration 0 gives:
`synthesis.tex` is not written yet.

## Derive-synthesis, iteration 0

Written 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), from the accepted expansive study. The study's
sections and the research records were not changed.

### What the concise study contains

- `sections/sintesis/01-inventario.tex` and `02-panorama.tex`: the texts of the Mass, with both
  forms of the Gospel, and the four senses.
- `sections/sintesis/04-temas.tex`: the three questions and the three interpretations, then the
  texts in the order of the Mass. It says which verses are heard in the short form of the Gospel.
- `sections/sintesis/10-comentario.tex`: the nations; the *hoy* of Psalm 2 and of Hebrews; why the
  Word became man; the glory that the disciples saw; birth from God; what is asked and awaited. A
  last part says once what the interpretations share, where the authors differ, how the
  interpretations complete one another, and the one verse that each loses with the short form.
- `sections/sintesis/90-aparato.tex`: scope, licences and *Referencias*, limited to what this
  document cites.
- `publication.toml` declares `[document.synthesis]`; `synthesis.tex` and the page of dates are
  generated.

### Bounds observed

- The fourteen block quotations have the study's wording and labels. The author reports were
  compared with the study, and most of them also with the registered passages.
- The five advisories of the last study review (STU-301 to STU-305) are not carried over.
- Bellarmine has three literal senses in the psalm and only the eternal birth in Hebrews; both
  halves are told. Hilary, Ambrose and Augustine are reported on the psalm, Chrysostom on the letter.
- Jn 1:15, 1:16 and 1:18 are used only with the words that they belong to the long form.
- By script, no run of more than six words agrees with the page read at Mass. The Spanish *Misal*
  is not held, so nothing could be compared with it; the prayers are described from the Latin.
- Theodoret, Theophylact, Rupert and Honorius are not used. Cassiodorus is, with his standing.

### Word count

By a script that strips the TeX commands and counts words of letters only: themes 1,334 (the note
on the Bible included) and commentary 3,136 without block quotations, in all 4,470. With the block
quotations, without their labels, 4,791.

### Trial print: page 2 does not fit

A disposable print of this text has **13 pages**, one too many. No line is overfull and the last log
says "undefined" nowhere. The generated table of dates fills page 2, and the three lines of its
Spanish note fall alone on page 3. Themes therefore stand on pages 4 and 5, and the commentary begins
on page 6. The contract asks for pages 3, 4 and 5.

Nothing in this leaf may repair it. The page is generated, the stage forbids a change of fonts or
margins, and the component check refuses a type override in the synthesis and also a `preamble` key,
which the English counterpart does not have. Both were tried and taken out. The repair belongs to the
shared `src/common/chronology-passage-table.tex` or to the generator's Spanish note. In a scratch copy
of the shared file, a line pitch of 10.8pt instead of 11.5pt at the same type size gives 12 pages, with
every marker on its page. All twelve pages of that print were looked at as images.

### Owed

- The shared repair of page 2, before any native print.
- The rows of the date table are in English until the shared chronology is translated.
- Native printing and the web edition were not run in this stage.

### Checks on this text

Exit 0: `document-types refresh --check`, the synthesis-edition component check in source mode,
`check-generation-metadata`, the seventeen content preflights that the synthesis gate names
(`provenance-matches-run` included) and `git diff --check` with the new files added by intent.
`document-schema check` exits 2 for one reason: `homily.tex`, which the next stage writes, does not
exist yet.

## Derive-synthesis, iteration 1

Repair of 31 December 2026, in the same run, by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). It answers the two blocking findings (SYN-01, SYN-02)
and the seven advisories of the first synthesis review. The expansive study's sections and the
research records were not changed. Every quotation and author report was set beside its place in the
study and beside the registered passage before anything was written.

### What was repaired

- **First sense of the psalms (SYN-01).** The section on the *hoy* now says that Psalm 2 was spoken
  first of Israel's king, with Benedict XVI's homily of 24 December 2010 and *Catechism* 441-445, as
  the study does. Both were read again on vatican.va; the bytes match the registered hashes.
  Bellarmine now *judges* his three senses literal. Psalm 97 (98) has its own first sense in the themes.
- **The day that is celebrated (SYN-02).** The acclamation, Preface III and *natus hodie* are said not
  to settle the *hoy* of Hebrews. Leo's sermon 26, 1 is tied to the question with what eyes.
- **Connections (SYN-03).** Chrysostom's king and poor man follow his own sentence on Jn 1:14, and
  Leo's greatest gift stands with what the children receive. The paragraph on the kingdom is rewritten.
  Each answer is now placed in the first, second or third interpretation.
- **Words (SYN-04 to SYN-09).** Cassiodorus, *e Hilario*, the sentence on the study's own procedure,
  the blessing, verses 16 and 18, Preface II, and a note on Is 9:5 and 9:6.
- **Quotations and their cause.** Four no longer open on a word that answers something cut: Leo 36,
  Chrysostom on Jn 1:14, Bernard, and Augustine's sermon 293, whose first half is now told. Augustine on
  Ps 97:3 is tied to the name *Israel*, which he explains there. The verse that Ambrose answers with
  (Heb 13:8) and Cyril's place (on Jn 7:39) are said to be other texts than those of the Mass.
- **Taken out because told twice.** Among others, the sentence that summed up the nations, the gloss on
  the colect's two halves, the Son's seat at the right hand and the gloss after Leo on the cross.

The appendix has no list of relations made by the authors. It says that links without an author's
name are this study's own, and that holds of the body. Every *Catechism* number used is in the references.

### Word count

By a script of the same kind as that of iteration 0: themes 1,330 and commentary 3,168 without block
quotations, in all 4,498; with them, 4,828. The same script gives 4,470 and 4,805 for iteration 0.

### Trial print

A disposable print has **13 pages**, as before, for the reason that iteration 0 gives: the
generated table of dates runs over page 2. No line is overfull and the last log says "undefined"
nowhere. `tools/print-document` refuses the leaf until `homily.tex` exists, so the print was made with
`pdflatex` from `synthesis.tex`, with a stamp that says the sources are uncommitted.

### Owed

- What iteration 0 lists as owed is still owed.

### Checks on this text

Exit 0: the nineteen checks of the synthesis gate (`document-types refresh --check`, the
synthesis-edition component check in source mode and the seventeen content preflights),
`check-generation-metadata`, and `git diff --check`.

## Derive-synthesis, iteration 2

Repair of 31 December 2026, in the same run, by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). It answers the two blocking findings (SYN-10, SYN-11)
and the four advisories of the second synthesis review. The expansive study's sections and the
research records were not changed. The reports that were reworded were compared with the study and
with the registered passages of Cassiodorus, Ambrose, Hilary, Chrysostom (*In Hebraeos* 2-3), Leo
(26, 1; 29, 3; 36, 1; 59, 4), Bernard, Bede, Jerome, Irenaeus, Augustine (*Sermo* 293) and Aquinas
(Ps 2; Heb 1).

### What was repaired

- **No talk about the plan (SYN-10).** The five places are rewritten, and so is the sentence that
  counted three reasons, one in each interpretation: it now says what each answers. The closing part
  no longer lists the verse that each interpretation loses. The answers on the nations, on why he
  became man and on the glory keep their interpretation's name.
- **Words that point back (SYN-11).** Hilary's sentence names the psalm. The five files were then read
  once for such words alone, each with the noun heard and the noun meant; about forty were mended,
  nearly all in the commentary.
- **The two halves of Ps 2:7 (SYN-12).** They stand together. The letter's next citation comes before
  them, as in Chrysostom, because his «también el «hoy»» looks back to it.
- **Places (SYN-13).** Jn 1:15 stands with the two births. The shoulder is tied to the eyes and to
  faith in the study's own voice.
- **Single sentences (SYN-14, SYN-15).** The two thousand years are counted from Jesus' ministry, as in
  the study, and not from his birth. The link of reign and petition is the one of the study's moral
  sense. The appendix tells the works against heresies and *Sermo* 293 apart from the commentaries.

### Word count

By a script of the same kind as the earlier ones: themes 1,325 and commentary 3,166 without block
quotations, in all 4,491; with them, 4,807. The same script gives 4,492 and 4,808 for iteration 1.

### Trial print

A disposable print made with `pdflatex`, as in iteration 1, has **13 pages**, for the reason that
iteration 0 gives. No line is overfull and the last log says "undefined" nowhere.

### Owed

- What iteration 0 lists as owed is still owed.

### Checks on this text

Exit 0: the nineteen checks of the synthesis gate, `check-generation-metadata` and `git diff --check`.

## Derive-homily, iteration 0

Written 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), from the accepted expansive and concise studies. No
finding was carried into the stage. The two studies and the research records were not changed.

### Argument and the detail it rests on

- **Audience:** a Hispanic adult parish assembly in the United States, addressed as *ustedes*, on
  Christmas Day.
- **Question.** How can a person who was already born be born of God (Jn 1:12-13)?
- **What the text changes.** A listener may think that to be a child of God is for good people, or
  that his origin or his past shuts him out. John says that believers are born of God, and in the
  next sentence that the Word became man. Bede says why the second stands there: so that no one may
  doubt the first. Augustine adds that the only Son did not wish to remain alone, and the second
  reading calls that Son heir of all.
- **Interpretations used:** `born-of-god` carries the argument. `word-seen` gives the psalm and
  faith; `child-king` gives the heir and the cleansing of sins (Heb 1:2-3).
- **Response, said once:** after Mass, speak to a person one does not know, ask with whom that
  person will spend the day, and share the meal or some time with anyone who would be alone. It
  grows out of Augustine's sentence. The practices of the homilies for the Night and the Dawn are
  others.

### Bounds observed

- Every verse used is in both forms of the Gospel.
- Jn 1:11 is followed at once by the Jews who received Jesus, and the question is put to the assembly.
- Three Fathers are named: Bede, Augustine, Leo. One sentence of Augustine is quoted, in the study's
  own rendering. Bede, *Homily* I, 7 (on Jn 1:12 and 1:13-14), Augustine, *In Ioannem* 2, 12-15,
  Leo, *Sermo* 26, 4 and Chrysostom, *In Ioannem* 10, 2 were read again in their registered
  passages. The other authors of the note are reported as the accepted study reports them.
- The Collect and the Prayer after Communion are described from the Latin. The Collect asks for our
  share in the Son's divinity and recalls his in our humanity; the last prayer asks for immortality
  and does not promise it. The sentences about prayers and chants that a separate check of the studies
  found inexact are not carried over. The Preface, the antiphons, the acclamation, the Prayer over the Offerings, the
  *Communicantes* and the blessing are not spoken of.
- The page of readings was fetched once (HTTP 200). By script, no run of six words agrees with it.
- The links and counsels that are the homily's own are listed in its terminal note. The study does not name
  confession; the call to it is the homily's own.

### Word count

1,323 spoken words by a script that counts words of letters only: about ten minutes at 130 to 140
words a minute. This is an estimate, not a timed delivery. The text was read through sentence by
sentence for sense and for a second meaning; no audible rehearsal took place.

### Trial print

A disposable print has 4 pages: the homily on pages 1 and 2, the note and the references on pages 3 and
4. No line is overfull and the log says "undefined" nowhere.

### Checks on this text

Exit 0: the nineteen checks of the homily gate (`document-types refresh --check`, the
homily-edition component check in source mode, the sixteen content preflights and
`provenance-matches-run`), `check-generation-metadata`, `document-schema check`, and
`git diff --check` with the new files added by intent.

### Owed

- What the earlier sections list as owed is still owed.
- Native printing and the web edition were not run in this stage.

## Derive-homily, iteration 1

Repair of 31 December 2026, in the same run, by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). It answers the two blocking findings (HOM-01, HOM-02),
the seven advisories and the observation of the first homily review. The studies and the other
research records were not changed.

### Argument and the detail it rests on

- **What the homily teaches, in one sentence:** the only Son of God was born of Mary so that we,
  already born of our parents, might be born of God in baptism and be his brothers and heirs.
- **Question.** How can a person who was already born be born of God (Jn 1:12-13)?
- **Answer, in the speech's own words.** In baptism God gives us his Holy Spirit and a share in his
  own life; so a person already born of his parents is born of God.
- **What the text changes.** The listener thinks that a person is born once, and that to be born of God
  is a manner of speaking or beyond belief. John says that believers are born of God, and in the next
  sentence that the Word became man. Bede says why the second follows the first: so that no one may
  doubt the first. Iteration 0 gave here another question, whether anyone is shut out. In this
  version that is a consequence, drawn from Jn 1:13 and Heb 1:3 after the answer.
- **Interpretations used:** as in iteration 0.
- **Response, said once:** as in iteration 0. It now grows from Jn 1:12: whoever receives Jesus
  receives his brothers.

### What was repaired

- **The order of the whole (HOM-01).** Only the Bede paragraph stands between the question and its
  answer, and it ends on «nacer de Dios». The answer names baptism and the Holy Spirit. Adoption comes
  after it and says why adoption by God is birth: he gives his own life. The Collect stands there. The
  cleansing of sins, the inheritance, faith, the ruins, the Our Father and Communion follow as what
  this birth gives.
- **Augustine's sentence (HOM-02)** is quoted once, with its sense (not the only heir) and with the plain
  statement that the Son lacked nothing. The refrain and the play on the word are gone.
- **Turns aside (HOM-03).** The lonely are met only in the closing request; those returning have one
  sentence; those who do not receive Communion are joined to those who do; the unbaptised have two short
  sentences at the answer. The passages on Jn 1:13, on sins and on the ruins stay.
- **Single sentences (HOM-04 to HOM-07).** The question is the preacher's. «Tomar parte» and «querer por»
  are gone. The priest is in the third person. The inheritance is Jesus himself, our salvation and light
  (Augustine, *In Ioannem* 2, 13).
- **The note (HOM-08).** It lists each link made aloud with its author and place, or as the homily's own.
  Two links that iteration 0 called its own belong to Fathers: «los suyos» as all whom he made
  (Augustine, 2, 12), and the birth of Jn 1:13 as baptism (Chrysostom, *In Ioannem* 10, 3).
- **Neighbouring homilies (HOM-09).** The objection is in indirect speech. The call to confession rests
  on Heb 1:3 and on the one baptism. The request does not end by turning to the listener in need.

### Bounds observed

- Every verse used is in both forms of the Gospel, and Jn 1:11 is followed at once by the Jews who
  received Jesus.
- Read again in the registered texts: Augustine, *In Ioannem* 2, 12-15; Bede, *Homily* I, 7, on Jn 1:12
  and 1:13-14; Leo, *Sermones* 22, 5 and 26, 2. 4; Chrysostom, *In Ioannem* 10 and the passage of *In
  Hebraeos* 2 on Jn 1:1. 3. The other authors of the note are reported as the accepted study reports
  them.
- Catechism 526, 654, 1265 and 1272 were read on vatican.va; the three pages have the registered
  hashes. No. 1272 (baptism is not repeated) stands on a registered page and is not among the loci
  of its binding.
- The Collect and the Prayer after Communion are described from the Latin. None of the fourteen inexact
  sentences of the separate check is used.
- The page of readings was fetched once (HTTP 200). By script, no run of six words agrees with it.

### Word count

1,457 spoken words by a script that counts words of letters only (1,323 in iteration 0): between ten and
eleven minutes at 130 to 140 words a minute. This is an estimate, not a timed delivery. The text was read
through for sense and for a second meaning; no audible rehearsal took place.

### Trial print

A disposable print has 4 pages, divided as in iteration 0. No line is overfull and the log says
"undefined" nowhere.

### Checks on this text

Exit 0: the nineteen checks of the homily gate, `check-generation-metadata`, `document-schema check` for
this guide, and `git diff --check`.

### Owed

- What the earlier sections list as owed is still owed.
- Native printing and the web edition were not run in this stage.

## Derive-homily, iteration 2

Repair of 31 December 2026, in the same run, by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). It answers the two blocking findings (HOM-10, HOM-11)
and the three advisories (HOM-12 to HOM-14) of the second homily review. HOM-15 was accepted there.
The studies and the other research records were not changed.

### Argument and the detail it rests on

- **Question, answer and interpretations used:** as in iteration 1.
- **Why to be born of God is to be baptised.** Jesus tells Nicodemus, who asks how an old man can be
  born, that one must be born of water and the Spirit (Jn 3:3-5). In baptism we receive the water, and
  God gives his Spirit and a share in his own life.
- **Who is born of God.** John says: those who believe. A small child is baptised in the faith of the
  Church, which his parents and godparents profess; that faith begins there and has to grow. The
  assembly professes it in the Creed of this Mass.
- **Response, said once:** as before. Its reason is now spoken: those born of God have the same Father.

### What was repaired

- **HOM-10.** A paragraph on Nicodemus gives the reason, told and not quoted, and says that John tells it
  further on. The next paragraph joins faith and the baptism of a small child. The sentence on
  believers that opened the psalm paragraph is gone.
- **HOM-11.** The Son is heir of all things, which belong to him (Heb 1:2). We are his inheritance and he
  is ours (Augustine, *In Ioannem* 2, 13). The speech, the note and the accepted study agree.
- **HOM-12.** The Bede paragraph names the two sentences of the Gospel by what they say.
- **HOM-13.** The sentence to those who return is gone. The person who will eat alone is now one of the
  brothers of the closing request and is not addressed as a group. The sentence on a hard childhood is
  shorter.
- **HOM-14.** The time, the report of Augustine's comparison and the word «enlaces» are corrected in the
  note. Its entry on the inheritance is joined to the report of Augustine, and two places of Leo are
  left out.
- **Other steps stated without a reason.** Two were found. That sonship is a gift now rests on John's
  word that Jesus gave it (Jn 1:12). That to receive Jesus is to receive his brothers now rests on the one
  Father.

### Bounds observed

- The verses of this Mass that are used are in both forms of the Gospel. Jn 3:3-5 is told openly as
  from another place.
- Read for this repair: Jn 3:1-8 in the Clementine Vulgate; Bede, *Homily* I, 7, on Jn 1:13 to the end of
  the paragraph, on the image of leaf n27 (PL 94, col. 43), whose hash matches the record; Augustine, *In
  Ioannem* 2, 12-15, and Leo, *Sermones* 24, 2 and 26, 2, in the registered passages; Catechism 526,
  1253, 1254, 1265 and 1272 on vatican.va, two pages with the registered hashes. Nos. 1253, 1254 and
  1272 are not among the loci of the binding of their page.
- The registered passage of Bede begins one sentence after his words on Jn 3:5.
- The page of readings was fetched once (HTTP 200). By script, no run of six words agrees with it.

### Word count

1,547 spoken words by a script that counts words of letters only (1,457 in iteration 1, 1,323 in
iteration 0): between eleven and twelve minutes at 130 to 140 words a minute. This is an estimate, not a
timed delivery. The text was read through for sense and for a second meaning; no audible rehearsal took
place.

### Trial print

A disposable print has 4 pages. No line is overfull and the log says "undefined" nowhere.

### Checks on this text

Exit 0 on the final speech, note and generation record: the nineteen checks of the homily gate,
`check-generation-metadata` and `document-schema check` for this guide. `git diff --check` first found a
blank line at the end of this record; it was removed.

### Owed

- What the earlier sections list as owed is still owed.
- Native printing and the web edition were not run in this stage.

## Author-study, iteration 3

Correction of 31 December 2026, in the same run, by `claude-opus-5-6` in a Claude Code harness
subagent (dispatched reasoning effort high). The accepted study was opened again because two checks made
outside the workflow, one of both studies and one of what they say of the prayers and chants, had found
sentences that did not agree with their sources. The work was done in two parts by one session: first both
studies were corrected (commit `f14b93f92f`); then a second reading of the changed sentences was answered in
the expansive study only. The packet's one finding, STALE-STUDY-REVIEW, asks for a new review of the changed
study. The plan, the three interpretations, their labels and the words of every quotation are unchanged. The homily and
the other research records were not changed.

### What was repaired

- **Prayers and chants.** The Collect, the Prayer over the Offerings, the three Prefaces, the
  *Communicantes*, the Entrance antiphon, the music of the psalm and the prayer after Communion are
  described as the Latin has them: what is asked is not told as granted, *placatio* is not satisfaction, and
  Preface III is not said to tell why God let himself be seen.
- **Reports of authors.** Corrected at the source: Jerome on the exile and the ruins; Cyril's citation of
  Heb 1:1-2, which stands at Is 52:6; Bede on the glory (with the Resurrection and the Ascension), his
  counsel, and his *Retractatio*; Augustine on adoption, on the sins that hindered it and on eternal life as
  wage and grace; Aquinas on the heir and on Is 9; Chrysostom on the two halves of Ps 2:7; Theodoret.
  «The harder thing has happened» was Leo's thought and is no longer given to Augustine.
- **Questions that had been passed over.** Who *los suyos* are (Augustine, *In Ioannem* 2, 12); how the Son
  *became* higher than the angels (Chrysostom, *In Hebraeos* 1, on Heb 1:4); how the only Son is also the
  *Primogénito* (Aquinas, *Super Hebraeos* 1, lect. 3, with Rom 8:29); that not all believe yet (Jerome on
  Is 52:9-10, with Mt 24:14); how the clean of heart will see God whom no one has seen (Mt 5:8, with Augustine,
  *In Ioannem* 3, 18. 20).
- **Comparison.** It says first what the three interpretations share and that none denies another, then what
  each asks and answers, then where the authors differ. The closed count of three differences is gone; the
  rule on the shoulder is among them, in the prose and in the table.
- **Words that point back.** The second reading had eight places in the expansive study where a noun, a
  link or an order was missing, and one cell of the table that was inexact. All nine are mended.
- **Torres Amat.** Heb 1:1-2 and 1:3, which stop before the sentence ends, now carry the omission mark.
- **The concise study,** in the first part of the work, received the same corrections where it says the same,
  with cuts beside them. The second reading's remarks on it are left to its own stage.

### Word count

By a new script of the same kind as the earlier ones, sections 00 to 50 have 11,749 words without block
quotations and 13,283 with them. The same script gives 11,269 and 12,803 for the text of iteration 2. For the
themes and commentary of the concise study it gives 4,495 and 4,811, and 4,507 and 4,823 before.

### Owed

- What the earlier sections list as owed is still owed, except the advisories settled here.
- `research/interpretations.md`: the gloss «the greater wonder has happened, so believe the lesser» belongs to
  Leo (*Sermo* 24, 2) and not to Augustine and Bede; Jerome names the captivity and the burnt city, not the
  return; Cyril's Heb 1:1-2 stands at Is 52:6, not 52:7; Bede's glory lacks the Resurrection and Ascension. The
  five questions listed above are not recorded there.
- `propers/verified.md`, the row on Isaiah and Hebrews with the Prologue: the same place of Cyril.

### Trial print

A disposable print of the expansive study made with `pdflatex` has 35 pages. No line is overfull and the last
log says "undefined" nowhere. It is not a print proof.

### Checks on this text

Exit 0: the twenty checks of the study gate (`document-types refresh --check`, the research-edition component
check in source mode, the seventeen content preflights and the trial web conversion),
`check-generation-metadata`, `document-schema check` for this guide and `git diff --check`.

## Research stage, iteration 0, of `proper-study` v27 run `b354b6f6c72a0887`, 1 January 2027

`claude-opus-5-6`, dispatched reasoning effort high, in a Claude Code harness subagent.

**Written.** `research/source-pack.toml`, new: 89 passages, of which 77 have their words and a Spanish
text, and 12 are withheld for rights. The originals were cut by script from the registered texts, and
each passage was read in its setting. `research/context.md`, `scope.md` and `interpretations.md` were
written anew, within the limits of the research guidance, from the same evidence.
`research/renderings.toml` keeps its 23 Torres Amat entries and has one entry for each passage of
the pack that may be printed, under the pack's key. So the keys of the author entries have changed:
64 old keys are gone, and the earlier run's prose still names 29 of them until author-study replaces it. `research/review-dependencies.toml` was cut to what settled something.

**Corrected.** `propers/verified.md` and the records now place Cyril's quotation of Heb 1:1-2 at Is 52:6.
The other errors that the last entry above lists as owed are mended in the new records. The manifest's
date and run were brought up to date. The chronology was generated again: only the hashes of the files it
reads changed. Its rows were read against their verses and none was found wrong.

**Word counts** (`wc -w`): context 823, limit 1,000; scope 2,361, limit 2,500; interpretations 2,315,
limit 2,500.

**Limits.** The texts were not collated again with the page scans, and the passage index was not searched
again; both rest on run `cff531388314c3e3`. The bishops' Spanish page was not fetched again. The
chronology table is in English and joins two Spanish names with *and*, which is the generator's doing.
The prose of the three documents is still that of the earlier run.

## Source-registration stage, iteration 0, of `proper-study` v27 run `b354b6f6c72a0887`, 1 January 2027

`claude-opus-5-6`, dispatched reasoning effort high, in a Claude Code harness subagent.

**Nothing new to register.** Every source of the pack and of `research/renderings.toml` was registered
and bound already. The eleven restricted files that the research stage fetched again were hashed and
agree with their records, and the numbers of the Catechism, the *Directorio* and the audience of
John Paul II that the pack reports were found in them.

**Checked.** By script, each of the 77 passages with their words stands inside the bounds of the passage
it names, and the five published Spanish versions set beside a Latin original stand in theirs. The
section numbers of Augustine, and those of Chrysostom's homily 12, were compared with numbered
editions held here.

**Changed.** In `source-bindings.toml` the roles now follow the pack: an author whose passage is in it is
`direct-witness`, an author read and not in it is `reception`. References to sections that the new
`scope.md` no longer has were removed; Cyril's section on Is 52:6-7 is described by its two verses; the
homily of Benedict XVI has its paragraphs as loci; and the collation row for Is 9:6 is bound, the 233rd
binding. `source-dispositions.toml` has the new digests and a row for that binding. In the pack, the two
pieces of `cirilo-jn-1-12` stood in the reverse of their order in Cyril; they and their Spanish were put
in his order.

**Limits.** No page image was read. The bindings of works read and not used were kept as the earlier run
left them, apart from those references. The records of Sabbatismus's Leo, Hilary and Jerome state the
licence and no `rights_jurisdiction`; adding it would change fingerprints that other guides pin. The shared link of
Cyril's section 5.1.5 names Is 52:7 only, though the section begins with v. 6.

## Research stage, iteration 1, of `proper-study` v27 run `b354b6f6c72a0887`, 1 January 2027

`claude-opus-5-6`, dispatched reasoning effort high, in a Claude Code harness subagent. This iteration
answers the first research review. The three interpretations, their keys and the 89 passages stay.

**The four blocking findings**

- RES-001. At Is 52:8 the eyes are those of Zion, the Church, in Cyril; the watchmen are left to
  Jerome. The pack has the words «your eyes» and the reason, the Word made flesh.
- RES-002. Bellarmine's three literal senses are given to the psalm, and his words on Hebrews are
  added: only the eternal birth can be meant there. This is now the first difficulty of `child-king`.
  The answer comes from Chrysostom's own text on Heb 1:4-5, of which two more pieces were copied; that
  it meets Bellarmine is marked as the study's judgement.
- RES-003. Aquinas's darkness at Is 9 is the perplexity of Judah under the third attack. The Latin
  that says so was added.
- RES-004. `scope.md` sets the Mass of Rupert and Honorius, the Missal before the reform and today's
  Mass side by side. The limits of both authors and finding 7 of `propers/verified.md` agree with it.

**Advisories.** RES-005 to RES-012 were followed. Athanasius is dropped as a lead, because no original
was read.

**Read for this.** Each changed entry was compared with the registered text it names. Cyril at Is 52:8
was read on an image of the printed page that the review stage had fetched. The older Mass was read in
the collated 1962 text of the repository, not on a page image.

**Word counts** (`wc -w`): context 823, limit 1,000; scope 2,499, limit 2,500; interpretations 2,498,
limit 2,500. To make room, `scope.md` lost a summary of the chronology rows and some bookkeeping.

**Limits.** Nothing was fetched and nothing needs registering. What iteration 0 lists as not done again
is still not done. The prose of the three documents is still that of the earlier run.

## Author-study stage, iteration 0, of `proper-study` v27 run `b354b6f6c72a0887`, 1 January 2027

`claude-opus-5-6`, dispatched reasoning effort high, in a Claude Code harness subagent.

**Written.** The prose of the expansive study is new, from the reviewed `research/interpretations.md`
and the source pack: the opening with its three questions, the texts one by one, the three
interpretations (`word-seen`, `child-king`, `born-of-god`) and a comparison in prose. It replaces the
earlier run's study.

**Revised.** The descriptions of the prayers and antiphons among the appointed texts no longer follow
the orations closely enough to pass for translations; the Torres Amat quotations are as they were. The
scope appendix and the references name only what this study uses, and the appendix adds a note on
Israel and the Church (Catechism 597, 839-840). `proper-components.toml` declares the
`argued-elements-v1` contract, and each interpretation lists only the elements it argues from. The
appendix on the celebration and its options is the earlier run's, unchanged.

**Bellarmine.** His objection at Heb 1:5 is set out in full. That Chrysostom's division of the verse
meets it is marked in the text as the judgement of this study.

**Checked.** The worksheet of marked sentences was read through against the passages. Five sentences
were changed because they put the study's own inference, or more than the author says, under a source
mark; «la explicación judía» of Hezekiah became «una explicación judía».

**Length.** 9,293 words of exposition, by the preflight's count (plan: 6,000 to 10,000).

**Limits.** Nothing was fetched and no page image was read. The concise study and the homily are still
the earlier run's: they belong to later stages, and they name keys of `research/renderings.toml` that
no longer exist.
