# The Claude Fourth Sunday of Advent, Year B revision

Run `03c1de71eac2736a`, `proper-study` v21, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b`,
date 2026-12-20, audience "adult parish assembly", research handoff
[`HANDOFF.md`](HANDOFF.md). Seeded at `ccfabe4f94`. Terminal disposition
**ACCEPTED**, with no escalations: 25 packets, 25 accepted results and 17
recorded interventions. The engine's record is archived in the leaf under
`evaluations/proper-study-results/03c1de71eac2736a/`, beside the first run's
`4ff8210409c9cb67`, whose account is
[`../claude-pc-s04-production-2026-12-07/CYCLES.md`](../claude-pc-s04-production-2026-12-07/CYCLES.md).

On 8 December 2026, after the first run was published, the maintainer asked
for every known issue that had arisen from that work to be fixed and the
result pushed to `main`. The shared-tool issues were fixed first, and the
leaf's standing findings were then carried into this revision run.

GPT's leaf for this identity stays published and its catalog cell unchanged;
the Gemini cell still reads "Planned". Every brief closed GPT's leaf, its
release records, its catalog cell, its built pages and its review records,
and every other provider's propers leaves.

## Shared-tool fixes before seeding

| Commit | Change |
| --- | --- |
| `9aeb304f9e` | `print-document` keeps its work directory beside an explicit `--out` (or under `TRIPTYCH_PRINT_WORK`), not in the checkout's `.scratch/`, and redacts the longest path prefix first in its receipt. |
| `85b7e0e0cb` | The web converter names a section reference in an unnumbered study by its heading, so a `\ref` no longer prints a heading count or a bare label. Eight links in seven GPT web conversions improve with it; no GPT file was edited. |
| `56053a5d48` | `proper-study` v21: the `section-references` preflight refuses `\ref` and its relatives in a v21 study, synthesis or homily; the guidance and the author fragment name sections in words. `orientation-v4`, the reader-form date page ("2 Kings 7:1", written-out source names), is current for new runs; v1 to v3 leaves regenerate byte-identically. |
| `8b97fc479e` | This leaf's date page, annotations and table regenerated as `orientation-v4`; [`HANDOFF.md`](HANDOFF.md). |
| `2a7652675f` | The web-editions producer shares `orientation-v4`'s book-name cache with its forked conversions; without it `browser-products record` refused to fork. |
| `d5c4576ea9`, `ccfabe4f94` | Browser products, release bindings (15 stale paths, scoped) and the corpus index re-recorded over those changes. |

## Commits of the run

| Commit | What |
| --- | --- |
| `7c4968b624` | Context, research and source registration: Bede's Gospel homilies in Migne PL 94 (public-domain OCR), the 8 December Book of Blessings Advent-wreath transcription state (metadata only), the PL 94 containment entry, and the re-pinned dispositions. |
| `dd81817b91` | The reviewed study, concise study and homily. |
| `4aa7d72bfb` | Build-artifacts' production note, committed so the edition revisions were clean before web generation (stamp `2026-12-08T22:40:35Z`). |
| `e58d70d9ef` | Generate-web 0's receipt (conversion `4079d0ce…`) and the engine's findings record. |
| `88579f525d` | The installation. |

## The one repair cycle

Research review 0 returned CHANGES_REQUIRED on **RES-015**: the research used
Amalarius of Metz, *Liber officialis* IV.30, as interpretive support for
Reading 3, though the author-standing registry records his censure (Quierzy,
838), which allows a censured writer only structural and contextual evidence.
Research 1 recorded the censure, counted three censured writers, kept
Amalarius to context (the *Rorate* sung as the Advent Vespers versicle), and
rested the step to the faithful's hearts on Rupert alone, still marked as
synthesis. Source registration 1 re-pinned binding 114, the only binding that
moved. Research review 1 passed. Every later review passed at its first round.

## What became of the first run's standing findings

| Finding | Outcome |
| --- | --- |
| RES-012 (Ambrose and Bernard credited with the step to the hearer) | Repaired by research 0: Ambrose and Bernard are credited only with what they say of and to Mary; the step rests on Bede and Peter Chrysologus, who make it themselves. Confirmed by research review 0. |
| RES-013 (Jerome's two readings out of his order) | Repaired by research 0; confirmed. |
| RES-014 (Aquinas *In Isaiam* 45 tagged to Reading 2) | Repaired by research 0; confirmed. |
| STU-013 (the Preface's *sustinuit* only as "bore") | Repaired in research, study and concise study: "awaited" first, "carried" second, with the Vulgate usage behind it. Confirmed by study review 0. The shared formulary owner record still says "bore"; see below. |
| STU-014, STU-015, STU-016, HOM-006 | Repaired by author-study 0; confirmed by study review 0. |
| SYN-008 (a Douay–Rheims quotation not the bound witness's) | Repaired: only the verb is quoted. Confirmed by synthesis review 0. |
| HOM-010 (Bernard's house of Jacob) | Repaired by derive-homily 0: Bernard's reason is given in his own order. Homily review 0 passed, checking Bernard at *Missus est* 4.2. |
| HOM-011 (the Ambrose credit in the note) | Repaired by derive-homily 0; homily review 0 passed. |
| Observation: Rupert and Bernard 4.8 on the *Rorate* imagery | Taken into Reading 3's moral sense. |
| Observation: bindings without a `loci` key | `loci` added to bindings 32, 38, 54, 55, 67 and 70; binding 39 keeps its loci in its notes, because its sermon divisions do not fit the work's locus pattern. |
| Observation: provenance headers stopping at iteration 1 | Both headers now record the first run's iteration 2 and this run. Research review 1 notes that the bindings header does not record research 1's change to binding 114. |
| Observation: the Eusebius scholium not cited in the body | Cited in the study's body. |
| Observation: page-2 lookups | Synthesis review 0 repeated them on the `orientation-v4` page and found it usable. |

## Findings this run raised that stand

Fresh reviews of a revised text find new things. Eight advisories stand; none
gated the run.

| Finding | What it says |
| --- | --- |
| RES-017 | Two summary cells in `research/interpretations.md` credit Bernard (*Missus est* 2.11) with Mary's knowing Isaiah, which only Ambrose and Bede say, and Rupert with reading *aperiatur terra* as the faithful's hearts. The study's own translation of Bernard is correct. |
| RES-018 | Peter of Celle's Sermo VI and Honorius's Annunciation sermon, both read, sit only inside the negative-search rows; binding 115 points Honorius at the volume's index. Neither sermon is used. |
| STU-017 | The study's Preface note ends with the approved English clause ("watchful in prayer and exultant in his praise"), "them" for "us". |
| STU-018 | The study calls Chrysostom's Homily 27 "the last" of his homilies on Romans; Homily 28 follows. It is on the published web page. |
| STU-019 | Bede's homily is cited as I.1 (Migne's order); the critical edition and the English translation number it I.3. |
| STU-020 | `proper-components.toml` lists Peter Chrysologus as a carrying author of the third interpretation, where his role there is an analogue. |
| SYN-009 | The concise study drops two limits the study keeps ("in *In Lucam* II.14–18"; "one way in which"). |
| HOM-001 | The homily no longer names Advent or the birth five days away; the published version had one sentence on it. |

Shared records that need their owner:

- The shared formulary owner record
  `temporal/shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`
  summarises Preface II with "bore" and closes on the clause STU-017 names.
  This leaf's chronology record pins that file's hash, so changing it means
  regenerating the leaf's chronology files; it was not changed during the
  run.
- `author-standing-v1.toml` has no row for Alphonsus Liguori (used in support
  only) or Peter of Celle (not used).

## Host events

- A system package upgrade replaced Pandoc's Haskell libraries while
  `browser-products record` ran before seeding; the record failed on a missing
  shared library and succeeded on retry with the same Pandoc 3.11.
- `make check-publication-inventories` failed throughout on the Gemini
  publication inventory (Gemini altar-server guides missing), inherited from
  `origin/main` and left to its owner.
- The source-family migration ledger's catalog snapshot went stale with this
  run's new source records; it is refreshed at reconciliation, as before.
