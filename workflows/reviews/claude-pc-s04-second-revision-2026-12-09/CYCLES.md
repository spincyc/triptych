# The second Claude Fourth Sunday of Advent, Year B revision

Run `de812c4c88951050`, `proper-study` v21, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b`,
date 2026-12-20, audience "adult parish assembly", research handoff
[`HANDOFF.md`](HANDOFF.md). Seeded at `d631329666`. Terminal disposition
**ACCEPTED**, with no escalations: 34 packets, 34 accepted results and 24
recorded interventions. The first revision's account is
[`../claude-pc-s04-revision-2026-12-08/CYCLES.md`](../claude-pc-s04-revision-2026-12-08/CYCLES.md).

This run's engine record is archived under
`evaluations/proper-study-results/de812c4c88951050/`. Each intervention recorded the
worker's whole dispatch envelope, which named the checkout and scratch paths
on the host, so the archive refused it until 10 December 2026, when
`tools/proper-study-run-archive` gained `--redact-interventions`. The archive
replaces the checkout root, the two host scratch directories and home-relative
paths with placeholders in each intervention's text and in one result's
strings, and `redaction-receipt.json` records every change with the native and
archived hashes; nothing else in the record changed. The
earlier runs `4ff8210409c9cb67` and `03c1de71eac2736a` are archived beside
it, where their interventions were one-line summaries.

On 9 December 2026 the maintainer asked for the major issues the Advent IV
work had left standing to be fixed. For this leaf, those are the advisories
the first revision published that put an error of fact, quotation,
attribution, doctrine or rights before a reader. The run ran beside the
Claude 1962 Advent IV revision (`307e03ee211a6724`) in the same checkout,
each worker closed to the other leaf.

GPT's leaf for this identity stays published and its catalog cell is
unchanged; the Gemini cell still reads "Planned". Every brief closed GPT's
leaf, its release records, its catalog cell, its built pages and its review
records, and every other provider's propers leaves.

## Before seeding

| Commit | Change |
| --- | --- |
| `a8661ded34` | `author-standing-v1.toml` rows for Alphonsus Liguori (Doctor, 1871), Hippolytus and Pius XI. |
| `3beaaa53cf` | The shared formulary owner record summarises Preface II from the Latin ("awaited", with *sustinuit*'s second sense "carried"; "keeping vigil in prayer and rejoicing in his praises"), not the approved English; the leaf's chronology record and annotations, which pin it, regenerated; [`HANDOFF.md`](HANDOFF.md). |
| `ceddb02867` | Browser products recorded over those records. |

## Commits of the run

| Commit | What |
| --- | --- |
| `1422db2519` | Research and source registration: RES-017 and RES-018 repaired; Honorius's Annunciation sermon and Peter of Celle's Sermo VI bound at their own loci (bindings 125, 126) with deferred rows; Augustine, *Quaestiones in Heptateuchum* 4.19, and Ambrose, *De Abraham* II.49, admitted as analogues (127, 128). |
| `57f3dce19d` | The reviewed study, concise study and homily. |
| `21c738cb2d` | Build-artifacts' note, committed so the edition revisions were clean before web generation. |
| `382a9ea218` | Generate-web 0's receipt and the engine's findings record. |
| `a33039ae09` | The web-review repair (below), reviewed again by study, synthesis and homily review 1. |
| `8e6872a58a`, `4c7a7b4f91` | Build-artifacts 1's note and generate-web 1's receipt (conversion `d965e033…`, stamp `2026-12-09T17:10:22Z`). |
| `93334ff5f5` | Web review 1's findings record. |
| `0d7bf184f7` | The installation: web review 1 recorded, the Claude inventory refreshed, browser products recorded, release bindings refreshed (scoped), and the new Augustine and Ambrose source records, with the 1962 run's Anthony of Padua edition, adopted. |

## The one repair cycle

Web review 0 returned CHANGES_REQUIRED on **WEB-001**: the second reading's
note said that Chrysostom, and Aquinas after him, read the Romans doxology as
Paul's own close to the letter. Homily 27, the bound passage, reads it after
14:23 as Paul's prayer for the weak, closing an exhortation before he turns to
the strong; the close of the letter is Aquinas's alone (*Super Romanos* 16,
lecture 2, *finit epistolam cum gratiarum actione*). Author-study 1 credited
each with his own reading and cleared WEB-002 (Augustine's *Enarrationes in
Psalmos* named in full, "sermon" spelled out) and WEB-003 (Augustine's
*inquit* restored). Derive-synthesis 1 cleared SYN-001 (in Bernard 2.11 the
prophets, not the spirit, foresee and foretell) and derive-homily 1 cleared
HOM-002 and HOM-003. Every review of the second round passed.

## What became of the standing findings the run was opened for

| Finding | Outcome |
| --- | --- |
| STU-018 (Homily 27 called the last on Romans) | Repaired by author-study 0: the doxology is placed in Homily 27, read after 14:23. WEB-001 then corrected the clause beside it. |
| STU-017 (the Preface's closing clause in the approved English) | Repaired in the owner record before seeding and in research, study and concise study: the petition is described from *pervigiles* and *exsultantes*, "with ineffable love" for *ineffabili dilectione*. Confirmed by study review 0. |
| RES-019, raised by research review 0 (the Prayer after Communion described in an English rendering of its opening) | Repaired in every edition: study, concise study and homily describe the prayer from the Latin, keeping only "pledge of eternal redemption" for *pignore redemptionis aeternae*, which both study reviews judged a literal rendering. The research map's row (`research/interpretations.md` line 151) and the scope note's "The research records do not reproduce it" (`research/scope.md` line 524) were not revisited, because research did not run again; they stand in the research records. |
| RES-017 (Bernard and Rupert credited with what they do not say) | Repaired by research 0; confirmed by research review 0. |
| SYN-009 (two limits dropped by the concise study) | Repaired by derive-synthesis 0; confirmed by synthesis review 0. |
| STU-019 (Bede cited by a numbering a reader cannot find) | Repaired: Migne's numbering is named, with PL 94 col. 9 ff., and the critical edition's differing number is noted. Study reviews 0 and 1 accept it and observe that three later in-text citations could also say "in Migne's numbering". |
| HOM-001 (the homily no longer named the feast five days away) | Repaired by derive-homily 0: after the Prayer after Communion's pledge the speech says, from the Latin, that we will ask to keep the feast of his birth, five days away, more devoutly the nearer it comes. The length stayed at about 1,440 spoken words. |
| STU-020 (Chrysologus listed as carrying the third lane) | Repaired by author-study 0. |
| RES-018 (two read sermons inside negative-search rows) | Repaired by research 0 and source registration 0. Rereading showed Peter of Celle's Sermo VI runs to OCR line 47391, not 47255; binding 126 and the scope matrix were corrected before the row was pinned. |
| Observation: the bindings header missed an iteration | Repaired by research 0. |

## Findings this run raised that stand

Fresh reviews of a revised text find new things. None of these gated the run;
none is an error of fact, quotation, attribution, doctrine or rights in a
published edition except where the table says so.

| Finding | What it says |
| --- | --- |
| RES-019 (research records only) | See above: the research map and scope note keep the English rendering and the unchecked claim. |
| RES-020 | The research map's Entrance antiphon row and the Alphonsus disposition still say the author-standing registry has no row for him; it gained one on 9 December. Research records only. |
| STU-021 | The apparatus's "Relations among the texts" omits Augustine's join of Psalm 88 with Nathan's oracle (*City of God* XVII.9) and Bernard's of Isaiah 7:14 with Gabriel's greeting (*Missus est* 2.11), so its closing sentence assigns those joins to the study. An attribution slip in the apparatus; the body credits both correctly. |
| STU-022 | A garden-path sentence reporting Irenaeus, *Against Heresies* III.21.4; accurate in substance. |
| STU-023 | The study's English of Bernard 2.11 lets "the one spirit" be read as the one who foresaw and foretold; in the Latin the prophets do. The concise study was corrected (SYN-001); the study's sentence was not, because author-study did not run after the finding. |
| SYN-010 | The concise study's "Aquinas gives both" sits after Jerome's house of David, while Aquinas's "thou" is Judah. |
| WEB-004 | One body citation, "(*Super Romanos* c. 16, l. 2)", leaves its abbreviations unexpanded for a parish reader. |

Observations recorded beside them:

- Synthesis review 1 noted that the study and the owner record describe the
  Solemn Blessing's second invocation (*in fide stabiles, spe gaudentes, et in
  caritate sollicitos*) as "steady in faith, joyful in hope and active in
  charity". A secondary transcription of the approved English reads "firm in
  faith, joyful in hope and active in charity", one word away. The blessing is
  optional and the invocation is a three-word series, but "active" is that
  translation's choice for *sollicitos*. It is left to the owner record and the
  next revision, with STU-021 to STU-023.
- The generated chronology cell names the first reading "2 Kings 7", the
  Douay name, while the reader hears 2 Samuel; the composition row reconciles
  them. This comes from `scripts/_proper_chronology.py` and is the tool's to
  change.
- The research map says the second lane touches the optional solemn blessing;
  the study's second lane does not.

## Host events

- `browser-products build` at installation refused because the inputs of nine
  families had changed since the last record, and `record` did the cold
  builds (13 products, 90,348 files).
- `make check-publication-inventories` failed throughout on the Gemini
  publication inventory, inherited from `origin/main`. `check-commentary-corpus`
  (stale corpus) and `check-catena-accounting` (seven Alphonsus Liguori
  passages from `origin/main` with no fragment edge or disposition) also failed
  at the base; none was this run's to repair.
- The source-family migration ledger's catalog snapshot and the corpus index
  went stale with the run's new source records; both are refreshed at
  reconciliation.
