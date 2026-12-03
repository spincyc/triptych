# Every cycle the Claude 1962 Immaculate Conception production entered

Run `fd80daa91a9048d8`, `proper-study` v20, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/f03-immaculate-conception`, date
2026-12-08, audience "adult parish assembly". It was seeded at `cc06de1d42`,
the authorization commit, on top of `origin/main` `4a695a5a3c`.

Terminal disposition **ACCEPTED**, with no escalations: 47 packets, 47
submitted results and 26 recorded interventions. The engine's own record is
archived in the leaf under
`evaluations/proper-study-results/fd80daa91a9048d8/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Tuesday, 8 December 2026 is the feast of the Immaculate Conception of the
Blessed Virgin Mary, a feast of the I class: white, Mass *Gaudens gaudebo*.
The privileged Advent feria is commemorated at the Collect, Secret and
Postcommunion (1962 Missal p. 425, nos. 1782-1784). The FSSP France, ICRSP
France and FSSPX Ordos for the date agree. The mode is complete, and fourteen
appointed elements are keyed.

Another provider's leaf for this identity was already published when the run
was seeded. This production is independent of it: every brief closed the
other providers' propers leaves for this identity, their release records,
their review records and the other provider's Immaculate Conception
monograph, and no worker opened them. At installation the other provider's
catalog cell and publication marker were preserved without being read for
layout.

## Commits

| Commit | What |
| --- | --- |
| `cc06de1d42` | The production-plan authorization line and paragraph bounding this production to identity `F03` for provider `claude`, the work-register section and the promised deliverable. Publication to main was not part of the decision. |
| `46ba72bfac` | Evidence paths for the deliverable's open requirements, after seeding; it touched only `promised-deliverables.toml`. |
| `5d4ff8dc68` | Source registrations, committed after artifact-gates 0: dated 30 November 2026 web editions with 8 December passages for the FSSP France, ICRSP France and FSSPX Ordos; Ambrose on Luke 1:26-29 checked against Migne; Augustine on Proverbs (*De civitate Dei* XVII.20) and on Psalms 29-30 and 86; Bernard's letters in Eales's English; the CCEL plain texts of ANF 3, 4, 6 and 9 and NPNF II/1, 2, 3, 6, 11 and 14; fragment-loci edges for the admitted readings. |
| `8320761bdf` | The leaf: the reviewed source checkpoint. All three editions carry the stamp `2026-12-01T07:27:42Z`. |
| `01498970de` | Generate-web 0's receipt and the engine's evaluation record. |
| `d3bc029b2c` | The installation. |

## Before seeding and during the run

The browser products for the authorization commit were built cold into the
workspace browser-data root while resolve-context 0 ran; that worker was told
to retry any refused read. The pinned pandoc 3.11 and Markdown 3.10.3 were
installed outside the checkout. The native TeX runtime cache was not verified
before seeding, which install-publication 0 later found (below).

Two other productions ran at the same time in separate git worktrees on
local branches: the Claude article *That Great and Terrible Commerce* and the
Claude Immaculate Conception monograph. Their source-library writes never
touched this checkout, so no gate here saw them.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research | 4 | 0 |
| source-registration | 5 | 0 |
| research-preflight | 5 | 1 |
| research-review | 4 | 3 |
| author-study, study-preflight | 3 each | 0 |
| study-review | 3 | 2 |
| derive-synthesis, synthesis-preflight | 2 each | 0 |
| synthesis-review | 2 | 1 |
| derive-homily, homily-preflight | 2 each | 0 |
| homily-review | 2 | 1 |
| every other stage | one | 0 |

Eight cycles. Seven were real defects that cold reviewers found. One was
caused by the driver: a wrong host note made research-preflight 0 fail. No
seal went stale and no stage reopened an upstream owner. The web review
passed on its first try.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-preflight 0 | source-registration | **GATE-SOURCE-PROJECTION-CURRENT:** the strict source-reader projection at the default working destination was never refreshed. The driver's host note had told workers to write projections to a scratch `--out`. The note was corrected for every later dispatch; source-registration 1 regenerated the projection at its default destination and research-preflight 1 passed. Driver-caused. |
| 2 | research-review 0 | research | **RES-001:** Aquinas carried reading A, though *ST* III q.27 a.2 denies it. **RES-002:** no public-domain witness was read for the Preface's last line. **RES-003:** the date 1863 was unsourced. Research 1 and source-registration 2 repaired them; the date now rests only on Lasance's summary, and says so. |
| 3 | research-review 1 | research | **RES-007:** Augustine, *De natura et gratia* 36.42, credited beyond what the NPNF English says. **RES-008:** no Douay-Rheims route for the scriptural English. **RES-009:** Ambrose, *De mysteriis* 7.39 on Cant 4:7, not searched. **RES-010:** Schuster vol. III pp. 298-305 held but recorded as absent. Research 2 and source-registration 3 repaired all four. |
| 4 | research-review 2 | research | **RES-013:** the held-text search claimed ten ANF and NPNF volumes the library did not hold, and the overstatement hid Jerome, *Against Jovinianus* I.30 on Cant 4:7. Research 3 fetched and searched the ten volumes, and weighed Jerome; two earlier bounded negatives were wrong (Jerome, *Dialogue against the Pelagians* I.16, on Lk 1:49; an ANF 6 homily on Ps 86:3). Source-registration 4 registered the ten texts and corrected the *Dialogue* citations to III.12-13; research-review 3 passed. |
| 5 | study-review 0 | study | **STU-001:** "redeemed in a more sublime manner" credited to the 1854 definition; in the bull it is the bishops' profession. **STU-002:** the consequential-difficulty test failed at *ST* III q.27 a.2: the answer was asserted and handed to "the theologians of the schools". **STU-003:** Bernard given Thomas's reason; Ep. 174 argues from concupiscence. **STU-004:** Mass texts credited with the study's debating moves. **STU-005:** paragraphs closed on one antithesis about a dozen times. |
| 6 | study-review 1 | study | **STU-010:** Leo, Ep. 31.2, quoted with ellipses that dropped "not yet" and "not", reversing his clause. Author-study 2 paraphrased the clause, kept only Leo's exact words in quotation marks, and checked every other ellipsis; study-review 2 passed. |
| 7 | synthesis-review 0 | concise study | **SYN-001:** "None of the Fathers reads the passage as Mary's words" outran a bounded search. **SYN-002:** the commentary retold facts and quotations the themes pages already give. Derive-synthesis 1 repaired both; synthesis-review 1 passed. |
| 8 | homily-review 0 | homily | **HOM-001:** the homily made Ambrose explain Mary's trouble by the greeting's newness. In II.8 he gives a virgin's modesty for her fear, and in II.9 says she wondered at the new form of blessing. Derive-homily 1 credited him only with II.9; homily-review 1 passed. The same misreading stands in both sealed studies (HOM-008, below). |

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000-0006 | resolve-context through research-review 3 | Recorded retroactively, at 03:37Z on 1 December after research-review 3, when the driver found none had been recorded. Each summarizes the notes actually given, from the driver's brief files. The dispatch envelope: every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-5`) with no inherited conversation, at its packet's declared effort, with the packet by exact path and SHA-256, a result path, a worker-owned scratch directory, the pinned environment, provenance, git and `advance` reserved to the driver, no tool or shared-record edits, and the independence terms. The host notes covered the browser products for the base, the working projections, the toolchain, earlier results and receipts given as read-only context, and the research defect classes of the previous Claude 1962 run. 0003 records the driver-caused projection note and its correction. |
| 0007, 0009, 0011 | author-study 0-2 | The provenance and web-probe environment reminders and the review results as read-only context. 0007 named the study defect classes of earlier Claude 1962 runs, prescribing no wording. 0009 added the result-schema disposition reminder and that a pattern repair applied by one rule had become a fixed formula in earlier runs. 0011 noted that study-review 1 found the rest sound and its findings local. |
| 0008, 0010, 0012, 0014, 0016, 0018, 0020, 0023 | every review from study-review 0 | The cold-reviewer envelope and the constant review host note; for web review, the checkpoint note. |
| 0013, 0015 | derive-synthesis 0-1 | The accepted reviews, the corrections a compression could undo (each as stated in the sealed study), the standing study advisories closed to the stage, and the concise-study defect class of authorities set beside claims with no reason. |
| 0017, 0019 | derive-homily 0-1 | The accepted reviews, settled corrections, standing advisories and earlier Claude homily defect classes; in iteration 1, that the findings were local and that Ambrose II.8-9 should be read in Ambrose, since the review traced HOM-001 to the sealed studies. |
| 0021 | build-artifacts 0 | The driver's check of the contribution line for every authoring iteration; host paths kept out of tracked files; edition sources closed. |
| 0022 | generate-web 0 | The checkpoint commits, a clean tree, and the edition sources closed. |
| 0024 | install-publication 0 | The installer brief: browser-products `record` and `check`, not `prune`; serial scoped binding refreshes; only the Claude cell of row F03 of `library/traditional-latin-mass.md` and this provider's inventory rows; the primary-provider marker rule; the other providers' cells and markers preserved and not read for layout. |
| 0025 | install-publication 0 | The worker returned BLOCKED: `release-bindings status` could not derive the native TeX catalog because the runtime cache `wasmtex-2026-47ff73bab1a2e548` was not hydrated. The driver hydrated it with `scripts/_native_tex_assets.py hydrate --archive-dir` from an already verified local copy of the declared archive (3048 files, verified; no network fetch) and resumed the same worker. It finished the two scoped refreshes and every terminal gate. |

None of the recorded interventions supplied a content conclusion; each
finding reached its owner through the packet's own route.

Host events. Author-study 0's first result was refused by `advance` for the
disposition "completed". The same worker corrected that field and its
`artifact_path`, and changed nothing in the leaf. Web-review 0 fetched the
CMAA 1962 facsimile, matched its registered hash, read pages 437-438 and
deleted the download.

## Sources the run settled

- **Latin.** The 1962 typical edition governs. The Preface's Latin is
  published from Mame 1922, with its differences from 1962 recorded
  (*majestátem*, the comma after *Cæli*).
- **English.** The Douay-Rheims (Challoner) gives the Introit, Lesson, Gradual
  verse and Gospel. Lasance 1945 gives the four chants that adapt Scripture,
  the orations and the Preface (No. 11). No English was composed for the
  Preface's Conception insertion.
- **Occurrence.** The FSSP France *Ordo du mois*, the ICRSP France Ordo and
  the FSSPX Ordo, registered as dated 30 November 2026 web editions with
  8 December passages.
- **The Fathers.** The held-text search now covers all sixty-eight ANF and
  NPNF volumes the library holds. ANF 2, 8 and 10 and NPNF I/3, 4 and 9 are
  neither held nor searched, and the scope appendix says so.

## Findings that did not gate

Across twelve cold reviews the run raised seventeen distinct blocking
findings, all repaired. Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results:
- research: RES-015 to RES-017;
- study: STU-008 and STU-016 to STU-020;
- concise: SYN-005 to SYN-009;
- homily: HOM-006 to HOM-008;
- web: WEB-001.

Worth a first revision, in this order:
- **HOM-008.** Both studies give Ambrose's *quia ... mirabatur* as the reason
  Mary was troubled (`sections/20-preserved-by-the-foreseen-death.tex` lines
  17-20; `sections/concise/10-commentary.tex` lines 20-24). In II.9 it explains
  why her pondering was prudent; II.8 gives a virgin's modesty for her fear.
  The homily is correct.
- **SYN-008.** "Clothed by God with Christ" is credited to Jerome and
  Augustine in both studies; only Jerome says it.
- **STU-019.** The Cyril quotation prints "shall" where the source has
  "shalt".
- **STU-016.** The first interpretation no longer mentions the Advent feria's
  Postcommunion, which the manifest gives a role.
- **WEB-001 (settles STU-008).** On the 1962 page the fi ligature hides the
  accent in *fieret*, *filiis* and *filii*. The study accents all three;
  `propers/verified.md` accents only *fíeret*. One stated rule should govern
  both records.
- **STU-018.** Section 40 says only Ambrose links Mary to the Church's images;
  section 30 quotes Augustine setting the mother and the city side by side.
- **SYN-006.** The concise study never translates the Preface's
  *Et te in Conceptióne immaculáta*.
- **RES-017.** Jerome, Ep. 54.3, is disposed as not-commentary, though scope
  §4.5 counts it an exposition.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| `author-standing-v1.toml` has no rows for Bernard, Pius IX, Anselm, Scotus, Alphonsus, John Damascene, Tertullian, Eusebius, Methodius or Gregory Thaumaturgus. | research 0-3; source-registration 3-4 | Shared source library. |
| The Latin provenance ledger has no rows for the six scriptural chants and lessons or the Preface; the translations ledger has no Douay-Rheims or Lasance rows for this formulary, and its Advent Collect row names Lefebvre 1925, which no stage read. | resolve-context 0; research 2; author-study 0 | Shared liturgical ledgers. |
| `propers.yaml` encodes the Introit as all of Isa 61:10, though the Missal omits the bridegroom clause. | resolve-context 0 | Shared propers record. |
| `calendar-rubrics` does not report the p. 425 pointer, and `calendar-days` lacks the 1962 Advent feria commemoration. | resolve-context 0 | Shared calendar records. |
| The proper-chronology loci give the Gospel and Offertory composition dates only and the Communion no scripture; there is no Annunciation event row and no traditional-attribution row for Proverbs or the Song of Songs. | resolve-context 0; research 0; synthesis-review 1 | Shared chronology corpus. |
| The generated date appendix prints "research pending", "how the corpus weighs each answer" and "USCCB web state (2026)", which is production wording for readers. | web-review 0 | Shared chronology generator. |
| `formulary-loci.yaml` has no locus for Schuster's 8 December chapter. `work-aliases.yaml` has no group for the new works, which keeps Augustine, *De doctrina christiana* III.31.44, and Ambrose, *De excessu fratris* II.119, from admission. The harvest records only authors who died by 1900. | source-registration 3 | Shared source library. |
| No work records for Jerome's *Against Jovinianus*, *Dialogue against the Pelagians* and Letters 22, 48, 54 and 79, Theodoret's letters, or the pseudonymous Annunciation homilies. The NPNF II/6 containment row lists two constituents. The CCEL print-basis years for NPNF II/2 and II/6 (1886, 1892) differ from the catalog editions (1890, 1893). | source-registration 4 | Shared source library. |
| The 1962 typical-edition facsimile is registered remote-only, so STU-008 could not be settled until web review fetched it. | study-review 0-2; web-review 0 | Shared source library. |
| The NPNF I/6 payload is not in the checkout, so Augustine, *Sermo* 91.8, could not be rechecked by the synthesis review. | synthesis-review 0 | Shared source library. |
| Nothing before install-publication checks that the native TeX runtime cache is present, though release bindings need it. Run 68 hit the same gap. | install-publication 0 | Workflow preflight or `workflows/OPERATOR.md`. |
| `tools/check-web-edition --document claude/...` without `--provider` looks for a nonexistent `src/gpt/claude/...` path instead of rejecting the form. No repository command renders one reader page before installation. | build-artifacts 0; web-review 0 | The web tools. |
| The content-phase schema check reports `homily.tex` missing before the homily stage. | derive-synthesis 0 | The preflight tools. |

## After acceptance

Main gained forty-three commits during the run. They include another
provider's publications on the same subjects as this branch's two other
Claude productions, an article on the exchange of the Incarnation and an
article on the Immaculate Conception in Advent, with their catalog rows,
inventories and work-register entries. The branch is reconciled with main
after the archive commit, so the reviewed conversion stands for the commit
the run accepted. Publication to main has not been requested for this
production.
