# Production and review record

## Author-study, iteration 0

30 December 2026. Run a137535a83628327 of proper-study v26, seed commit
aebb0bf7338833ec2d65165dabd62c6e09fc3f53. Author: Claude Opus 5.6, in a fresh
Claude Code session. No review has been made of this text.

**What was written.** The expansive study in Spanish (es-US): the opening and map
of the ten appointed texts; the Latin of the Missal with Torres Amat and a
description of each oration and of the Alleluia; each text in its setting; three
interpretations of the whole Mass with their four senses; a comparison; the
scope appendix and Referencias. With it, `publication.toml`,
`proper-components.toml` (synthesis and homily components declared, not
written), `format.tex`, `web-edition.toml` and `generation-metadata.tex`. The
entrypoint and the date appendix were generated from the declaration.

**Size.** About 10,200 words of exposition (opening, settings, interpretations and
comparison), 1,700 in the section of appointed texts and 1,600 in the apparatus.

**Bounds kept.**

- The orations, the Alleluia and the chants adapted from Scripture are described
  in the third person, never translated.
- Ps 79:3b, Ps 23:8-10 and Mt 1:22-25 are not sung or read in this Mass. Where
  an author argues from them, the study says so.
- Joseph's thought is given as three answers with their authors. Cyril is cited
  for the suspicion on Hab 3:2 only.
- Gregory of Nyssa's first entrance is said to come from an Ascension sermon, and
  no claim is made that the Offertory was chosen because of him.
- Schuster and Justin were read in English and are paraphrased. Cassiodorus's
  Spanish has unresolved rights and is paraphrased.
- Links between texts that no named author makes are listed in the scope
  appendix as the study's own.

**Quotations.** Every block quotation names a key of `renderings.toml`. A script
compared each one with the words recorded there; the Torres Amat passages were
also compared, letter for letter, with the bound chapter text.

**Mended before submission.** Sentences in the body that told what the study had
read, or named its own synthesis, were restated as facts about the Mass or the
authors, and their limits moved to the scope appendix. Quotations and reported
arguments that stood without a work and locus were given one.

**Checks.** Run on this leaf alone, after the last change to the prose:
`document-types refresh --check`; the research-mode content check of
`scripts/_proper_study.py`; the thirteen named content-preflight checks;
`check-generation-metadata`; and the web conversion probe. All passed.
`tools/document-schema check --phase source` reports one error, that
`synthesis.tex` does not exist. A schema-2 leaf is expected to have it, and its
own stage writes it. The web page was converted but not inspected in a
browser, and no PDF was made.

## Author-study, iteration 1

30 December 2026. Run a137535a83628327 of proper-study v26. Repair by Claude
Opus 5.6, in a fresh Claude Code session, after study-review iteration 0 (four
blocking findings, six advisory) and the research as corrected since. The text
as repaired has not been reviewed.

**The ten findings.**

- *STU-001.* On Rm 1:4 Augustine speaks of the Lord himself, as man. Aquinas is
  given his own answer: the person of Christ is predestined, and not the human
  nature, insofar as he exists as man. The application to the faithful no longer
  suggests a man who was there before the union.
- *STU-002.* The seven links are marked as the study's own or given back to the
  text. The same fault was looked for in all three interpretations and mended at
  the opening of the first; at the four names, the Collect, the manna, the
  Secret and the Offertory there; at the Offertory, the angel's explanation, the
  three texts on "his people" and the Secret in the second; and at the census,
  the signs in the Epistle and Gregory's first entrance in the third.
- *STU-003.* The comparison gives no reason for the choice of texts and does not
  rank the interpretations.
- *STU-004.* Schuster is cited from *Liber Sacramentorum* II (1933), pp. 150-151,
  and Justin from the Spanish of Ruiz Bueno. Both are paraphrased.
- *STU-005 to STU-010.* Ambrose's reasoning is given; the collation note is in the
  appendix only; the Cassiodorus reference says what was done; Origen is named,
  with his condemnation; Chrysostom is quoted as recorded and cuts are marked; the
  two awkward sentences are rewritten.

**What the research changed.** Joseph's title has a section of its own: Augustine
in his own name, Bernard's denial beside it, then Jerome, Bede and John Paul II.
Also mended: the resurrection is a proof in Chrysostom's name only; Irenaeus and
Augustine's early exposition are told apart; Bernard's throne is not earthly; the
"us" of Bernard III.10 is no longer made to speak of Communion; Jerome's limit on
"all flesh" is stated; Durandus also admits the morning taken literally; the angel
does not correct Joseph in Jerome or Bede; Bellarmine, Chrysologus and Chrysostom
are reported more exactly.

**Size.** About 10,900 words of exposition (opening, settings, interpretations and
comparison), 1,600 in the section of appointed texts and 1,800 in the apparatus,
by a script that counts words after removing commands.

**Limits.** The bound passages of the authors named in repaired sentences were
reread. Aquinas on Romans 1 and Schuster were read in copies fetched by the
study review; Aquinas on Psalm 23 and Redemptoris custos 7 and 21 in copies whose
SHA-256 equals the record. Chrysostom's text is digital and was not compared
with a page image.

**Checks.** Run on this leaf alone, after the last change to the prose:
`document-types refresh --check`; the content check of
`scripts/_proper_study.py` for the research edition; the seventeen named
content-preflight checks of the study stage; `check-generation-metadata`; the
web conversion; `git diff --check`. All passed.
`tools/document-schema check --phase source` still reports that `synthesis.tex`
does not exist. The converted page was not inspected in a browser, and no PDF
was made.

## Author-study, iteration 2

30 December 2026. Run a137535a83628327 of proper-study v26. Repair by Claude
Opus 5.6, in a fresh Claude Code session, after study-review iteration 1 (three
blocking findings, six advisory). The text as repaired has not been reviewed.

**The nine findings.**

- *STU-011.* Augustine (*Epistula* 153, 9) no longer says that the angel came
  because Joseph was just. The reasons that the study credits to an author were
  reread for the whole study. Four more were corrected: why few have the
  knowledge Bernard speaks of (*In vigilia Nativitatis* III, 3); his lamp, which
  shines, with nothing said of outward light (III, 4); Chrysostom's argument from
  the angel's words and not from the name alone; and Isaiah's words, which for
  Chrysostom (*In Matthaeum* 10) announce how far the Gospel will reach.
- *STU-012.* The formula "puede" with an infinitive is gone from the links
  between texts. A link stands only with its reason: a shared word, act or
  moment. Dropped: the feast as first light of the eternal day; the sun of
  Chrysostom beside the morning chants; the princes of the Missal as Gregory's
  guardians; the three interpretations read in order.
- *STU-013.* The teaching on the marriage follows Augustine, Bernard, Jerome and
  Bede: Leo XIII, *Redemptoris custos* 7 and Aquinas (*Summa Theologiae* III, 29,
  2), then *Redemptoris custos* 21 on the fatherhood. All are paraphrased. The
  comparison agrees. The study now also says that the Church confesses Christ as
  Son of God from eternity, where it reports the views on *praedestinatus*.
- *STU-014 to STU-016, STU-018, STU-019.* Repaired as the review asked. Bede on
  Lk 3:6, who repeats Gregory, is no longer cited.
- *STU-017.* The five short quotations are now given without quotation marks.
  `research/renderings.toml` belongs to the research stage and was not changed.

**Size.** About 10,750 words of exposition by a script that removes commands; the
same script counts 11,030 in the text as reviewed.

**Limits.** The bound passages behind the author's reasons were reread.
*Redemptoris custos* and Aquinas on Romans 1, Psalm 23 and Matthew 1 were read in
copies whose SHA-256 equals the record. Cassiodorus and Schuster were not reread:
the study says of them what `research/scope.md` records. Chrysostom's digital
Greek has faults of optical reading and was not compared with a page image.

**Checks.** Run on this leaf alone, after the last change to the prose:
`document-types refresh --check`; the content check of
`scripts/_proper_study.py` for the research edition; the content-preflight checks;
`check-generation-metadata`; the web conversion; `git diff --check`. All passed.
`tools/document-schema check --phase source` still reports that `synthesis.tex`
does not exist. The converted page was not inspected in a browser, and no PDF
was made.

## Derive-synthesis, iteration 0

31 December 2026. Run a137535a83628327 of proper-study v26. The concise study,
written by Claude Opus 5.6 in a fresh Claude Code session from the accepted
expansive study. No review has been made of this text.

**What was written.** `sections/sintesis/`: the map of the ten texts; the four
senses; the themes of the Mass in its order; a commentary under six questions
(what is known on the eve; why Joseph meant to leave Mary; Son of David and Son of
God; which morning, and who will see; which gates; the bread of the eve); the scope
note and Referencias. `[document.synthesis]` was declared in `publication.toml`,
and `synthesis.tex` and the date page were generated from it. The expansive study
was not changed.

**What was chosen and left out.** Ambrose, Hilary, Justin, Cyril and Rabanus on
Joseph, Jerome and Bede on Joseph's titles, Chrysostom and Irenaeus on "all flesh",
Aquinas on the gates, and Durandus are in the expansive study only.

**Bounds kept.** Nothing is claimed that the expansive study does not claim. Where
saints differ (Joseph's reason, his titles, *praedestinatus*, the morning, "all
flesh", the gates), each is named at his own place, and the teaching of the Church
follows on the marriage, the fatherhood and the eternal Sonship. The links that no
author makes are listed in the scope note.

**Length, by a word count of the source** (macros removed, loci counted, quotation
headings not): map 274, overview 267, themes 1176, commentary 3162; scope note and
Referencias 999. Overview, themes and commentary together: 4605.

**Checks.** The commands of the `synthesis-preflight` stage were run on this text
and exited 0, as did `check-generation-metadata`. A script compared each quotation
with `renderings.toml` and with the expansive study's wording.
`document-schema check --phase source` exits 2 because `homily.tex`, which the leaf
already declares, is not written yet. No PDF was built and no web page was inspected.
The Spanish was read by its author only.

## Derive-homily, iteration 0

31 December 2026. Run a137535a83628327 of proper-study v26. The homily, written by
Claude Opus 5.6 in a fresh Claude Code session from the two accepted studies. No
review has been made of this text, and nobody has delivered or timed it.

**What was written.** `sections/homilia/10-homilia.tex` (the speech) and
`sections/homilia/90-nota.tex` (the note and Referencias). `[document.homily]` was
declared in `publication.toml`, a comment there that named the homily as undeclared was
shortened, and `homily.tex` was generated. The two studies were not changed.

**Argument.** Joseph is told who the child is and is told not to be afraid to receive
Mary. The Collect calls the same Son Redeemer and Judge, and asks that he be seen
without fear. He is received today at the altar, and tonight in a person.

**The decisive detail.** The angel's command is *noli timere accipere Mariam*. Joseph is
told to receive Mary, and the child is the reason. A listener who thinks of
receiving Jesus as something inward hears that Joseph received him by keeping in his
house the woman he had meant to leave. With other readings the argument would lose the
command, its reason, and the prayer about the Judge.

**Relation to the studies.** Mainly the second interpretation, with Bernard on the chant
and the last morning from the first, and David's Son, the King of the Offertory and
Ambrose from the third.

**Beyond the studies.** Chrysostom's explanation of *accipere* (*In Matthaeum* 4, on
Mt 1:20: ἔνδον κατέχειν, she whom God gives into your hands) is in the bound Greek
passage and not in the studies. Mt 25:31-40 and the centurion's words before Communion
are the homily's own. The note lists every link that no cited author makes.

**Length.** 1327 spoken words, by a count of the source, which has no commands: about ten
minutes at 135 words a minute. An estimate, not a timing.

**Sources read again.** In the original, in the bound passages: Augustine, *Sermo* 51,
9-10; Jerome on Mt 1:19; Bernard, *Super Missus est* II, 14 and 16, and *In vigilia
Nativitatis* III, 5 (III, 1-7 also in Spanish); Chrysostom, *In Matthaeum* 4, on Mt 1:20;
Ambrose, *De mysteriis* 53; Rupert III, 13; Honorius IV, 103; Gregory of Nyssa on the
manna. Gregory the Great is used as the accepted study reports him.

**Rehearsal.** The text was read through for sense and for the ear by its author only,
in writing.

**Checks.** The commands of the `homily-preflight` stage were run on this text and exited
0, as did `check-generation-metadata` and `document-schema check --phase source`. A script
found no run of six words in common with the USCCB's Spanish page that has Mt 1:18-24
(18 December 2026). The house-voice check has no phrase rules for Spanish. No PDF was
built and no web page was inspected.

## Derive-homily, iteration 1

31 December 2026. Run a137535a83628327 of proper-study v26. Repair by Claude Opus 5.6, in
a fresh Claude Code session, after homily-review iteration 0 (two blocking findings, six
advisory, one observation). The text as repaired has not been reviewed, and nobody has
delivered or timed it.

**The findings.**

- *HOM-001.* Chrysostom's explanation of «recibir» now stands with his premise, that the
  betrothed Mary already lived in Joseph's house (*In Matthaeum* 4, on Mt 1:18). The
  scene before it says only that Joseph had not yet received her as his wife. The
  conclusion is that, if he left Mary, he left the child too. It holds whether or not she
  already lived there. «Le abrió su casa» and «recibió en su casa a María», which
  supposed that she did not, are gone.
- *HOM-002.* The chant is the Introito, explained once and so named in all five places.
  The Colecta is now explained by its place in the Mass, since in a parish the word also
  means the collection of money. The Gospel is no longer called «la lectura de hoy», and
  the Communion chant is spoken of as a verse.
- *HOM-003 to HOM-008.* Mended: the change of the words of Exodus; what Joseph feared,
  from Chrysostom and Bernard; the eternal morning given to Bernard; Mary of the house of
  David (*Super Missus est* II, 16); the Offertory and the Secret joined to the altar; the
  points of Spanish.
- *Found in the same search.* «Cuando no podía explicarse lo que pasaba» was dropped: for
  Augustine, Joseph thought that he could explain it.
- *The observation* on `research/interpretations.md`, `research/scope.md` and the study
  concerns accepted work of other stages, which was not changed.

**The decisive detail** is still *noli timere accipere Mariam*. The reason that iteration
0 gives, that Joseph received Jesus by keeping in his house the woman he had meant to
leave, is Chrysostom's picture of the scene. What the homily now rests on is common to
both: in receiving her he received the child.

**Length.** 1442 spoken words (1327 in iteration 0), by a count of the source: a little
over ten and a half minutes at 135 words a minute. An estimate, not a timing.

**Sources read again**, in the bound passages: Chrysostom, *In Matthaeum* 4, on Mt
1:18-21; Augustine, *Sermo* 51, 9-10; Jerome on Mt 1:18-25; Bernard, *Super Missus est*
II, 14-16, and *In vigilia Nativitatis* III, 1-5 and 7; Ambrose, *De mysteriis* 53;
Gregory the Great, *Homiliae in Evangelia* 20, 7; Gregory of Nyssa on the manna; Rupert
III, 13; Honorius IV, 103. Chrysostom and Gregory of Nyssa were read in digital Greek
with faults of optical reading, not on the page.

**Rehearsal.** The text was read through from beginning to end by its author only, in
writing.

**Checks.** The commands of the `homily-preflight` stage were run on this text and exited
0, as did `check-generation-metadata`, `document-schema check --phase source` and
`git diff --check`. The house-voice check has no phrase rules for Spanish. The USCCB's
Spanish page with Mt 1:18-24 (18 December 2026) refused a script, so the comparison by
script was not repeated; nine phrases of the retelling were put to the page through a
reading tool, which reported one of four words in common («pensó dejarla en secreto»,
unchanged from iteration 0). No PDF was built and no web page of the guide was inspected.

## Publication

31 December 2026. Install-publication, iteration 0, run a137535a83628327 of proper-study
v26, by Claude Opus 5.6 in a fresh Claude Code session. No finding was handed to it. It
changed no sentence of the study, the concise study or the homily, and no research record
but this one.

**Reviews.** The dispositions are those in the run's own record. The hash is the start of
the SHA-256 that the run records for the last result.

| Review | Iterations | Last result |
| --- | --- | --- |
| Research | 0 changes required; 1 pass; 2 changes required; 3 pass | `ed5aa87c8b810a49` |
| Expansive study | 0 and 1 changes required; 2 pass | `0008e5fdad85cf5f` |
| Concise study | 0 pass | `384ca4f148615e6b` |
| Homily | 0 changes required; 1 pass | `d4c101983ffe01df` |
| Source checks before the web page | 0 pass | `97af5c9c6c70bfc4` |
| Web page of the expansive study | 0 pass | `c53cad3158853fd1` |

The inputs of the five reviews were computed before and after the edits of this stage. Each
of the five sets is the same before and after.

**Web page.** The expansive study was converted again from its committed sources before
anything was edited. The result is the reviewed page byte for byte, SHA-256
`c45b66ee4c6e8d9970eee1f0d6a2e95790fa97ee08656e227679295c5a5048aa`, as in
`research/web-artifact.json`. `web-edition.toml` records the passed web review as the
inspection of that page, with its limits. The web pages of the concise study and the homily
have had no web review; only the converter's checks cover them.

**Release records.** The study, the concise study and the homily each have one, made with
`tools/release-bindings add-publication`, with the status `alpha` under the standing
authorization `perpetual-public-repository-2026`.

**Catalog.** In `es/library/traditional-latin-mass.md` the Claude cell of row 05, until now
`Previsto` with a link to the English study, links the three Spanish web pages. The page has
one publication marker for this guide, in Claude's name because ChatGPT is the primary
provider. No other cell, row or marker was changed, and the English catalog was not touched.

**Advisories.** Nineteen stand, none of them blocking: one on the research, five on the
study, six on the concise study, five on the homily and two on the web page.
`evaluations/blocking-findings-v1.toml` has them all. They are left as they are, because
this stage may not change a reviewed text.

**Print.** No print export was asked for, and none was made.

**Checks.** With the edits in place, these exited 0 for this guide: the publication-phase
check of `scripts/_proper_study.py`, the conversion check of all three web pages,
`check-web-edition`, `document-library check`, `document-schema check --phase content`,
`document-types refresh --check` and, for the whole repository, `release-bindings status`
and `check-generation-metadata`. The public-release check stops in this checkout, because
the browser data have not been built here. With the browser data of another checkout of this
repository it exits 0, and it includes the comparison of the Spanish catalog with the
English one. The checks of the whole site and the deployment come after this record.
