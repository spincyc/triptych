# Every cycle the Claude 1962 Fourth Sunday of Advent production entered

Run `525a632191b82a44`, `proper-study` v20, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent`, date
2026-12-20, audience "adult parish assembly". It was seeded at `9d63435674`,
the authorization commit, on top of `origin/main` `8cc101d91c`.

Terminal disposition **ACCEPTED**, with no escalations: 56 packets, 56
submitted results and 40 recorded interventions. The engine's own record is
archived in the leaf under
`evaluations/proper-study-results/525a632191b82a44/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Sunday, 20 December 2026 is the Fourth Sunday of Advent, a Sunday of the I
class, in violet; Mass *Rorate caeli*; station at the Twelve Holy Apostles. The
*Calendarium* names no saint on XIII Kal. Jan., so nothing is commemorated. The
FSSP France and ICRSP France Ordos for the date agree on the Mass. The mode is
complete, and ten appointed elements (nos. 88-97, printed pp. 14-15) are keyed.

No GPT or Gemini leaf for this identity existed when the run was seeded or when
it ended; row 04's ChatGPT and Gemini cells still read "Planned". Every brief
closed the other providers' leaves for this identity, their release records and
their review records.

## Commits

| Commit | What |
| --- | --- |
| `9d63435674` | The production-plan authorization line and paragraph bounding this production to identity `04` for provider `claude`, with publication to main authorized; the work-register section and the promised deliverable. |
| `ce214d2da4` | Source registrations, committed after artifact-gates 0: checked passages for Ambrose on Luke II.17, 18, 67 and 73; Augustine on Psalms 5 and 144; Chrysostom on 1 Corinthians X and XI; Jerome on Isaiah 45:8 from PL 24; Cyril on Luke 3:6; the *Catena aurea*'s three extracts on Luke 3:6; metadata-only dated states of the two Ordos and of Anthony of Padua's Latin; fragment-loci edges; the calendar's advent-4 Offertory and two chronology corrections (below). |
| `58b29ccf9a` | The leaf: the first reviewed source checkpoint, stamp `2026-12-06T18:36:52Z`. |
| `55672f9fab` | The second checkpoint: the WEB-001 repairs of all three editions, stamp `2026-12-06T20:21:48Z`. |
| `66dad8d1ff` | Generate-web 1's receipt and the engine's evaluation record. |
| `1541610edf` | The installation. |

## Before seeding and during the run

The browser products for the authorization commit were built cold in a clean,
detached worktree (13 products, 64,699 files, about 14 minutes). At the base
`make -k check-sources` had one failure: `source-family-migration check`
refuses a stale `canonical_catalog_snapshot`. That ledger fails the same way on
`origin/main` `e5725d9341`, and it is not a deploy gate. `test_chronology*`
has eleven failures at the base, and at the end of the run the same eleven
(369 tests). Three further chronology modules (`test_workflow_chronology`,
`test_proper_chronology_reads`, `test_proper_chronology_annotations`) fail five
tests and error two, identically on `origin/main` and on this branch.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 5 each | 0 |
| research-review | 5 | 4 |
| author-study, study-preflight | 4 each | 0 |
| study-review | 4 | 2 |
| derive-synthesis, synthesis-preflight, synthesis-review | 2 each | 0 |
| derive-homily, homily-preflight, homily-review | 2 each | 0 |
| build-artifacts, artifact-gates, generate-web | 2 each | 0 |
| web-review | 2 | 1 |
| every other stage | one | 0 |

Seven cycles, all real defects that cold reviewers found. No gate failed and no
seal went stale. The second rounds of the concise study, the homily and the
build-and-convert stages were not failures. The engine reopened them because
web review 0's finding changed the expansive study they derive from.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the Offertory sings Lk 1:28 and then the closing clause of Lk 1:42, but the shared calendar keyed only Luke 1:28, so the date table lost the Visitation. **RES-002:** the Introit verse, Ps 18:2, had no date row although its title names David. **RES-003:** the Gospel printed as two groups with the same rows. **RES-004:** Jerome on Isa 45:8 was deferred for want of a public-domain Latin, which PL 24 in the library supplies. **RES-005:** two universal negatives about the Fathers on Isa 45:8 outran a sweep that read one Father. Research 1 and source-registration 1 repaired all five; the calendar repair needed the driver's lift of the envelope for the advent-4 entry only (intervention 0004). |
| 2 | research-review 1 | research | **RES-010:** Origen and Amalarius, censured in `author-standing-v1.toml`, carried interpretations; the three-documents guidance admits a censured writer only as structural and contextual evidence. Research 2 made them context. |
| 3 | research-review 2 | research | **RES-015:** the field on Lk 3:6 was set as Gregory against the censured Origen, though Chrysostom (*Hom. in Matt.* X) reads the verse otherwise in a held text. Research 3 added Chrysostom, and Cyril, as the alternative. |
| 4 | research-review 3 | research | **RES-018:** the record said that the Zacynthius scholium 105-3 carries the same sentences as Payne Smith's Cyril on Lk 3:6 and the *Catena*'s Cyril; it begins only at "no longer Israel only". Research 4 corrected the record and left unresolved whether Cyril's opening sentences come from his Luke or his Isaiah; research-review 4 passed. |
| 5 | study-review 0 | study | **STU-001:** the second interpretation never treated the Introit. **STU-002:** a fixed formula, "In this interpretation", twelve times. **STU-003:** texts credited with the study's inferences. **STU-004:** roles given by a shared word or a verse the Mass does not read. **STU-005:** Luke's form of Isaiah 40 called his own where it is the Greek's; the study now says only that it differs from the Vulgate Isaiah. **STU-006:** two interpretations shared one anagogical sense. |
| 6 | study-review 1 | study | **STU-004**, the remainder, local. Author-study 2 repaired it; study-review 2 passed. |
| 7 | web-review 0 | study | **WEB-001:** RG, RGMR, CMAA, PL and NPNF were never expanded, and "Heb." stood both for the Hebrew psalm numbering and for the Letter to the Hebrews. Author-study 3 repaired the study; study-review 3 passed. The engine then reopened the concise study and the homily, which made the same expansions in their References and note; synthesis-review 1 and homily-review 1 passed, and web review 1 passed on the new conversion. |

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-5`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Each worker received its packet by exact path and SHA-256, a result path, a worker-owned scratch directory, the pinned environment, provenance, the reservation of git and `advance` to the driver, no tool or shared-calendar edits, and the independence terms. |
| 0001-0015 | research 0-4, source-registration 0-4, research-review 0-4 | Host notes (products, working projections, base state, toolchain); earlier results and receipts as read-only context. 0004 lifted the shared-calendar bar for the advent-4 entry only, on the precedent of `18ff53ff73`, and closed it again afterwards; 0013-0014 stated which source records were the run's own to correct. |
| 0016-0021 | author-study 0-2, study-review 0-2 | The accepted research and reviews as read-only context; defect classes earlier Claude studies blocked on, with no wording prescribed; in iterations 1 and 2, how earlier repairs of the same findings had over-corrected, and that the last finding was local. |
| 0022-0025 | derive-synthesis 0, derive-homily 0 and their reviews | The corrections a compression could undo, standing advisories not to inherit, and defect classes earlier Claude concise studies and homilies blocked on. |
| 0026-0028 | build-artifacts 0, generate-web 0, web-review 0 | Host facts; the checkpoint commits `ce214d2da4` and `58b29ccf9a`. |
| 0029-0037 | the WEB-001 cycle | Author-study 3 told the finding was local; derive-synthesis 1 and derive-homily 1 told what changed upstream and reminded that the editorial abbreviation rule covers every independent edition; the checkpoint commit `55672f9fab`; cold reviews with host facts only. |
| 0038-0039 | install-publication | The installer brief (`record` and `check`, not `prune`; scoped binding refreshes; only the Claude cell of row 04, its marker and the Claude inventory rows). 0039 corrected the brief, below. |

None of the recorded interventions supplied a content conclusion; each finding
reached its owner through the packet's own route.

Host events, each disclosed by the worker concerned or found by the driver:
- **Envelope.** The first envelope closed all of `~/.claude/`, which hid the
  global guidance from the first workers. From source-registration 0 on it
  closed only the harness's project and tool-results directories.
- **A false staleness claim.** Research 1 said the GPT `pc-s04-year-b` leaf's
  chronology record was stale at the base. The driver found it current at the
  base; this run's Ps 18 binding is what makes its snapshot stale (below).
- **Idle workers.** Source-registration workers 0, 1, 2 and 4 stayed "waiting on
  background work" after replying, and the driver stopped each before running
  gates.
- **Stray files.** A worker run without the pinned environment left a git-ignored
  `scripts/__pycache__`, which the driver removed. Web review 0 left a 339 MB
  ignored cache under `build/source-library/`.
- **A proof comparison.** Derive-homily 1 wrote the committed `90-note.tex` over
  its draft for one comparison proof, then restored its draft.
- **Closed directory.** The harness saved two large outputs into the closed
  tool-results directory (generate-web 0, homily-review 1); neither worker
  opened them.
- **The installer brief.** The brief forbade `ADOPT=1`, which is tighter than
  the repository's scoped rule (`make refresh-release-bindings ADOPT=1 ONLY=`
  restricted to the production's own paths). The installer stopped with a
  BLOCKED draft naming the 84 paths it needed. They were:
  - 35 leaf files;
  - the 3 release records;
  - 11 source records from `ce214d2da4`;
  - 35 unchanged committed records reached through the leaf's
    `research/source-bindings.toml`, none of them changed on main since the
    base.

  The driver checked each path and recorded 0039. The installer ran exactly
  that adoption, re-ran the gates and replaced its draft before it was
  submitted.

## Sources the run settled

- **Calendar.** The advent-4 Offertory encodes the unnumbered closing clause from
  Luke 1:42 as a second passage, keeping the printed *Luc.* 1, 28.
- **Chronology.** David's traditional attribution for Ps 18:2-7, and the Luke
  3:4-6 orientation context marked whole-passage, so the Gospel prints once.
- **Jerome on Isa 45:8.** From a transcription of PL 24 read on its page
  images.
- **Luke 3:6.** The *Catena aurea*'s three extracts (Chrysostom, Cyril, Gregory),
  with the attribution of Cyril's opening sentences left unresolved.
- **Occurrence.** The FSSP France *Ordo du mois* and the ICRSP France Ordo, read
  on 6 December 2026 and registered as dated, metadata-only editions.

## Findings that did not gate

Across fifteen cold reviews the run raised fifteen distinct blocking findings,
all repaired. Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results:
- research: RES-021;
- study: STU-012 to STU-015;
- concise: SYN-002 to SYN-005;
- homily: HOM-001 to HOM-009;
- web: WEB-002 to WEB-004.

Worth a first revision, in this order:
- **WEB-003.** "Ps 56:8, Heb. 57:7" should be Heb. 57:8
  (`sections/30-way-into-the-heart.tex` line 163).
- **SYN-004.** The concise study's anagogical row has Ambrose say the flower
  "will be restored"; his Latin is present, *nunc … reparatur*.
- **HOM-007.** "The angel says to Mary, 'Hail, Mary, full of grace'": the name is
  the Offertory's addition, not Luke's.
- **HOM-008.** The homily says Paul brought the Corinthians down, then that only
  the Lord brings a proud man down, and never reconciles the two.
- **STU-014.** The expansive study still puts "like" inside Schuster's quotation
  marks; the concise study was repaired.
- **WEB-002 and SYN-005.** "This interpretation follows Gregory, for two
  reasons" announces the study's choice. Author-study 3 left it because study
  review 0's STU-002 repair kept that one sentence.
- **WEB-004.** "17 U.S.C." unexpanded in both studies' Rights paragraphs.
- **STU-012, STU-013, STU-015, SYN-002, SYN-003, RES-021, HOM-001 to HOM-006
  and HOM-009:** wording, attribution, citation and record details.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The GPT `pc-s04-year-b` leaf's chronology snapshot is stale through this run's Ps 18 David binding, which adds a generated row; its gate still passes because typed leaves assemble chronology live. | research 1; driver check | Another provider's leaf (`guidance/staleness.md`). |
| The Clementine Vulgate record prints "Galiææ" at Lk 3:1. | research | Shared text record. |
| The Gregory *Homiliae in Evangelia* EPUB is listed `storage = "tracked"` while `.gitignore` excludes EPUBs, so the research-phase check fails where the payload is absent. | research workers | Shared source library. |
| The Chrysostom CCEL edition record lacks a translator credit; correcting it repins GPT and Gemini bindings. | source-registration | Cross-provider repin; needs explicit authority. |
| Anthony of Padua's work record has a `locus_pattern` that excludes Advent IV. | source-registration | Shared source library. |
| Ambrose's `luke-1-28-29` passage gives locus 2.8 where the text runs 8-9; Augustine's Wikisource Ps 79 passage gives 79.2 where 79.3 is meant. | research | Shared source library. |
| The generated date page: the 1 Cor composition row has no place; the Ps 18:2 setting cell names a theme; it prints production wording ("research pending", "Project Gutenberg eBook 1581", "USCCB web state"), leaves NABRE and USCCB unexpanded, and doubles a closing quote in "'David, King,'". The same generator wording is in 89 generated pages. | synthesis-review 0-1, web-review 0-1 (observations) | Shared generator and corpus. |
| Earlier Claude 1962 leaves use Origen and Amalarius without the treatment RES-010 required. | research-review 1 | Earlier leaves; a later revision. |
| `source-family-migration-v1.toml`'s `canonical_catalog_snapshot` is stale on `origin/main`. | base check | Shared ledger, not a deploy gate. |
| Suggested workflow criteria: a censure check at research preflight; a check that a catena's alternative readings of a consequential verse are represented; lane `authors` in `proper-components.toml` checked against the names cited (STU-013). | RES-010, RES-015, STU-013 | Workflow owner. |

## After acceptance

Main gained 12 commits during the run: the Gemini altar-server guide series
and their types, a promulgated Roman Missal DAG on the acta-missalis page, a
liturgy browser UI change, and the release-binding and corpus-index refreshes
over each. A read-only trial merge conflicted
only in the three derived release files. The branch is reconciled with main
after the archive commit, so the reviewed conversion stands for the commit the
run accepted. Publication to main is authorized for this production.
