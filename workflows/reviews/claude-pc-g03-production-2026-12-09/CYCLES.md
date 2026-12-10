# Every cycle the Claude postconciliar Immaculate Conception production entered

Run `0b5aaace6f7454a3`, `proper-study` v21, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/general-calendar/pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc`,
date 2026-12-08, audience "adult parish assembly". Seeded at commit
`b8721dcd83` on 2026-12-09T12:35Z and accepted at 2026-12-10T04:51Z.
Terminal disposition **ACCEPTED**, with no escalations: 74 packets, 74
accepted results, 53 interventions. The engine's own record is archived in
the leaf under `evaluations/proper-study-results/0b5aaace6f7454a3/` by
`tools/proper-study-run-archive` (receipt schema 8). Intervention 0002, a
driver host note to source registration 0, named a worker's scratch
directory by its absolute path, and five research results did too. The
archive replaces that directory with `<worker-scratch>` in those six files
and records their original and archived hashes; the native run is
unchanged. The intervention opt-in was added to the tool for this run after
it was accepted. This file is the driver's account of why the run went
round, which the run directory does not state.

The run is an independent Claude production. Its workers were closed to
every provider's 1962 leaves for the feast, every other provider's
postconciliar propers leaves, every provider's article, monograph or study
on the Immaculate Conception, and the Claude Rue du Bac study produced
alongside it in a separate lane. Two workers disclosed incidental exposure,
listed under host interventions below; neither used what it saw.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research-review | 5 | 3 |
| study-review | 7 | 4 |
| synthesis-review | 4 | 2 |
| homily-review | 3 | 1 |
| web-review | 2 | 1 |
| every program gate | one per round | 0 |

Eleven cycles in all, which are the run's non-PASS transitions. The 21 cold
reviews raised 26 blocking findings. No stage reached its iteration budget.
Study review came closest: its count of consecutive rounds raising only new
findings reached 3 of 4 before study review 4 passed. Every program gate
passed when it ran, but one gate failure was pre-empted by a driver
correction (cycle 3 below).

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | Five blocking findings. RES-001: interpretation 1's decisive difficulty misstated what Jerome's *Quaestiones hebraicae* on Gn 3:15 prefer and infer. RES-002: the Gospel homily credited to Bede falls inside the *Homiliae subdititiae* of the bound PL volume, so it is not Bede's. RES-003: Jerome on Eph 1:4 was credited with a claim his locus does not make. RES-004: Origen was reported without the censures `author-standing-v1.toml` records. RES-005: the shared orientation label for Is 61:10 read "In the response the speaker rejoices", which is wrong where the verse is an entrance antiphon. The driver cleared a scoped edit of that shared label to a neutral form (commit `17c0d31523`), after checking that the freshness gate passes and that the Third Sunday of Advent Year B leaves that also use it were already non-current. Research iteration 1 repaired the rest. |
| 2 | research-review 1 | research | RES-013: the research said it read Chrysologus, Sermo 140, "in both columns" but never reported the sermon's own sentence a few lines from the ones it quoted. Research iteration 2 repaired it; research review 2 passed. |
| 3 | study-review 0 | research, then study | Seven blocking findings. STU-001 (research): commit `02c3e42393` changed the research after its review accepted it. While authoring, study-preflight's `restricted-not-reproduced` check refused the restricted ICEL antiphonary bound as `translation-control`. That gate routes only to author-study, which may not edit research. So the driver changed that one role to `official-control` (the role Claude's Advent Year B leaves give the same artifact), re-pinned its disposition digest, committed it separately and recorded intervention 0011. The cold study reviewer found the change and routed it back to research for review. STU-002 (research): the consequential-difficulty test failed at Chrysostom on Eph 1:4 and Jerome. STU-003 to STU-007 (study): sources credited with what they do not say; a roll call of unused elements closing each interpretation; aphoristic paragraph endings; sentences addressed to a preacher; seven references with no edition. Research iteration 3 took the research findings. |
| 4 | research-review 3 | research | RES-019: the STU-002 repair quoted Chrysostom on "in love having predestinated us" without its opening clause. Research iteration 4 repaired it; research review 4 passed and confirmed the driver's ICEL correction. |
| 5 | study-review 1 | study | Four blocking findings: STU-003 left at one place (60:56–59); STU-016, the difficulty test at Jerome on Eph 1:4; STU-017, paraphrasing a quotation just given and restating positions at every comparison; STU-018, every interpretation ending on the same "already complete in Mary" claim. |
| 6 | study-review 2 | study | STU-024: the first interpretation never mentioned the second reading. |
| 7 | study-review 3 | study | STU-030: the study marked its own cross-text steps with one recurring device ("Read with …", "Heard beside …"), five of them written by the previous round's repairs. From here the driver's host notes asked each author to keep repairs narrow, to sweep a finding's pattern across the whole study, and to add no new recurring formula. Study review 4 passed. |
| 8 | synthesis-review 0 | study, then synthesis | SYN-001 (study): a sentence in the study's own voice counted Mary among Adam's children born into the fallen condition and then said she alone was kept from it. Study review 4 had graded it advisory (STU-034). The driver judged a self-contradiction on the defined dogma too serious to publish. Its host note for synthesis review 0 named the advisory and the stage's repair route to the study, and asked the reviewer to judge it independently. The reviewer graded it blocking. SYN-002: the concise never introduced its three interpretations. SYN-003: compression credited Justin and Augustine with more than they say. Author-study 5 repaired SYN-001 (study review 5 passed); derive-synthesis 1 took the rest. |
| 9 | synthesis-review 1 | synthesis | SYN-007: the SYN-002 repair surrounded the introduction with sentences describing the document, and the close repeated the introduction. Derive-synthesis 2 repaired it; synthesis review 2 passed. |
| 10 | homily-review 0 | homily | HOM-001: the step from Gn 3:15 to the first instant of Mary's life rested on an enmity that "never ends", which excludes a later lapse but not a gap at the start. Advisory HOM-005 found the Collect given in wording almost identical to the restricted approved US English. The driver's host note for derive-homily 1 stated that the approved English is restricted and is not reproduced. Derive-homily 1 repaired HOM-001 and gave every Mass text in the homily's own words from the Latin. Homily review 1 passed. |
| 11 | web-review 0 | study | WEB-001: one limit, that the Fathers quoted do not speak of Mary's conception, recurred as a refrain through all three interpretations. Study review 4 had graded the same pattern advisory (STU-035). Author-study 6 kept it at the five places where leaving it out would mislead. The engine then re-ran the dependent chain: study review 6, derive-synthesis 3 and synthesis review 3, derive-homily 2 (the spoken text was unchanged and two clauses left the note) and homily review 2, build-artifacts 1, generate-web 1, and web review 1, all passing. |

Each was a real defect that no mechanical gate caught. Cycles 5 to 7 show a
pattern: repairs written to a finding's suggested wording became the next
round's refrain. The narrow-repair host note ended that. Cycles 8 and 11
show that a cold review can grade advisory a defect that a later, wider
review rightly blocks, and that the downstream re-review chain absorbed the
late study repair without reopening research.

## Findings that did not gate

The leaf's `evaluations/blocking-findings-v1.toml` records 15 standing
advisories and 10 observations. The driver adds no findings of its own.
Four classes are worth a first revision:

- **Grouped attributions (STU-040, SYN-009, and `research/interpretations.md`
  line 82).** Summary sentences credit Jerome and Bede with the Justin–Irenaeus
  antithesis of Mary's obedience and Eve's disobedience. Jerome and Bede set
  Eve against Mary as death against life. The commentaries quote both
  correctly where they treat them.
- **Single statements to tighten (STU-037, STU-039, SYN-010, SYN-011,
  SYN-012, HOM-008).** STU-037: the repaired original-sin sentence opens "In
  the first reading", seeming to credit Genesis with transmission at
  conception, and says the man and the woman hide where the verses show the
  man. STU-039: Ambrose, *Expositio* II.8, is misreported on why Mary was
  troubled.
- **Research loose ends (RES-021 to RES-023).** Three advisories on the
  Chrysostom repair, Jerome's unit 4.1, and the oration summaries. No stage
  after research review may write research records.
- **Shared generator data.** The page-2 date table dates the first reading
  only by the Clementine Vulgate ("A.D. 1598"). Luke, Ephesians and Isaiah
  resolve. This comes from the shared chronology projection, outside the leaf.

## Host interventions and events

Most of the 53 interventions are per-stage host notes. Each records the
commit under work, the worker's freshness and closures, and "no content
conclusion".

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage runs as a fresh Claude Code harness subagent with no inherited conversation, at its packet's declared effort. Each worker gets its packet by exact path and SHA-256, a result path, a worker-owned scratch directory outside the repository, and the pinned environment. Git, `advance` and browser-product builds stay with the driver. No tool, workflow or shared-calendar edits. The independence closures listed above apply. |
| 0011 | author-study | The ICEL antiphonary role correction described in cycle 3. |
| — | synthesis-review 0 | The host note named standing study advisory STU-034 and this stage's repair route to the study, and left the judgement to the reviewer (cycle 8). |
| — | derive-homily 1 | The host note stated that the approved US English of the Mass texts is restricted and is not reproduced (cycle 10). |
| — | install-publication 0 | The installer was cleared to run `tools/browser-products record` and `check` and to write this publication's release, catalog, inventory, classification and rights records. It filled the native TeX runtime offline into the checkout's ignored `.scratch/native-tex-runtime` from a sibling worktree's archive, with the tool's hash check. The release-binding refresh also re-recorded this lane's own PC-G family commit `0f7fffa893`, which predates the seed. `make check-release-bindings` was not run inside the stage because it triggers `browser-products build`, which is the driver's. |
| — | source-registration | One registration worker reported while background work of its own was still running. The driver stopped it; the tree was clean. |
| — | web-review 0 | The reviewer disclosed that a filename-only search for a locator listed two 1962 Advent I files. It did not open them. |
| 0049 | build-artifacts 1 | The worker disclosed opening one archived result of another provider's 1962 production, for a different feast, to learn the result format. It held a four-sentence summary, and only the field layout was used. The stage writes no content. |

**Model provenance.** Every agent stage ran as `claude-opus-5-5`, the
driver's model, at its declared effort: `high` for the research,
registration, author, derive, build, web and install stages, `xhigh` for the
21 reviews. The leaf's `generation-metadata.tex` records the authoring
contributions. Every web, probe, install and gate command ran under the
pinned environment (Python Markdown 3.10.3 first on `PATH`, pinned pandoc).
