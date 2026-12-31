# Production and review record

## Author-study, iteration 0

Authored 30 December 2026 in `proper-study` v26, run `733b18d881ec677a`, seeded
at commit `58af5fc897262fb4825cd99ff26346fcd3760164`, by `claude-opus-5-6` in a
fresh Claude Code harness subagent (dispatched reasoning effort high). The study
is *The Nativity of the Lord, Mass during the Day*, formula `PC-S05-ABC-DAY`,
Lectionary no. 16, for 25 December 2026. The leaf had no earlier study prose. No
research evidence record was changed.

### What the study contains

- **Opening** (`sections/00-opening.tex`): Isaiah's *shall see* and the psalm's
  *have seen*, the standing notice on the study English, the three questions and a
  map of the fourteen appointed texts.
- **Appointed texts** (`sections/05-appointed-texts.tex`): Douay–Rheims
  (Challoner) at every Scripture text, with unappointed words marked; the Latin of
  the two antiphons from the Missal of 1862 and of the Alleluia verse from a hand
  Missal of 1945; Latin incipit and an original description for the prayers,
  Prefaces, *Communicantes* and blessing. The two forms of the Gospel stand under
  their own headings. One `proper-<key>` label stands at each of the fourteen keys.
- **Each text in its setting** (`sections/10-texts-in-setting.tex`).
- **Three interpretations**, under the keys of `research/interpretations.md`,
  each with its own four senses: `word-seen`, `child-king` and `born-of-god`.
- **Comparison**, generated date appendix, liturgical resolution with all fourteen
  branch identifiers, scope appendix and References.

### Bounds observed

- The wording of the United States Lectionary was not read, and the study makes no
  statement about it. Text differences are stated against the Clementine Vulgate
  and the *Nova Vulgata* only.
- *To-day* in Hebrews 1:5 is taken of eternity, on Bellarmine's reason. The birth in
  time is reported under the authors who hold it. Theodoret is not used.
- Three research advisories were left to the next research author, and their faults
  are not repeated: Schuster's remark on the midnight Alleluia is not used;
  Chrysostom's two remarks on *to-day* are given as eternity and *the flesh*; the
  registration headers were not touched.
- The argument from *again* in Hebrews 1:6 is said to need the Greek order, which
  the study text does not have. What rests on the longer Gospel, on one Preface, on
  Eucharistic Prayer I or on the optional blessing is marked where it stands.
- Links between texts that no author makes are the study's own, and the scope
  appendix says which links have authors.
- No reason is given for the choice of any reading or chant beyond what the
  *Ordo* says of the Roman tradition.
- No approved United States English is reproduced. The descriptions of the prayers
  follow the Latin.

### Use of each text in each interpretation

Every declared text is used in the body of each interpretation, before its four
senses. Lines are those of the section files as they stand after iteration 1.

| Text | `word-seen` | `child-king` | `born-of-god` |
| --- | ---: | ---: | ---: |
| Entrance antiphon | 54 | 5 | 14 |
| Collect | 58 | 70 | 20 |
| First reading | 14 | 36 | 34 |
| Responsorial psalm | 5 | 45 | 36 |
| Second reading | 31 | 54 | 91 |
| Alleluia verse | 62 | 130 | 129 |
| Gospel (both forms) | 97 | 134 | 42 |
| Prayer over the Offerings | 91 | 42 | 142 |
| Preface | 46 | 164 | 144 |
| Communicantes | 57 | 71 | 85 |
| Communion antiphon | 145 | 47 | 154 |
| Prayer after Communion | 156 | 165 | 158 |
| Solemn blessing | 141 | 155 | 131 |

### Extent

About 9,200 words of exposition (opening without its map and notice, setting,
interpretations, comparison), of which about 6,900 are in the three
interpretations. The notes to the appointed texts, the printed texts, the map and
the appendices are not counted.

### Checks

The document type was refreshed and checked. The component manifest check (scope and
content phases), the generation-record check, the content preflight, the
provenance check against this run, the content-phase source check and a trial web
conversion were run on this leaf and passed. Quotations from English translations
were compared by program with the bound passages, and three of Ambrose and Gregory of
Nyssa with the registered translations; the Douay–Rheims passages were set from the
tracked Challoner text by program. Renderings of Latin authors are the study's own.
No PDF was built and no page was looked at in a browser.

## Author-study, iteration 1

Repaired 30 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude
Code harness subagent (dispatched reasoning effort high), against the three
blocking findings and two advisories of the first cold study review. Only the
study changed: `sections/10-texts-in-setting.tex`, `20-word-seen.tex`,
`30-child-king.tex` and `40-born-of-god.tex`. No research evidence record was
changed.

### Findings

- **STU-001.** Augustine now calls Christ an angel because he brought a message, and
  Lord of the angels because he is the Word of God made flesh (*Tractates on John*
  24.7).
- **STU-002.** Bellarmine's *actual faith* is explained as faith in use, and the
  believers whom he blames have the gift of faith and leave it unused.
- **STU-003.** The statement that a first child is so called because others come after is
  gone. Cyril's own explanation of *firstborn* stands in its place (*Homilies on
  Luke* 1).
- **STU-004, STU-005** (advisory). Three links between texts are now worded as the
  study's own, and Jerome is said to explain the runner's peace, not to go straight
  to the child.

### Other sentences repaired for the same causes

- Aquinas on the purgation of sins (*Super Hebraeos*, c. 1, lect. 2): the loss of God's
  likeness and of the inheritance is his reason, and had been given as the study's.
- Aquinas on the adoring angels (lect. 3): he argues that the one adored is their Lord.
  The study had made him say that they adore because he is God.
- Chrysostom on *power* (*Homilies on John* 10): the zeal needed is one of his reasons,
  not the only one.
- Aquinas on the sight of God (*Super Ioannem*, c. 1, lect. 11): no created mind knows
  God as fully as he can be known. The study had said that the blessed never see to
  the end of him.
- *He has no army*, and *because God has done something new*, were the study's own
  general statements. The first is replaced from Cyril's explanation of the shoulder,
  the second by the psalm's words.
- The runner who reports that the enemies are taken is added from Cyril (*In Isaiam*
  V.1), where the study had said that the psalm shows how the peace was won.

### Extent and checks

The study is about 170 words longer, nearly all of it in the three interpretations.
Sentences that give an author's reason were compared with the bound texts, or with the
registered translations and Latin, and not with the research summaries. English
quotations were compared again by program with the texts. The document-type,
component (scope and content phases), generation-record, content-preflight,
run-provenance and content-phase source checks and a trial web conversion were run
again on the leaf and passed. No PDF was built and no page was looked at in a browser.

## Derive-synthesis, iteration 0

The concise study was written from the accepted expansive study. The expansive study,
the research evidence records and the source records were not changed.

### What was written

- `sections/concise/01-inventory.tex` and `02-overview.tex` (page 1): the fourteen texts
  in the order of the Mass, with their options, and the four overview rows.
- `sections/concise/04-themes.tex` (pages 3 and 4): the texts in order, ending with the
  three questions.
- `sections/concise/10-commentary.tex` (from page 5): the three interpretations compared
  at eight places in the texts, with a closing table of their four senses.
- `sections/concise/90-apparatus.tex`: scope note and References.
- `[document.synthesis]` in `publication.toml`; `synthesis.tex` and the generated page 2
  by `document-types refresh`.

### Texts used by each interpretation in the commentary

| Text | Seen by all the ends of the earth | A child's shoulder | Born of God |
| --- | --- | --- | --- |
| Entrance Antiphon | the child as what is seen | the shoulder | *nobis* |
| Collect | | his share in our manhood | the two works |
| Isaiah 52 | watchmen, arm, ends of the earth | God reigns, peace | the ruins restored |
| Psalm 97 | *have seen* | victory song, kingdom | new song, verse 2 |
| Hebrews 1 | the prophets, the brightness | the heir, *to-day*, the angels | *to-day*, Firstborn |
| Alleluia verse | the great light | the Gentiles called | |
| Gospel | the glory; 1:18 where read | *his own* | 1:12-14 |
| Prayer over the Offerings | | peace made complete | |
| Preface | I, II | II | III |
| Communion | *have seen* | | eating and drinking |
| Prayer after Communion | sight of God | life under the King | immortality |
| Blessing (optional) | news to others | | |

The *Communicantes* is treated in the themes only.

### Advisories of the last study review

The five places noted as advisory in the accepted study (STU-006 to STU-010) are stated
here as that review asks: John the Baptist comes in once before the incarnation is told
and once after it; Cassiodorus quotes Isaiah's promise in the words of Luke 3:6;
Chrysostom's *as far as human reasoning goes* is kept; Rupert's chain of texts is
credited in the scope note; and the limit on *to-day* in Hebrews is stated as a fact.

### Extent

- About 6,100 words of exposition (themes 1,480, commentary 4,640 with its table); about
  8,200 in all with the map, overview and appendix. This is above the profile's rough
  figure of 4,500 and below the accepted concise study for 1 January.
- Page fit is an estimate from the word counts of that study and not a proof: about 12
  pages in all. No page was built or looked at.

### Checks

- Every English quotation was compared by program with the bound texts or the
  Douay-Rheims. Two were not in the compared set and were looked up at their registered
  witnesses: Ambrose on Psalm 118 and Chrysostom on Matthew.
- Reports of authors were compared with the expansive study and most of them again with
  the held texts. For Benedict XVI the wording follows the registered record.
- Runs of twelve or more words shared with the expansive study outside quotations were
  looked for by program and rewritten, except titles, loci and the lines of the map.
- `document-types refresh --check`, `check-proper-components` (scope and content),
  `check-generation-metadata`, `check-content-preflight` (synthesis edition, whole leaf,
  and run provenance), `_proper_study.py check` (content phase, synthesis edition,
  source mode) and a trial web conversion passed.
- No native print, public site, test suite or browser product was run.

## Derive-synthesis, iteration 1

Repaired 30 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), against the three blocking findings
and six advisories of the first cold review of the concise study. Only
`sections/concise/01-inventory.tex`, `04-themes.tex`, `10-commentary.tex` and
`90-apparatus.tex` changed. The expansive study and the research evidence were not changed.

### Findings

- **SYN-001.** The Collect, the Prayer over the Offerings, the three Prefaces, the
  *Communicantes*, the Prayer after Communion, the blessing and the Alleluia verse are
  described again from the Latin, in the third person, in the map, the themes and the
  commentary. The commentary no longer says that it gives the Collect's words.
- **SYN-002.** Chrysostom now argues from *He was in the world: and the world was made by
  him* (John 1:10), which is what he quotes (*Homilies on Hebrews* 3).
- **SYN-003.** At Communion the people see what looks like bread, and know by faith whom
  they receive.
- **SYN-004 to SYN-009** (advisory). The scope note limits its caution to the Hebrew;
  the unnamed image of a day without morning or evening is gone; Bernard's likeness to
  Augustine is stated beside his likeness to Chrysostom; Psalm 97:2 is quoted as the
  Douay-Rheims divides it; the deacon is named at the mixing of the water and wine; and
  one of the four statements about God's more wonderful work is cut.

### Other sentences repaired for the same causes

- The Collect is said to go farther than Cyril's phrase, as the expansive study has it,
  and not to ask for more than Cyril.
- Jerome (*Against Jovinian* II.29) says that we are made one body with Christ by eating
  his flesh and drinking his blood. The concise study had made him say it of passing from
  the flesh into the Word.
- Chrysostom (*Homilies on John* 10) says that nobody can take from us the *power* to be
  God's children. The concise study had seemed to say it of the image stamped in baptism.
- Cyril's runner (*In Isaiam* V.1) does not come to a city at war; that was added.
- The arm that is *revealed* is the Greek text's, which Cyril and Jerome both read.

### Extent and checks

- The four files are 16 words shorter in all: the themes about 1,440 words and the
  commentary about 4,650 with its table.
- The text was compared by program with the registered file of the 2011 United States
  altar book (hash matched) at this Mass, the Prefaces, the *Communicantes* and the
  blessing. The English of the priest's prayer at the mixing and of the Alleluia verse
  was compared from memory. No run of six words or more is shared except Scripture in the
  Douay-Rheims and titles.
- Every quotation of Scripture that the concise study says an author makes, and the
  reports of the authors, were compared with the authors' texts. The Latin of Leo's
  *Sermon* 29.3 and Benedict XVI's homily were read on their web pages; Leo's *Sermons*
  21 and 26, Ephrem's first hymn, Tertullian and Cyprian in the same translations on
  another web site.
- `document-types refresh --check`, `check-proper-components` (scope phase, and content
  phase for the synthesis edition), `check-generation-metadata`, `check-content-preflight`
  (synthesis edition, whole leaf, and run provenance), `_proper_study.py check` (content
  phase, synthesis edition, source mode) and a trial web conversion passed.
  `check-proper-components` for the content phase of the whole leaf fails, because the
  homily has not yet been written.
- No native print, public site, test suite or browser product was run.

## Derive-synthesis, iteration 2

Repaired 30 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code
harness subagent (dispatched reasoning effort high), against the one blocking finding and
two advisories of the second cold review of the concise study. Only
`sections/concise/10-commentary.tex` and `90-apparatus.tex` changed. The expansive study
and the research evidence were not changed.

- **SYN-010.** Cassiodorus is no longer set against Saint Luke. Luke 3:4-6 gives *all
  flesh shall see the salvation of God* as Isaiah's, and so does Cassiodorus (on Psalm
  97:3-4, Latin). The commentary and the scope note both say so. The rest of the concise
  study was read for a verse credited to one biblical book that the book itself quotes
  from another; none was found.
- **SYN-011** (advisory). The scope note says that the reference Is 9:5 is from the
  published changes for the 2008 reprint, and that the approved English was read in an
  electronic copy whose printing could not be identified. The list of changes is in the
  References.
- **SYN-012** (advisory). Bellarmine's report ends before the study's own conclusion about
  preaching begins.
- To keep the length, a few phrases of the scope note were shortened: the Lectionary's
  full title (it stands in the References), the sentence on the full study, the one on the
  descriptions of the prayers, and the remark that Rupert goes further than the other
  authors.

The extent is unchanged: the themes about 1,430 words and the commentary about 4,570 with
its table. The checks of the concise study's preflight passed on this text. No native
print, public site, test suite or browser product was run.

## Derive-homily, iteration 0

Written 30 and 31 December 2026 in `proper-study` v26, run `733b18d881ec677a`, by
`claude-opus-5-6` in a fresh Claude Code harness subagent (dispatched reasoning effort
high), from the two accepted studies, which were not changed. No research evidence record
was changed.

### What the homily preaches

- `sections/homily/10-homily.tex`: the third interpretation, `born-of-god`, for an adult
  parish assembly. Leo on peace comes from the second, `child-king`. They are compatible
  because Leo rests his appeal on John 1:13 itself (*Sermon* 26.5).
- **What changes in the hearer's understanding, and the detail that changes it.** A person
  who came for the story of Christ's birth hears that John tells our birth first. The
  detail is the order of John 1:13 and 1:14: *of God* is followed at once by *And the Word
  was made flesh*. Bede gives the reason for the order in a homily on this Gospel for
  Christmas Day.
- **Texts joined.** John 1:1-3, 10-14; Hebrews 1:2-5; Isaiah 52:7-9; the Collect, with the
  priest's prayer at the mixing of the water and wine; the Prayer after Communion.
- **Gospel.** Verses 1-5 and 9-14 only, so it stands with either form. It names no
  antiphon, psalm, Preface, Eucharistic Prayer or blessing. If the readings of another
  Christmas Mass are used, it does not fit.
- **Response asked.** One: before the day is over, tell a person with whom one is not at
  peace that one wants the quarrel to end.

### Sources read again for it

- Bede, *Homilies* I.7, on John 1:12-14: the Latin of the checked passages bound to this
  leaf, and the whole comment on these verses in the bound machine text of PL 94. Every
  report of Bede in the speech is from the Latin.
- Leo, *Sermon* 26.5: the English bound to this leaf, and the Latin in the online data file
  of the Migne text fetched on 30 December 2026. Its SHA-256 begins `e736537a` and matches
  the artifact registered on 27 December, not the earlier file `86b255bf` that this leaf
  binds for Sermons 25, 29 and 30. The research owner may wish to bind it for 26.5.
- Augustine, *Tractates on John* 2.13 (English) and 2.15 (Latin), and *De peccatorum
  meritis* II.38 (English), and Chrysostom on Matthew 2.2 (English): for the note only.
- Jerome on Isaiah 52:9 (English), for the burned city. Cyprian's *Letter* 63.13 is named
  in the note only, from the studies; no Latin of it is bound, and the speech does not
  report him.

### Extent and checks

- Spoken text: 1,330 words, an estimated 10.2 to 11.1 minutes at 130 to 120 words a minute.
  This is arithmetic; no delivery has been timed. The text was read through silently for
  sense and sentence length, and not aloud.
- The speech was compared by program with the English of the Collect, of the prayer at the
  mixing of the water and wine and of the Prayer after Communion, given from memory: no run
  of four words is shared. The United States Lectionary was not read.
- The checks of the homily's preflight were run on this text. No native print, public site,
  test suite or browser product was run.

## Derive-homily, iteration 1

Written 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), against the first cold homily review: one
blocking finding and six advisories. The studies and the research evidence records were not
changed.

- **HOM-001, blocking.** The speech no longer says that the Father has not adopted people who
  quarrel. It says that he has adopted those born of God as his heirs, and that his heirs are
  to be of one mind and one love; it adds Leo's next sentence, *Ad unam reformatos imaginem
  oportet animam habere conformem*. Leo's English was read in the bound passage, and his Latin
  in the tracked machine text of PL 54. The note gives both sentences whole and says how the
  speech takes them.
- **The same fault elsewhere.** Every sentence of the speech was read as if heard alone, for a
  condition, a denial or an *only* that would put a baptized person outside. No other was
  found.
- **HOM-002.** One sentence after Bede's, in the preacher's voice, names confession as the way
  back after a long time away. The note records it as the Church's teaching.
- **HOM-003.** Two sentences from Jerome on Isaiah 52:9, read in the bound English: the ruins
  were restored after the Word was made flesh and dwelt among us, and the city is the Church
  of those who would believe through the apostles.
- **HOM-004, HOM-005, HOM-006.** Hebrews 1:5 names the persons, and the last paragraph returns
  to this Mass before it speaks of the prayer. The mixing of the water and wine is taken out
  of the list of the homily's own links. The Latin in the note has English beside it, and the
  note says that the translations marked Claude are by an artificial-intelligence model.
- **HOM-007.** Left to the research owner: Leo's *Sermon* 26.5 is still bound in English only.

The response asked of the hearer is unchanged. The spoken text now has 1,397 words, an
estimated 10.7 to 11.6 minutes at 130 to 120 words a minute, in place of the figures given
under iteration 0. This is arithmetic; no delivery has been timed, and the text was read
through silently and not aloud. The checks of the homily's preflight were run on this text.
No native print, public site, test suite or browser product was run.

## Build-artifacts, iteration 0

Validated 31 December 2026 in the same run by `claude-opus-5-6` in a fresh Claude Code harness
subagent (dispatched reasoning effort high), at commit
`00526fa2c4877e53bd518d1f134f8ea9bfb27879`. The studies, the homily, the generated files, the
manifests and the evidence were not changed; only this section was added.

### Source outputs

- `document-schema check --phase content --run-gates`: 1 document, 3 outputs, no schema errors.
  Content identity `52332f18b6942e69`, evidence identity `2cae087f42413f6e` (first 16 digits).
- `document-types refresh --check` and the source-mode `artifacts` phase of
  `_proper_study.py check` passed.
- The four review seals (research, study, synthesis, homily) compute. No sealed file differs
  from the commit that recorded its review's acceptance (`f3fe9b2f73`, `1602dc9e48`,
  `43d808b16b`, `00526fa2c4`). This compares files with Git, not with the engine's stored seals.
- The strict source projection was left to `artifact-gates`.

### Trial print of the three outputs

The packet asks for no print export. All three were typeset with `print-document build` so that
the layout could be seen. Every page was looked at as an image at 100 dots an inch, by the same
worker that built them. That is not the independent review that a printed edition needs.

| Output | Pages | PDF SHA-256, first 16 digits |
| --- | ---: | --- |
| Study | 30 | `223c56a0373210ff` |
| Concise study | 13 | `e0763a1037a70308` |
| Homily | 4 | `0b9238e2d5b77399` |

Fonts are embedded and references are settled in all three.

- **The concise study does not meet the print limits.** The two closing lines of its Scriptural
  Date and Location page fall on a page of their own, page 3. The themes then stand on pages 4
  and 5 and the commentary begins on page 6, and the whole is 13 pages where the profile allows
  12. The source is the generated page and its table, which has twelve passages.
- A trial outside the checkout put the page right without a change of text: in the `opening`
  region of `[document.synthesis]`, no paragraph space on that page and one more line of height
  after the table. The result is 12 pages with every marker in its place. It was not applied,
  because it changes `synthesis.tex`, which the concise study's review seals.
- In the study, one table cell is 2.5 points too wide (`sections/85-liturgical-resolution.tex`,
  the `roman-canon-communicantes` row, page 26), and the last of the first interpretation's four
  senses stands alone at the top of page 14.
- In the study, a quotation inside a quotation opens with a closing mark
  (`sections/40-born-of-god.tex`, line 53, page 18).

No printed edition is accepted by this record.

## Publication

Install-publication stage of `proper-study` v26, run `733b18d881ec677a`, iteration 0, 31 December 2026, by
Claude Opus 5.6 (`claude-opus-5-6`) in a fresh Claude Code harness subagent (dispatched reasoning effort high). No finding was
forwarded to it. It changed no sentence of the study, the concise study or the homily, and no research record but this one.

- **Reviews.** The dispositions are those that the engine's status report gives. The advisories are counted from the commits that
  record each acceptance.

  | Review | Iterations | Advisories left |
  | --- | --- | ---: |
  | Research | 0 to 3 changes required; 4 pass | 3 |
  | Expansive study | 0 changes required; 1 pass | 5 |
  | Concise study | 0 and 1 changes required; 2 pass | 2 |
  | Homily | 0 changes required; 1 pass | 2 |
  | Source checks before the web page | 0 pass | |
  | Web page of the expansive study | 0 pass; 1 pass (see iteration 1 below) | 3 |

  From the commit that accepted the homily (`00526fa2c4`) to this stage, the only files of the leaf that changed are this record, the
  engine's record of findings and the web receipt.
- **Web page.** The expansive study was converted again from its committed sources before anything was edited, and once more after
  `web-edition.toml` was edited. Both times the result is the reviewed page byte for byte, SHA-256
  `635e5490a76f78614f0fafc0a844e98868e8bc17533bf8ce356155087de0499e`, as in `research/web-artifact.json`. `web-edition.toml` records the
  passed web review as the inspection of that page, with its limits: the reviewer looked at a preview made with the site's stylesheet at
  1280, 900 and 500 pixels, and not at a build of the public site. The web pages of the concise study and the homily have had no
  web review. The converter's checks are all that covers them.
- **The date of the declaration.** `web-edition.toml` had no `reviewed` date, and its check failed without one (advisory WEB-02). It now has
  31 December 2026. The declaration was read again for this: the check finds no construct that would make the study unfit for a web page.
  That date, unlike the inspection, is among the inputs that the engine seals for the web review. The seal of the web review computed after
  this stage therefore differs from the one computed before it, though the page is the same. The engine is expected to ask for the web
  review again on that account. The seals of the research, the study, the concise study and the homily are unchanged.
- **Release records.** The study, the concise study and the homily each have one, made with the repository's release tool, with the
  status `alpha` under the standing authorization `perpetual-public-repository-2026`. The maintainer's decisions of 16 and 23 December
  2026 for this Mass are in `guidance/liturgy/propers-production-plan.md`.
- **Catalog.** In `library/novus-ordo-liturgy.md` the Claude cell of the row for the Nativity of the Lord, which had the Vigil only, now also
  links the three web pages under Day. The page has one publication marker for this Mass in Claude's name. In the Spanish catalog,
  `es/library/novus-ordo-liturgy.md`, the Claude cell of the same row gives the Day as planned (`Previsto`), with a link to the English
  study. No other cell, row or marker was changed.
- **Advisory WEB-01.** The quotation inside a quotation that opens with a closing mark (`sections/40-born-of-god.tex`, line 53) is left as it is,
  because this stage may not change a reviewed text.
- **Print.** No print export was asked for, and none was made. The faults that the trial print showed, under Build-artifacts, stand.
- **Checks.** These passed on this leaf: the publication phase of the three-document check, the conversion of all three web pages with every
  fidelity check, the check of the web declaration, the document schema with its owning gates, the document library, the release bindings and
  the comparison of the two catalogs' structure. The release check of this guide (`public-alpha check`) gave no verdict, because it needs
  the shared browser data, which are not built in this checkout. The checks of the whole site come after this record.

### Iteration 1

Install-publication stage of the same run, iteration 1, 31 December 2026, by Claude Opus 5.6 (`claude-opus-5-6`) in a fresh Claude Code
harness subagent (dispatched reasoning effort high). It changed only the three inspection fields of `web-edition.toml` and this section.

- **Why the page was reviewed again.** The first installation, above, added the `reviewed` date to `web-edition.toml`. That date is part of what
  the web review seals, so the first web review no longer counted. The page was made again and came out byte for byte the same, SHA-256
  `635e5490a76f78614f0fafc0a844e98868e8bc17533bf8ce356155087de0499e`.
- **The new verdict.** A second independent web review (iteration 1) passed the page with three advisories and nothing blocking.
  `web-edition.toml` now records this review, with its limits, in place of the first. WEB-02, the missing date, is met. WEB-01 stands. WEB-03 and
  WEB-04 are new and concern `sections/90-apparatus.tex`: what the References and the Rights paragraph say of the New American Bible, Revised
  Edition, and the edition of Haydock's notes. All three wait for the study's next revision, because this stage may not change a reviewed text.
- **What was confirmed.** The three release records, the catalog rows in English and Spanish and the one publication marker stand as the first
  installation made them. The study was converted once more and gave the reviewed bytes. The seals of all five reviews are the same before
  and after this stage's edits.
- **Checks.** The release check of this guide, which had given no verdict for want of the browser data, now has them and passes. The
  publication phase of the three-document check, the conversion of all three web pages, the check of the web declaration, the document schema
  with its owning gates, the document library and the release bindings pass too. The checks of the whole site are still to be run.
