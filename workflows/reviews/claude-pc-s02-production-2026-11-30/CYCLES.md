# Every cycle the Claude postconciliar Second Sunday of Advent, Year B production entered

Run `dcd652c81ff32c02`, `proper-study` v20, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b`,
date 2026-12-06, audience "adult parish assembly". It was seeded at `c644f11029`,
the authorization commit.

Terminal disposition **ACCEPTED**, with no escalations: 40 packets, 40 submitted
results and 17 recorded interventions. The engine's own record is archived in
the leaf under `evaluations/proper-study-results/dcd652c81ff32c02/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Sunday, 6 December 2026 is the Second Sunday of Advent in Lectionary Year B:
violet, Lectionary no. 5 (Is 40:1-5, 9-11 / Ps 85 (84):9ab-10, 11-12, 13-14 /
2 Pt 3:8-14 / Mk 1:1-8). The Gloria is omitted and the Creed is said; the
Missal appoints Preface I of Advent, and the Advent solemn blessing is
optional. Under the Universal Norms the Sunday stands at place 2, and the
optional memorial of Saint Nicholas is not celebrated (UN 60). Twelve
appointed elements are keyed.

No other provider had a leaf for this identity when the run was seeded. Every
brief closed the other providers' propers leaves, release records and
production records, and the 1962 First and Second Sunday of Advent leaves and
production records of every provider, Claude's included, as the other family.
During the run another provider's production of this identity reached `main`;
it was never an input.

## Commits

| Commit | What |
| --- | --- |
| `c644f11029` | The production-plan authorization line and paragraph bounding this production to identity `pc-s02` for provider `claude`, with publication to main once the branch is reconciled and the deploy gates pass; the work-register section and the promised deliverable. |
| `fa421c7bad` | Source registrations, the chronology event for John's preaching, the edition registry rows for `PC-S02-B`, the shared Missal formulary owner and its Makefile dependency, committed after artifact-gates 0. |
| `1c1992e13e` | The leaf: the reviewed source checkpoint. All three editions carry the stamp `2026-11-30T18:40:46Z`. |
| `6b5fd9ba4b` | Generate-web 0's receipt, the web declaration's `reviewed` date and the engine's standing-findings record. |
| `1b965a310e` | The installation. |

The browser products for the committed base were built cold in a clean,
detached worktree (13 products, 31,475 files), because the run's uncommitted
leaf would have changed family inputs in the working checkout. The pinned
pandoc 3.11 and Markdown 3.10.3 were installed outside the checkout, and the
native TeX runtime cache (`wasmtex-2026-47ff73bab1a2e548`) was verified before
seeding. At the base `make -k check-sources` passed with no failures.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 2 each | 0 |
| research-review | 2 | 1 |
| author-study, study-preflight | 3 each | 0 |
| study-review | 3 | 2 |
| derive-synthesis, synthesis-preflight | 2 each | 0 |
| synthesis-review | 2 | 1 |
| derive-homily, homily-preflight | 3 each | 0 |
| homily-review | 3 | 2 |
| every other stage | one | 0 |

Six cycles, all real defects that cold reviewers found. No seal went stale and
no stage reopened an upstream owner. The web review passed on its first try.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** Augustine's join of Ps 85 (84):14 to John's "Parate viam" (En. in Ps. 84.16) was said to rest on his lemma's *praeibit*, with his text called "Clementine-type"; it rests on *via* and *ponet in via gressus suos*, which the Nova Vulgata and the Clementine share word for word. **RES-002:** Jerome on Isaiah 40:1-2 (PL 24 cols. 413-415) was misreported: he makes every one in whom the Spirit dwells a *consolator*, not the Paraclete; the record omitted his ordering of the causes (*causa consolationis ... causa remissionis*) and the textual basis of his remitted/loosed distinction (*dimissa* against the Septuagint's *solutum*); the Nova Vulgata's *expiata est* at 40:2 was never collated; and the second interpretation's test of its hard place did not follow from Jerome. Research 1 and source-registration 1 repaired both, and research-review 1 passed. |
| 2 | study-review 0 | study | Five blocking findings. **STU-001:** each interpretation closed on the same "The rest of the Mass in this light" subsection, a roll call that gave every text a part and credited the texts with the study's own inferences. **STU-002:** repository and retrieval vocabulary in the scope appendix, References and resolution notes. **STU-003:** "formulary" and "join" about twelve times in reader prose. **STU-004:** the study said Ambrose (*In Lucam* II.68) only reported the figure of John as the Law; he goes on to draw it himself (*Ita Lex et Ecclesiae praenuntia, et gratiae poenitentia est*), against the narrower sealed research row. **STU-005:** the comparison credited Ambrose to the wrong interpretation, set up dangers each interpretation already answered, and had a "differ" cell naming no difference. |
| 3 | study-review 1 | study | **STU-009:** the study's own psalm-numbering rule (Lectionary number, Vulgate in parentheses) was broken at eight places, two of them pointing at the wrong psalm (Ps 90 (89):4; Ps 102 (101):26-27), and the apparatus misdescribed the generated appendix. **STU-010:** a restatement pattern through the second and third interpretations. The STU-001 repair had kept all twelve texts in each interpretation; the pattern that followed roll-call repairs in the two previous Claude runs (coverage dropped, then a stock formula) did not recur. Author-study 2 made contained repairs and study-review 2 passed. |
| 4 | synthesis-review 0 | concise study | **SYN-001:** three places said a Father wrote on another text and then that his sentence "gives" the concise study's own conclusion (Jerome twice, Augustine once), and Bede was made to "answer" 2 Pt 3:9. Derive-synthesis 1 stated each link once as the commentary's own inference; synthesis-review 1 passed. |
| 5 | homily-review 0 | homily | **HOM-001:** the homily called Jerusalem's "double" a strange comfort, gave Jerome's order of causes, and never said in the preacher's own voice how that answers the difficulty or how the double stands to the cross. **HOM-002:** production vocabulary in the homily's note, which also called uncorrected OCR a transcription. Derive-homily 1 repaired both. |
| 6 | homily-review 1 | homily | **HOM-006:** the note claimed the final text had been read through in full and checked for sentence length, which the production record did not support, and its word count had been carried forward by arithmetic (1,440 against 1,443 counted). Derive-homily 2 recounted (1,430 final), read the text through once, and made the note and the record agree; homily-review 2 passed. |

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-5`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Each worker received its brief by exact path and SHA-256, and through it its packet by exact path and SHA-256, a result path and a worker-owned scratch directory, the pinned environment, provenance, the reservation of git and `advance` to the driver, no tool or shared-calendar edits, and the independence terms. |
| 0001-0004 | research 0-1, source-registration 0-1 | Host notes (sealed products for the base, working projections at the producers' default destination, the clean base, toolchain); the accepted earlier results and receipts as read-only context; the clarification that edition registry rows the packet assigns are in scope; reminders of defect classes earlier Claude research reviews blocked on, and of the overcorrection that denies a join the sources make. |
| 0005-0007 | author-study 0-2 | The own-contribution-line reminder, the review results as read-only context with the settled misreadings and standing research advisories, and the study defect classes of earlier Claude runs. Iteration 1 named the two-sided overcorrection the roll-call repair caused in the last two Claude runs and noted that STU-004 ran against a sealed research row; iteration 2 asked for contained repairs. |
| 0008-0009 | derive-synthesis 0-1 | The accepted reviews, the standing study advisories, the sealed research row the study corrects, the corrections a compression could undo, and, in iteration 1, a request for contained repairs. |
| 0010-0012 | derive-homily 0-2 | The accepted reviews and standing advisories, the settled corrections, earlier Claude homily defect classes and, in iterations 1 and 2, the existing rules behind HOM-001, HOM-002 and HOM-006. |
| 0013 | build-artifacts 0 | The provenance check covering every authoring iteration; the checkpoint commit to follow. |
| 0014-0015 | generate-web 0, web-review 0 | The checkpoint commits and the edition sources closed; the two uncommitted files outside the revision closure. |
| 0016 | install-publication 0 | The installer brief: browser-products `record` and `check`, not `prune`; serial scoped binding refreshes; only the Claude cell of the Year B row of `library/novus-ordo-liturgy.md` and this provider's inventory rows; the primary-provider marker rule; another provider's publication of this identity on main left to the driver's merge, not anticipated or opened. |

Driver additions the engine did not record as interventions: the constant host
note given to every review (sealed products, working projections read-only, the
base state, the toolchain). None of them, and none of the recorded
interventions, supplied a content conclusion; each finding reached its owner
through the packet's own route.

Three host events. Workers ran repository Python that left bytecode caches
under `scripts/` (none under `src/`); the driver removed them after each stage.
The study's author left `web-edition.toml` without the `reviewed` date the
web-edition check requires; generate-web 0 added it, outside the editions'
revision closure, so the stamp did not move. During synthesis-preflight 0 a
`commentary-work-index` loop from another session on the host was seen; it ran
outside this checkout and had exited.

`tools/proper-study-run-archive` refused the archive. Build-artifacts 0's
hygiene validation reads "No /home, /tmp or .scratch string appears in any file
under the leaf", and the privacy audit took the bare tokens `/home` and `/tmp`
for private paths. As `workflows/OPERATOR.md` provides, the tool was changed
only after acceptance (`d2ab2ce1dd`): a bare top-level system directory name
with no subpath now reads as prose, with tests that `/home/`, `/home/user`,
`/tmp/x`, `/tmpfoo` and `/tmp.d` still refuse. The run was then archived with
`--redact-worker-scratch` (eleven result strings naming the driver's worker
scratch directory) and `--relativize-artifact-paths` (the authoring results'
`artifact_path`), and a second export to a scratch directory matched the leaf
copy byte for byte. The driver confirmed that the archive names no host path.

## Sources the run settled

- **Latin.** The Missal formulary and the *Ordo lectionum Missae* govern; the
  Nova Vulgata for the readings, the Clementine Vulgate for comparison; the
  Gelasian and Hadrianum for the orations' history.
- **English.** Douay-Rheims for Scripture. The approved U.S. Missal and
  Lectionary English is treated by description and locus only; the homily
  quotes one Lectionary word ("expiated"), which it explains.
- **Registered by the run (`fa421c7bad`):** restricted artifact records for the
  Nova Vulgata Mark, Luke, 2 Peter and Baruch pages, the USCCB readings page for
  6 December 2026 and the Book of Blessings Advent-wreath transcription; Migne
  PL 93 with its OCR text and containment entry; Bede's *In epistolas septem
  catholicas* with its PL 93 segment; a PL 24 edition and segment of Jerome on
  Isaiah; Gregory's Homilies 7 and 20 as verified passages with their edges;
  and a claimless chronology event for John's preaching (Mark 1:4-8).

## Findings that did not gate

Across eleven cold reviews the run raised thirteen distinct blocking findings,
all repaired. Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results:
- research: RES-006 to RES-008;
- study: STU-017 to STU-021;
- concise: SYN-006 to SYN-008;
- homily: HOM-010.

Worth a first revision, in this order:
- **The Gregory References entry.** Both studies' References call the Latin of
  Gregory's homilies "the Migne printing"; it was read in a Latin Wikisource
  edition whose own record names no source. The homily's note was corrected
  (HOM-009).
- **STU-018 to STU-021.** The expansive study says Isaiah 40:2 is "sung" this
  Sunday (it is read); leaves four production words in the apparatus ("joins",
  "Text control.", "witnessed", "deliveries"); lets a 1 Cor 7:31 citation cover
  Bede's added *non substantia*; and has an ambiguous "he" at
  `sections/40-patience-and-the-day.tex` line 122. STU-017: a point in the same
  section is made twice.
- **HOM-010.** A 58-word sentence on Bede after the paragraph's conclusion, and
  "that last verse of Mark", which can be heard as the end of the Gospel.
- **SYN-006 to SYN-008.** Three unclear phrasings in the concise commentary.
- **Sealed research rows.** `research/scope.md` §3.2 softens Jerome's "non
  Israel ... sed populum Dei" (RES-006); the records give only the apostles as
  the herald of Isaiah 40:9, where Jerome gives two readings (RES-007); the
  records give Ambrose II.68 only as a report of what "plerique" say; and §5
  names a relative run-scratch path (RES-008). The studies follow the sources.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| `src/sources/calendars/postconciliar/propers.yaml` (`advent-2`) gives both antiphons as straight citations: the Entrance antiphon as Isaiah 30:19 and 30:30 with no `Cf.`, without 30:29; the entry's own note marks both antiphons as unread leads. | resolve-context 0; research 0; source-registration 0 | Shared calendar record. |
| The PL 24 containment entry omits the translation of Origen's homilies on Isaiah's visions (col. 935) and the Appendicula (col. 973). | source-registration 0 | Shared source library. |
| The `work.bede.in-marci-evangelium-expositio` locus pattern admits only Mark 10, so no Mark 1:1-8 passage can be registered (as in the First Sunday of Advent run). | source-registration 0 | Shared source library. |
| The tracked PL 24 OCR is unusable for Jerome and the PDF is not retained, so each reviewer re-downloaded it to read page images. | study-review 1; homily-review 2 | Shared source library. |
| The generated Scriptural Date and Location page prints "Project Gutenberg eBook 1581" and "research pending" on a reader surface, splits the Entrance Antiphon across two rows, leaves one psalm row's historical setting empty and gives 2 Peter no place. | study-review 1-2; synthesis-review 0-1; web-review 0 | Shared chronology generator and corpus. |
| The shared map table heads its first column "Element", production vocabulary on page 1. | synthesis-review 0-1; web-review 0 | The shared format. |
| The concise study's page 11 running head names the appendix while the page opens on the commentary. | synthesis-review 1 | The document class. |
| `web-edition check` and `make check-proper-components` refuse a leaf until `homily.tex` exists, so the concise web probe cannot run before the homily stage. | derive-synthesis 0-1 | The web and component tools. |
| The homily note's word count is kept by hand; a preflight that counts the spoken words would catch drift. The note's template is shared by four earlier accepted Claude homilies. | homily-review 0-1 | The homily preflight and profile. |
| The USCCB publisher site answered 403 to direct requests for the GIRM; workers read the registered Internet Archive copies. | resolve-context 0 | External availability. |

## After acceptance

Main gained eighteen commits during the run, among them another provider's
publication of this identity. A read-only trial merge before acceptance
conflicted in the work register, the production plan, the promised
deliverables, `src/sources/chronology/events.yaml`, `fragment-loci.yaml` and
one shared source edition both runs registered at the same path (the USCCB
readings page for 6 December 2026). The branch is reconciled with main after
the archive commit, so the reviewed conversion stands for the commit the run
accepted.
