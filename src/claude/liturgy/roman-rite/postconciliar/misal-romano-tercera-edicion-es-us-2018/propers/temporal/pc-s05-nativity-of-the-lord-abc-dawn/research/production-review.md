# Production and review record

## Author-study, iteration 0

Authored 31 December 2026 in `proper-study` v26, run `5bcaca9b4e250a0f`, seeded at
commit `8a9b90e1d5`, by `claude-opus-5-6` in a fresh Claude Code harness subagent
(dispatched reasoning effort high). The study is the *Natividad del Señor, Misa de
la aurora*, formula `PC-S05-ABC-DAWN`, under the *Misal Romano*, tercera edición
(es-US), and *Leccionario* no. 15, for 25 December 2026. It was written in Spanish
from the start for an adult in a Hispanic parish in the United States. No finding was
carried into the stage, and no research record was changed.

### What the study contains

- **Opening** (`sections/00-apertura.tex`): the Mass, its three questions, and a
  `maptable` of the thirteen appointed texts.
- **Appointed texts** (`sections/05-textos.tex`): the study-text notice; Torres Amat at
  each reading and at the source verses of the two antiphons, which adapt and do not
  quote them; Latin incipit and Spanish description for each prayer, the three
  Prefaces, the *Communicantes* and the blessing. One `proper-<key>` label for each of
  the thirteen keys. What the page read at Mass has and lacks is stated by single words.
- **Each text in its setting** (`sections/10-cada-texto.tex`).
- **Three interpretations**, with the keys of `research/interpretations.md`, each with
  its difficulty, its limit from an author and its own four senses:
  `light-for-the-just`, `word-seen-and-told`, `saviour-to-zion`. Each uses all thirteen
  texts.
- **Comparison** (`sections/50-comparacion.tex`): a table of eight rows and four
  paragraphs.
- Generated date appendix, liturgical resolution with the fifteen branches of
  `research/context.md`, scope appendix and *Referencias*.
- `publication.toml`, `proper-components.toml` (schema 2), `format.tex`,
  `generation-metadata.tex` and `web-edition.toml` (eligible, reviewed 2026-12-31).

### Word count

Counted by a script that strips the TeX commands: about 10,050 words in the opening,
the texts, the settings, the three interpretations and the comparison, block quotations
excluded; about 11,400 with them. The appendices are not counted.

### Bounds observed

- The seven advisories of the research review (RES-101 to RES-107) govern the text. The
  telling is placed at Lk 2:17 on the page and at 2:18 only from Torres Amat. The
  inheritance of Tit 3:7 is future on the page. Bellarmine is reported on Ps 96:11–12
  only and not quoted. Bede's *hodierno tempori* is not used of Christmas Day. Cyril of
  Alexandria's Zion is given in his two readings.
- Cyril of Jerusalem is paraphrased, with his word for *indirectly*; no rendering of him
  is registered.
- Two passages (Cyril of Jerusalem, *Catechesis* X.12; Ambrose, *Explanatio psalmi* I,
  33) stand beside polemic against Jews. The scope appendix says so and gives the
  Church's teaching (Catechism 597–598; *Nostra aetate* 4).
- Aquinas is given as standing against the third interpretation at Is 62:11.
- *Works of justice*, *word* and *Saviour* (in Isaiah) are not on the page read at Mass.
  Each use says which text has them.
- Nothing of the Spanish *Misal* or *Leccionario* is reproduced. A script compared the
  study with the page of readings for runs of six words and found only titles, names
  and headings.

### Source limits

The Spanish *Misal*, the printed Mexican *Leccionario* and the United States Spanish
General Instruction were not read. No source was found for the Prayer after Communion or
for the difference between the *Ordo*'s response and the page's. Bellarmine was read in
an abridged English version, Cyril of Alexandria on Luke in catena extracts.

### Owed

- The research records still need the corrections of RES-101 to RES-107.
- `research/source-bindings.toml` has no binding for the Catechism page with nos. 597–598
  (registered artifact `p122a4p2-sp-html-b8fd3cb3`), which the scope appendix cites. The
  page was read at this stage and matched its registered hash.
- The generated chronology table is printed in English, and it shows Is 9:2, 6 and Lk
  1:33 without *cf.*
- No print proof was made. A trial TeX run outside the repository gave 30 pages with
  no overfull line.

## Author-study, iteration 1

Repaired 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the first study review: five
blocking findings (STU-001 to STU-005) and eight advisories. The record of iteration 0
above is kept as it was written; where it differs from this section, this section holds.

### What changed

- **Notes on the study (STU-001).** They are out of the body and stand once in the scope
  appendix: the versions in which Bellarmine, Lapide on Luke and *Summa* III, q. 83 were
  read, the lack of any author who comments the thirteen texts together, and the fact that
  none says the Communion antiphon was chosen for its likeness to the first reading.
- **Prayers and chants (STU-002).** Each sentence with a prayer, Preface, chant or
  reading for its subject was set beside its Latin or its verse. What the words do not
  say is in the study's own voice or is gone.
- **Reports of authors (STU-003).** Each sentence that introduces or paraphrases an
  author was read again beside the registered passage, for its verb, order, addressee,
  object and hard words. Beyond the loci of the review, the order of the source was
  restored for Chrysostom on Mt 4:16, Augustine on Ps 96:6 and 96:12, Ambrose on Ps 1,
  Bernard's first Nativity sermon, Bede on what Mary had read and Cyril on Zec 9:9.
- **Words against the Jews (STU-004).** The appendix gives no number. It names Cyril of
  Jerusalem, Ambrose, Chrysostom, Jerome in four places, Cyril of Alexandria in two and
  Bernard. The statement of iteration 0 that two passages are concerned was wrong.
- **The page read at Mass (STU-005).** Nothing is said of its wording at Lk 2:18. The
  statement that the page puts the inheritance of Tit 3:7 in the future is withdrawn
  too, because `research/context.md` has no note of it. The page was not asked again.
- **Advisories.** STU-006, 007, 008, 010, 011 and 013 are done. STU-009 is met by naming
  the two further English versions in the appendix and the references. STU-012 is met
  for General Instruction no. 63, which is cited from the bound Latin of 2002; the
  binding of Catechism 597–598 is still owed.

### Word count

By a new script that strips the TeX commands and counts words of letters only: about
9,670 words without block quotations and 10,650 with them. The same script gives 9,710
and 10,690 for iteration 0, so these figures are not to be compared with the 10,050 and
11,400 above.

### Owed

- The corrections of RES-101 to RES-107 in the research records, and the binding of the
  Catechism page with nos. 597–598.
- A dated reading of the page at Lk 2:18 and Tit 3:7, if either is to be described.
- Bindings for the Latin of Lapide on Luke and of *Summa* III, q. 83, a. 2, if they are
  to be cited from the Latin.
- The generated chronology table is still in English.
- No print proof was made.

### Checks on this text

Exit 0: `document-types refresh --check`, the research-edition component check in source
mode, `check-generation-metadata`, every content preflight that the study gate names, the
four Spanish ones included, and the trial web conversion. `document-schema check` exits 2
for one reason: `publication.toml` declares `synthesis.tex`, which a later stage writes.

## Author-study, iteration 2

Repaired 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the study review that followed
iteration 1: three blocking findings (STU-101 to STU-103) and eleven advisories (STU-104 to
STU-114). The records above are kept as they were written; where they differ from this
section, this section holds.

### What changed

- **Saint Thomas on the Mass at dawn (STU-101).** The study states the three births of
  *Summa* III, q. 83, a. 2, ad 2, one for each Mass, and gives the dawn the second, which
  happens in time but is spiritual. The cause was an English version. The other reports
  that had rested on a translation were therefore compared with the original:
  - Bellarmine, *Explanatio in Psalmos*, Paris, Vivès, 1874, vol. 2, printed p. 158. The
    study had followed the abridged English, "that which constitutes him a just man". The
    Latin says of the light *sine qua non esset justus*, and of verse 12 that so great a
    benefit must never be forgotten. The paragraph follows the Latin now.
  - Lapide on Lk 2:17 and 2:19, and the Spanish translations quoted from Jerome, Bernard,
    Leo, Ambrose (*De paradiso* 29) and Augustine (*De civitate Dei* XVIII, 35): the
    reports agree with the Latin.
- **Verses that were not named (STU-102).** Augustine's verse is Is 48:22 and Ambrose's is
  Is 9:2; both are named. The same fault was looked for in every section. Verses are now
  named also for Cyril of Jerusalem and Aquinas (Is 62), Cyril of Alexandria on John,
  Bernard (Is 9:6 and Tit 3:4), Augustine (Zec 9:9) and two cells of the comparison.
- **Foreign words (STU-103).** Every Latin, Greek and Hebrew word outside the headings and
  the map was listed, and each has its Spanish sense where it stands. The Hadrianum's title
  *De nocte* is left out.
- **Advisories.** STU-104 to STU-113 are done as the review asked. The inference from
  *fulgebit* is marked as a step beyond Saint Thomas. The two interpretations that began
  with a count of Fathers begin with their answers.
- **Appendix and references.** Bellarmine, Lapide on Luke and *Summa* III, q. 83 are cited
  from the Latin that was read.

### Word count

By a script that strips the TeX commands and counts words of letters only, sections 00 to
50: 9,962 words without block quotations and 11,696 with them, against 9,677 and 11,411 for
iteration 1 by the same script. The figures of the earlier sections come from other scripts.

### Owed

- STU-114, which belongs to the research records and was left: bindings for the Latin of
  *Summa* III, q. 83, a. 2 and of Lapide on Luke, and the entry on Aquinas in
  `research/scope.md`, section 5.1, which still names two births. Bellarmine needs a
  binding to the edition of 1874 for the same reason.
- The corrections of RES-101 to RES-107 and the binding of the Catechism page with nos.
  597-598.
- A dated reading of the page read at Mass at Lk 2:18 and Tit 3:7. It was not asked again.
- The generated chronology table is still in English.
- No print proof was made.

### Checks on this text

Exit 0: `document-types refresh` and its `--check`, the research-edition component check in
source mode, `check-generation-metadata`, the seventeen content preflights that the study
gate names, the four Spanish ones and `provenance-matches-run` included, and the trial web
conversion. `document-schema check` exits 2 for one reason: `publication.toml` declares
`synthesis.tex`, which a later stage writes.

## Derive-synthesis, iteration 0

Written 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the accepted expansive study. No
finding was carried into the stage. The study's sections and the research records were not
changed.

### What the concise study contains

- `sections/sintesis/01-inventario.tex` and `02-panorama.tex`: the thirteen texts and the
  four senses.
- `sections/sintesis/04-temas.tex`: the three interpretations named, and the texts in the
  order of the Mass.
- `sections/sintesis/10-comentario.tex`: seven subjects, each with its difficulty and the
  interpretations that answer it. They are the just and the reward (Ps 96:11, Is 62:11, Tit
  3:5), faith and sight, whom the shepherds found, peace and good will, who is to tell, the
  two comings, and the daughter of Zion at Communion. A last part says once where the
  interpretations agree, where they differ and how they complete one another.
- `sections/sintesis/90-aparato.tex`: scope note, licences and *Referencias*, limited to
  what this document cites. Each digital text under CC BY or CC BY-SA that the document quotes,
  renders or reports has its name, address and licence there, taken from its record under
  `src/sources`.
- `publication.toml` declares `[document.synthesis]`; `synthesis.tex` and the page of dates
  are generated.

### Bounds observed

- Every report of an author was compared with the expansive study, name by name and at the
  same verse. The sixteen block quotations have the study's wording and labels.
- The nine advisories of the last study review (STU-201 to STU-209) were kept in view. The
  two renderings of STU-203 are not quoted; both passages are reported in other words. The
  *Directorio homilético* is not used. Cyril of Alexandria is said to meet the psalm's verse
  while he explains the prologue of John. The Prayer after Communion is not said to ask
  *again*.
- *Works of justice*, *word* and *Saviour* (in Isaiah) are not on the page read at Mass, and
  each use says so.

### Word count

By a script that strips the TeX commands and counts words of letters only, without the
labels of the quotations and the note on the Bible: themes 1,172 and commentary 3,111, in
all 4,283, block quotations included. With those labels and that note the count is 4,592.

### Trial print

A disposable print of the working text (three `pdflatex` passes) has 12 pages: texts and
senses on page 1, dates and places on page 2, themes on pages 3 and 4, commentary on pages 5
to 10, apparatus on pages 10 to 12. No line is overfull and no reference is undefined. All
twelve pages were looked at as images. The preamble carries the same setting of the date
table as the English document, and the table fits on one page.

### Owed

- The rows of the date table are in English until the shared chronology is translated; the
  note under the table says so.
- Four quotations fall at the head of a page and the sentence that introduces them at the
  foot of the page before (pages 6 to 10).
- Native printing and the web edition were not run in this stage.

## Derive-homily, iteration 0

Written 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the accepted expansive and concise
studies. No finding was carried into the stage. The two studies and the research records were
not changed.

### Argument and the detail it rests on

- **Audience:** a Hispanic adult parish assembly in the United States, addressed as
  *ustedes*, on Christmas morning.
- **What the text changes.** A listener may leave the telling of Christ to priests, or think
  that his own life disqualifies him. Lk 2:17 says on the page read at Mass that the
  shepherds *told* (*contaron*) what they had been told of the child. Bede calls the faithful
  who care for a household shepherds. The psalm gives the light to the just, and Tit 3:4-7,
  read in the same Mass, says that God made us just without our deserving it.
- **Interpretations used:** `word-seen-and-told` carries the argument; `light-for-the-just`
  answers the second objection; `saviour-to-zion` gives the daughter of Zion and Bernard's
  warning.
- **Response, said once:** before the Christmas meal someone in the house tells this Gospel in
  his own words, before the crib or at table, and all keep a moment of silence.

### Bounds observed

- No author is quoted word for word; each is reported, and the reports were read beside the
  registered passages of Ambrose (*In Lucam* II, 53-54), Augustine (*Enarratio* 96, 10. 18-19),
  Bede (*Homily* I, 6) and Bernard (*In Epiphania* 1). Jerome and Cyril of Alexandria are
  reported as the accepted study reports them.
- Augustine's limit stays: the light asks for an upright heart. Bernard's *not without penance*
  stays beside his *for very little*.
- The links that are the homily's own are listed in its terminal note.
- Prayers and antiphons are described from the Latin of 2002. The Spanish *Misal* was not
  read, and the page of readings was not asked again. The *Communicantes*, the Preface and the
  blessing are not used.
- The advice to go to confession is the homily's own, and it says so. The study has Bernard's
  penance and does not name the sacrament.

### Word count

1,389 spoken words by a script that counts words of letters only: about ten and a quarter
minutes at 135 words a minute. This is an estimate, not a timed delivery. The text was read
through sentence by sentence for sense and for the ear; no audible rehearsal took place.

### Trial print

A disposable print of the working text (three `pdflatex` passes, with a revision stamp marked
as uncommitted) has 4 pages: the homily on pages 1 and 2, the note and the references on pages 3
and 4. No line is overfull and no reference is undefined.

### Checks on this text

Exit 0: `document-types refresh` and its `--check`, the homily-edition component check in source
mode, the sixteen content preflights and `provenance-matches-run` that the homily gate names,
and `check-generation-metadata`. `document-schema check` also exits 0.

### Owed

- STU-114 and SYN-001 to SYN-009, which belong to the study and the concise study, are left for
  their owners.
- Native printing and the web edition were not run in this stage.

## Derive-homily, iteration 1

Repaired 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the first homily review: two
blocking findings (HOM-001, HOM-002) and six advisories (HOM-003 to HOM-008). The record of
iteration 0 is kept as it was written; where it differs from this section, this section
holds. The two studies and the research records were not changed.

### What changed

- **Spoken to the assembly (HOM-001).** The call to an upright heart, to faith, to penance
  and confession, and to telling the Gospel is made by the preacher to *ustedes* or with
  *nosotros*. Saints other than Mary, Joseph, Paul and Luke are named five times, against
  twelve: Bede twice, Augustine twice, Bernard once. Ambrose and Jerome are no longer named
  aloud. The terminal note says who stands behind each step that is not credited in the
  speech. Augustine's condition, an upright heart, and Bernard's penance stay.
- **The objection answered (HOM-002).** The listener who says that his life disqualifies him
  from speaking of God is answered in the same paragraph: Paul told his own past (Tit 3:3)
  when he spoke of God's mercy, and the listeners' past does not oblige them to be silent
  either. The psalm then answers the separate thought that the feast is for others.
- **Bernard (HOM-003).** The idiom *por muy poco* is gone. The sentence follows the accepted
  study: a child is contented with little, though not without penance.
- **Mary (HOM-004), the Collect (HOM-005), the antiphons (HOM-006), the hard sentences
  (HOM-007) and the abbreviations of the note (HOM-008)** are done as the review asked. The
  Collect is called the prayer said before the readings.
- **Phrases shared with the Vigil's homily.** The four that the review observed are no longer
  in the speech.
- Bede's words on what the ordained are for are no longer reported.

### Sources read again

Bede, *Homily* I, 6; Augustine, *Enarratio* 96, 10. 18-19; Ambrose, *In Lucam* II, 53-54;
Bernard, *In Epiphania* 1, in Spanish and in Latin; Jerome on Is 62:10-12: each in its
registered passage. Cyril of Alexandria is reported as the accepted study reports him. The page
of readings was not asked again.

### Word count

1,368 spoken words by the script used for iteration 0, against 1,389: about ten minutes at 135
words a minute. This is an estimate, not a timed delivery. The text was read through sentence
by sentence for sense and for the ear; no audible rehearsal took place.

### Trial print

A disposable print of the working text (three `pdflatex` passes, with a stand-in revision
stamp) has 4 pages: the homily on pages 1 and 2, the note and the references on pages 3 and 4.
No line is overfull and no reference is undefined.

### Checks on this text

Exit 0: `document-types refresh` and its `--check`, the homily-edition component check in source
mode, the sixteen content preflights and `provenance-matches-run` that the homily gate names,
and `check-generation-metadata`.

### Owed

- STU-114 and SYN-001 to SYN-009, as recorded for iteration 0.
- Native printing and the web edition were not run in this stage.

## Derive-homily, iteration 2

Repaired 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the later homily review: one
blocking finding (HOM-101) and eight advisories (HOM-102 to HOM-109). The records above are
kept as they were written; where they differ from this section, this section holds. The two
studies and the research records were not changed.

### What changed

- **One meaning by ear (HOM-101).** The answer to the listener who feels unworthy to speak of
  God is now *A san Pablo su pasado no le impidió hablar de Dios. La vida que ustedes han
  llevado hasta hoy tampoco les impide hablar de Dios.* The subject comes first and *callar* is
  gone. The note says the same. Every other sentence was read for a second sense, and those
  that had one were mended.
- **Joy (HOM-102).** The psalm supplies the upright heart and promises it joy; the Communion
  antiphon asks Zion to rejoice; the assembly goes home with joy. Augustine's advice to believe
  before seeing is given to those who see no light and feel no joy, as he gives it (*Enarratio*
  96, 19).
- **Order (HOM-103).** After confession one sentence leads back to telling. The bread and wine,
  Communion and the last prayer come in that order, and the offerings are joined to the child in
  the manger.
- **The child who does not yet speak (HOM-104).** He is the Word of God, which is Bernard's
  thought (*In Nativitate* 5, 1), credited in the note. That the shepherds speak for him is the
  homily's own.
- **HOM-105, HOM-107, HOM-108 and HOM-109** are done. In HOM-107 *lo que es divino* stands for
  *quod divinum est*.
- **HOM-106 in part.** The speech now says what a child's being contented with little has to do
  with sin: it is easy now to be reconciled, and penance is needed. Bernard's sentence that a
  child forgives easily is in the registered passage but not in the accepted study, so it is not
  reported. That God forgives in confession is said in the preacher's voice.

### Sources read again

Bernard, *In Nativitate* 5, 1 and *In Epiphania* 1, 1-4, in the registered Spanish; Augustine,
*Enarratio* 96, 10. 18-19; Ambrose, *In Lucam* II, 50-54; Bede, *Homily* I, 6; Jerome on Is
62:10-12: each in its registered passage. The Latin of Bernard was not read again. Cyril of
Alexandria is reported as the accepted study reports him. The page of readings was not asked
again and its text is not held, so no comparison of wording by script was made.

### Word count

1,380 spoken words, counting words of letters only, against 1,368 for iteration 1 by the same
count: about ten minutes at 135 words a minute. This is an estimate, not a timed delivery. The
text was read through sentence by sentence for sense and for the ear; no audible rehearsal took
place.

### Trial print

A disposable print of the working text (three `pdflatex` passes, with a stand-in revision stamp)
has 4 pages. No line is overfull and no reference is undefined.

### Checks on this text

Exit 0: `document-types refresh --check`, the homily-edition component check in source mode, the
sixteen content preflights and `provenance-matches-run` that the homily gate names, and
`check-generation-metadata`.

### Owed

- STU-114 and SYN-001 to SYN-009, as recorded for iteration 0.
- Native printing and the web edition were not run in this stage.

## Build-artifacts, iteration 0

Validated 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). No reader text, research record or declaration was
changed; this section is the only addition.

### Checks

Exit 0: `document-schema identities`; `document-schema check --phase content --run-gates`
(1 document, 3 outputs, 0 errors; the generation, component and content gates it runs all pass);
`document-types refresh --check` (current).

Identities computed from the sources: content
`2bac42dca2b59eac653bd9e6525a6e539313380ae4f3acfa0a87cb683292df40`; evidence
`2ca71905b5ff1aff17c48ec783aacb797c1351193b28ae210e813470d204574c`.

### Trial print

A disposable print of each output with `print-document build`, kept outside the repository. Every
build exits 0. No log has an overfull or underfull line, a missing character or an undefined
reference, and every font is embedded. All 47 pages were looked at as images.

| Output | Pages | PDF SHA-256 |
| --- | --- | --- |
| Expansive study | 31 | `fde2516b0e5b12dea18cb7264b954ac657bd1a249faf4d72a2338eb80a0ea928` |
| Concise study | 12 | `6202887277c83f1ae5baafd73924ef99c0a19c58d06dc492cef5f220408b826e` |
| Homily | 4 | `11d1bdc20b7439323020c692babc977150ffa1dcb92119ed2fc6a23af4d6bdd2` |

In the concise study the texts and senses are on page 1, the date table and its notes on page 2,
the themes on pages 3 and 4, and the commentary begins on page 5.

### Seen on the page, and left for the owners

- Expansive study, page 6: the running head is *Cada texto en su lugar*, though the page still
  belongs to *Los textos de la Misa*. The head is set before the section breaks to page 7
  (`sections/10-cada-texto.tex`, line 1). `\Needspace{8\baselineskip}` before that line mends it
  in a trial copy and changes no other page.
- Concise study, page 1: in the table of the four senses each text begins one line below its
  name, because the page marker opens the second cell (`sections/sintesis/02-panorama.tex`,
  lines 3 to 6). With the marker after the name in the first cell the rows align in a trial copy,
  and no other page changes.
- Expansive study, pages 10 and 24 are about a quarter full, each before a section that opens a
  new page.

### Torres Amat's additions

The sixteen block quotations and the short quotations in running prose were compared with the
additions listed in `research/renderings.toml` and in the shared scan collation of the edition.
Every listed addition that is quoted is in italic, and none stands unmarked. The homily quotes no
verse of Torres Amat. The page scans were not read again.

### Owed

- The web edition, the whole-library gates and a cold review of any issued print.

## Generate-web, iteration 0

Converted 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high). No reader text, research record or declaration was
changed. This section and the receipt `research/web-artifact.json` are the only additions.

- `edition_revision show` reported `uncommitted: false` for the study, the concise study and the
  homily. The page carries the study's stamp, 2026-12-31T10:04:06Z.
- `tpt web-edition` exits 0. Two conversions gave the same bytes, SHA-256
  `f23dcf149a1c17411216276ea4178545a3a3c63f7f70a9477f60d70006f1ab53`, which the receipt records.
- `check-web-edition` for this document exits 0: one eligible declaration.
- Outside the generated date appendix, the words, the 309 italic passages and the 19 external
  addresses of the page were compared by script with the section files, and none is missing or added.
  The running heads of the print are not in the page.
- `web-edition check --leaf` exits 1, because the publication has no release disposition yet. The
  concise study and the homily were not converted in this stage.

## Publication

31 December 2026. Install-publication, iteration 0, run `5bcaca9b4e250a0f` of
proper-study v26, by Claude Opus 5.6 in a fresh Claude Code session. No finding was
handed to it. It changed no sentence of the study, the concise study or the homily, and
no research record but this one.

**Reviews.** The dispositions are those in the run's own record. The hash is the start of
the SHA-256 that the run records for the last result.

| Review | Iterations | Last result |
| --- | --- | --- |
| Research | 0 changes required; 1 pass | `07114e0450fc267a` |
| Expansive study | 0 and 1 changes required; 2 pass | `ce28ac504044f8d5` |
| Concise study | 0 pass | `83dc7712d307843b` |
| Homily | 0 and 1 changes required; 2 pass | `c2426be1ef04b912` |
| Source checks before the web page | 0 pass | `97af5c9c6c70bfc4` |
| Web page of the expansive study | 0 pass | `06610a6c8a04c85c` |

The inputs of the five reviews were computed before the first edit of this stage and again
with the catalog, the release records and the inspection in place. Each of the five sets was
the same both times.

**Web page.** The expansive study was converted again from its committed sources before
anything was edited. The result is the reviewed page byte for byte, SHA-256
`f23dcf149a1c17411216276ea4178545a3a3c63f7f70a9477f60d70006f1ab53`, as in
`research/web-artifact.json`. `web-edition.toml` records the passed web review as the
inspection of that page, with its limits. The web pages of the concise study and the homily
have had no web review; only the converter's checks cover them.

**Release records.** The study, the concise study and the homily each have one, made with
`tools/tpt release-bindings add-publication`, with the status `alpha` under the standing
authorization `perpetual-public-repository-2026`.

**Catalog.** In `es/library/novus-ordo-liturgy.md`, in the row «La Natividad del Señor», the
line *Aurora* of the Claude cell, until now `Previsto` with a link to the English study, links
the three Spanish web pages. The catalog has one publication marker for this guide, in
Claude's name because ChatGPT is the primary provider. No other line, cell, row or marker was
changed, and the English catalog was not touched.

**Advisories.** Thirty-six stand, none of them blocking: seven on the research, nine on the
study, nine on the concise study, seven on the homily and four on the web page.
`evaluations/blocking-findings-v1.toml` has them all. They are left as they are, because this
stage may not change a reviewed text.

**Print.** No print export was asked for, and none was made.

**Checks.** With these edits in place and before this section was written, the following
exited 0 for this guide: the publication-phase check of `scripts/_proper_study.py`,
`tools/tpt web-edition check --leaf` for all three web pages, `check-web-edition`,
`document-library check`, `document-schema check --phase content`,
`document-types refresh --check`, `check-generation-metadata` on each of the three outputs
and, for the whole repository, `release-bindings status`. `tools/tpt public-alpha check`
exited 1 in this checkout, because the browser data have not been built here. With the
browser data of another checkout of this repository it exited 0. The checks of the whole
site and the deployment have not been run.
