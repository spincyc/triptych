# Every cycle the Claude postconciliar Fourth Sunday of Advent, Year B production entered

Run `4ff8210409c9cb67`, `proper-study` v20, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b`,
date 2026-12-20, audience "adult parish assembly". It was seeded at
`c8455fc486`, the authorization commit, on top of `origin/main` `7cca3eebda`.

Terminal disposition **ACCEPTED**, with no escalations: 51 packets,
51 submitted results and 36 recorded interventions. The
engine's own record is archived in the leaf under
`evaluations/proper-study-results/4ff8210409c9cb67/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Sunday, 20 December 2026 is the Fourth Sunday of Advent, Year B (Lectionary
no. 11), under the 2011 Missal and the United States calendar: 2 Samuel
7:1-5, 8b-12, 14a, 16; Psalm 89; Romans 16:25-27; Luke 1:26-38. The calendar
computation, both USCCB liturgical calendars, the registered readings page and
the *Ordo lectionum Missae* no. 11 agree, and nothing is inscribed on 20
December. The inventory has twelve elements, eleven required and the optional
solemn blessing.

GPT's leaf for this identity was published before the run was seeded; its
catalog cell is unchanged and the Gemini cell still reads "Planned". Every
brief closed GPT's leaf, its release records, its catalog cell, its built pages
and its review records, and every other provider's propers leaves.

## Commits

| Commit | What |
| --- | --- |
| `c8455fc486` | The production-plan authorization line and paragraph bounding this production to identity `pc-s04-fourth-sunday-of-advent-year-b` for provider `claude`, with publication to main authorized; the work-register section and the promised deliverable. |
| `e3483ae583` | Source registrations, committed after artifact-gates 0: eleven Augustine passages on Psalm 88; a Cassiodorus Psalm 88 edition with its public-domain Latin and nine passages; metadata-only restricted states of the Nova Vulgata 2 Samuel and Romans pages and of a transcription of the *Book of Blessings* Advent wreath; twenty fragment-loci edges with the regenerated Catena and Septuagint indexes; the shared pc-s04 formulary owner and the PC-S04-B edition-registry rows. |
| `2bb80f5561` | The leaf: the first reviewed source checkpoint. |
| `1461dfcecd` | The second checkpoint: the WEB-001 repair of the study and the re-derived concise study and homily, stamp `2026-12-07T22:08:26Z`. |
| `9786b96896` | Generate-web 1's receipt and the engine's evaluation record. |
| `f3894f6380` | The installation. |
| `73fc142ad8` | The corpus index over the committed installation. |

## Before seeding and during the run

The browser products for the authorization commit were built and checked in
the workspace cache before seeding. At the base two checks failed, both
inherited from `origin/main`: `check-publication-inventories` on the Gemini
inventory, which lacks the Gemini altar-server guides, and
`source-family-migration check` on a stale `canonical_catalog_snapshot`.
`test_chronology*` and the three workflow-chronology modules had 18 failures
and errors in 487 tests at the base, and at the end of the run the same 18 in 487 tests.

The proper-study checks ran in source mode throughout, as the gates do. Print
mode fails at the base on two git-ignored payloads (the Hadrianum PDF and a
Pustet leaf) that are hydrated only in the workspace artifact cache.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 3 each | 0 |
| research-review | 3 | 2 |
| author-study, study-preflight | 4 each | 0 |
| study-review | 4 | 2 |
| derive-synthesis, synthesis-preflight, synthesis-review | 2 each | 0 |
| derive-homily, homily-preflight | 3 each | 0 |
| homily-review | 3 | 1 |
| build-artifacts, artifact-gates, generate-web | 2 each | 0 |
| web-review | 2 | 1 |
| every other stage | one | 0 |

Six cycles, all real defects that cold reviewers found. No gate failed and no
seal went stale. The second rounds of the concise study and the build-and-convert
stages, and the third round of the homily, were not failures: the engine
reopened them because web review 0's finding changed the expansive study they
derive from.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** Bede on Luke 1:34 (PL 92) misreported: he opens with Mary's resolve of virginity before saying, after Ambrose, that she asks the manner and not a sign. **RES-002:** a moral sense rested on Guéranger's meditation on Isaiah 35, which is the Matins lesson of the older Fourth Sunday, not an element of this formulary. **RES-003:** Theodoret and Origen, censured in `author-standing-v1.toml`, carried interpretations; the profile admits a censured writer only as structural and contextual evidence. **RES-004:** Jerome on Isaiah 45:8 reports two interpretations held by others and develops only the second; the record gave him both as his own. **RES-005:** the chronology note conflated when a prophecy was given with what a verse refers to. **RES-006:** `scope.md` gave each liturgical commentator's heading without recording which of his elements match this Mass and which differ. Research 1 repaired all six. |
| 2 | research-review 1 | research | **RES-009:** the third reading's moral sense applied the earth's opening to the hearer and credited it to Aquinas, who says it of the Virgin alone. Research 2 credited Aquinas only with what he says and marked the application as synthesis; research-review 2 passed. |
| 3 | study-review 0 | study | **STU-001:** Bernard credited with joining the throne of David to the Passion before Pilate; in *Super Missus est* 4.1 the Pilate scene is the objection he answers. **STU-002:** summary sentences credited named authors with more than their cited texts state. **STU-003:** all three interpretations ended in the same closing roll call through the rest of the Mass. **STU-004:** liturgical texts made the subjects of the study's own inferences. |
| 4 | study-review 1 | study | **STU-009:** the STU-003 repair removed the roll calls and left six texts out of a lane's prose entirely. Author-study 2 gave each a clause where that lane's argument uses it; study-review 2 passed. |
| 5 | homily-review 0 | homily | **HOM-001:** the closing response handed the assembly a text, translated for the homily, to say to the Lord; `guidance/editorial.md` forbids an AI contributor to translate a text offered for vocal prayer. **HOM-002:** the governing reversal of 2 Samuel 7 returned again and again as a closer or a tag. Derive-homily 1 repaired both; homily-review 1 passed. |
| 6 | web-review 0 | study | **WEB-001:** the study referred to four sections by number, but the propers format sets no section numbers, so the web page showed raw TeX labels as link text and print would have shown "(section )". Author-study 3 named the sections in words and recorded the study's revisions in its provenance (clearing HOM-009); study-review 3 passed. The engine then reopened the concise study and the homily, which were re-derived and cleared their own standing advisories (SYN-001 to SYN-007, HOM-007, HOM-008); synthesis-review 1 and homily-review 2 passed, and web review 1 passed on the new conversion. |

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-5`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Each worker received its packet by exact path and SHA-256, a result path, a worker-owned scratch directory, the pinned environment, provenance, the reservation of git and `advance` to the driver, no tool or shared-calendar edits, and the independence terms. |
| 0001-0009 | research 0-2, source-registration 0-2, research-review 0-2 | Host notes (products, working projections, base state, source-mode checks); earlier results and receipts as read-only context; that repairs must not overcorrect or put the study's own application in a witness's mouth. |
| 0010-0015 | author-study 0-2, study-review 0-2 | The accepted research and reviews as read-only context; research advisories not to inherit; defect classes earlier Claude studies blocked on, with no wording prescribed; in iterations 1 and 2, that a repair of one finding must not undo another's required result. |
| 0016-0021 | derive-synthesis 0, derive-homily 0-1 and their reviews | Standing advisories not to inherit; restricted downloads to be deleted from scratch after use; a repaired pattern to be repaired at every instance. |
| 0022-0024 | build-artifacts 0, generate-web 0, web-review 0 | Host facts; the checkpoint commits `e3483ae583` and `2bb80f5561`. |
| 0025-0033 | the WEB-001 cycle | Author-study 3 told the committed checkpoint is its base; derive-synthesis 1 and derive-homily 2 told what changed upstream and which standing advisories not to carry; the checkpoint commit `1461dfcecd`; cold reviews with host facts only. |
| 0034-0035 | install-publication, publication-gates | The installer brief: `record` and `check`, not `prune`; release bindings refreshed only in the scoped form naming the run's own paths, with `ADOPT=1` within that scope; only the Claude cell of the pc-s04 row, one `claude:`-prefixed marker and the Claude inventory rows. 0035 recorded the driver's commits of the installation and the corpus index before the gates. |

None of the recorded interventions supplied a content conclusion; each finding
reached its owner through the packet's own route.

Host events, each disclosed by the worker concerned or found by the driver:
- **Source mode.** The research worker first ran the research check in print
  mode and met the two git-ignored payloads; the driver confirmed the check
  passes in source mode, and later briefs said so.
- **Idle workers.** Several workers stayed "waiting on background work" after
  replying; the driver stopped each before running gates.
- **Closed directory.** The harness saved large outputs into the closed
  tool-results directory for several workers (among them synthesis-review 1,
  homily-review 2, generate-web 1). None opened them. The installer pointed a
  wait at its own command's task-output file there, which held only that
  command's exit line.
- **Print work directories.** `tools/print-document` writes a work directory
  under the checkout's `.scratch/print-document/` even with `--out`.
  Author-study 3 removed the one it created; derive-synthesis 1 and
  synthesis-review 1 reused one that predated them and left it.
- **Restricted downloads.** Reviewers that fetched restricted pages (Aquinas
  *Super Romanos*, the Nova Vulgata) matched them to the registered hashes and
  deleted them after reading.
- **Scoped adoption.** The installer ran two scoped refreshes: 6 stale paths,
  all changed only by this run, and `ADOPT=1 ONLY` over 112 new paths (38 leaf
  files, the 3 release records, 12 paths from `e3483ae583`, 59 unchanged source
  records in works the leaf's bindings name, and 4 records of the Giles Bede
  volume the bound Bede segments reference). Nothing from another provider or
  leaf was pending.

## Sources the run settled

- **Psalm 88.** Augustine's *Enarrationes* on Psalm 88 (eleven passages) and
  Cassiodorus on Psalm 88 (a new public-domain Latin edition, nine passages),
  admitted to the Catena with their fragment-loci edges.
- **Restricted states.** The Nova Vulgata 2 Samuel and Romans pages, and a
  transcription of the *Book of Blessings* Advent wreath, registered
  metadata-only.
- **The formulary owner.** Claude's
  `temporal/shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`,
  with the Collect's Hadrianum seat, the antiphons' history and negative
  sacramentary searches, and the PC-S04-B rows of the Claude edition registry.

## Findings that did not gate

Across fourteen cold reviews the run raised fifteen distinct blocking
findings, all repaired. Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results:
- research: RES-012 to RES-014;
- study: STU-013 to STU-016;
- concise: SYN-008;
- homily: HOM-006, HOM-010, HOM-011;
- web: WEB-002.

Worth a first revision, in this order:
- **STU-014.** The study says the Prayer after Communion's conclusion "is
  addressed to the Son"; the prayer is addressed to the Father (*quaesumus,
  omnipotens Deus*) (`sections/05-appointed-texts.tex` lines 270-272).
- **STU-015.** "The one who came down into the Virgin's womb" is credited to
  Irenaeus III.21.6, who says only that he who descended is he who ascended
  (`sections/40-dew-and-the-opened-earth.tex` line 201). The concise study was
  repaired (SYN-003).
- **HOM-006.** The study's References credit Marcus Dods with translating *City
  of God* XVII; George Wilson translated it in Dods's edition
  (`sections/90-apparatus.tex` line 102). The concise study was repaired.
- **STU-016.** "Most" in quotation marks as the Ordo's word; the Ordo says
  *praesertim*, "especially" (`sections/10-texts-in-setting.tex` lines 9-13).
- **SYN-008.** The concise study quotes the Douay-Rheims at Ps 88:39 as "thy
  anointed"; the Challoner text the leaf cites reads "my anointed"
  (`sections/concise/04-themes.tex` lines 56-57).
- **STU-013.** The Preface's *sustinuit* is given only as "bore", where the
  concise study says "awaited".
- **HOM-010 and HOM-011:** the homily gives Bernard's conclusion on the house
  of Jacob without his reason (Jacob as the one who supplants), and its note
  credits the second interpretation only with Ambrose on Mary's question.
- **RES-012 to RES-014:** research-record attributions. An application to the
  hearer is cited to Ambrose II.15 and Bernard 4.8, who do not make it; Jerome
  on Isaiah 7:14 keeps both readings of *vocabis*, as Aquinas does; and
  Aquinas's *In Isaiam* is tagged a carrier of the second reading, which does
  not rest on it.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| `guidance/liturgy/propers-three-documents.md` line 433, and the author-study packet's fragment, suggest naming the date appendix with `\ref{sec:date-location}`, the form behind WEB-001 under the unnumbered propers format. | web-review 0-1 (observation); author-study 3 | Guidance and workflow owner. |
| The web converter's link audits check only that a fragment target exists, not that link text is not a raw label or a section number (WEB-002). | web-review 0-1 | `tools/web-edition`. |
| The generated date page prints "2 Kings. 7:1-5" with a stray period, shows corpus production wording to readers, and cites Haydock reporting Ussher for the Psalm 88 setting at "Ps.70.1", possibly the wrong locator. | generate-web 1; web-review 0-1 (observations) | Shared chronology generator and data. |
| `make check-publication-inventories` fails on the Gemini inventory (missing altar-server guides). | base check; installer | Another provider's inventory. |
| The USCCB GIRM pages answered 403; context resolution read the registered Internet Archive copies. | resolve-context | External host. |
| `tools/print-document` writes its work directory into the checkout's `.scratch/` even with `--out`. | author-study 3 | Tooling. |
| `source-family-migration-v1.toml`'s `canonical_catalog_snapshot` was stale at the base. | base check; installer | Shared ledger, not a deploy gate; reconciled with main after acceptance if it is still stale. |

## After acceptance

Main gained five commits during the run: an expansion of the Catena over the
post-Exodus Old Testament books, a move of the Day reader's formulary and
translation controls into the reader's configuration chrome, and the
browser-product, release-binding and corpus-index refreshes over each. A
read-only trial merge conflicted in the generated Catena and Septuagint
registers, in `src/sources/commentary/fragment-loci.yaml`, where both sides
appended edges, and in the derived release and index files. The branch is
reconciled with main after the archive commit, so the reviewed conversion
stands for the commit the run accepted. Publication to main is authorized for
this production.
