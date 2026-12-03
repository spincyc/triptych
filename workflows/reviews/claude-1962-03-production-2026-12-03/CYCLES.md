# Every cycle the Claude 1962 Third Sunday of Advent production entered

Run `8c9751d023c6a0bb`, `proper-study` v20, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/03-third-sunday-of-advent`, date
2026-12-13, audience "adult parish assembly". It was seeded at `f5339c9335`,
the authorization commit, on top of `origin/main` `a4587f0301`.

Terminal disposition **ACCEPTED**, with no escalations: 37 packets, 37
submitted results and 25 recorded interventions. The engine's own record is
archived in the leaf under
`evaluations/proper-study-results/8c9751d023c6a0bb/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Sunday, 13 December 2026 is the Third Sunday of Advent, a Sunday of the I
class: violet or, by permission, rose; Mass *Gaudete in Domino*; station at St
Peter's. St Lucy (III class) falls on the same day and is not commemorated
(Rubricae generales 15, 95, 111 a). The FSSP France and ICRSP France Ordos for
the date agree on the Mass. The mode is complete, and ten appointed elements
(nos. 21-30, printed pp. 4-5) are keyed.

GPT and Gemini leaves for this identity were already published when the run was
seeded. This production is independent of them: every brief closed the other
providers' propers leaves, their release records and their review records, and
no worker opened them. At installation their catalog cells and markers were
preserved and their pages not read.

## Commits

| Commit | What |
| --- | --- |
| `f5339c9335` | The production-plan authorization line and paragraph bounding this production to identity `03` for provider `claude`, with publication to main authorized; the work-register section and the promised deliverable. |
| `d83fd90d8d` | Source registrations, committed after artifact-gates 0: new works and passages for Augustine, *Sermones* 21, 46, 171, 288 and 293, and Theodoret on Philippians; checked passages of Augustine on Psalm 79, Cyril on John 1, Jerome on Isaiah 63 and Aquinas on Philippians 4, John 1:26 and Isaiah 35; metadata-only dated states of the two Ordos and of Anthony of Padua's Latin; fragment-loci edges; the chronology event for the Gospel. |
| `c317b7ac91` | The leaf: the reviewed source checkpoint. All three editions carry the stamp `2026-12-03T17:51:36Z`. |
| `3ad4414aca` | Generate-web 0's receipt and the engine's evaluation record. |
| `2270706b1a` | The installation. |

## Before seeding and during the run

The native TeX runtime cache (`wasmtex-2026-47ff73bab1a2e548`, 3048 payloads)
was verified before seeding, and the pinned pandoc 3.11 and Markdown 3.10.3
were installed outside the checkout. The browser products for the authorization
commit were built cold in a clean, detached worktree (13 products, 31,867
files, 603 s beside another workspace's build) while resolve-context 0 ran, so
`calendar-rubrics` refused in that stage. At the base `make -k check-sources`
passed with no failures. `test_chronology*` has eleven failures at the base; the
run added none (369 tests, the same failing set, with research 0's chronology
edits in the tree).

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 2 each | 0 |
| research-review | 2 | 1 |
| author-study, study-preflight | 3 each | 0 |
| study-review | 3 | 2 |
| derive-synthesis, synthesis-preflight | 2 each | 0 |
| synthesis-review | 2 | 1 |
| derive-homily, homily-preflight | 2 each | 0 |
| homily-review | 2 | 1 |
| every other stage | one | 0 |

Five cycles, all real defects that cold reviewers found. No gate failed, no
seal went stale and no stage reopened an upstream owner. The web review passed
on its first try.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** Augustine, *Sermo* 293.5, was treated as quoting the Communion's verse (Isa 35:4); his words follow Isaiah 63:9 in the Greek form. **RES-002:** interpretation 3's claim conflicted with Augustine's own answer on the past tense of Ps 84:2-3, and Bellarmine was credited with a thanksgiving he does not mention. **RES-003:** Anthony of Padua, who carries two interpretations, was missing from the comparison of commentators on this Mass. **RES-004:** three Aquinas rows were deferred for rights although public-domain printings are held. Research 1 and source-registration 1 repaired all four. |
| 2 | study-review 0 | study | **STU-001:** Fathers credited with the interpretation's own thesis. **STU-002:** appointed texts credited with the study's inferences, in all four interpretations. **STU-003:** John as the voice and Christ as the Word never explained. **STU-004:** interpretation 4 did not answer its own difficulty, the fear of hearers who know their guilt. **STU-005:** English composed for the Secret and Postcommunion. |
| 3 | study-review 1 | study | **STU-014:** Augustine, *Sermo* 293.4, credited with asking a man to "own" the darkness in his heart. Author-study 2 repaired the three places; study-review 2 passed. |
| 4 | synthesis-review 0 | concise study | **SYN-001:** in five places the comparison misled on which interpretation holds which answer. Derive-synthesis 1 repaired them; synthesis-review 1 passed. |
| 5 | homily-review 0 | homily | **HOM-001:** the speech did not say plainly what the Lord's nearness is, left out that Christ died, and did not say how he is near now. **HOM-002:** a hearer often could not tell whether "he" was John or Christ. Derive-homily 1 repaired both; homily-review 1 passed. |

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-5`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Each worker received its packet by exact path and SHA-256, a result path, a worker-owned scratch directory, the pinned environment, provenance, the reservation of git and `advance` to the driver, no tool or shared-calendar edits, and the independence terms. |
| 0001-0006 | research 0-1, source-registration 0-1, research-review 0-1 | Host notes (products, working projections at the producers' default destination, base state, toolchain); earlier results and receipts as read-only context; defect classes earlier research reviews blocked on; in iteration 1, which shared records were the run's own to correct. |
| 0007-0012 | author-study 0-2, study-review 0-2 | The accepted reviews and settled corrections as read-only context; defect classes earlier Claude studies blocked on, with no wording prescribed; in iterations 1 and 2, how earlier repairs of the same findings had over-corrected, and that the last findings were local. |
| 0013-0020 | derive-synthesis 0-1, derive-homily 0-1 and their reviews | The accepted reviews, the corrections a compression could undo, standing advisories not to inherit, and that findings were local. |
| 0021-0024 | build-artifacts, generate-web, web-review, install-publication | The contribution-line check; checkpoint commits; the installer brief (`record` and `check`, not `prune`; serial scoped binding refreshes; only the Claude cell, marker and inventory rows; the other providers' cells preserved and not read). |

None of the recorded interventions supplied a content conclusion; each finding
reached its owner through the packet's own route.

Host events, each disclosed by the worker concerned. The first study author
searched the harness session's shared `tool-results` directory for string
matching, then redid the check on its own readings; the envelope closed that
directory from study-review 0 on. Research-review 0 stopped a filename search
over the whole filesystem and used none of it. Source-registration 1 listed file
names, once across the checkout after a failed `cd`, and opened no closed file.
The harness refused one over-wide search in research 1; it did not run and was
not retried. The study reviews and the second concise review read Anthony of
Padua's text on the registered live pages; downloaded copies stayed in scratch.

## Sources the run settled

- **Latin.** The 1962 typical edition governs. The Pustet 1862 wording of the
  Epistle and the Communion differs from it, so the Latin delivery for the ten
  texts is Mame 1922, whose words are the same as 1962 in all ten.
- **Occurrence.** The FSSP France *Ordo du mois* and the ICRSP France Ordo, read
  live on 3 December 2026 and registered as dated, metadata-only editions.
- **Chronology.** An event for the Gospel (John answering the envoys at Bethany
  beyond the Jordan) with its binding and orientation.

## Findings that did not gate

Across ten cold reviews the run raised thirteen distinct blocking findings, all
repaired. Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results:
- research: RES-013 to RES-017;
- study: STU-023 to STU-027;
- concise: SYN-006 and SYN-008 to SYN-011;
- homily: HOM-007 to HOM-011 (HOM-006 accepted);
- web: WEB-001 to WEB-003.

Worth a first revision, in this order:
- **SYN-002.** The expansive study's scope appendix says that the Sundays of
  Advent are preferred to any occurring feast, without the exception for the
  Immaculate Conception (Rubricae generales 15). The concise study is correct.
- **HOM-008.** "Nothing they saw would have told them" says more than the Gospels
  do (Jn 1:32-33; Lk 3:21-22).
- **STU-023.** The first interpretation quotes the Communion as "behold our God";
  the clause is "behold our God will come" (`sections/20-near-and-unknown.tex`
  lines 94-95).
- **STU-027.** One literal sentence from Anthony matches Spilsbury's published
  English while the appendix calls the English the study's own.
- **WEB-001.** The Gospel note does not list *ad Ioánnem* for the Vulgate's *ad eum*.
- **STU-024 to STU-026, WEB-003, SYN-008 to SYN-011, HOM-007 and HOM-009 to
  HOM-011:** wording, attribution and citation details.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The 1962 finding aid marks the Alleluia (Ps 79:3) as composed, so the date table has no row for it. | resolve-context 0; web-review 0 | Shared calendar record. |
| `author-standing-v1.toml` has no rows for Bernard or Alphonsus Liguori. | research 0 | Shared source library. |
| `formulary-loci.yaml` lists nothing for `advent-3`. | research 0 | Shared source library. |
| Aquinas on John 1:26 is verified but deferred until two shared records or rules change. | source-registration 1 | Shared source library. |
| Cassiodorus on Psalm 79 is available from the host that supplied his Psalm 84 but was not bound. | research-review 1 (RES-015) | A later research round. |
| Rubricae generales Missalis romani no. 503 is not among the bound places of the leaf's Missal binding. | homily-review 0 (HOM-006, accepted) | It would reopen the research and every later review. |
| Anthony quotes Isaiah 1:3 just before the sentence the study uses; neither study records it. | homily-review 0 (observation) | A later research round. |
| The chronology event for John 1:19-28 adds a generated date row to the GPT and Gemini readers of this Sunday and moves the "Last revised" stamp on 130 existing readers. | install-publication 0 | Generated from the shared chronology; no GPT or Gemini source file changed. Their owners may want to look at the new row. |

## After acceptance

Main gained 41 commits during the run, among them corrections to the Claude F03
studies, a Gemini *Magnificat* dossier and a redesign of the reader pages. A
read-only trial merge conflicted only in five generated files. The branch is reconciled with main after the archive commit, so the
reviewed conversion stands for the commit the run accepted. Publication to main
is authorized for this production.

Archiving needed one tooling change, made after acceptance as
`workflows/OPERATOR.md` provides. A research 0 note names a file in a sibling
worker's scratch directory through `..`. `tools/proper-study-run-archive`
refused every `..` under the declared directory, although its documented rule
refuses only a path that leaves it. It now tracks the depth and refuses as soon
as a path steps outside. Two tests cover the refusal and the redaction.
