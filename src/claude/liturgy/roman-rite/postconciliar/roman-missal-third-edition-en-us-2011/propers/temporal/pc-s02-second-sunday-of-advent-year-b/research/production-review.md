# Production and review record

## Author-study

Authored 30 November 2026 in `proper-study` v20, run `dcd652c81ff32c02`,
seeded at commit `c644f110294da49f26541e9ad97d9ed4b9d9112d`, at iteration 0,
by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high). The canonical study is *The Second Sunday of Advent,
Year B*, formula `PC-S02-B`: the Second Sunday of Advent of the *Roman
Missal*, Third Edition, for the dioceses of the United States, with
Lectionary no. 5, for the occurrence of 6 December 2026. No prior or carried
finding was forwarded to the stage. The research review's advisories RES-006
and RES-007 and its observations are recorded in
`evaluations/blocking-findings-v1.toml`; how the study observes them is stated
below. No research evidence record was changed at this stage.

### What the study contains

- **Opening** (`sections/00-opening.tex`): Mark's opening and John, the
  standing notice on the study English and on psalm numbering where Scripture
  first appears, the first reading's command to comfort, the psalm, the
  second reading and the prayers in brief, the three questions, and a
  twelve-row map of the appointed texts (the solemn blessing marked optional),
  with the rubrics and the chant options.
- **Appointed texts** (`sections/05-appointed-texts.tex`): the Douay–Rheims
  (Challoner) at every appointed Scripture text, with the words the
  Lectionary does not appoint in brackets (Isaiah 40:6–8; Psalm 84:9d; Luke
  3:4a, 3:5 and the *et* of 3:6; the unused parts of the antiphons' source
  verses); the Lectionary-Latin notes of `propers/verified.md` findings 1–5 at
  Isaiah 40:1, 2, 3, 5 and 9, Psalm 85 (84):9, 11–12 and 14, 2 Peter 3:10 and
  12, and Mark 1:2 and 4; the antiphons by Latin incipit and description, with
  their departures from Isaiah 30:19, 29–30 and Baruch 5:5; 4:36 stated (owner
  findings 1, 2 and 5) and their source verses printed as sources; the Collect,
  Prayer over the Offerings, Preface, Prayer after Communion and solemn
  blessing by incipit, description and short Latin phrases. One
  `\label{proper-<key>}` stands at each of the twelve keys, immediately after a
  heading naming only that text.
- **Each text in its setting** (`sections/10-texts-in-setting.tex`): what the
  books state about the relations (*Praenotanda* 67, 93, 123; GIRM 61–62;
  Universal Norms 39), the three *Ordo* titles, and each text's literary,
  textual and liturgical setting, including the Gelasian and *Hadrianum*
  antecedents of the Collect, Prayer over the Offerings and Prayer after
  Communion (owner findings 6–7) and the historical chant of the Sunday (owner
  finding 8), stated as facts of the texts.
- **Three interpretations**, each its own component, each with a section on
  where it strains and its own four senses, under the lane keys of
  `research/interpretations.md` (the closing sections on the rest of the Mass
  were removed at iteration 1; see below):
  - `voice-before-the-word`, *The Voice before the Word: The Way Made by
    Repentance and Confession*. Carrying authors Gregory the Great, Ambrose
    of Milan, Augustine of Hippo, Jerome. Developed: Gregory, *Hom. in Ev.*
    7.2–3 and 20.2–4, 6; Ambrose, *In Lucam* II.67, 68 (the figure he reports
    from *plerique*, and his own conclusion from it, from iteration 1), 73, 79; Augustine, *En. in Ps.*
    84.9, 14–16; Jerome on Matthew 3:3–4 and on Isaiah 40:3–5; Bede on Mark
    1:8 (his own sentence only); Aquinas on Isaiah 40 and Honorius on the
    Introit as support.
  - `comfort-my-people`, *Comfort My People: Pardon after Judgment, and God
    Who Comes in Person*. Carrying authors Jerome, Augustine of Hippo.
    Developed: Jerome, *In Isaiam* XI (cols. 413–418: the two constructions of
    v. 1; the order of causes with Luke 12:47; the consolers in whom the
    Spirit dwells, with 2 Corinthians 1:3–4; the people of God and Zechariah
    2:10–11; *dimissa* and *solutum*; v. 5; both construals of the herald;
    *Ecce Deus vester*; the shepherd and the lambs); Augustine, *En. in Ps.*
    84.3, 9, 11–13; Jerome on Isaiah 30:19; Aquinas, Durandus and Honorius as
    support.
  - `patience-and-the-day`, *The Patience of the Lord and the Day of God*.
    Carrying authors Bede, Jerome, Gregory the Great, Augustine of Hippo.
    Developed: Bede on 2 Peter 3:8–15 (PL 93 cols. 81–84); Jerome on Isaiah
    30:18, 30:27–30 and 40:10; Gregory, *Hom. in Ev.* 20.7; Augustine, *De
    civitate Dei* XX.18, 24; Aquinas, Rupert and Durandus as support.
- **Comparison** (`sections/50-comparison.tex`): a table and a section on
  agreement and tension; the disagreement of Jerome and Gregory on Luke 3:6
  kept open, and the Jerome–Bede difference on Mark 1:2 named.
- **Generated Scriptural Date and Location appendix**, then the **Liturgical
  Resolution** appendix with the branch IDs of `research/context.md`, the
  **Scope and Qualifications** appendix and **References**.

### Bounds observed

- Augustine's join of Psalm 85:14 to John's cry is presented as resting on
  *via* and *ponet in via gressus suos*, which the Lectionary's Latin shares;
  his *praeibit* is named as his own Latin and nothing hangs on it.
- Jerome's consolers are everyone in whom the Spirit dwells, not the
  Paraclete; his causes are given in his order (the double received, then
  remission, then comfort); the *dimissa*/*solutum* distinction is presented
  as his reasoning on his own two texts, with the Lectionary's *expiata*
  stated; Jerome is not made to say which kind of forgiveness the people of
  God from the nations receives.
- RES-006: Jerome's contrast is reported as he makes it (not Israel, Jacob
  or Judah, the names used elsewhere, but the people of God, into which many
  nations are to be turned), with no "only".
- RES-007: Jerome's two construals of the herald of Isaiah 40:9 are both
  given, the apostles as one of them.
- The Fathers' burning of the works (2 Peter 3:10) is stated as their
  Clementine-type text against the Lectionary's *invenientur*; Bede is not
  credited with any comment on 3:12; the Collect's *festinantes* and the
  *properantes* of 3:12 are set side by side as words of the texts, and from
  iteration 1 the Prayer after Communion is set beside Bede's sentence on the
  passing form of the world as the study's own inference.
- Bede's comments on Mark 1:3–6 are credited to Gregory and Jerome; Bede is
  cited on Mark for his own sentence on 1:8 and for his answer on 1:2.
- Ambrose's figure of John as the Law is presented as what *plerique* say,
  with their reason, followed from iteration 1 by his own conclusion at II.68
  (*Ita Lex et Ecclesiae praenuntia, et gratiae poenitentia est*).
- Jerome's remarks on Hezekiah and on the Jewish reading of Isaiah 30:19, and
  Gregory's sentence in Hom. 20.3 applying the valleys and mountains to two
  peoples, are not used; the scope appendix says so. Augustine's
  speculation on where the saints will be during the fire is not used.
- The medieval commentators (Honorius, Rupert, Durandus) are cited only for
  the two antiphons; the scope appendix says in one clause that their Mass had
  another Collect, Epistle and Gospel.
- No approved United States English of the Lectionary, psalm refrain or
  Missal is reproduced. The descriptions of the orations, Preface and blessing
  were written away from the approved wording and anchored on the Latin
  (*festinantes*, *consortes*, *suffragia meritorum*, *indulgentiae
  praesidiis*, *sapienter perpendere*, *caelestibus inhaerere*). Only the
  Preface's and the blessing's incipits are given in Latin.
- No other Mass of the present Missal is named except the Thursday of the
  Second Week of Advent, which now carries the *Hadrianum*'s Collect, and the
  Advent weekday formularies that repeat two of this Sunday's prayers (owner
  findings 3 and 6).
- No Scripture date appears outside the generated appendix; the study names
  the appendix by title and uses no `\ref`, so the known
  `\ref{sec:date-location}` rendering defect does not arise.

### Verification performed at this stage

Every Douay–Rheims verse printed or quoted was read in the tracked verse files
(Isaiah 30:18–19, 29–30 and 40:1–11; Psalm 84:1–14 and 89:4; 2 Peter
3:3–15; Mark 1:1–8; Luke 3:4–7, 12:37, 12:47 and 14:11; Baruch 4:36–37 and
5:1–7; Malachi 3:1; Matthew 9:2; John 10:14 and 21:15; 2 Corinthians 1:3–4;
Zechariah 2:10–11). The Latin of Gregory (Hom. 7.2–3, 20.2–7), Ambrose (*In
Lucam* II.67, 68, 73, 79), Augustine (*En. in Ps.* 84.3, 9–16) and Bede (on
Mark 1:7–8) was re-read in the tracked electronic texts. The Latin of Jerome
(page images of PL 24 and PL 26), Bede on 2 Peter (page images of PL 93),
Augustine's *City of God* and Aquinas on Isaiah is quoted only as the reviewed
research records give it and was not re-read at this stage. English
renderings of Latin are the author's.

No file or record of another provider's leaf for this identity, their release
or production records, the 1962 First or Second Sunday of Advent leaves of any
provider or their production records, or another worker's directory was
opened at this stage.

### Substantive length and pages

Counted on the section sources with markup removed: opening 1,371 words;
appointed texts 2,982 (of which roughly 1,300 are the printed Douay–Rheims);
each text in its setting 2,239; the three interpretations 3,314, 2,863 and
2,521; comparison 722. Substantive exposition is therefore about 16,000
words, including the Fathers' Latin quoted beside its English, above the
profile's 6,000–10,000 planning range, which is not a quota; repeated
textual notes were removed from the setting section, and reviewers may judge
whether any passage should be cut. The terminal matter adds the liturgical
resolution (895), the scope appendix and References (1,973) and the
generated date appendix.

### Checks and proof

- `tools/tpt document-types refresh --leaf claude/<proper>` generated
  `main.tex` and `generated/scriptural-date-location.tex`; `--check` reports
  current.
- `scripts/_proper_study.py check … --date 2026-12-06 --phase content
  --edition research --require-presentation --require-format
  --require-authority --require-orientation --require-orientation-v3 --mode
  source`: pass.
- `check-content-preflight --edition research`: references-used (26
  entries), identifiers-resolve, bindings-valid (77), restricted-not-reproduced
  (17 restricted, none reproduced), relation-coverage (3 lanes),
  unquoted-not-quoted, structural-meta-labels (103 headings), house-voice,
  chronology-record-current, chronology-annotations-current,
  chronology-claims-supported (13 rows) and provenance-matches-run: all pass.
- Web probe: `tools/tpt web-edition --provider claude --output
  build/tpt-runs/dcd652c81ff32c02/artifacts/author-study-0/web-probe <proper>`
  converted the study; all twelve `proper-<key>` anchors and the section and
  lane anchors are present, and no raw TeX survives.
- Author proof (informal, not a print review): compiled with `pdflatex`
  (three passes, no overfull boxes) in the worker's scratch directory with a
  proof-only revision stamp: 34 physical pages.

## Author-study, iteration 1

Revised 30 November 2026 in the same run, `dcd652c81ff32c02`, at iteration 1,
by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high), against the cold study review's five blocking
findings and three advisories. No research evidence record was changed.

### Findings repaired

- **STU-001.** The three subsections *The rest of the Mass in this light* were
  removed. Each text's contribution now stands in the argument of the Father
  whose reasoning bears on it, with every link between texts stated once in
  the study's own voice with its reason. Placements: in the first
  interpretation, the Entrance Antiphon and Honorius beside Gregory's voice
  that announces; the Collect's *nulla opera terreni actus* beside Gregory's
  bolted door; the Alleluia verse at Gregory's homily on Luke 3:4; 2 Peter
  3:9 beside Ambrose's penance; the Preface's *humilitate carnis assumptae*
  beside Gregory's sandal-strap; the Prayer over the Offerings with Augustine
  84.9 (*de misericordia Dei … non de meritis ipsius*, re-read in the tracked
  Latin); the Prayer after Communion and Rupert on the Communion Antiphon
  beside Jerome on John's food and dress; the solemn blessing's first
  invocation beside Bede on 1:8. In the second, the Prayer over the Offerings'
  *indulgentia* beside Jerome's order of causes; the Gospel's baptism in the
  Spirit beside Jerome's comforters; both antiphons with Jerome on Isaiah
  30:19 and Honorius beside Jerome's people of God; the Clementine
  *evangelizas* of Isaiah 40:9 beside Mark 1:1; the Preface and the Collect's
  *consortes* after *Ecce Deus vester*; the Prayer after Communion beside the
  shepherd who feeds; the blessing's last invocation beside Augustine 84.9;
  2 Peter 3:13 beside the psalm's glory dwelling in the land. In the third,
  Augustine 84.3 and Psalm 85 (84):10 beside Bede on 3:8 (moved from the
  second interpretation); the solemn blessing beside Jerome's blessed who wait;
  the Collect and 2 Peter 3:12 beside Jerome on 30:18 (the former third
  strain, folded into the argument); Rupert and Durandus on the Introit beside
  Jerome on 30:27–30; the Gospel's ending and the Communion Antiphon's future
  *veniet* in Gregory's section; the Prayer after Communion beside Bede on
  3:13; the Preface and the Prayer over the Offerings in Bede's holy vigils.
  The sourced material the finding named (Honorius IV.100, Rupert III.3,
  Durandus VI, Jerome on Isaiah 30:19, Augustine 84.9) stays. Jerome on
  Isaiah 30:19 was removed from *Each text in its setting* so that it has one
  home.
- **STU-002.** File paths, the chronology corpus, "audited", the records
  paragraph and its link-class label, and the retrieval-failure reason were
  removed from the appendices; a plain review fact replaces the records
  paragraph. The Douay–Rheims is cited as Challoner's revision (its
  electronic text names no printing), the Clementine as the text of Migne's
  edition of 1880 and the King James Version as the standard Oxford text of
  1769, as their edition records state. "Vienna corpus" is now the CSEL by
  name, and the identifier line reads "the Year B form of".
- **STU-003.** "Formulary" and "join" no longer appear in the reader prose
  or apparatus; the Missal's rubric for this Sunday, the Missal's Masses, and
  "link" or "connects" stand in their place. Two pointers to the plan ("as the
  interpretation … shows", "as the interpretations below show") were removed.
- **STU-004.** Ambrose II.68 now reports the figure as *plerique*'s, their
  reason, and his own conclusion from it (re-read in the tracked Latin of
  book II). The research records' bound that the figure "should not be
  presented as his own" (`research/interpretations.md`, Reading 1 Limits) is
  narrower than the source and is left for the research owner.
- **STU-005.** The comparison's paragraph credits each Father only to the
  interpretation that uses him and sets no interpretation against a danger it
  already meets; the table cell says that Jerome gives two construals of the
  herald and that the Fathers cited do not differ on it.

### Advisories cleared

STU-006 (Gregory's homily 7 now described in its order), STU-007 (both
denials replaced by the positive claim; the sentence after Bede's quotation
removed) and STU-008 (GIRM expanded in the liturgical-resolution appendix
before the branch table; PL expanded at its first use in *Each text in its
setting*).

### Other changes in the same files

Maxim closers and restatements cut where the repair passed them: "If either is
set aside, the Gospel's two verses pull apart"; "The patience is real, and so
is its limit"; Bede's two peaces restated after the quotation; "The middle one
turns from the way to the end of the way"; the third interpretation's "has
room for both" and its repeat of which interpretation follows Jerome, which
the comparison states. "The centre of the psalm" is now "verse 12".

### Length, checks and proof

Substantive exposition after revision, counted on markup-stripped sources:
opening 1,380; appointed texts 2,937; each text in its setting 2,166; the
three interpretations 3,181, 2,760 and 2,362; comparison 706; about 15,500
words in all. `tools/tpt document-types refresh --check`: current. 
`scripts/_proper_study.py … --phase content --edition research` with the
presentation, format, authority and orientation-v3 requirements: pass.
`check-content-preflight --edition research`: every check passes, and
`provenance-matches-run` passes against this run. Web probe at
`build/tpt-runs/dcd652c81ff32c02/artifacts/author-study-1/web-probe`:
converted, all twelve `proper-<key>` anchors present once, no raw TeX. The
study uses no `\ref`.


## Author-study, iteration 2

Revised 30 November 2026 in the same run, `dcd652c81ff32c02`, at iteration 2,
by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high), against the cold study review's two blocking findings
and six advisories. The repairs are confined to the sentences the findings
name; passages that passed review were not rewritten. No research evidence
record was changed.

### Findings repaired

- **STU-009.** Every psalm citation in the reader prose and the scope
  appendix now gives the Lectionary number with the Vulgate number in
  parentheses, as the opening declares, each correspondence taken from the
  tracked Douay–Rheims psalm-numbering concordance: Psalm 85 (84):9, 10, 12
  and 14 (Vulgate 84:9–14, Hebrew 85, verse numbers agreeing), Psalm 90
  (89):4 (Vulgate 89:1–17 = Hebrew 90:1–17) and Psalm 102 (101):26–27
  (Vulgate 101:2–29 = Hebrew 102:2–29). The Douay–Rheims witness label and
  the section numbers of Augustine's *Enarrationes* keep those books' own
  numbering. The scope appendix's chronology paragraph is now one sentence
  pointing to the generated appendix; its numbering clause, which misdescribed
  the appendix, and its restatement of the appendix's result for Mark 1:4–8
  were cut.
- **STU-010.** Five restatements removed as the finding prescribes: the
  closer after Jerome's Luke 12:47; the paraphrase after Jerome's sentence on
  the comforters; the repeated sentence on Jerome's two Latin texts, with the
  first strain of the second interpretation reduced to the survival of his
  order of causes under *expiata*; the chiastic paraphrase after Jerome on
  Isaiah 30:18; and the second statement of the *exurentur*/*invenientur*
  difference, the second strain of the third interpretation now beginning
  from "that word in verse 10".

### Advisories cleared

STU-011 (the conditional on God's time restated as the account Bede and
Augustine share; the negative result on Bede and 2 Peter 3:12 removed from
the body; the remark on Mark's ending moved out of Gregory's paragraph into a
third strain of the third interpretation, which says where this Mass
proclaims the judgment). STU-012 (*Ecce Deus vester … quem contempsistis in
humilitate venientem* marked as Jerome's exposition of the herald's message).
STU-013 (the Communion Antiphon's future now read with Gregory's joy of the
just at the judgment, the participle note and the second Durandus citation
cut; Rupert's image completed from *De divinis officiis* III.3, re-read in
the tracked PL 170 OCR: *commiserens mater totum hoc officium canit, jamjam
imminere contestans desideranti reditum patris*). STU-014 (Gregory's
formulation credited to him alone in the first interpretation's lead and
literal sense, with Ambrose's body-and-soul answer beside it; the forgiveness
reserved to the coming one credited to Gregory, *Homiliae in Evangelia* 20.2,
not to Mark 1:8). STU-015 (the Gelasian prayer "that replaces it here").
STU-016 ("horizon" replaced by the return from exile of which the prophet
speaks).

### Length, checks and proof

Substantive exposition is essentially unchanged at about 15,500 words: the
second interpretation lost some 60 words and the third gained about 40 with
its new strain. `tools/tpt document-types refresh --check`: current.
`scripts/_proper_study.py check … --phase content --edition research` with the
presentation, format, authority and orientation-v3 requirements: pass.
`check-content-preflight --edition research`: every check passes, and
`provenance-matches-run` passes against this run. Web probe at
`build/tpt-runs/dcd652c81ff32c02/artifacts/author-study-2/web-probe`:
converted, all twelve `proper-<key>` anchors present once, no raw TeX. The
study uses no `\ref`.

## Derive-synthesis

Authored 30 November 2026 in the same run, at iteration 0, by
`claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high), from the expansive study as its second review accepted
it. No prior or carried finding was forwarded; the study-review-2 advisories
STU-017 to STU-021 were forwarded as things not to carry. The stage wrote the
`[document.synthesis]` declaration in `publication.toml`, the five concise
components under `sections/concise/`, the generation record's contribution
line and this section; `tools/tpt document-types refresh` generated
`synthesis.tex` and `generated/scriptural-date-location-page.tex`. The
components and roles in `proper-components.toml` were already declared and are
unchanged. No study section, research evidence record or generated chronology
record was changed.

### What the concise study contains

- **Page 1**: the twelve appointed texts in the order of the Mass (the solemn
  blessing marked optional), with a note on colour, Gloria and Creed, the
  Preface's rubric, chant substitution and the study English; then the four
  overview rows, each author named beside the clause he states.
- **Page 2**: the generated Scriptural Date and Location page.
- **Pages 3–4, The Propers: Themes and Movement**: Mark's opening and the
  *Praenotanda*'s account of Advent readings, the *Ordo*'s three titles; then
  the texts in the order of the Mass with what each says, keeps and omits (the
  Entrance Antiphon in Isaiah 30, the Collect's *occursus*, *festinantes* and
  *consortes*; Isaiah 40 with *Consolamini* against the Douay vocative,
  *expiata*, the desert's punctuation, verse 5, the omitted verses 6–8, the
  herald's two forms and the shepherd; the psalm's unsung first half, its past
  tenses and *in via*; 2 Peter 3 with the scoffers, *exurentur* against
  *invenientur*, *properantes* and verse 15 not read; the Alleluia verse in
  Luke's Greek form and the Gospel, with Jerome on John's food; the Missal's
  prayers, Preface, *Universal Norms* 39, the Communion Antiphon with Baruch
  5:7 and the solemn blessing), ending on the three questions.
- **The Propers: Three Interpretations Compared** (from page 5): the three
  controlling claims; then eight questions at which the interpretations meet:
  "unto remission of sins" (Gregory 20.2 and 7.3, Ambrose II.79 and II.68,
  Jerome's comforters, Bede on Mark 1:8 with the solemn blessing); the way and
  the heart (Gregory 7.2 and 20.3–20.6, Ambrose II.73, Augustine 84.14–84.16
  with his step resting on *via* and *ponet in via*, not on *praeibit*, Jerome
  on Matthew 3 and Isaiah 40:3–5, Aquinas; the objection of human labour);
  "double for all her sins" (Jerome's ordered causes and Luke 12:47, Aquinas,
  *dimissa* against *solutum*, *expiata*, "my people" and the nations, Jerome
  on Isaiah 30:19, the Prayer over the Offerings with Augustine 84.9 and Bede
  on 2 Peter 3:14); Psalm 85 (84):12 in Augustine's two explanations and 84.12;
  "Behold your God" (Jerome's both readings of the herald, *evangelizas* and
  *Initium Evangelii*, Jerome's own expansion, the shepherd, Jerome on Isaiah
  30:27–30, Rupert, Durandus and Honorius on the antiphon); Luke 3:6 (Jerome
  against Gregory 20.7, with Aquinas giving both; the warning Mark lacks;
  *salutare* in the response); the Lord's patience (Bede on 3:8–9 and 15,
  Jerome on Isaiah 30:18, *properantes* and *festinantes* answered as an
  inference); "what manner of people" (Augustine, *De civitate Dei* XX.18 and
  XX.24 with Psalm 102 (101):26–27, Bede's *non substantia* kept apart from 1
  Corinthians 7:31, the holy vigils, the Prayer after Communion); and a
  closing paragraph with a table of the three interpretations' four senses.
- **Appendix: Scope and Qualifications** and **References**, listing only
  sources the concise study cites (19 entries).

### Bounds observed

- Every attribution is the study's; the brief's corrections are kept
  (Augustine's link through *via*; every one in whom the Spirit dwells a
  *consolator*; Jerome's causes ordered; *dimissa* against *solutum*; the
  *Nova Vulgata*'s *expiata*; *salutare Dei* as Jerome's Septuagint lemma;
  both readings of the herald; the expansion of 40:9–10 as Jerome's own;
  Augustine 84.9 *de misericordia Dei … non de meritis ipsius*; Ambrose's
  conclusion at II.68; psalms numbered with the Lectionary first).
- STU-017 to STU-021 are not carried: no point is made twice; Isaiah 40:2 is
  not said to be sung; none of the flagged words is used; 1 Corinthians 7:31
  is cited for Paul's words only, and *non substantia* is Bede's; no pronoun
  is left without a clear antecedent.
- Inferences that join texts the Fathers did not join are stated as
  inferences; the disagreement of Jerome and Gregory over Luke 3:6 is left
  unresolved. The Missal's prayers are described in the concise study's own
  words, not in the approved English.
- No sacramentary or lectionary history, and no other Mass, is named. The
  concise prints no `\ref`; the full study's date appendix is named by title.

### Verification performed at this stage

No source was re-read. Every quotation is taken with its wording and citation
from the reviewed study.

### Checks and proof

- `tools/tpt document-types refresh --leaf claude/<proper>` wrote
  `synthesis.tex` and `generated/scriptural-date-location-page.tex`; `--check`
  reports current.
- `scripts/_proper_study.py check` (content phase, synthesis and research
  editions, source mode, presentation, format, authority, orientation and
  orientation-v3 requirements): pass.
- `check-content-preflight --edition synthesis`, all checks (references-used:
  19 entries; structural-meta-labels: 25 headings; house-voice: 9 files;
  restricted-not-reproduced: 17 restricted of 77 bound, none reproduced;
  chronology checks current), and provenance-matches-run for this run: pass.
  `make check-metadata` and `make check-generated-documents-current`: pass.
- `tools/tpt check-proper-components --edition synthesis`: content phase
  valid; artifacts phase valid against the informal proof's PDF, aux and log
  placed in a scratch build root.
- Web probe: the converter, run into the stage's scratch area, wrote only the
  main edition's Markdown; `tools/tpt web-edition check --leaf` refuses
  because `homily.tex` does not exist yet ("homily_entrypoint names a missing
  or empty file").
- Informal author proof (not a cold print review), compiled with `pdflatex`
  in three settled passes with a proof-only revision stamp, outside the tree:
  12 physical pages, no overfull boxes; zref markers place inventory, overview
  and the four sense rows on page 1, chronology on page 2, themes on pages 3–4
  and the commentary from page 5; the rights colophon shares page 12 with the
  References. PDF SHA-256
  `4611a3009d6a8906732faef17d141d8051b05456744a1759fb64e94beb17ac1e`.

### Substantive length

Measured on the proof's text layer with running heads and page numbers
removed: page 1, 680 words; Themes and Movement, 1,706; the commentary with
its senses table, 4,733; about 7,120 substantive words in all. The scope
appendix adds 977, and the References with the colophon 429.

### Shared defects for their owners

- `tools/tpt web-edition check` and `tools/check-proper-components` (make
  target) require `homily.tex` before the derive-homily stage can write it
  (tools owner).

## Derive-synthesis, iteration 1

Revised 30 November 2026 in the same run, `dcd652c81ff32c02`, at iteration 1,
by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high), against the cold synthesis review's one blocking
finding and four advisories. The repairs are confined to the sentences the
findings name and one further instance of the same construction; passages
that passed review were not rewritten. No study section, research evidence
record, generated record or manifest was changed.

### Finding repaired

- **SYN-001.** Three links the expansive study marks as its own inference had
  been made the work of a Father's sentence; each is now stated once in the
  commentary's voice with its reason, and the disclosure that the Father wrote
  on another text stays. Jerome's comforters (on Isaiah 40:1–2): John's last
  words promise the Spirit, and if everyone in whom the Spirit dwells is a
  comforter, the baptism John promises makes comforters. Augustine on Psalm
  85 (84):12: Isaiah's verse taken alone can be heard as the end of a
  sentence served; set beside Augustine's explanation, the pardon rests on the
  sacrifice of one born of the Virgin. Jerome on Isaiah 30:18: he says that
  the Lord holds back his hand until his people turn; the delay Peter speaks of
  has the same purpose (2 Peter 3:9), so the day waits on their turning. The
  same construction at the Communion Antiphon ("with Gregory's answer") now
  credits the link to the third interpretation, which follows Gregory on
  Luke 3:6, and "Gregory draws a warning from his answer" now reads "from the
  judgment he finds in the verse". Bede's verb on 2 Peter 3:9 is "concludes".

### Advisories cleared

SYN-002 (the opening sentence denying a rivalry deleted). SYN-003 (Honorius
cited for the Entrance Antiphon alone, given to the prophets through whom
Christ's coming is announced to the synagogue, re-read at *Gemma animae*
IV.100 in the tracked PL 172 OCR: *de persona prophetarum inofficiatur, per
quos Adventus Christi Synagogae annuntiatur sic, Populus Sion*). SYN-004 (the
psalm's run cited as vv. 9–14). SYN-005 (the restating sentence on
Augustine's two explanations deleted).

### Length, checks and proof

Substantive length is essentially unchanged at about 7,120 words (the
commentary's source lost one word). `tools/tpt document-types refresh
--check`: current. `scripts/_proper_study.py check` (content phase, synthesis
and research editions, source mode, presentation, format, authority,
orientation and orientation-v3 requirements): pass.
`check-content-preflight --edition synthesis`, all checks (references-used: 19
entries; house-voice: 9 files), and provenance-matches-run for this run: pass.
`tools/tpt check-proper-components --edition synthesis`: content phase valid;
artifacts phase valid against the informal proof's PDF, aux and log placed in
a scratch build root. `make check-metadata` and `make
check-generated-documents-current`: pass. Informal author proof (not a cold
print review), `pdflatex` in three settled passes with a proof-only revision
stamp, outside the tree: 12 physical pages, no overfull boxes; zref markers
place inventory, overview and the four sense rows on page 1, chronology on
page 2, themes on pages 3–4 and the commentary from page 5. PDF SHA-256
`f61a9f764fdd29485da90a97b0f6ff9d9eafcf44b4f4fa5f55e9f244054b0161`. The
concise study prints no `\ref`.

## Derive-homily

Authored 30 November 2026 in the same run, `dcd652c81ff32c02`, at iteration
0, by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high), from the expansive study as its third review accepted
it and the concise study as its second review accepted it. No prior, carried
or advisory finding was forwarded to the stage; the standing advisories of
those reviews (STU-017 to STU-021, SYN-006 to SYN-008) were treated as things
not to inherit. The stage wrote the `[document.homily]` declaration in
`publication.toml`, the two homily components `sections/homily/10-homily.tex`
and `sections/homily/90-note.tex`, the generation record's contribution line
and this section; `tools/tpt document-types refresh` generated `homily.tex`.
The homily components were already declared in `proper-components.toml` and
are unchanged. No study section, concise section, research evidence record,
generated chronology record, format file or web-edition record was changed.

### What the homily says

For an adult parish assembly at the Mass of 6 December 2026. Its argument is
the second interpretation, *Comfort My People*, with the first, *The Voice
before the Word*, for John's baptism, and the third, *The Patience of the
Lord and the Day of God*, for the time of waiting, as the expansive study's
comparison relates the three (what is asked of those who hear the cry, what
God gives in coming, why the time between lasts).

In order: Mark's opening, with no birth narrative, the voice, John and the
people confessing, the mightier one and the baptism in the Spirit, the Gospel
stopping before Jesus appears; Mark 1:4 in the Douay against 1:8, with
Gregory (*Hom. in Ev.* 20.2) on the baptism John preached because he could
not give it; Isaiah 40:1–2, the command to comfort given to unnamed
speakers, Jerome on speaking to the heart, the word "expiated" explained, and
the double; Jerome's order of causes with Luke 12:47; Psalm 85 (84):12 with
Augustine (84.13), Christ born of a woman to offer the sacrifice of the
cross, and the Prayer over the Offerings; Jerome's comforters in whom the
Spirit dwells, with Paul's blessing, set beside Mark 1:8, and Bede on the
daily baptism in the Spirit; Zion as the herald of 40:9 in the United States
reading, Jerome's two construals and his words for her message, and the
shepherd of 40:11; Peter's answer to the scoffers with Bede on 2 Peter 3:15;
one response; and the Communion verse, ending on the shepherd who feeds his
flock at the altar and will come in strength.

**The change the texts make, and the detail that makes it.** The familiar
difficulty is what can be said to someone who grieves over a sin: to say that
it did not matter is untrue, and no one but God can forgive it. Three details
change it. Isaiah 40:1–2 commands comfort without naming who gives it and
grounds the comfort in a guilt dealt with (Jerome's order: the double, the
pardon, the comfort). Mark 1:4 and 1:8 give John a forgiveness he preached and
could not give (Gregory), and end on the promise of the Spirit, whom Jerome
makes the reason every one in whom he dwells is a comforter. And at Isaiah
40:9, as the United States reading has it, the herald sent up the mountain is
Zion, the city comforted in verse 2. The decisive textual detail is the
unnamed plural of Isaiah 40:1 read with Mark 1:8. The argument would not
survive a change of readings: it rests on Isaiah 40:1–2 and 9, Mark 1:4 and
1:8, and Psalm 85 (84):12.

**The response.** Before Christmas, to speak to the heart of someone who
grieves over what he has done: not to say that it did not matter, but that
God forgives it, that it was paid for on the cross, and that his God is
coming, and, for a Catholic, where Christ gives that forgiveness. It comes
from Isaiah 40:1–2 and from Gregory's John, and is said once. Compared with
the series' recent postconciliar homilies (confession of one's own sleep on
the First Sunday of Advent; the coin and a person loved genuinely; the farm
and merchandise and something given away; a promise not kept; an unearned
good met with gladness), it asks the listener to speak to another, not to
examine or give, and it drops the "one person" formula of the Twenty-ninth
Sunday.

### Bounds observed

- No new evidence-dependent claim. Every author is credited with what the
  studies credit him with, at the study's locus; the homily's own links are
  listed in the terminal note. Jerome's comforters are those in whom the
  Spirit dwells, not the Paraclete; his causes are given in order; his
  expansion of the herald's message is given as his own words; both his
  construals of 40:9 are kept. Jerome on sins remitted and loosed is not used,
  so nothing is said of *dimissa* or *solutum* against *expiata*. Bede on
  2 Peter 3:15 is said to explain Peter's answer, not the verses read.
- The study-review and synthesis-review advisories are not inherited: Isaiah
  40:2 is said to be heard in the first reading, not sung; no production word
  ("join", "witness", "reading" for an interpretation) is used in the speech;
  1 Corinthians 7:31 and Bede's *non substantia* are not used; Bede's sentence
  on Mark 1:8 is given as his comment on that verse, after the speech's own
  inference is stated in its own voice; Leviticus 26:12 is not used.
- Augustine's link of Psalm 85 (84):14 to John's cry is not used; Augustine
  84.9 is not used; the disagreement of Jerome and Gregory over Luke 3:6 does
  not arise.
- Nothing depends on a sung or recited form of the psalm, the Alleluia verse
  or either antiphon; the optional blessing is not mentioned; the speech says
  "everyone here who has been baptized".
- No Latin is spoken. Scripture is quoted in the Douay–Rheims, named once, at
  Mark 1:4, Isaiah 40:2, 9 and 11, Psalm 85 (84):12, 2 Corinthians 1:3–4 and
  2 Peter 3:9. Of the Lectionary's English only the word "expiated", which the
  speech explains, is quoted; the Gospel and the Communion verse are told in
  the speech's own words, the latter from its Latin future *veniet* and
  *a Deo tuo*. The Missal's approved English is not quoted. No anecdote,
  personal experience or attributed quotation is invented. The homily prints
  no `\ref`.

### Verification performed at this stage

Re-read in the tracked texts: Gregory, *Hom. in Ev.* 20.2 (*dare non potuit.
Remissio etenim peccatorum in solo nobis baptismo Christi tribuitur … quia
dare non poterat, praedicabat*), in the registered Wikisource passage;
Augustine, *En. in Ps.* 84.13 (*Veritas de terra orta est: Christus de femina
natus est … ut justificarentur homines divina gratia … sacrificium passionis,
sacrificium crucis*), in the registered Latin passage record; Bede, *In Marc.*
I on 1:8 (*Baptizamur autem a Domino in Spiritu sancto … accendimur*), in the
retained Latin text; Bede on 2 Peter 3:15 (*ideo longanimiter exspectat, ut
plures salventur*), in the retained OCR of PL 93; Jerome on Isaiah 40:1–2 and
40:9–10 (*ad cor loqui*, the ordered causes with Luke 12:47, *Omnisque qui
habet in se habitatorem Spiritum sanctum … consolator est, cui et nunc
praecipitur, ut consoletur populum Dei*, *debent excelsa conscendere*, *Ecce
Deus vester, quem semper exspectabatis …*), in the retained OCR of PL 24,
cols. 413–415 and 417–418, against the study's reading of the page images; the
Douay–Rheims verses quoted, in the repository's Challoner text. The United
States wording "expiated" at Isaiah 40:2 and Zion as the herald at 40:9 are
taken from `propers/verified.md` finding 1 and were not re-read.

### Length and pace

The spoken body is 1,383 words, counted as whitespace-separated words with
comments and markup removed: about 10.6 minutes at 130 words a minute, 11.1
at 125 and 11.5 at 120. That is arithmetic on the count; no delivery was
timed. The prose was read through in its final form for sense and ease of
speech, silently, not aloud.

### Checks and proof

- `tools/tpt document-types refresh --leaf claude/<proper>` wrote
  `homily.tex`; `--check` reports current.
- `scripts/_proper_study.py check` (content phase, homily, synthesis and
  research editions, source mode, presentation, format, authority and
  orientation-v3 requirements): pass.
- `check-content-preflight --edition homily`, all checks (references-used: 8
  entries; structural-meta-labels: 7 headings; house-voice: 3 files;
  restricted-not-reproduced: 17 restricted of 77 bound, none reproduced), and
  provenance-matches-run for this run: pass. `make check-metadata`, `make
  check-generated-documents-current` and `make check-proper-components`:
  pass.
- Web probe: the homily edition converted from its own entrypoint with the
  converter's `edition_selection` into the stage's scratch area; the speech,
  the note and the References are present. `tools/tpt web-edition check
  --leaf` refuses only because the leaf has no alpha or hold disposition yet,
  which the publication stages own.
- Informal author proof (not requested by the packet and not a cold print
  review), built with `tools/print-document build --edition homily` outside
  the tree: 4 physical pages, the speech in two columns on pages 1–2, the
  note and References on pages 3–4 with the rights colophon on page 4. PDF
  SHA-256 `5fc61b45c27034d686363a205f400bda1359aebe6bed7361c926123f521efd5e`
  (stamped with its build time, since the sources are uncommitted).

## Derive-homily, iteration 1

Revised 30 November 2026 in the same run, `dcd652c81ff32c02`, at iteration 1,
by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high), against the cold homily review's two blocking findings
and three advisories. The repairs are confined to the passages the findings
name; the rest of the speech, which the review found faithful in every
attribution and proper to this Sunday, was not rewritten. Only
`sections/homily/10-homily.tex`, `sections/homily/90-note.tex`, the
generation record's contribution line and this section changed. No study
section, concise section, research evidence record, generated record,
`publication.toml`, component manifest, format file or web-edition record was
changed, and `homily.tex` is current without regeneration.

### Findings repaired

- **HOM-001.** The difficulty of Jerusalem's double is now closed in the
  preacher's own voice, in two steps. At the end of the Jerome paragraph: the
  comfort is a real pardon that does not pass over her sins, and Jerusalem is
  forgiven because her punishment is over (Jerome's order of causes, with the
  inference listed as the homily's own). After Augustine on the psalm, a new
  paragraph: heard alone, Isaiah's verse is the end of a sentence served; the
  Church reads it to us beside this psalm; for us, the guilt Isaiah calls
  expiated has been atoned for by the sacrifice of the cross; so the notice the
  Church reads to us is not that we have served our sentence but that Christ
  has died for our sins. This takes up the prisoner image and states how the
  cross stands to the double without making a Father say it: Jerome is not
  made to say which pardon the people of God receive, and Augustine is kept to
  the psalm. The Prayer over the Offerings follows as its own sentence, a
  prayer that pleads no merits, introduced by the preacher's "That is why".
  The note's list of the homily's own connections now names both inferences
  and the prayer "prayed for that reason".
- **HOM-002.** The terminal note is rewritten in plain words: the count is
  stated without the mechanics of counting; the run-in labels are "Relation to
  the studies" and "Texts quoted"; the sentence reporting that the speech does
  not stage a turn is deleted; the Fathers' list is introduced as "What each
  Father says, at his own passage"; "the studies' editorial synthesis" is "the
  studies'"; "every lawful celebration of the formulary" is "of this Mass";
  and the account of re-reading is replaced by "Gregory, Augustine and both
  works of Bede are given in the homily's own English of the Latin cited
  below; Jerome in the English of the expansive study, from the Migne columns
  cited." The note no longer calls the uncorrected PL 24 OCR a transcription;
  what was re-read at iteration 0 stands in that section of this record, where
  it is called OCR. Every fact the note carried for a reader is kept.

### Advisories cleared

HOM-003 ("Jerome keeps the double, and gives the causes in order" replaces the
denial and the opaque "puts the verse in order"). HOM-004 (the response opens
"So speak to the heart of someone who grieves over what he has done", without
the "before Christmas" frame of the First Sunday's homily). HOM-005 (the
response names penance as where Christ forgives the sins of the baptized;
Gregory's sentence is unchanged).

### Verification performed at this stage

No new source-dependent claim, quotation, Latin or translation was added, so
no source was re-read; the added sentences restate Jerome's order of causes as
the iteration 0 section records it re-read, and the homily's own inferences
are listed in the note. The revised passages were read through in the speech's
order for sense and for one hearing, silently, not aloud.

### Length and pace

The spoken body is 1,440 words by the same count as iteration 0 (1,383 plus
the 57 words the repairs added, net): about 11.1 minutes at 130 words a
minute, 11.5 at 125 and 12.0 at 120, within the 10–12 minute range. That is
arithmetic on the count; no delivery was timed.

### Checks and proof

- `tools/tpt document-types refresh --leaf claude/<proper> --check`: current.
- `scripts/_proper_study.py check` (content phase, homily edition, source
  mode, presentation, format, authority and orientation-v3 requirements): pass.
- `check-content-preflight --edition homily`, all checks (references-used: 8
  entries; structural-meta-labels: 7 headings; house-voice: 3 files;
  restricted-not-reproduced: 17 restricted of 77 bound, none reproduced), and
  provenance-matches-run for this run: pass. `make check-metadata`, `make
  check-generated-documents-current` and `make check-proper-components`:
  pass.
- Web probe: the homily edition converted from its own entrypoint with the
  converter's edition selection into the stage's scratch area; the revised
  speech, the note and the References are present.
- Informal author proof (not a cold print review), built with
  `tools/print-document build --edition homily` outside the tree: 4 physical
  pages, the speech in two columns on pages 1–2, the note and References on
  pages 3–4 with the rights colophon on page 4. PDF SHA-256
  `6930f3da26282b42d0904b4d6d03427058f35dc7c0cddd8401efd8fee18a6d40`
  (stamped with its build time, since the sources are uncommitted). The
  homily prints no `\ref`.

## Derive-homily, iteration 2

Revised 30 November 2026 in the same run, `dcd652c81ff32c02`, at iteration 2,
by `claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high), against the cold homily review's one blocking finding,
HOM-006, and three advisories, HOM-007 to HOM-009. The review found every
attribution sound and HOM-001 to HOM-005 cleared, so the speech was changed
only where an advisory touched it. Only `sections/homily/10-homily.tex`,
`sections/homily/90-note.tex`, the generation record's contribution line and
this section changed. No study section, concise section, research evidence
record, generated record, `publication.toml`, component manifest, format file
or web-edition record was changed, and `homily.tex` is current without
regeneration.

### Finding repaired

- **HOM-006.** The spoken text was recounted by the method iteration 0 states
  (whitespace-separated words, with comment lines and markup, here the five
  `\bigskip` commands, removed). The iteration-1 text counts 1,443 words, as
  the review found; the 1,440 given in the note and in the iteration-1
  section above was arithmetic, not a count. After this iteration's changes
  the final text counts 1,430 words, and the note and the section below give
  that figure with the same pace arithmetic. The note's last sentence on
  length and pace now says only what this section records: "The final text
  was read through silently for sense and ease of speech, not aloud." The
  words "in full" and "sentence length" are gone from it, because no separate
  check of sentence length was made at any iteration. The read-through itself
  is recorded under "Verification performed at this stage".

### Advisories cleared

- **HOM-007.** The two sentences after "has been atoned for by the sacrifice of
  the cross" are replaced, with that sentence, by one: "For us, the guilt
  Isaiah calls expiated was atoned for not by a sentence we served but by
  Christ's sacrifice on the cross." "Sacrifice" is kept, so that Augustine's
  sacrifice of the cross and the following "That is why" still connect. The
  note's list of the homily's own connections is brought into step.
- **HOM-008.** "Set Jerome's sentence beside John's promise" is "Put Jerome's
  words beside John's promise", so that "sentence" is heard only as the
  prisoner's. "Hard to square with John's last words" is "hard to square with
  what John says at the end of today's Gospel".
- **HOM-009.** (1) The note gives the Prayer over the Offerings' phrase whole,
  *tuae nobis indulgentiae succurre praesidiis*. (2) Bede's sentence on
  2 Peter 3:15 is cited to PL 93, cols. 83–84, in the exact loci and the
  References. (3) The References describe Gregory's text as "Latin text, Latin
  Wikisource electronic edition", without naming the Migne printing. The
  studies' identical Gregory entries belong to their own owners and were not
  touched.

### Verification performed at this stage

- The Latin of the Prayer over the Offerings was re-read in the shared
  formulary owner's `propers/verified.md`, finding 6, which gives the Gelasian
  wording *tuae nobis indulgentiae succurre praesidiis* and records that the
  2002 prayer differs from it only in the order of *humilitatis nostrae
  precibus*. The Missal's page was not re-read at this stage.
- Bede's sentence was located in the retained Internet Archive OCR of PL 93:
  it stands at physical line 5711, after the page header carrying the column
  numbers 83 and 84 (line 5622) and before the header of column 85 (line
  5775). That agrees with the registered page map, which puts cols. 83–84 on
  PDF p. 46. The page image was not re-read: the PDF is not retained and was
  not fetched again. The citation of cols. 83–84 therefore rests on the OCR's
  page placement and the registered page map, not on a fresh reading of the
  image.
- The edition record of the Latin Wikisource text of Gregory's homilies was
  re-read: it records the source as unknown and the text as not a certified
  Migne transcription. Homily XX was not collated with a PL 76 witness, so PL
  76 is not cited.
- No other source was re-read, and no new source-dependent claim, quotation,
  Latin in the speech or translation was added. The rewritten sentence of
  HOM-007 restates the inference recorded at iteration 1.
- After the last change to its words, the whole final spoken text was read
  through once, from the first paragraph to the last, silently, for sense and
  ease of speech; it was not read aloud. Nothing was changed as a result. A
  later edit re-wrapped source lines of the second paragraph without changing
  a word.

### Length and pace

The spoken body is 1,430 words, counted as whitespace-separated words with
comment lines and markup (the five `\bigskip` commands) removed: about 11.0
minutes at 130 words a minute, 11.4 at 125 and 11.9 at 120, within the 10–12
minute range. That is arithmetic on the count; no delivery was timed.

### Checks and proof

- `tools/tpt document-types refresh --leaf claude/<proper> --check`: current.
- `scripts/_proper_study.py check` (content phase, homily edition, source
  mode, presentation, format, authority and orientation-v3 requirements): pass.
- `check-content-preflight --edition homily`, all checks (references-used: 8
  entries; structural-meta-labels: 7 headings; house-voice: 3 files;
  restricted-not-reproduced: 17 restricted of 77 bound, none reproduced), and
  provenance-matches-run for this run: pass. `make check-metadata`, `make
  check-generated-documents-current` and `make check-proper-components`:
  pass.
- Web probe: the homily edition converted from its own entrypoint with the
  converter's edition selection into the stage's scratch area; the revised
  speech, the note with its new count, the whole Latin phrase and Bede's
  narrowed columns, and the References with the Gregory entry as revised are
  present.
- Informal author proof (not a cold print review), built with
  `tools/print-document build --edition homily` outside the tree: 4 physical
  pages, the speech in two columns on pages 1–2, the note and References on
  pages 3–4. PDF SHA-256
  `386afe6ff54b7b70fbda4bfe6fcd6c72e0b4fe000e6827c6a38ed02dc0279861`
  (stamped with its build time, since the sources are uncommitted). The
  homily prints no `\ref`.

## Reviews and gates recorded by the engine

These are the engine's own recorded results for run `dcd652c81ff32c02`, as
the run holds them when installation begins. No acceptance is claimed beyond
them; the terminal publication gates had not run when this record was
written. Each result's SHA-256 is the hash the engine recorded for that
result, and each was re-hashed from the run directory and matched. The scope
gate and every research, study, synthesis and homily preflight of the run
passed.

| Stage, iteration | Result | Findings and observations | Result SHA-256 |
| --- | --- | --- | --- |
| research-review 0 | CHANGES_REQUIRED | blocking RES-001, RES-002; advisory RES-003 to RES-005; four observations | `bfcc68e3d4e7f3d3851712a85206a98a37590c3f3fcbab1979aec6c61990d0c9` |
| research-review 1 | PASS | advisory RES-006 to RES-008; four observations | `fde7e74ad7e1e1b43295262d80f10b2fe57250197d901a728e14a7e24129b083` |
| study-review 0 | CHANGES_REQUIRED | blocking STU-001 to STU-005; advisory STU-006 to STU-008 | `d3bc4cc7f8dcb144f62bedeea5c0cdad5311e756f1e0bd0992c068aa277c1090` |
| study-review 1 | CHANGES_REQUIRED | blocking STU-009, STU-010; advisory STU-011 to STU-016; one observation | `8daa9b4e2524ea3aa20fd86dc9406fc7de0b61dbcbf882416ef9db043149cafe` |
| study-review 2 | PASS | advisory STU-017 to STU-021; one observation | `87289324b34a25210718e4cb1d37dd38953b043ebdea6f1aa891d31d8c5a3618` |
| synthesis-review 0 | CHANGES_REQUIRED | blocking SYN-001; advisory SYN-002 to SYN-005; two observations | `25d416d48db77adfb7d0fbb46ef1534dbb0d796061c59ba4a3e528ab5dcda257` |
| synthesis-review 1 | PASS | advisory SYN-006 to SYN-008; three observations | `0a457635d18a873f2bc17f58c3b350e6cdc3475838ea3c649a5fd61261fe25c9` |
| homily-review 0 | CHANGES_REQUIRED | blocking HOM-001, HOM-002; advisory HOM-003 to HOM-005; two observations | `7e3c6a7c0212f39e719d39801c1542b8758505cc1ddb7530e625bc6397cb7dd5` |
| homily-review 1 | CHANGES_REQUIRED | blocking HOM-006; advisory HOM-007 to HOM-009; one observation | `44a4bc54b6676f17ec44c064c4e18d4dc57698f2ee9a6a2f52ffc2cac5609a70` |
| homily-review 2 | PASS | advisory HOM-010 | `3de26d03df63cf0898d0722056daa82d56e550c8ea87a17781a755a26e5c0e2c` |
| build-artifacts 0 | PASS | worker stage; no print export requested, no PDF built | `7414442546eb097f0c9623a230137c8e02939da6f3c97dc9a5f91f2fd229afec` |
| artifact-gates 0 | PASS | none | `97af5c9c6c70bfc4459030f6b4c4d3ef1c5d44f458a9759ff4ab5fcbb5607d3c` |
| generate-web 0 | PASS | worker stage | `d6effed349493e7db48ae7c1de197394a63bb355fe04de1ee3d4d02f33781526` |
| web-review 0 | PASS | no findings; two observations | `d7e1f6ca6a42cd99ef12b1a591b8b1e7d60ed28261674fc30781e38b5a1420ac` |

- **Generate-web, iteration 0.** The canonical study alone was converted from
  the committed sources (stamp 2026-11-30T18:40:46Z).
  `research/web-artifact.json` records the conversion at SHA-256
  `28fce44b1f639f542363c14385329121d7071dfc77db7d9c158baf5f6d4dee23`. The
  stage also added the `reviewed` date to `web-edition.toml`, which the
  declaration check requires, before the web review sealed it.
- **Web review, iteration 0.** The reviewer reproduced the conversion byte
  for byte, aligned the authored text word by word against the TeX in
  order, checked its italics, Douay-Rheims verses, headings, anchors, tables
  and links, and viewed it inside the site layout in headless Chromium at
  1280 and 390 px. The sealed browser-products reader context refused
  mid-run, so the reader's browse context was built by hand for this leaf
  alone and the Generate PDF action was not exercised. Its two observations
  concern shared owners, not this leaf's prose: the generated chronology
  evidence wording that now reaches the reader page, and the shared map
  table's first column head, `Element`, in `src/common/propers-format.tex`.

## Install-publication, iteration 0 — 30 November 2026

The worker is a fresh Anthropic Claude Code harness subagent
(`claude-opus-5-5`) with no inherited conversation, dispatched at the
packet's declared effort `high`, on Claude Code CLI 2.1.332. No reviewed
source, evidence record, receipt or contribution line was changed at this
stage. Nothing a reader sees changed, so the generation record gains no
contribution.

### Checks before publishing

- The five review-input seals (research, study, synthesis, homily and web),
  recomputed with `scripts/_proper_study.py seal`, equal the inputs each
  passing review recorded, before and after this stage's records were
  written.
- `tools/tpt document-types refresh --check --leaf claude/<canonical-id>`:
  current.
- `scripts/_proper_study.py check --phase content` with presentation, format,
  authority, orientation and orientation-v3, source mode, for the study and
  the synthesis and homily editions: pass.
- A fresh conversion of the canonical study with `tools/web-edition` into
  scratch is byte-identical to the reviewed conversion and to the receipt
  (`28fce44b…4dee23`), and carries the committed stamp.

### Publication records

- Release records. `tools/release-bindings add-publication --provider claude
  --catalog library/novus-ordo-liturgy.md --status alpha`, once for each
  declared output, wrote the bare ID, `-synthesis` and `-homily` records
  under `release/publications/claude/…/temporal/`. Each holds only `status =
  alpha` and the standing `perpetual-public-repository-2026` authorization;
  the path derives the rest.
- Catalog. In `library/novus-ordo-liturgy.md` the Claude cell of the Second
  Sunday of Advent row now reads Year B and links the Full Study Guide,
  Synthesis and Homily web readers in the manifest's order. It links no PDF.
  The ChatGPT and Gemini cells are unchanged. The manifest's primary
  provider is `gpt`, so the one canonical marker added is
  `claude:<canonical-id>`.
- Web inspection. `web-edition.toml` records web review 0 as the study
  reader's inspection: `inspected = "2026-11-30"`, the reviewing provider and
  run, and its method with the conversion hash. The synthesis and homily
  readers carry no inspection and remain converter-verified.
- `scripts/_proper_study.py check --phase publication` (source mode, with the
  same requirements), `tools/check-web-edition` and `tools/tpt web-edition
  check --leaf claude/<canonical-id>` (3 reader outputs) passed after these
  records were written.

This record was closed before the source inventories were refreshed and the
browser products recorded, because the leaf's own files are inputs to both.
The inventory refresh, the browser-product descriptor and the release-binding
refresh that follow are their own records (`src/sources/inventories/`,
`release/browser-products.json`, `release/public-alpha.json`), and the
terminal publication gates are the engine's.

## Post-publication correction, 2026-11-30

Made on 30 November 2026, after the three editions were published, by
`claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched
reasoning effort high, Claude Code CLI 2.1.332), as post-publication
correction 0. It is not a stage of `proper-study`: no packet was issued and
run `dcd652c81ff32c02` stays archived as it was. The maintainer set the scope
on 2026-11-30 (the top entry of `PROJECT-WORK.md`): in this leaf, the Gregory
source credit in both studies and the standing advisories STU-017 to STU-021,
SYN-006 to SYN-008 and HOM-010; outside this leaf, the retirement of the
chronology event this production added, the advent-2 antiphon citations in
the postconciliar propers calendar, and the PL 24 containment entry. Widening
the locus pattern of Bede's *In Marci evangelium expositio* was also asked
for and was deferred by the maintainer: it moves the source fingerprint that
reviewed bindings of several leaves pin, and is to follow this correction as
separate commits. A separate fresh reviewer checks every changed sentence and
record. In this leaf only these files changed: `sections/90-apparatus.tex`,
`sections/30-comfort-my-people.tex`, `sections/40-patience-and-the-day.tex`,
`sections/concise/10-commentary.tex`, `sections/concise/90-apparatus.tex`,
`sections/homily/10-homily.tex`, `sections/homily/90-note.tex`, the
generation record's new contribution line and this section. No other
research record, generated file, evaluation record, `publication.toml`,
`web-edition.toml` or entrypoint of this leaf was changed.

### Shared records changed with this correction

These are recorded here because this leaf's sealed records name or rest on
them; the records themselves were changed outside this leaf, by the
correction's driver and its other worker.

- **The chronology event this production added is retired.** In commit
  `af16b35fdf` the claimless event `life-of-christ.preaching-of-john-the-baptist`
  and its Mark 1:4–8 binding were removed from `src/sources/chronology/`.
  The dated `life-of-christ.john-begins-preaching` already covers Mark 1:1–8
  and is the event the Scriptural Date and Location appendix shows for the
  Gospel and the Alleluia verse ("John preaches repentance at the Jordan",
  A.D. 27–29); no other file depended on the retired ID, and the corpus
  validates with 298 events. This leaf's sealed records are left as written
  and now record history: `research/scope.md` section 8.2 still says that this
  production's research stage added the event, and the context of the Maas
  ("Jesus Christ", *Catholic Encyclopedia* vol. 8) binding in
  `research/source-bindings.toml` still names it. The event no longer exists.
- **Advent-2 antiphon citations.** In
  `src/sources/calendars/postconciliar/propers.yaml` the Entrance Antiphon and
  the Communion Antiphon of the Second Sunday of Advent each carry a note of
  the citation checked in the Missale Romanum 2002 and the ICEL 2010
  Antiphonary on 2026-11-30 (Cf. Is 30:19, 30; Bar 5:5; 4:36, without Cf.),
  and the Mass note has a dated note superseding its statement that the two
  antiphons were unread leads. The reading is recorded in
  `src/sources/inventories/postconciliar-seasonal-collation-v1.toml` under
  `advent_2_sunday_antiphons_2026_11_30`. It agrees with the shared
  formulary's `propers/verified.md`, findings 1, 2 and 5.
- **PL 24 containment.** `src/sources/inventories/source-containment-v1.toml`
  now lists two further constituents of PL 24, read on page images of the
  registered volume: Origen's *Homiliae in Isaiam* in Jerome's Latin (the
  editors' Admonitio from col. 935, nine homilies from col. 937) and the
  anonymous *Appendicula* on Isaiah 1:1–6 (cols. 973–978).
- **Bede's *In Marci* locus pattern.** Deferred, as above; the work record is
  unchanged.

### Source credits

- **Gregory, both studies.** The scope appendix of each study grouped
  Gregory's *Homiliae in Evangelia* with Ambrose, Augustine and Bede as read
  in "electronic Latin texts of the Migne printing" (expansive) or "the Latin
  text of the Migne printing" (concise), and both References gave "Latin text
  of the Migne printing". The text bound for Gregory is the Latin Wikisource
  electronic edition of 17 September 2026, whose edition record lists its
  printed source as unknown and calls it not a certified Migne transcription.
  Gregory now stands in his own clause, "Gregory's homilies in the Latin
  Wikisource electronic edition, which does not name its printed source", and
  both References read "Latin text, Latin Wikisource electronic edition", the
  wording the homily's References already used (HOM-009). The homily note
  agrees and was not changed.
- **The other credits, checked and left.** Each was followed from
  `research/source-bindings.toml` to its edition record. Ambrose on Luke: the
  Corpus Corporum transcription of Migne, PL 15 (1845), reproduced on Latin
  Wikisource. Augustine on the psalms: the Corpus Corporum transcription of
  the Maurist text in Migne, PL 36–37, reproduced on Latin Wikisource. Bede on
  Mark: the Latin Wikisource page, which names Migne PL 92 and Corpus
  Corporum. All three are electronic Latin texts of the Migne printing, as the
  credits say. Jerome on Isaiah (PL 24, 1865), Jerome on Matthew (PL 26, 1845)
  and Bede on 2 Peter (PL 93, 1862) are bound to the Internet Archive PDFs of
  those volumes, read on page images, as the credits say. The *City of God*
  is bound to the CSEL 40.2 text, Aquinas to the Parma volume 14, Honorius and
  Rupert to the Migne volumes PL 172 and 170, Durandus to the Lyon edition of
  1612, and the Clementine Vulgate to the electronic text whose catalogue
  names Migne's edition of 1880. Each credit matches.

### Standing advisories

- **STU-017** (`sections/40-patience-and-the-day.tex`). The paragraph on the
  two Latin forms of 2 Peter 3:10 now ends at "laid open before the judge
  rather than consumed", option (a) of the finding. The two sentences that
  followed, which said the point the second strain makes and called the two
  forms "the two readings", are removed. The second strain stands unchanged.
- **STU-018** (`sections/30-comfort-my-people.tex`). "The verse sung on this
  Sunday" is "the verse proclaimed this Sunday": Isaiah 40:2 is in the first
  reading, and no chant of this Mass sets it.
- **STU-019.** (a) In section 40 the third strain reads "The warning that
  follows the seeing of all flesh in Gregory's homily is Luke's next verse",
  without "joins". (b) The *New American Bible* entry reads "read on the
  bishops' conference's website; the text is protected and is described, not
  quoted"; the chronology record binds the introductions in their USCCB web
  states. (c) The Lectionary entry reads "as given in" for "as witnessed by".
  (d) The run-in label "Text control." is "Texts used." Items (b) to (d) are
  in `sections/90-apparatus.tex`.
- **STU-020** (section 40). Bede's sentence is now introduced as Paul's words
  with Bede's addition: "He takes Paul's 'the fashion of this world passeth
  away' (1 Cor 7:31) and adds *non substantia*, 'not its substance':
  *Praeteriit enim figura hujus mundi, non substantia*." The study's former
  English of the whole sentence is not repeated, since its two halves are now
  translated where they stand; the concise commentary already words it so.
  Checked against the Douay–Rheims 1 Corinthians 7:31 ("For the fashion of
  this world passeth away") and the PL 93 OCR at physical line 5602
  (*Praeteriit enim figura hujus mundi, non substantia*, with no reference to
  Paul in Migne's text).
- **STU-021** (section 40). "The joy he gives the just" is "the joy of the
  just", so that the joy is not Gregory's to give.
- **SYN-006** (`sections/concise/10-commentary.tex`). "Bede, on the same
  verse, adds a sentence of his own. The Lord baptizes his faithful…" is
  "Bede, on the same verse, says that the Lord baptizes his faithful in the
  Spirit 'not only…'"; the quotation is unchanged.
- **SYN-007** (concise commentary). Jerome's citation now comes first, with
  Leviticus named as the verse he cites: "(*Commentarii in Matthaeum* I, on
  Mt 3:3–4, PL 26, cols. 29–30, citing Lev 26:12)". At col. 29 Jerome quotes
  the verse outright (*dicens: Habitabo in eis, et inambulabo …*, with the
  Migne reference *Levit. xxvi, 12*), as the correction's review read it on
  the page image; the expansive study says that he cites the promise of
  Leviticus 26:12, and research/scope.md section 3.1 gives the reference.
  The first wording of this repair, "alluding to", understated the citation
  and was corrected after review (COR-002).
- **SYN-008** (concise commentary). "As well" is deleted: "Jerome's two Latin
  forms differ at the verb."
- **HOM-010** (`sections/homily/10-homily.tex`). The Augustine sentence (49
  words) is two: "Justice looks down from heaven, Augustine says, when men are
  made just by the grace of God. To bring that about, the truth was born of
  the Virgin Mary, so that he could offer a sacrifice for them: the sacrifice
  of his passion, the sacrifice of the cross." Checked against *Enarratio* 84.13
  in the tracked Latin: *ut justitia de coelo prospiceret, id est, ut
  justificarentur homines divina gratia, veritas nata est de Maria virgine; ut
  posset pro illis justificandis offerre sacrificium, sacrificium passionis,
  sacrificium crucis*. The Bede sentence (58 words) is two and now stands
  before the paragraph's conclusion, directly after the sentence saying that
  the Gospel ended with John's promise, so that "that verse" is Mark 1:8:
  "Saint Bede, writing on that verse, says that the Lord baptizes his faithful
  in the Holy Spirit on the day of their baptism, when they are washed for the
  forgiveness of sins. And he baptizes them every day, Bede says, when by the
  grace of the same Spirit they are set on fire to do what pleases God." The
  paragraph then goes on as before, "Everyone here who has been baptized has
  received that Spirit. Put Jerome's words beside John's promise, and
  Isaiah's first command is spoken to you: comfort my people", and ends on
  Isaiah's command. Checked against Bede on Mark 1:8 in the tracked Latin:
  *Baptizamur autem a Domino in Spiritu sancto, non solum cum in die
  baptismatis fonte vitae in remissionem peccatorum abluimur, verum etiam
  quotidie cum per gratiam ejusdem Spiritus ad agenda quae Deo placent
  accendimur*. Each Father's point stays under his name.

### Homily note, length and pace

The spoken body was recounted by the method stated at iteration 2
(whitespace-separated words with comment lines and the five `\bigskip`
commands removed): 1,430 words before this correction, as the note said, and
1,429 after it. The note now gives 1,429; its pace figures still hold (about
11.0 minutes at 130 words a minute, 11.4 at 125 and 11.9 at 120). Each of the
two long sentences is now two: Augustine's of 17 and 31 words, Bede's of 32
and 26, against a body average of about 20. After the last change, the whole spoken text was read through once,
silently, for sense and ease of speech; it was not read aloud, as the note
says. Every other statement of the note was checked against the final text
and holds: the Fathers' points, the homily's own connections, the texts
quoted and the exact loci are unchanged.

### Checks and proof

- `tools/tpt document-types refresh --check --leaf claude/<proper>`: current.
- `make check-proper-components` and `tools/tpt web-edition check --leaf
  claude/<proper>` (3 reader outputs): pass.
- `scripts/_proper_study.py check --phase content --mode source` with
  presentation, format, authority, orientation and orientation-v3
  requirements, for the study and the synthesis and homily editions: pass.
- `check-content-preflight` for the research, synthesis and homily editions,
  all checks (references-used 26, 19 and 8 entries; structural-meta-labels
  95, 25 and 7 headings; house-voice; restricted-not-reproduced 17 of 77
  bound, none reproduced): pass.
- `make check-metadata`: pass.
- Web probe: the study converted with `tools/web-edition` into the worker's
  scratch area; every changed passage, including the *Rights* clause added
  after review, reads as written above (conversion SHA-256
  `839f8d7049a180470b8307d4a8337e59968dcb3c392c80af548da0aa275c06dd`).
- Informal author proofs (not a cold print review), built with
  `tools/print-document build` outside the tree and stamped with their build
  time, since the sources are uncommitted: study 33 physical pages, concise
  study 12, homily 4, as reviewed; no overfull or underfull box and no LaTeX
  warning beyond the shared `epstopdf` shell-escape notice. The study and the
  concise study were rebuilt after the review repairs; the homily's inputs
  did not change again. PDF SHA-256: study
  `9fe88aadef9b471395c13c679c551b9b08a42e5f7eb761e1f38d9043c2c5971e`,
  concise `222b44fa56e0f047d5cc48f5f7b7e6b9ffc881712a6575e33c583082afb18936`,
  homily `fd4513344b3361f8ca72515bd8bebac5b295dd51ce746f01c6786fc45687cd54`.
- All the checks above were run again after the review repairs, with the
  same results.

### Repairs after the correction's review

The cold review of this correction returned CHANGES_REQUIRED with one
blocking finding and two advisories for this leaf, and a lower-level note;
all were repaired in the same session.

- **COR-001.** This section first stated the maintainer's scope as the leaf
  items only and said that no shared file was changed. Its opening now
  states the whole scope and limits the file list to this leaf, and the
  section *Shared records changed with this correction* records the retired
  chronology event that the sealed `research/scope.md` section 8.2 and the
  Maas binding still name, the advent-2 antiphon citations, the PL 24
  containment entry and the deferred Bede locus pattern. No sealed record and
  no shared file was edited from this leaf.
- **COR-002.** "Alluding to Lev 26:12" is "citing Lev 26:12" in the concise
  commentary, and the SYN-007 entry above and the contribution line say so.
- **COR-003.** The expansive study's *Rights* paragraph had covered Gregory
  under "the volumes of Migne" while the credit wrongly named Migne. It now
  adds: "Gregory's Latin, an ancient text in the public domain, is quoted from
  the Latin Wikisource transcription, which is offered under the Creative
  Commons Attribution-ShareAlike 3.0 licence (or the GNU Free Documentation
  License)." The bound artifact records the export as offered under CC BY-SA
  3.0 Unported, alternatively the GNU FDL, with the repository electing
  CC BY-SA 3.0 (`rights_status = "licensed"`). The concise study's rights
  paragraph names only the protected texts and makes no public-domain
  statement about any edition of the Fathers, so it carries no claim to
  correct and was left unchanged; the homily note has no rights statement
  beyond the Douay–Rheims.
- **Sentence lengths.** "The two changed sentences are now 31 and 32 words"
  described the longest of the four new sentences; the homily paragraph
  above now gives all four.
