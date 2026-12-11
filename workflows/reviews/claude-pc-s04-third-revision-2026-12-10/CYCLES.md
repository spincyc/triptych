# The third Claude Fourth Sunday of Advent, Year B revision

Run `5b57cb77a7471c9a`, `proper-study` v21, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b`,
date 2026-12-20, audience "adult parish assembly", research handoff
[`HANDOFF.md`](HANDOFF.md). Seeded at `0a520b77f3`. Terminal disposition
**ACCEPTED** on the first pass through every stage, with no escalations: 21
packets, 21 accepted results and 15 recorded interventions, each a one-line
summary. The second revision's account is
[`../claude-pc-s04-second-revision-2026-12-09/CYCLES.md`](../claude-pc-s04-second-revision-2026-12-09/CYCLES.md).

This run's engine record is archived under
`evaluations/proper-study-results/5b57cb77a7471c9a/`, beside the earlier runs.
The archive replaced one host scratch path in research 0's result with a
placeholder; `redaction-receipt.json` records the change with the native and
archived hashes, and no other byte differs.

On 10 December 2026 the maintainer asked for the known issues the Advent IV
work had left standing to be fixed, without changing any GPT or Gemini file.
For this leaf, those are the advisories and observations the second revision
recorded. The run ran beside the second Claude 1962 Advent IV revision
(`440bb05ac989b61b`) in the same checkout, each worker closed to the other
leaf.

GPT's leaf for this identity stays published and its catalog cell is
unchanged; the Gemini cell still reads "Planned". Every brief closed GPT's
leaf, its release records, its catalog cell, its built pages and its review
records, and every other provider's propers leaves.

## Before seeding

| Commit | Change |
| --- | --- |
| `506fc0f7bf`, `080017b667`, `e0ae738eb4`, `f5c4f68426`, `51230f75ec` | Shared chronology fixes: the review diff reads both revisions' own works; Maas named before each quotation in the Lucan-account basis; the Galatians date label restored to what its basis supports; `orientation-v4` reader forms amended (quoted titles, 2 Samuel for the first reading); both Advent IV leaves' chronology snapshots refreshed. |
| `5093c66e5a` | The shared formulary owner record describes the Advent Solemn Blessing from the Latin. |
| `4f3dfcc61c` | [`HANDOFF.md`](HANDOFF.md). |
| `0a520b77f3` | The Claude publication inventory refreshed for the archives of 9 December. |

## Commits of the run

| Commit | What |
| --- | --- |
| `719ea2559f` | The owner record's Solemn Blessing corrected after seeding. `5093c66e5a` had followed a review observation that gave the second invocation as *in caritate sollicitos*; the 2002 Missal (p. 370) reads *in caritate efficaces*. The owner record now says "effective in charity", and resolve-context's account was corrected by research. |
| `86995e1128` | The reviewed research, source registration, study, concise study and homily check (below), committed before generate-web so the edition revisions were clean (stamp `2026-12-10T19:07:43Z`). |
| `41e965d198` | The installation: web review 0 recorded as the study reader's inspection, the Claude inventory refreshed, browser products recorded, release bindings refreshed (scoped), and the run's new source records adopted. |

## What the run did

**Research** repaired RES-019 (the three Prayer after Communion rows of the
research map now describe what the prayer asks, keyed to the Latin, and the
scope note claims only what was checked) and RES-020 (the stale clause that
Alphonsus Liguori has no author-standing row was removed from the map and his
disposition row). The map's Solemn Blessing row now describes the second
invocation from *in caritate efficaces*. An uncapped discovery pass found
passages the library had gained since the second revision: Cyril of
Alexandria and John Chrysostom on Isaiah 7 and 45, Cornelius a Lapide on
2 Kings 7 and Isaiah 45:8, and Ambrose's *Apologia David altera* 23 and 30
were read and bound (bindings 129-142). They confirm the study's readings and
change none of them.

**Source registration** registered the USCCB readings page as of 10 December
and the Internet Archive capture of the Saint Louis University "Thoughts from
the Early Church" page as restricted metadata (bindings 143, 144), wrote
admitted rows for the fourteen new passages, and re-pinned the Honorius row
after rereading the OCR.

**Author-study** made each repair inside its own sentence or paragraph.
STU-021: the apparatus's relations paragraph names Augustine's join of
Psalm 88 with Nathan's oracle (*City of God* XVII.9) and Bernard's of
Isaiah 7:14 with Gabriel's greeting (*Super Missus est* 2.11), and claims as
the study's own only the links no author is named for. STU-022 and STU-023:
in Bernard 2.11 the prophets foresee and foretell, and the Irenaeus sentence
reads cleanly. WEB-004: "*Super Romanos*, chapter 16, lecture 2". The
blessing's second invocation reads "steadfast in faith, rejoicing in hope and
effective in charity" in the appointed-text note and the opening map. The
comparison now reports Lapide's contrary ranking of the literal sense of
Isaiah 45:8 (*hæc de Christo ad litteram accipienda sunt*). Bede's homily
carries "in Migne's numbering" at its first citation.

**Derive-synthesis** cleared SYN-010 (Aquinas has the Virgin or Judah call
the child, checked in the Parma edition), followed the study's blessing and
Lapide changes, narrowed the scope note's closing sentence as STU-021 did, and
shortened the scope note and References so the print export stays at twelve
pages. **Derive-homily** found the speech used none of the changed sentences;
it is unchanged at 1,442 spoken words.

Every review passed on its first reading.

## What became of the standing findings the run was opened for

| Finding | Outcome |
| --- | --- |
| STU-021 (relations paragraph assigns Augustine's and Bernard's joins to the study) | Repaired by author-study 0 and derive-synthesis 0; confirmed by study review 0. |
| STU-022 (garden-path sentence on Irenaeus) | Repaired by author-study 0. |
| STU-023 (Bernard 2.11's English lets "the one spirit" foresee) | Repaired by author-study 0: the prophets foresee and foretell. |
| SYN-010 (Aquinas's "thou" beside Jerome's house of David) | Repaired by derive-synthesis 0. |
| WEB-004 (unexpanded *Super Romanos* citation) | Repaired by author-study 0. |
| RES-019 (Prayer after Communion described from an English rendering in the research map) | Repaired by research 0. |
| RES-020 (stale no-standing clause for Alphonsus) | Repaired by research 0. |
| Observation: the Solemn Blessing described in the approved English's word | Repaired in the owner record (`5093c66e5a`, corrected by `719ea2559f`), research, study and concise study, from *efficaces*. |

## Findings this run raised that stand

None gated the run. None is an error of fact, quotation, attribution, doctrine
or rights in a reader-facing edition.

| Finding | What it says |
| --- | --- |
| RES-021 | `research/scope.md` section 6 still says the library holds no Lapide on Isaiah or Kings; the same record now reports reading him. Research records only. |
| RES-022 | Reading 3's Limits bullet on the literal sense of Isaiah 45:8, and the Comparison's list of real disagreements, name only Aquinas and Jerome; Lapide's contrary ranking is recorded in `scope.md` section 7 and the map's 10 December section. The study and concise study report it. |
| RES-023 | The research map's Reading 2 gives Ambrose, *In Lucam* II.15, the narrative form of the point and Bede the outright statement; Ambrose already says outright that the manner was kept for the angel to tell (binding 63). |
| STU-024 | Two paragraphs of the study close on a small rhetorical turn (a chiasmus on the letter's first and last words; "it does not say how"). |
| STU-025 (accepted) | The body never presents Aquinas's reading of the verb of Isaiah 7:14; the authors declined the lead. |
| SYN-011 | The concise study carries the same two closers as STU-024. |

Observations recorded beside them: two header comments in
`research/source-bindings.toml` (near lines 82 and 1318) still say Lapide on
Isaiah 45:8 is not cited, which the study now does; `scope.md` section 1's
"Form read" bullet does not list the readings of 10 December; the apparatus's
list of authors read only in English omits Theodoret. The concise study's
twelfth page is full: any addition moves the rights notice to a thirteenth.

## Host events

- The run shared the working source projection under
  `.scratch/browser-data-work` with the 1962 run. The 1962 run's first
  research preflight failed on that projection's drift and was re-entered;
  this run's was not affected.
- `browser-products build` at installation refused because inputs had changed
  since the last record, and `record` did the builds (13 products).
- Installation adopted 39 Ambrose, Cyril, Chrysostom and Lapide source records
  that the leaf's bindings now cite. They had been on `main` since 8 December
  (Catena Omnia Waves 5-6) but no leaf had bound them. The installer's brief
  did not list them, so it returned them to the driver, who adopted them with
  `make refresh-release-bindings ADOPT=1 ONLY=…` under the maintainer's
  authority; the installer then re-ran every publication gate.
- `make check-publication-inventories` failed throughout on the GPT and Gemini
  inventories, which this work could not edit. `check-source-family-migration`
  and `check-corpus-index` went stale with the new records; they are refreshed
  at reconciliation.
