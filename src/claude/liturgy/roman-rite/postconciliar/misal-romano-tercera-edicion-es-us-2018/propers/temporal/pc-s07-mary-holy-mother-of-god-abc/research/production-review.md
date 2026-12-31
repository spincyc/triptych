# Production record — `PC-S07-ABC` (es-US, Claude edition)

## Author-study, proper-study v26, run `71cd26158a656fc3`, iteration 0

Written by the author-study stage on 30 December 2026 (Claude Opus 5.6) from
the reviewed research records (`research/scope.md`,
`research/interpretations.md`, `research/renderings.toml`,
`propers/verified.md`, `research/context.md`; research review iteration 2:
PASS, three advisories). The study was written in Spanish from those records
and is not a translation. No research record was changed.

The English guide to this Mass: its `sections/`, `synthesis.tex`,
`homily.tex`, generated pages, evaluations, production record and web record
were not opened. Three of its files were, on 31 December 2026 (UTC), before any
section was written: `publication.toml` and `proper-components.toml` at
00:17:31, the latter again at 00:21:04, for the architecture they declare; and
`format.tex` at 00:17:38, which holds one running-head macro. A directory
listing at 00:17:31 showed its file names. This was checked against the
session's own transcript. Form was taken from the published Spanish guides to
the first two Sundays of Advent, Year B.

### Actual scope

- `publication.toml`: `[document] type = "proper-study-v1"` with the Spanish
  `[document.main]` fields. The concise and homily editions are left to the
  stages that write them.
- `proper-components.toml`: schema 2, `orientation-v4`, rights-limited
  appointed-text mode, fourteen element keys, the planned concise and homily
  components, and three lanes (`made-of-a-woman`,
  `his-name-was-called-jesus`, `mary-kept-all-these-words`). Each lane lists
  the authors its section develops. Lapide, Denis the Carthusian, Sedulius and
  Benedict XVI are cited in the study and counted in no lane; Bellarmine is
  cited only in the treatment of the psalm.
- Sections: opening and fourteen-row map (`sections/00-apertura.tex`); the
  appointed texts with their fourteen `proper-<key>` anchors
  (`05-textos.tex`); each text in its place (`10-cada-texto.tex`); three
  interpretations, each with its own four senses (`20-hecho-de-mujer.tex`,
  `30-el-nombre-de-jesus.tex`, `40-maria-guardaba.tex`); the comparison
  (`50-comparacion.tex`); the liturgical resolution with its fifteen branches
  (`85-resolucion-liturgica.tex`); the scope appendix and the Referencias
  (`90-aparato.tex`).
- `main.tex` and `generated/scriptural-date-location.tex` were written by
  `tools/tpt document-types refresh`, not by hand.
- `generation-metadata.tex` and `web-edition.toml` were created. The latter
  declares eligibility and records no inspection, because none was made.

### Substantive word count

Counted with markup, URLs and labels removed. The opening, the treatment of
each text, the three interpretations and the comparison have about 7,550 words
of the study's own Spanish prose, and about 10,500 with their quotations. The
section of appointed texts adds about 860 words of notes and descriptions, and
the two written appendices about 2,280. No print proof was made, so no page
count is recorded.

### The three research advisories

- Galatians 4:5: Augustine's meaning is given as «recuperar» and «volver a
  recibir», with his own remark on *recipiamus*. Plain «recibir» is not given
  as his meaning.
- Isaiah 9: the study does not discuss the shoulder, so Cyril is credited with
  no reading of it.
- Origen, Didymus and Theodoret are not named in the study.

### Source limits as printed

- No Spanish text of the *Misal Romano* or the *Leccionario* is reproduced.
  Orations, Preface, *Communicantes*, antiphons and blessing are named by
  their Latin opening and described in Spanish; the readings are cited by
  number, with the USCCB readings page linked. The Torres Amat notice stands
  in the opening before the first quotation of Scripture and again in the
  scope appendix.
- Every block quotation is a `spanishwitness` with a `renderings.toml` key.
  Own renderings say «traducción propia del latín» or «del griego».
  Reserved translations (the BAC Augustine, the Holy See's Benedict XVI) are
  quoted inline only, in short phrases.
- The pairings of Numbers 6:27 with Luke 2:21 and of Hebrews 1:1-2 with Luke
  2:19 are the study's own. Since iteration 1 only the scope appendix says so.
  Each lane states the matching fact about its authors: neither Cyril nor
  Bernard brings in the other text, and Jerome and Bede explain Luke 2:19
  without citing Hebrews.
- The connections of the orations, Preface and blessing with the readings are
  stated as the study's own in the scope appendix.
- The printed Spanish *Misal* and *Leccionario*, chapter VIII of the General
  Instruction in the United States Spanish edition, a Hebrew Numbers and a
  Greek Hebrews were not at hand; the scope appendix says so.

### Checks run at this stage

Run on the final sections and manifests:

- `tools/tpt document-types refresh --check`: exit 0.
- Content preflight, research edition, all checks: exit 0;
  `provenance-matches-run` against this run: exit 0.
- `scripts/_proper_study.py check --phase content --edition research` with the
  presentation, format, authority, orientation-v4 and source-disposition
  requirements: exit 0.
- `tools/document-schema check`, source and content phases: exit 2, with one
  error each, the absent `synthesis.tex`, which the derive-synthesis stage
  writes.
- Web-edition probe: exit 0, with the fourteen `proper-<key>` anchors in the
  output. An earlier probe's Markdown was read from beginning to end except
  for part of the generated chronology notes; no browser rendering was looked
  at.
- Not run: any print build.

## Author-study, proper-study v26, run `71cd26158a656fc3`, iteration 1

A repair by Claude Opus 5.6 on 30 December 2026 of the four blocking findings
and seven advisories of study review iteration 0. No lane, element, block
quotation or rendering key was added or removed, and no research record except
this one was changed.

### Repairs

- **Places.** A script listed the sentences of every section that name an
  author or quote. Each quotation and reported argument now has its work and
  place where it is used or in the block beside it. The opening's overview
  gives none and refers the reader to the interpretations. The places
  added were compared with the registered passages, or with the source copies downloaded
  at the research stage (Thomas on Galatians and Hebrews). Two were not
  compared with their text again: the place in Denis the Carthusian is the one
  in `renderings.toml`, and Bede's homily I, 12 was read only in the OCR of the
  1862 Migne. That homily is now in the references; it is reported and not
  quoted, and the scope appendix says why.
- **Closings.** The surveys that ended the first and third interpretations and
  the section on the names of Jesus are gone. Cyril on the manger and Bede on
  Luke 2:51 stay as evidence.
- **Process.** The body no longer speaks of what was read or searched for. The
  comparison's two rows on support became one row on the texts the authors
  relate. The scope appendix alone keeps the account of the search.
- **Proclaimed text.** Every row of the table of differences in `context.md`
  is described in the note on its text, except the added «por Christo» of
  Galatians 4:7, which the italics already mark. A clause also stands where an
  argument uses the word: the face in Numbers 6:26 and Psalm 66 (67), and the
  circumcision in Luke 2:21. The USCCB page was read again in the copy the
  study review had downloaded. None of its wording is reproduced.
- **Advisories.** Chrysostom's question on Hebrews 1; the two resurrections
  under the eighth day; Bernard's «más que»; Jerome's answer given as another
  speaker's; *regit* in the poem's printed tradition; Scripture quoted in an
  author's own form; and the filler paragraph, deleted.

### Substantive word count

By a new count with markup, URLs and labels removed: about 7,780 words of the
study's own prose in the opening, element treatments, interpretations and
comparison, and about 10,620 with quotations. The same count gives 7,680 and
10,520 for the iteration 0 text, so its figures are not directly comparable
with those recorded above. The notes in the section of appointed texts have
about 1,040 words and the two written appendices about 2,030.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- Content preflight, research edition, all checks: exit 0;
  `provenance-matches-run` against this run: exit 0.
- `scripts/_proper_study.py check --phase content --edition research` with the
  same requirements as at iteration 0: exit 0.
- `tools/document-schema check`, source and content phases: exit 2, with one
  error each, the absent `synthesis.tex`, which the derive-synthesis stage
  writes.
- Web-edition probe: exit 0, with the fourteen `proper-<key>` anchors in the
  output. No browser rendering was looked at.
- The study's sections were read through once in Spanish after the repairs; a
  few phrases and line breaks were changed after that reading.
- Not run: any print build.

## Author-study, proper-study v26, run `71cd26158a656fc3`, iteration 2

A repair by Claude Opus 5.6 on 30 December 2026 of the one blocking finding and
six advisories of study review iteration 1. No lane, element, block quotation
or rendering key was added or removed, and no research record except this one
was changed.

### Repairs

- **Texts missing from an interpretation.** The repair at iteration 1 had taken
  out the closing surveys and left some texts in no sentence of an
  interpretation. Each now stands where the argument uses it, from the
  contribution that `interpretations.md` records. No closing survey was
  restored. A table of the fourteen texts against the three sections has no
  empty place. The texts added:

  | Text | First | Second | Third |
  | --- | --- | --- | --- |
  | `entrance-antiphon-a` | already there | already there | Mary and the shepherds |
  | `collect` | already there | Hilary on «salvación» | Jerome on the silent cry of Moses |
  | `gospel-acclamation` | already there | the many names of Isaiah | already there |
  | `prayer-over-offerings` | already there | already there | Bede on what Mary had read |
  | `preface` | already there | Cyril on the face | already there |
  | `communicantes` | the title Mother of God | Thomas on «Salvador» | Jerome's «hoy» |
  | `prayer-after-communion` | already there | Bede on keeping the Christian name | Cyril on the manger as a table |
  | `solemn-blessing` | Augustine on the adopted sons | Benedict XVI on the blessing | the two accounts of what Mary compared |

- **Advisories.** The remark on the face in the proclaimed text stands in the
  notes on the texts and once where Cyril reaches Numbers 6:26. The short
  quotations inside the prose name their translation. The sentence that the
  whole Mass names Mary was corrected. Benedict XVI's words are placed as in
  his homily, and the conclusion drawn from them is marked as drawn. Cyril on
  the manger and Bede on Luke 2:51 were joined to the argument. Lapide's psalm
  has both numbers.
- **Read again for this repair:** Cyril on Luke 2:7 in Greek, Benedict XVI's
  homily in Spanish, Bede's homily I, 6 and, in the optical text only, I, 12,
  and Jerome's homilies on the Nativity and on Psalm 66. The prayers were
  described from the study's own descriptions and the research records; the
  Latin typical edition was not opened again.

### Substantive word count

By a new count with markup, URLs and labels removed: about 8,510 words of the
study's own prose in the opening, element treatments, interpretations and
comparison, and about 11,300 with quotations. The same count gives 7,950 and
10,740 for the iteration 1 text.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- Content preflight, research edition, all checks: exit 0;
  `provenance-matches-run` against this run: exit 0.
- `scripts/_proper_study.py check --phase content --edition research` with the
  same requirements as at iteration 0: exit 0.
- `tools/document-schema check`, source and content phases: exit 2, with one
  error each, the absent `synthesis.tex`, which the derive-synthesis stage
  writes.
- Web-edition probe: exit 0, with the fourteen `proper-<key>` anchors in the
  output. No browser rendering was looked at.
- Not run: any print build.

## Derive-synthesis, proper-study v26, run `71cd26158a656fc3`, iteration 0

The Spanish (es-US) concise study was written from the full study that study
review iteration 2 accepted. The full study's sections were not changed.
Written at this stage: the five files of `sections/concise/`, the
`[document.synthesis]` table of `publication.toml`, one added reference in
`proper-components.toml` and one line in `generation-metadata.tex`.
`synthesis.tex` and `generated/scriptural-date-location-page.tex` come from
`tools/tpt document-types refresh`.

### What it holds

- The inventory of the fourteen texts and four overview rows; the themes in the
  order of the Mass; a commentary that compares the three interpretations under
  six subjects (the Child, his mother, the eighth day, the blessing, the heart,
  Communion); the appendix with the statement of limits and the works cited.
- Eight block quotations, each compared by script with the full study's text
  under the same rendering key and identical to it.
- Each of the fourteen texts is used by each interpretation in the commentary
  where its argument needs it. This was checked in a table of texts against
  interpretations; the commentary has no closing survey.
- The full study and the concise study were compared by script for runs of
  seven or more of the same words outside quotations. Outside the inventory the
  longest run is sixteen words, the two subjects that the *Ordenación de las
  lecturas* names; the others are titles, references and short phrases.
- The advisories of study review iteration 2 were kept in view: «últimamente»
  is not given as the proclaimed acclamation; Augustine's section number is
  given as n. 9 on verse 8; only the two real disagreements, on what Mary
  compared and on «ayer», are given as such; Bernard's sermons are named in the
  references.

### Not carried over

Gregory of Nazianzus, Leo, Denis the Carthusian, Bede's homily I, 12 and the
history of the prayers are left to the full study. So are Thomas's five
other reasons for the circumcision, Bernard's treatment of the six names one by
one, and Bede's pages on Abraham's name.

### Limits

No author's text was opened anew for a claim beyond the full study; several
loci had been checked at their sources before writing (Bede, *Hom.* I, 6 and
I, 10; Jerome on the Nativity and on Psalm 66; Cyril, *De adoratione* XI and
*Letter* 1; Athanasius to Epictetus; Bernard's three sermons). No printed Misal
or Leccionario was seen. No print proof was made, so no page count is claimed.

### Substantive word count

With markup, URLs and labels removed: about 4,820 words in the opening page,
themes and commentary with quotations, and about 4,450 without the block
quotations. The generated date page and the appendix are not counted.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- Content preflight, synthesis and research editions, all checks: exit 0 each;
  `provenance-matches-run` against this run: exit 0.
- `scripts/_proper_study.py check --phase content`, synthesis and research
  editions, with the same requirements as at author-study iteration 0: exit 0
  each.
- `tools/document-schema check`, source and content phases: exit 2, with one
  error each, the absent `homily.tex`, which the derive-homily stage writes.
- Web-edition probe of the full study: exit 0. The concise study was converted
  with the same tool's companion selection: no TeX command is left in the text
  and every heading is present. No browser rendering was looked at.
- Not run: any print build.

## Author-study, proper-study v26, run `71cd26158a656fc3`, iteration 3

A repair by Claude Opus 5.6 on 30 December 2026 of the one finding of synthesis
review iteration 0 that concerns the full study (SYN-004), and of the nine
advisories of study review iteration 2. The concise study was not changed. No
lane, element, block quotation or rendering key was added or removed, and no
research record except this one was changed.

### Repairs

- **The collect.** Its description in the opening table and in the first
  interpretation, and the heading and closing sentence of its treatment, were
  reworded from the Latin.
- **The other descriptions.** Each description of an antiphon, prayer, reading,
  acclamation, the Preface, the *Communicantes* and the blessing in the full
  study was read against the Latin of the 2002 typical edition with the 2008
  corrections. Those that followed the familiar Spanish were reworded: in the
  opening summary, both Entrance antiphons, the collect, the second reading,
  the Preface, the Communion antiphon and the blessing in the table and the
  notes, the prayer over the offerings and the prayer after Communion in the
  notes, and single sentences in the treatments and the interpretations.
- **Comparison by script.** The study's own prose, without its block
  quotations, was compared with the readings, psalm and acclamation on the
  USCCB page for 1 January 2027, fetched again on 30 December 2026 and
  identical to the copies used by the reviews; no run of five or more words in
  common is left. The prayers and antiphons were compared with the listings of
  one third-party site that the synthesis review had downloaded, which are not
  an official copy; the runs of five or more words left are names of texts,
  titles of Christ and of Mary, and «el cielo y la tierra» in the account of
  Sedulius's verse. Those listings have no text of the *Communicantes* or of
  the solemn blessing, which were judged from the Latin alone. No printed
  *Misal* was seen, and none of its wording is given here.
- **Advisories of study review iteration 2.** All nine were taken, each by a
  changed word, sentence or heading: the acclamation is no longer credited with
  Torres Amat's word, and the note on it says how the *Nova Vulgata* and the
  proclaimed text differ; Augustine's section is cited as n. 9 on Psalm 66
  (67); Thomas's step on motherhood is said once; the reason for asking what
  Mary compared is the study's; the comparison speaks of points on which the
  authors differ, and the two accounts of God's face may both stand; the
  sentence on the *Communicantes* follows Thomas's argument; Chrysostom's
  channel and *Lumen gentium* 52 are reported as they stand; Thomas's sixth
  reason is in plainer words; Bernard's sermons are named in the references.
- **Read again for this repair:** the Latin of the Mass's prayers, Chrysostom
  on Matthew 4 (the sentence on the channel), Thomas, III, 37, 1, *Lumen
  gentium* 52, and the *Nova Vulgata* at Hebrews 1, 2.

### Substantive word count

By the same count as at iteration 2: about 8,590 words of the study's own prose
in the opening, element treatments, interpretations and comparison, and about
11,380 with quotations. The iteration 2 text gives 8,510 and 11,300.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- Content preflight, research edition, all checks: exit 0;
  `provenance-matches-run` against this run: exit 0.
- `scripts/_proper_study.py check --phase content --edition research` with the
  same requirements as at iteration 0: exit 0.
- `tools/document-schema check`, source and content phases: exit 2, with one
  error each, the absent `homily.tex`, which the derive-homily stage writes.
- Web-edition probe: exit 0, with the fourteen `proper-<key>` anchors in the
  output. No browser rendering was looked at.
- Not run: any check of the concise study, and any print build.

## Derive-synthesis, proper-study v26, run `71cd26158a656fc3`, iteration 1

A repair by Claude Opus 5.6 on 30 December 2026 of the findings of synthesis
review iteration 0 that concern the concise study (SYN-001, 002, 003 and 005)
and of its five advisories (SYN-006 to 010). The full study was not changed,
and no research record except this one. Changed: the five files of
`sections/concise/` and one line in `generation-metadata.tex`.

### Repairs

- **The verb in Sedulius (SYN-001).** The concise study no longer says that the
  antiphon changed it: some old edition of the poem has the antiphon's word.
- **Bede on the shepherds (SYN-002).** His sentence is given for the pastors of
  the Church, of whom he says it; the extension to all who receive Communion is
  the study's own sentence.
- **The same slip elsewhere.** Every report of a named author was compared with
  the full study, and most with the held text. Corrected: Bernard on
  circumcision (more proper to one who is to be saved than to the Saviour);
  Jerome on the word «mujer» and on the blessing of the psalm, which is prayed
  for; Irenaeus on the just defeat; Cyril on Isaiah, against the Manichaeans;
  Bede on the Son under the Law; Thomas on the cry of the heart; Ambrose on
  «ayer» and «hoy»; Lapide on Luke 2, 19, who himself ends with a psalm.
- **The descriptions of the texts (SYN-003).** Each was read against the Latin
  and reworded where it followed the familiar Spanish: in the inventory, the
  first Entrance antiphon, the readings, the acclamation, the Preface, the
  Communion antiphon, the prayer after Communion and the blessing; in the themes, the collect, the acclamation, the Gospel, the
  prayer over the offerings and the Communion antiphon; in the commentary, the
  collect and the four names of the second Entrance antiphon.
- **Communion (SYN-005).** The closing section says why the authors differ on
  «ayer» and ties Bernard, Cyril and Bede to receiving Communion.
- **Advisories.** The interpretations have short names (SYN-006); the sentence
  on Jerome and Moses says what it is for (SYN-007); the remark on the study's
  own proposal is left to the appendix (SYN-008); Benedict XVI's clause on Mary
  is reported and not quoted (SYN-009); three sentences were reordered
  (SYN-010).
- **The solemn blessing.** The priest speaks in it to the faithful; the earlier
  wording made it a petition to God.

### Difference from the full study

The block quotation of Bede, *Hom.* I, 10, on the day of judgment is rendered
anew from «mox peracto judicio», so that «mox» belongs to the entrance, as soon
as the judgment is over, and not to the judgment. The full study kept its earlier
rendering until author-study iteration 4, below, which gave it the same sense. The
other seven block quotations are identical to the full study's.

### Comparison by script

Runs of five or more words shared with the USCCB page for 1 January 2027 and
with one third-party listing of the prayers and antiphons, which is not an
official copy: what is left is names of texts, titles of Christ and of Mary,
short set phrases, and a clause of Numbers 6, 27 quoted from Torres Amat. The
listing has no *Communicantes* and no solemn blessing; these were judged from
the Latin alone. No printed *Misal* was seen, and none of its wording is given
here.

### Limits

Not opened again at the source, and compared with the full study only:
Chrysostom on Galatians, Matthew 4 and Hebrews 1, Cyril on Hebrews 1, 2, Thomas on Hebrews 1 and on Galatians 4,
lect. 3, Bellarmine, Jerome on Isaiah, Benedict XVI and *Lumen gentium*. No
print proof was made, so no page count is claimed.

### Substantive word count

By the same count as at iteration 0: about 5,130 words with quotations and
about 4,760 without the block quotations (4,820 and 4,450 before). The
qualifications restored and the section on Communion account for the increase,
which passes the workflow's rough upper figure of 4,500.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- Content preflight, synthesis and research editions, all checks: exit 0 each;
  `provenance-matches-run` against this run: exit 0. An earlier run of the
  synthesis preflight on the same day exited 1, on a psalm number split over
  two lines, which was mended.
- `scripts/_proper_study.py check --phase content`, synthesis and research
  editions, with the same requirements as at iteration 0: exit 0 each.
- `tools/document-schema check`, source and content phases: exit 2, with one
  error each, the absent `homily.tex`, which the derive-homily stage writes.
- Web-edition probe of the full study, and conversion of the concise study with
  the same tool's companion selection: exit 0 each. No browser rendering was
  looked at.
- Not run: any print build.

## Derive-synthesis, proper-study v26, run `71cd26158a656fc3`, iteration 2

A repair by Claude Opus 5.6 on 30 December 2026 of the one blocking finding of
synthesis review iteration 1 (SYN-01) and of its four advisories (SYN-02 to
05). The full study was not changed, and no research record except this one.
Changed: four files of `sections/concise/` (not the appendix) and one line in
`generation-metadata.tex`.

### Repairs

- **Prayers tied to a paragraph by a formula (SYN-01).** Every paragraph of the
  overview, the themes and the commentary was read for the same habit. In the
  commentary each prayer now stands once, where its own Latin words give the
  reason: the collect with Mary's motherhood («auctorem vitae suscipere»); the
  *Communicantes* with the title Mother of God («Genetricis»); the prayer after
  Communion with the title Mother of the Church («Ecclesiae Matrem»); the
  prayer over the offerings with the heirs who do not yet hold the whole
  inheritance («initiis», «perfectione»); the Preface with the face that shines
  («lumen aeternum»). The other ties were cut and not replaced: the prayer over
  the offerings with Bernard on the blood and with what Mary compared; the
  prayer after Communion at the end of three paragraphs; the collect with
  Hilary and with Moses; the acclamation with the names in Isaiah; the
  *Communicantes* with Bernard and with Jerome's «hoy»; and two passing
  mentions of the Preface. In the section on Communion one of three sentences
  on receiving «al mismo que» is left.
- **Bede, *Hom.* I, 10 (SYN-02).** The block now has the full study's words,
  with a marked cut where the two renderings of «mox peracto judicio»
  differed. This replaces the difference recorded under iteration 1. The other
  seven block quotations are identical to the full study's.
- **Single sentences.** «Lo lleva a término» for the prayer over the offerings
  (SYN-03). The step from Moses to Mary's silence is gone with its tie to the
  collect (SYN-04). Five sentences are in plainer words, and what Luke leaves
  unsaid is with what Mary compared the things she kept (SYN-05).

The fourteen texts all remain in the inventory, the themes and the commentary.
Not every interpretation uses every text in the commentary any longer, as was
recorded at iteration 0; the full study does.

### Limits

Read again for this repair: the Latin of the three prayers, the Preface and the
*Communicantes*, in a fresh copy of the 2002 text that matches the registered
hash; Bede's Latin in the held text; and Jerome on «mujer» in the held
translation. Every other report was compared with the full study only. The
comparison with the USCCB page and the listing of the prayers was not run
again. No print proof was made, so no page count is claimed.

### Substantive word count

By a new count with markup and labels removed: about 4,950 words with
quotations and about 4,480 without the block quotations, in the opening page,
themes and commentary. The same count gives 5,230 and 4,750 for the iteration 1
text.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- Content preflight, synthesis edition, the sixteen checks of the workflow's
  gate one by one: exit 0 each; `provenance-matches-run` against this run:
  exit 0.
- `scripts/_proper_study.py check --phase content --edition synthesis` with the
  same requirements as at iteration 0: exit 0.
- The house-voice check has no Spanish rules; the Spanish was judged by
  reading, the last sentence of every paragraph one after another included.
- Not run: any check of the full study, whose sections did not change, any
  web-edition probe and any print build.

## Derive-homily, proper-study v26, run `71cd26158a656fc3`, iteration 0

The Spanish (es-US) homily was written by Claude Opus 5.6 on 31 December 2026
from the two accepted studies, whose files were not changed. Written at this
stage: `sections/homily/10-homilia.tex`, `sections/homily/90-nota.tex`, the
`[document.homily]` table of `publication.toml` (and the comment above
`[document]`, which had said that the homily was still to be declared) and one
line in `generation-metadata.tex`. `homily.tex` comes from
`tools/tpt document-types refresh`. The English guide's prose, the homilies of
the other Christmas guides and the evaluations were not opened.

### Argument

- **Opening question.** At the new year people wish one another good things. What
  is the blessing that God himself taught?
- **What changes.** The blessing asks that God's face shine on his people. Cyril
  says that the Father's face is the Son. The face that the shepherds see is
  therefore a child's, received from Mary, who is Mother of God. To be blessed is
  to be looked on by God as his children, also in a year that brings pain.
- **Decisive details.** In every phrase of Nm 6, 24-26 the Lord is the one who
  acts, and his face is named; in Gal 4, 4 the Son is born of a woman; in Lc 2, 21
  the child is named on the day he is circumcised.
- **At the altar and after.** The prayer over the offerings, Communion, the final
  blessing, and then the blessing given in families, which is the one response.
- **Relation to the study.** The second and first interpretations, with Mary's
  keeping of what she heard from the third. The terminal note lists the links that
  are the homily's own.

### Sources read for this stage

Read in the original: Cyril, *De adoratione* XI, on Lc 2, 21 and *Letter* 1, in the
bound Greek passages; Bernard, *In circumcisione* II, 3, in the Latin printed
beside the bound translation, downloaded again; the prayers, the Preface and the
blessing in a fresh copy of the 2002 Latin that matches the registered hash. The
readings were read on the USCCB page for 1 January 2027. The reports of Thomas,
Lapide, Jerome, Bede (*Hom.* I, 6) and Benedict XVI, which stand only in the note,
follow the accepted study and were not opened again. No printed Spanish *Misal* was
seen.

### Word count and pace

1,370 spoken words, about ten minutes at 130 to 140 words a minute. This is an
estimate; there was no timed or audible delivery.

### Comparison by script

The speech shares no run of five or more words with the USCCB page. With one
third-party listing of the prayers, not an official copy, the speech and its note
share only the end of the title of Christ in the collect and the name of a prayer.

### Checks run at this iteration

Run after the last change to the speech, the note and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `scripts/_proper_study.py check --phase content --edition homily` with the
  presentation, format, authority and orientation-v4 requirements: exit 0.
- Content preflight, homily edition, the sixteen checks of the workflow's gate one
  by one: exit 0 each; `provenance-matches-run` against this run: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- `tools/document-schema check`, source and content phases: exit 0 each.
- The house-voice check has no Spanish rules; the Spanish was judged by reading.
- Not run: any web-edition probe and any print build.

## Derive-homily, proper-study v26, run `71cd26158a656fc3`, iteration 1

A repair by Claude Opus 5.6 on 31 December 2026 of the three blocking findings
of homily review iteration 0 (HOM-DOC-001, HOM-PAS-001, HOM-SRC-001) and of its
four advisories. The two accepted studies were not changed. Changed:
`sections/homily/10-homilia.tex`, `sections/homily/90-nota.tex`, one line in
`generation-metadata.tex` and this record. The argument, the opening question
and the one response are those of iteration 0.

### Repairs

- **Mary's faith (HOM-DOC-001).** «También a nosotros nos costará creer» is gone.
  What Mary and the listeners share is hard days; the speech says that she never
  stopped believing, and gives the difficulty in believing to the listeners alone.
  Every other sentence on Mary, the shepherds, Cyril and Bernard was read for what
  it implies. One more was changed: «madre del hombre» is now «madre de un hombre».
- **The Lord's death and resurrection (HOM-PAS-001).** One sentence after Bernard
  says that what began on the eighth day was accomplished when Jesus died on the
  cross and rose. One sentence in the hard days gives his cross and resurrection as
  the ground of hope. At Communion the faithful receive the risen Jesus. No section
  and no second response was added.
- **Whose link it is (HOM-SRC-001).** Every entry of the note's list was compared
  with the bound passages, and the speech was read for others. Besides the three that
  the review names, these have an author: the priest compared with Aaron (Rabanus, Lapide), the threefold name and
  the Trinity (Rabanus, Lapide), a parent's blessing beside the priest's (Lapide on
  Nm 6, 27), the face turned away as displeasure (Rabanus), Israel's longing for the
  shining face (Cyril, *De adoratione* XI), Mary's blessedness beside her keeping
  (Benedict XVI), the name of Jesus as salvation of all nations (Cyril on Lc 2, 21),
  and the *Abba* beside the Our Father (Jerome on Gal 4, 6). «Una mamá es mamá de su
  hijo, y no solamente del cuerpo» is Cyril's reasoning in *Letter* 1 and is now
  given to him. What the list still claims is the joining that no author read makes.
  Jerome on Ps 66 and on Galatians, and Rabanus, are in the references; the speech
  names no new author.
- **Advisories.** The paragraph on the title Mother of God was rewritten for one
  hearing, with «sometido a la Ley de Moisés» before Cyril's answer (HOM-ORA-001).
  The prayer over the offerings is tied to the blessing received in Baptism
  (HOM-ORA-002). The four small stumbles (HOM-REG-001) and the three sentences of
  the note (HOM-NOT-001) were mended.

### Sources read for this iteration

Read in the original, in the bound passages: Cyril, *De adoratione* XI, *Letter* 1
on Gal 4, 4-5 and on Lc 2, 21; Jerome, the homily on Ps 66 and the one on the
Nativity; Rabanus on Nm 6, 22-27; Lapide on Nm 6, 23-27 and Lc 2, 16-21; Augustine
on Ps 66; Bede, *Hom.* I, 6 and I, 10. Read in the bound translation: Bernard, *In
circumcisione* I and II, and Jerome on Gal 4, 6. Read on the web pages whose hashes
match the registered ones: Benedict XVI, 1 January 2012, whole; Thomas on Gal 4, 4;
Cyril's *Letter* 1 on mothers and their children, in the electronic Greek text only,
not on a page image; *Marialis cultus* 5. The other bound passages were searched by
word for the same links and not reread whole. No printed Spanish *Misal* was seen.

### Word count and pace

1,422 spoken words (1,370 at iteration 0), a little over ten minutes at 130 to 140
words a minute. This is an estimate; there was no timed or audible delivery.

### Comparison by script

The speech and the note share no run of five or more words with the USCCB page for
1 January 2027, downloaded again. The comparison with a listing of the prayers was
not repeated; the changed sentences on the prayers were written from the Latin.

### Checks run at this iteration

Run after the last change to the speech, the note and the generation record:

- `tools/tpt document-types refresh --check`: exit 0.
- `scripts/_proper_study.py check --phase content --edition homily` with the
  requirements of the workflow's gate: exit 0.
- Content preflight, homily edition, the sixteen checks of the workflow's gate one
  by one: exit 0 each; `provenance-matches-run` against this run: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- `tools/document-schema check`, source and content phases: exit 0 each.
- The house-voice check has no Spanish rules; the Spanish was judged by reading.
- Not run: any web-edition probe and any print build.

## Build-artifacts, proper-study v26, run `71cd26158a656fc3`, iteration 0

Validation of the three source outputs by Claude Opus 5.6 on 31 December 2026.
No section, manifest, entrypoint or generation record was changed; this record
is the only file written.

### Results

- `tools/document-schema check --phase content --run-gates`: exit 0, one
  document, three outputs, no error. `tools/document-schema identities`: exit 0;
  content identity `8d0a6d9ae43bfbac30a202cef6efb7a94f610b6a789e78369cec5634228f792a`,
  evidence identity `cea7a6baff14edfb416e4a1bc2d40391cacd15df31c31b07946b4b9d5f9c0de0`.
- `scripts/_proper_study.py check --phase artifacts --mode source` with the
  requirements of the workflow's gate: exit 0.
- `tools/tpt document-types refresh --check --leaf` on this leaf: exit 0.
- `tools/tpt check-generation-metadata` on each of the three outputs: exit 0.
- Git shows no difference, since the commit that recorded each acceptance, in
  any file that the study, synthesis and homily reviews bind. The comparison
  with the sealed values, the research seal among them, is left to the
  artifact gate, and so is the strict source projection.

### Print proofs

No print export was requested. Disposable proofs were typeset outside the
checkout, and every page was looked at once as an image. This is not a print
review.

| Edition | Result | Pages |
| --- | --- | --- |
| Full study | **Did not typeset**; mended at author-study iteration 4, below | 36, in a proof with the fault bridged |
| Concise study | Typesets; no overfull line or unsettled reference | 12 |
| Homily | Typesets; no overfull line or unsettled reference | 5 |

- **The full study stopped on one letter.** `sections/30-el-nombre-de-jesus.tex`,
  line 67, wrote the Hebrew word with U+02BF, for which the shared TeX format
  has no definition: «Unicode character ʿ (U+02BF) not set up for use with
  LaTeX», and no PDF. The proof that was looked at declared the letter in a copy
  of the entrypoint. A second proof with U+2018 in its place, «yeshu‘ah», also
  typesets, in 36 pages. The section is accepted text, so it was not changed;
  the repair was left to the author-study stage, which made it at iteration 4.
- **The concise study's opening pages.** The generated date table fills page 2
  and its notes run on to page 3. The themes then stand on pages 4 and 5 and
  the commentary begins on page 6, where the print profile asks for 2, 3 to 4
  and 5. The total of 12 pages is within the 10 to 12 asked for.
- **Smaller points of layout.** The rights notice stands alone on the last page
  of the full study and of the homily. In the full study several sentences that
  introduce a quotation end a page, with the quotation on the next one, and
  «Communicantes» in the table of variants was 2.5 points too wide (mended at
  author-study iteration 4).
- **Language of the printed matter.** The date tables and their notes are in
  English, as the pages themselves say. The stamp prints «Last revised (UTC)»
  after «Última revisión», by a rule of the shared preamble. The keys in the
  table of variants are English words. No word is divided against the Spanish
  rules, and the quotation marks follow the Spanish use.

## Author-study, proper-study v26, run `71cd26158a656fc3`, iteration 4

A repair by Claude Opus 5.6 on 31 December 2026 of the accepted full study, after
the page build found that it did not typeset. The finding forwarded to this
stage, STALE-STUDY-REVIEW, says only that the study's bytes had changed since
study review iteration 3; the changes are those listed here. The concise study
and the homily were not changed. No lane, element, block quotation or rendering
key was added or removed, and no research record except this one was changed.

### Repairs

- **One letter.** The Hebrew word in the second interpretation is written
  «yeshu‘ah», with U+2018. A scan by script of every `.tex` file of the leaf
  found no other letter outside what the shared TeX format defines.
- **The solemn blessing (STU-302).** The priest speaks it to the faithful and
  wishes them what God gives. The opening table, the note on the text, its
  treatment, and one sentence each in the second and third interpretations said
  or suggested that it is addressed to God, and were corrected.
- **The psalm (STU-301).** The note no longer says that the Greek names mercy
  twice in v. 2, because the Greek witnesses differ. The Clementine Vulgate and
  Torres Amat are named for it.
- **Ambrose (STU-303).** Two sentences after the quotation say that he does not
  make Mary lack faith. That the shepherds' report is one of the «pruebas de la
  fe» is the study's inference from his words.
- **Two renderings (STU-304).** Jerome's sentence on the Word that always was is
  in Spanish word order. Bede's «mox peracto judicio» now belongs to the
  entrance into the kingdom. The concise study's block quotation of Bede, with
  its marked cut, agrees with the new text.
- **The prayer over the offerings (STU-305).** The sentence in the first
  interpretation names the faithful as its subject and gives the whole petition.
- **What Mary compared.** Luke says what she kept and not with what she compared
  it; the opening of the third interpretation now says so, as the concise study
  does.
- **Layout.** «Communicantes» in the table of variants may be divided, and fits
  its column.

### Read again for this repair

The registered Latin of Ambrose, *In Lucam* II, 53-54, and of Bede, *Hom.* I,
10. The two accepted companions and their reviews were read against the full
study. The Latin of the blessing was not read at its source: this leaf records
only its opening words and its place, and study review iteration 3 quotes its
first invocation. The comparison by script with the USCCB page was not
repeated.

### Left in the research records

Two statements were found wrong or too wide and were not changed, because the
research is accepted: `research/interpretations.md`, under its ground rules, says
that in the solemn blessing God «is asked to bless, keep and guide»; and
`propers/verified.md`, finding 2, says without limit that the Greek names mercy
twice in Ps 66 (67), 2.

### Substantive word count

By a new count with markup, URLs and rendering keys removed, which also counts
headings and references in the text: about 9,530 words of the study's own prose
in the opening, element treatments, interpretations and comparison, and about
12,770 with quotations. The same count gives 9,450 and 12,690 for the iteration
3 text, for which the earlier count gave 8,590 and 11,380. The study has
therefore grown by about 80 words.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check --leaf` on this leaf: exit 0.
- `scripts/_proper_study.py check --phase content --edition research` with the
  requirements of the workflow's gate: exit 0.
- Content preflight, research edition, the sixteen checks of the workflow's gate
  one by one: exit 0 each; `provenance-matches-run` against this run: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- `tools/document-schema check`, source and content phases: exit 0 each.
- Web-edition probe: exit 0, with the fourteen `proper-<key>` anchors in the
  output. No browser rendering was looked at.
- A disposable print proof of the full study with `tools/print-document`:
  exit 0, 36 pages, no overfull line, missing character or undefined reference.
  The pages with changed text were looked at as images. This is not a print
  review.
- Not run: any check of the concise study or the homily.

## Derive-synthesis, proper-study v26, run `71cd26158a656fc3`, iteration 3

A revision by Claude Opus 5.6 on 31 December 2026 of the accepted concise study,
after the full study was repaired (author-study iteration 4) and passed study
review iteration 4. The full study, the homily and every research record except
this one were not changed. Changed: `sections/concise/01-inventario.tex`,
`04-temas.tex` and `10-comentario.tex`, and one line in
`generation-metadata.tex`.

### Brought into line with the full study

- **The prayer over the offerings.** The opening table and the section on the
  blessing now name the faithful as those who glory in the beginning of grace
  and ask to be glad of its completion. The themes already said so.
- **Luke 2:19.** The commentary says that what the shepherds told was one of
  Ambrose's «pruebas de la fe» and that he does not say that Mary lacked faith.
  The themes give both things that Jerome and Bede have her compare with what
  she saw, the prophets and the angel's words.
- **Aaron's blessing.** Aaron wishes Israel the light of God's face; the
  sentence had said that he asks for it.
- **No change needed.** The solemn blessing was already spoken by the priest to
  the faithful in all three places. The full study's other new rendering, of
  Jerome on the Word that always was, is not quoted in the concise study.

### Advisories of synthesis review iteration 2

- **SYN-21.** Christ takes the weight of the Law to free others from it.
- **SYN-22.** In the section on Communion Athanasius and the antiphons open the
  first two parts; only the third keeps its label.
- **SYN-23.** The sentence on Numbers gives its reason. The one on the second
  Entrance antiphon stands where Isaiah and Gabriel are first named.
- **SYN-24.** «Belén» is explained as «casa del pan», the step that Bede's
  Latin makes («id est, domum panis vivi»).

### Advisories of study review iteration 4, looked for here

The order of the last sentence, on Bede's Bethlehem above, was mended as STU-002
asks. The other four faults are not in the concise study: it says which verb is
heard at Mass (STU-001), does not say that Jerome repeats Hilary (STU-003), has
no «los antiguos» over Lapide (STU-004), and states directly what Cyril proves
(STU-005).

### Limits

Every sentence, cell and summary that names several authors was compared with
the full study name by name. Read again at the source: Bede, *Hom.* I, 6, whole,
and Ambrose, *In Lucam* II, the end of 53 and 54. Every other report was compared with the full
study only. The comparison with the USCCB page was not run again; no description
of a reading was changed.

### Substantive word count

By a new count with markup, labels and rendering keys removed: about 4,850 words
with quotations and about 4,380 without the block quotations, in the opening
page, themes and commentary. The same count gives 4,800 and 4,330 for the
iteration 2 text, for which the earlier count gave 4,950 and 4,480. The concise
study has therefore grown by about 50 words.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- The nineteen checks of the workflow's synthesis gate, one by one: exit 0 each.
  They are `tools/tpt document-types refresh --check --leaf`,
  `scripts/_proper_study.py check --phase content --edition synthesis` with the
  gate's requirements, and seventeen content preflights of the synthesis
  edition, `provenance-matches-run` against this run included.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- By script: seven of the eight block quotations are identical to the full
  study's; the eighth, of Bede, *Hom.* I, 10, differs by its marked cut.
- A disposable print proof of the concise study with `tools/print-document`:
  exit 0, 12 pages, no overfull line, missing character or undefined reference.
  Pages 1, 7 and 10 of a proof made before the last three small changes were
  looked at as images. This is not a print review.
- The house-voice check has no Spanish rules; the Spanish was judged by reading.
- Not run: any check of the full study or the homily, whose sections did not
  change, and any web-edition probe.

## Derive-synthesis, proper-study v26, run `71cd26158a656fc3`, iteration 4

A repair by Claude Opus 5.6 on 31 December 2026 of the concise study, after
synthesis review iteration 3. Changed: `sections/concise/04-temas.tex` and
`10-comentario.tex`, one line in `generation-metadata.tex`, and this record. The
full study, the homily and the other research records were not changed.

### The blocking finding

- **SYN-I3-01.** It is Mary, in Lapide's text, who sets the swaddling bands
  beside Ps 103 (104). The paragraph now gives her that act, says what Lapide
  denies (that she compared the prophets' oracles about Christ), and says that
  she recalls Scripture in his explanation too. The two ways of imitating her
  now differ in what each asks for first.

### The same fault, looked for in the whole concise study

Every sentence of the themes, the commentary and the four sense rows that
reports an author on what Mary, the shepherds, Paul, the psalmist or another
speaker thinks, says or does was compared with the author's text, with the few
exceptions named under "Read again". Three more
were made exact, all in the section on the heart:

- Thomas on Gal 4:6: the Spirit makes us cry (*clamare facientem*); the sentence
  had only that we cry.
- Jerome on Gal 4:6: he gives the words on the Our Father to the Apostle
  («Nunca, dice, …»).
- Jerome on Ex 14:15: it is Scripture that calls the groaning of Moses a cry.

### Advisories

- **SYN-I3-02.** The sentence on Nm 6:26 names the proclaimed text.
- **SYN-I3-03.** The block of Bede, *Hom.* I, 10, is printed whole. All eight
  block quotations are now identical to the full study's. The three that keep a
  marked cut join two extents that `research/renderings.toml` lists apart. No
  sentence or table cell leans on the omitted words unless it reports them
  itself (Is 7:14 and Gabriel, before the block of Jerome on Lk 2:19).
- **SYN-I3-04.** One sentence says what God gives with his Name, and the premise
  from Cyril on which the study draws it.
- **SYN-I3-05.** One sentence says what changes with the speaker of the psalm.
- **SYN-I3-06.** Bede's shepherds of the Church contemplate the life of the
  Fathers before them, and find in it the Church, her teachers and Christ.

### Read again for this repair

The registered text, at the places cited, of Jerome (Galatians, Isaiah, Psalm
66, Nativity), Irenaeus, Cyril (*De adoratione*, *Letter* 1, Isaiah, Luke),
Augustine (Galatians, Psalm 66, *De sancta virginitate*), Ambrose, Athanasius,
Hilary, Chrysostom, Rabanus, Bede, Bernard, Lapide and Thomas (*Summa* III, 37).
Thomas on Galatians and Hebrews, Bellarmine on Psalm 66 and the homily of
Benedict XVI were fetched again and matched their registered digests. Not opened
again: Cyril's fragment on Heb 1:2 (compared with the full study's quotation),
Sedulius, *Lumen gentium* 53, and the *Praenotanda* 95 a. The comparison with
the USCCB page was not run again; no description of a reading was changed.

### Left in the full study

It is accepted and was not touched. `sections/40-maria-guardaba.tex` says that
Lapide himself ends by setting the swaddling bands beside a psalm, under a
quotation that shows it is Mary, and its allegorical sense shortens Bede on Lk
2:16 as the concise study did.

### Substantive word count

By a new count with markup, labels and rendering keys removed: about 5,170 words
with quotations and about 4,680 without the block quotations, in the opening
page, themes and commentary; the themes and commentary alone have about 4,550
with quotations and 4,060 without. The same count gives 5,030, 4,550, 4,410 and
3,920 for the iteration 3 text, for which the earlier count gave 4,850 and 4,380
in the first two. The concise study has therefore grown by about 140 words.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- The nineteen checks of the workflow's synthesis gate, one by one: exit 0 each,
  `provenance-matches-run` against this run included.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- By script: the eight block quotations are identical to the full study's.
- A disposable print proof of the concise study with `tools/print-document`:
  exit 0, 12 pages, no overfull line, missing character or undefined reference.
  Pages 8 and 9 were looked at as images. The notes of the generated date table
  still run on to page 3, so the themes stand on pages 4 and 5 and the commentary
  begins on page 6, as recorded above. This is not a print review.
- The house-voice check has no Spanish rules; the Spanish was judged by reading.
- Not run: any check of the full study or the homily, whose sections did not
  change, and any web-edition probe.

## Derive-homily, proper-study v26, run `71cd26158a656fc3`, iteration 2

A revision by Claude Opus 5.6 on 31 December 2026 of the accepted homily, after
the full study (author-study iteration 4) and the concise study (derive-synthesis
iterations 3 and 4) were mended. The two studies were not changed. Changed:
`sections/homily/10-homilia.tex`, `sections/homily/90-nota.tex`, one line in
`generation-metadata.tex` and this record. The argument, its order and the one
response are those of iteration 1.

### Brought into line with the studies

- **The priests' blessing.** In Nm 6, 24-26 the priest speaks to the people and
  wishes them God's favour. The speech had said twice that the priests, or Aaron,
  asked for it, and once that he wished it. It now says in all three places that
  he wishes it, as both studies do. «Quien dice "Dios te bendiga" está haciendo
  una oración» stays: Cyril calls this blessing the priests' prayer (τῆς ἱερέων
  εὐχῆς) and the priest the one who prays over them (τὸν ἐπευχόμενον ἱερέα), and
  the note now says so. The asking that Cyril reports is of the Jews, in the words
  of Ps 79 (80), and the note names the psalm.
- **What Mary compared.** The note now says that Luke does not tell with what she
  compared what she kept; that for Jerome and Bede she compared what she had read
  in the prophets with what she saw, and that both recall the angel's words; and
  that Lapide denies that she compared the prophets' oracles, and has her compare the
  shepherds' report with her own experience, and lowliness with majesty.

### Advisories of homily review iteration 1

- **HOM-ORA-003.** God teaches the words with which the priests are to bless the
  people. «Son tres frases cortas» replaces «Son pocas palabras».
- **HOM-ORA-004.** Mary, Jesus and God's work are named where a pronoun stood.
  «Merecimos», for *meruimus*, became «hemos podido acoger»; the reason that the
  collect gives is unchanged.
- **HOM-SRC-002.** The note gives Lapide's two senses at Nm 6, 25 and the one he
  prefers, and counts him beside the comparison for the first only.
- **HOM-NOT-002.** The note gives Catechism 149 for Mary's unfailing faith, and
  the references name it. The number was read on the Holy See's Spanish page
  <https://www.vatican.va/archive/catechism_sp/p1s1c3a1_sp.html> on 31 December
  2026 (21,321 bytes, SHA-256
  `1511d85b433c0c8b59ddb8b50cdeb8f56e6d7858717f2439af752acb2ae42770`). It is not
  bound in `source-bindings.toml`, which has the Catechism at 527 only. The library
  has no record of this Spanish page; it catalogues the archived English page with
  nos. 144-149. Registration and binding are owed to the research owner.

### Sources read for this iteration

Every sentence of the speech and of the note that reports an author, a reading or
a prayer was compared with both studies. Read again in the bound passages: Cyril,
*De adoratione* XI, *Letter* 1 on Gal 4, 4-5 and on Lc 2, 21; Jerome on Ps 66, on
the Nativity and on Gal 4, 6; Bede, *Hom.* I, 6, from Lc 2, 19 to the end;
Rabanus on Nm 6, 22-27; Lapide on Nm 6, 23-27 and Lc 2, 19 and 21; Bernard, *In
circumcisione* I and II, 3. Benedict XVI, 1 January 2012, and Thomas on Galatians
were fetched again and match their registered hashes. Not opened again: Cyril's
*Letter* 1 on mothers and their children, and the Latin of the prayers and the
Preface, which were compared with the studies' descriptions.

### Word count and pace

1,435 spoken words (1,422 at iteration 1), a little over ten minutes at 130 to 140
words a minute. This is an estimate; there was no timed or audible delivery.

### Comparison by script

With the USCCB page for 1 January 2027, fetched again and identical to the copy
recorded in `context.md`, the speech shares no run of five or more words, and the
note only the citation of the first reading.

### Checks run at this iteration

Run after the last change to the speech, the note and the generation record:

- The nineteen checks of the workflow's homily gate, one by one: exit 0 each.
  They are `tools/tpt document-types refresh --check --leaf`,
  `scripts/_proper_study.py check --phase content --edition homily` with the
  gate's requirements, and seventeen content preflights of the homily edition,
  `provenance-matches-run` against this run included.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- `tools/document-schema check`, source and content phases: exit 0 each.
- The house-voice check has no Spanish rules; the Spanish was judged by reading.
- Not run: any web-edition probe and any print build.

## Build-artifacts, proper-study v26, run `71cd26158a656fc3`, iteration 1

Validation of the three source outputs by Claude Opus 5.6 on 31 December 2026,
after the full study, the concise study and the homily were mended and accepted
again. No section, manifest, entrypoint or generation record was changed; this
record is the only file written.

### Results

- `tools/document-schema check --phase content --run-gates`: exit 0, one
  document, three outputs, no error. `tools/document-schema identities`: exit 0;
  content identity `9b8209b14e600476a864598d893fe29e301f098144a874c8cba58ad192c9665e`,
  evidence identity `cea7a6baff14edfb416e4a1bc2d40391cacd15df31c31b07946b4b9d5f9c0de0`,
  the latter as at iteration 0.
- `scripts/_proper_study.py check --phase artifacts --mode source` with the
  requirements of the workflow's gate: exit 0.
- `tools/tpt document-types refresh --check --leaf` on this leaf: exit 0.
- `tools/tpt check-generation-metadata` on each of the three outputs: exit 0.
- Not run here: the comparison with the sealed review values and the strict
  source projection, which belong to the artifact gate.

### Print proofs

No print export was requested. One disposable proof of each edition was typeset
outside the checkout with `tools/print-document`, and every page was looked at
once as an image. This is not a print review.

| Edition | Result | Pages |
| --- | --- | --- |
| Full study | Typesets, exit 0 | 36 |
| Concise study | Typesets, exit 0 | 12 |
| Homily | Typesets, exit 0 | 5 |

The final log of each has no overfull or underfull line, missing character or
undefined reference, and every font is embedded. «yeshu‘ah» (full study, page
18), whose earlier spelling stopped the study at iteration 0, prints, and
«Communicantes» in the table of variants (page 31), then 2.5 points too wide,
fits its column. No text runs into the margin, no heading is parted from its
text, and no line of a longer paragraph stands alone at the head or foot of a
page. The words divided at a line end follow the Spanish rules, or stand in Latin
titles and quotations. The proofs hold no Greek or Hebrew letters: the words from
those languages are transliterated.

Points of layout that remain, none of which stops the print:

- **Full study, page 36.** The rights notice stands alone on the last page. The
  shared closing of the document type is written to prevent this, but the space
  it asks for, three lines, is less than the notice needs.
- **Full study, quotations.** Seven sentences that introduce a quotation end a
  page, with the quotation on the next one, on pages 9, 10, 12, 17, 18, 21 and
  22. The shared quotation environment does not hold the two together.
- **Concise study, page 3.** The date table fills page 2, and its five lines of
  notes stand alone on page 3. The themes are therefore on pages 4 and 5 and the
  commentary begins on page 6, where the print profile asks for 3 to 4 and 5. The
  length, 12 pages, is within the 10 to 12 asked for.
- **Homily, page 5.** The last page holds two references, the revision stamp and
  the rights notice.
- **English in the printed matter.** The date tables and their notes are in
  English, as the pages say; the stamp prints «Last revised (UTC)»; and the keys
  in the table of variants are English words.

## Generate-web, proper-study v26, run `71cd26158a656fc3`, iteration 0

Conversion of the full study by Claude Opus 5.6 on 31 December 2026, for the
independent web review. This is not a review and no inspection is claimed. No
section, manifest, entrypoint or generation record was changed. `reviewed` in
`web-edition.toml`, which dates the declaration, was changed from 30 to 31
December 2026, and `research/web-artifact.json` was written.

### Conversion

- Revision of each edition, all from committed sources: full study
  2026-12-31T07:33:12Z, concise study 2026-12-31T08:32:43Z, homily
  2026-12-31T09:21:31Z.
- `tools/tpt web-edition` on the full study: exit 0. SHA-256 of the converted text
  `5a4865031f59f2683a69236051cacfe40eb5ffcd17c5b0b6d5fa297e5187b6f6`.
- `scripts/_proper_study.py snapshot-web`: exit 0.
- `tools/tpt check-web-edition` on this document: exit 0.
- `tools/tpt web-edition check --leaf`: exit 1, because the document has no release
  record yet; that record belongs to the installation. The concise study and the
  homily were not converted at this stage.

### What was looked at

- Every word of the nine authored sections stands in the converted text in the same
  order, by script; only the column headings of two tables are added, from the
  shared format. The generated date section was read, not compared by script.
- The page was built with the site's own functions in a local copy and opened in
  headless Chromium at 1440, 768, 390 and 320 pixels. The page is never wider than
  the window. There are 72 headings with no level skipped, 4 tables, 55 quotations
  and no repeated anchor; all fourteen `proper-<key>` anchors are present, and the
  79 different links inside the page reach their targets. At 390 pixels and below,
  the tables of texts, comparison and variants scroll sideways in their own box and
  the date table is set in two lines a row.
- The seventeen addresses outside the site each answered with status 200.

### Left as found

- In the four senses of the second interpretation, Bede's quotation belongs to the
  anagogical sense. The page shows it directly after that sense but outside the
  list, without its indentation. The cause is the converter:
  `nest_lists_for_site` in `tools/web-edition` widens the indentation of bulleted
  and numbered items only, not of definitions. Words, order and credit are intact.

## Author-study, proper-study v26, run `71cd26158a656fc3`, iteration 5

A repair by Claude Opus 5.6 on 31 December 2026 of the accepted full study, after
web review iteration 0 found one blocking fault, WEB-001. The concise study, the
homily and every research record except this one were not changed.

### The repair

- **Hebrews 1, 2.** The words «y cuanto ha existido en ellos», which Torres Amat
  added, stood inside the brackets that mark words of Scripture not sung at this
  Mass. They now stand after the brackets, in the italics that mark the
  translator's words in the other quotations. The note names both additions, this
  clause and «Jesu-Christo», and says that the clause belongs to the part not sung.

### The same fault, looked for everywhere

The nine Torres Amat quotations set as blocks were compared by script, word for
word, with the registered verse files, and their marked words with the inventory in
`research/renderings.toml`. Every other addition was already marked and named or
covered by the note. The Torres Amat phrases quoted within sentences of the full
study, and the one in the concise study (Nm 6, 27), contain no addition; the homily
quotes no translation of the Bible. No argument of the study rests on an added
word, and no sentence states how many additions there are. The page images were not
read again.

### Substantive word count

The note is 24 words longer. The count of iteration 4 does not include the
appointed texts and their notes, and stands: about 9,530 words, and about 12,770
with quotations.

### Checks run at this iteration

Run after the last change to the sections and the generation record:

- `tools/tpt document-types refresh --check --leaf` on this leaf: exit 0.
- `scripts/_proper_study.py check --phase content --edition research` with the
  requirements of the workflow's gate: exit 0.
- Content preflight, research edition, the sixteen checks of the workflow's gate
  one by one: exit 0 each; `provenance-matches-run` against this run: exit 0.
- `tools/tpt check-generation-metadata` on this document: exit 0.
- `tools/document-schema check`, source and content phases: exit 0 each.
- Web-edition probe: exit 0, with the fourteen `proper-<key>` anchors. The
  quotation and its note were read in the converted text. No browser rendering
  was looked at.
- Not run: any check of the concise study or the homily, and any print build.
  `research/web-artifact.json` still describes the page before this repair.

## Derive-synthesis, proper-study v26, run `71cd26158a656fc3`, iteration 5

A comparison by Claude Opus 5.6 on 31 December 2026 of the concise study with the
full study as mended at author-study iteration 5. No line of the concise study
needed a change and none was made. This record is the only file written;
`generation-metadata.tex` has no new line, because nothing was contributed to the
text.

- **Torres Amat's additions.** By script, the quotations of the concise study were
  compared with the 73 registered verse files, and its whole text with the additions
  listed in `research/renderings.toml`. It quotes his Bible once, Nm 6, 27, letter
  for letter, and that verse has no addition. Two listed additions, «reinar» and «es
  el que», are common words that occur in reports of Bede and Cyril and quote
  nothing.
- **Hebrews 1, 2.** The concise study does not contain «y cuanto ha existido en
  ellos», and no sentence rests on it. The table, the themes, the commentary and the
  appendix use the acclamation only for the prophets and the Son, and Cyril's
  fragment for the two births.
- **Cyril on the Name (study review iteration 5, STU-502).** The commentary says that
  the Father gave the Son the name above every name (Flp 2, 9), as the registered
  Greek of *De adoratione* XI does, and does not say that Cyril calls that name
  Jesus. The sentence that joins the Name of Numbers with the Child of Luke is the
  study's own, after the statement that neither Cyril nor Bernard joins the two
  texts. The themes give Cyril only the face that shines.
- The eight block quotations are still identical to the full study's.

The word count of iteration 4 stands: about 5,170 words with quotations and about
4,680 without the block quotations.

Checks, run after this comparison: the nineteen checks of the workflow's synthesis
gate, one by one, `provenance-matches-run` against this run included, exit 0 each;
`tools/tpt check-generation-metadata` on this document, exit 0. Not run: any check
of the full study or the homily, any web-edition probe and any print build.

## Derive-homily, proper-study v26, run `71cd26158a656fc3`, iteration 3

A comparison by Claude Opus 5.6 on 31 December 2026 of the homily and its note with
the full study as mended at author-study iteration 5. No line of the speech or the
note needed a change and none was made. This record is the only file written;
`generation-metadata.tex` has no new line, because nothing was contributed to the
text.

- **Hebrews 1, 2.** The speech recalls only the part that is sung: God spoke to the
  ancients through the prophets and to us in his Son. The note cites the acclamation
  as Heb 1, 1-2. Neither contains «y cuanto ha existido en ellos» or the rest of the
  part not sung, and no sentence rests on it.
- **Torres Amat's additions.** By script, the speech and the note were compared with
  the 73 registered verse files and with the additions listed in
  `research/renderings.toml`. They share no run of five or more words with any verse
  appointed for this Mass; the runs shared with other verses are common phrases. One
  listed addition, «es el que», occurs in the note as ordinary words («que no es el
  que se proclama en la misa») and quotes nothing.
- **Cyril on the Name (study review iteration 5, STU-502).** Neither the speech nor
  the note mentions the name above every name or Flp 2, 9. The note gives Cyril, on
  Lc 2, 21, only that the name of Jesus means the salvation of all nations, as the
  full study does, and lists the joining of Nm 6, 27 with Lc 2, 21 as the homily's own.

The count of iteration 2 stands: 1,435 spoken words, a little over ten minutes at
130 to 140 words a minute, by estimate. The argument and the textual detail on which
it turns are unchanged.

Checks, run after this comparison and before this section was written, on the speech,
note and generation record as they stand: the nineteen checks of the workflow's homily
gate, one by one, `provenance-matches-run` against this run included, exit 0 each;
`tools/tpt check-generation-metadata` on this document, exit 0. Not run: any check of
the two studies, any web-edition probe and any print build.

## Build-artifacts, proper-study v26, run `71cd26158a656fc3`, iteration 2

Validation of the three source outputs by Claude Opus 5.6 on 31 December 2026,
after author-study iteration 5 marked the translator's addition in the quotation of
Hebrews 1, 2 and the three texts were accepted again. No section, manifest,
entrypoint or generation record was changed; this record is the only file written.

### Results

- `tools/document-schema check --phase content --run-gates`: exit 0, one
  document, three outputs, no error. `tools/document-schema identities`: exit 0;
  content identity `cc03d97962e09eff39ca9738cc0ec1b7c9ecedeb137d044d5ef0a514f8b219f1`,
  evidence identity `cea7a6baff14edfb416e4a1bc2d40391cacd15df31c31b07946b4b9d5f9c0de0`,
  the latter as at iterations 0 and 1.
- `scripts/_proper_study.py check --phase artifacts --mode source` with the
  requirements of the workflow's gate: exit 0.
- `tools/tpt document-types refresh --check --leaf` on this leaf: exit 0.
- `tools/tpt check-generation-metadata` on each of the three outputs: exit 0.
- Among the sections, only `sections/05-textos.tex` differs from iteration 1. Since
  the commit that passed the study, Git shows changes in this record and in
  `evaluations/blocking-findings-v1.toml` only.
- These checks ran before this section was written. Not run here: the comparison
  with the sealed review values and the strict source projection, which belong to
  the artifact gate.

### Print proofs

No print export was requested. One disposable proof of each edition was typeset
outside the checkout with `tools/print-document`, and every page was looked at once
as an image, page 6 of the full study and its neighbours at a larger size. This is
not a print review.

| Edition | Result | Pages |
| --- | --- | --- |
| Full study | Typesets, exit 0 | 36 |
| Concise study | Typesets, exit 0 | 12 |
| Homily | Typesets, exit 0 | 5 |

The final log of each has no overfull or underfull line, missing character or
undefined reference, and every font is embedded.

- **Hebrews 1, 2 (full study, page 6).** The part not sung stands in brackets and
  italics, and «y cuanto ha existido en ellos» follows in italics outside them, as
  the note below the quotation says. The quotation and its note are whole on the page.
- **Full study, quotations.** Five sentences that introduce a quotation end a page,
  with the quotation on the next one, on pages 12, 17, 18, 21 and 22.
- **Full study, page 36.** The rights notice still stands alone on the last page.
- **Concise study, page 3.** The notes of the generated date table still run on to
  page 3 and stand alone there, so the themes are on pages 4 and 5 and the commentary
  begins on page 6.
- **Homily, page 5.** The last page holds two references, the revision stamp and the
  rights notice.

## Generate-web, proper-study v26, run `71cd26158a656fc3`, iteration 1

Conversion of the full study by Claude Opus 5.6 on 31 December 2026, after web
review iteration 0 and author-study iteration 5, for the independent web review.
This is not a review and no inspection is claimed. No section, manifest, entrypoint
or generation record was changed. `reviewed` in `web-edition.toml` already had the
date of this day and was left as it stands; `research/web-artifact.json` was written
again.

### Conversion

- Revision of each edition, all from committed sources: full study
  2026-12-31T11:40:24Z, concise study 2026-12-31T08:32:43Z, homily
  2026-12-31T09:21:31Z.
- `tools/tpt web-edition` on the full study: exit 0. SHA-256 of the converted text
  `b17c114d61b229959b0b3bd68355204342f8f12a106fe44b17e19bf6ad692ed3`.
- `scripts/_proper_study.py snapshot-web`: exit 0.
- `tools/tpt check-web-edition` on this document: exit 0.
- `tools/tpt web-edition check --leaf`: exit 1, because the document has no release
  record yet; that record belongs to the installation. The concise study and the
  homily were not converted at this stage.

### Compared with the page of iteration 0

Three lines of the converted text differ, and no others: the quotation of Hebrews
1, 1-2, the paragraph after it, and the revision stamp. The pages rendered from the
two texts differ in the same three places. In the quotation, the brackets now close
after «los siglos», and «y cuanto ha existido en ellos;» follows them in italics, as
the note under the quotation says.

### What was looked at

- The converted text was read once from beginning to end.
- The page was built with the site's own functions in a local copy, without the
  print button and the language links, and opened in headless Chromium at 1440, 768,
  390 and 320 pixels. The page is never wider than the window. There are 72 headings
  with no level skipped, 4 tables, 55 quotations and no repeated anchor; all fourteen
  `proper-<key>` anchors are present, and every link inside the page reaches its
  target. The whole page was looked at as images at 1000 pixels, and the quotation of
  Hebrews also at 390.
- The seventeen addresses outside the site are those of iteration 0 and were not
  asked again.

### Left as found

- Bede's quotation in the anagogical sense of the second interpretation still stands
  outside the list of senses, without its indentation, for the cause given at
  iteration 0. Words, order and credit are intact.

## Publication

31 December 2026. Install-publication, iteration 0, run `71cd26158a656fc3` of
proper-study v26, by Claude Opus 5.6 in a fresh Claude Code session. No finding was
handed to it. It changed no sentence of the study, the concise study or the homily, and
no research record but this one.

**Reviews.** The dispositions are those in the run's own record. The hash is the start of
the SHA-256 that the run records for the last result.

| Review | Iterations | Last result |
| --- | --- | --- |
| Research | 0 and 1 changes required; 2 pass | `1c6c963e484b12c2` |
| Expansive study | 0 and 1 changes required; 2, 3, 4 and 5 pass | `2855e562c5117fb0` |
| Concise study | 0 and 1 changes required; 2 pass; 3 changes required; 4 and 5 pass | `356e5cb4af8cf35a` |
| Homily | 0 changes required; 1, 2 and 3 pass | `a384d3602d36dbac` |
| Source checks before the web page | 0 fail; 1 and 2 pass | `7981c4f2602b3b78` |
| Web page of the expansive study | 0 changes required; 1 pass | `36e2e976975d19fb` |

The inputs of the five reviews were computed before the first edit of this stage and again
with the catalog, the release records and the inspection in place. Both times each of the
five sets was the one that the run recorded for the last pass.

**Web page.** The expansive study was converted again from its committed sources before
anything was edited. The result is the reviewed page byte for byte, SHA-256
`b17c114d61b229959b0b3bd68355204342f8f12a106fe44b17e19bf6ad692ed3`, as in
`research/web-artifact.json`. `web-edition.toml` records the passed web review as the
inspection of that page, with its limits. The web pages of the concise study and the homily
have had no web review; only the converter's checks cover them.

**Release records.** The study, the concise study and the homily each have one, made with
`tools/tpt release-bindings add-publication`, with the status `alpha` under the standing
authorization `perpetual-public-repository-2026`.

**Catalog.** In `es/library/novus-ordo-liturgy.md` the Claude cell of the row «Santa María,
Madre de Dios», until now `Previsto` with a link to the English study, links the three
Spanish web pages for Years A, B and C. The page has one publication marker for this guide,
in Claude's name because ChatGPT is the primary provider. No other cell, row or marker was
changed, and the English catalog was not touched.

**Advisories.** Twelve stand, none of them blocking: three on the research, two on the
study, three on the concise study, three on the homily and one on the web page. One more
finding on the homily was accepted as it is. `evaluations/blocking-findings-v1.toml` has
them all. They are left as they are, because this stage may not change a reviewed text.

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
