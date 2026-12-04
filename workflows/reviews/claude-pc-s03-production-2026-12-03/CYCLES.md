# Every cycle the Claude postconciliar Third Sunday of Advent production entered

Run `6ebc2e3cd4749e63`, `proper-study` v20, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s03-third-sunday-of-advent-year-b`,
date 2026-12-13, audience "adult parish assembly". It was seeded at `5c718c1d43`,
the authorization commit, on top of `origin/main` `63b84a294b`.

Terminal disposition **ACCEPTED**, with no escalations: 37 packets, 37
submitted results and 25 recorded interventions. The engine's own record is
archived in the leaf under
`evaluations/proper-study-results/6ebc2e3cd4749e63/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Sunday, 13 December 2026 is the Third Sunday of Advent, Year B (Lectionary no. 8,
violet, or rose where it is kept). The memorial of St Lucy falls on the same date
and is omitted. Twelve appointed elements are keyed, one of them (the solemn
blessing) optional. The Missal formulary names "Preface I or II of Advent"; the
date rubrics leave Preface I on 13 December, so no stage argues from Preface II.

GPT has a published leaf for this identity. This production is independent of it:
every brief closed the other providers' propers leaves, their release records and
their review records, and also the 1962 leaves and records of every provider. At
installation the GPT cell and marker were preserved and its pages were not read.

## Commits

| Commit | What |
| --- | --- |
| `5c718c1d43` | The production-plan authorization line and paragraph bounding this production to identity `pc-s03` for provider `claude`, with publication to main authorized; the work-register section and the promised deliverable. |
| `1f71961385` | Source registrations, committed after artifact-gates 0: new passages of Augustine, Ambrose, Bede, Cyril of Alexandria, Origen, Gregory of Nyssa and Theodoret on the appointed readings, with public-domain artifacts; metadata-only dated states of the U.S. liturgical sources; fragment-loci edges; the shared formulary owner; edition registry rows. |
| `7f6b1ca48b` | The leaf: the reviewed source checkpoint. The edition stamp is `2026-12-04T07:22:44Z`. |
| `89aed13557` | Generate-web 0's receipt and the engine's evaluation record. |
| `091adce111` | The installation: the Third Sunday row of the Novus Ordo catalog, three alpha release records, the Claude inventory, browser products (13 products, 32,129 files) and the scoped release bindings (107 paths). |

## Before seeding and during the run

The native TeX runtime cache (`wasmtex-2026-47ff73bab1a2e548`) was verified in the
earlier run, and the pinned pandoc 3.11 and Markdown 3.10.3 are installed outside the
checkout. The browser products for the authorization commit were built cold in a clean,
detached worktree (13 products, 32,017 files, 1021 s beside other workspaces' builds),
and `make -k check-sources` passed there with no failures.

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

Five cycles, all content defects that cold reviewers found. No gate failed, no seal went
stale and no stage reopened an upstream owner. The web review passed on its first try.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | Nine findings. The chronology record was stale (its pin, not its rows). The sweep of Luke 4:18-19 recorded Bede as not found in text the library holds, and missed Lapide and Cyril of Alexandria; Theodoret on 1 Thessalonians was recorded as not found in the very file cited. Interpretation 3 named the year of favour and the day of vengeance as a difficulty and did not work it through, and misreported Jerome and Ambrose. Interpretation 1's claim as worded was Augustine's alone. Gregory of Nyssa's singer was misstated. A row deferred Augustine's *Tractate* 4.1, on which interpretation 2 rests. Three element rows gave prayers images they do not contain. A *Notitiae* locus was wrong. Research 1 and source-registration 1 repaired all nine, adding Origen on Luke. |
| 2 | study-review 0 | study | **STU-01:** the second interpretation's main difficulty answered by the study's own exegesis, not its witnesses' reasoning. **STU-02:** Augustine's words about a psalm credited as his answer about Isaiah 61:10. **STU-03:** the order of the year of favour and the day of vengeance, on which the third interpretation depends, disputed by its own witnesses and not said. **STU-04:** a comparison that showed a difference its authors do not hold. **STU-05:** Bernard credited with the opposite of what he says. **STU-06:** staged questions and maxim closers. |
| 3 | study-review 1 | study | **STU-16:** the third interpretation never used the Alleluia verse. **STU-17:** Bede's book number. Both one-line repairs. |
| 4 | synthesis-review 0 | concise study | **SYN-01:** "first", "second" and "third" used for interpretations beside other numbered things, so that a reader would assign Augustine's points wrongly. **SYN-02:** a closing comparison the study does not support, with the shared ground unstated. **SYN-03:** "that verse" pointing at the wrong verse, with Latin left untranslated. |
| 5 | homily-review 0 | homily | **HOM-01:** the argument lost where John's joy is explained. **HOM-02:** the unearned gift blurred in three places. **HOM-03:** the speech telling people what the liturgical books do. Derive-homily 1 repaired all three. |

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope: every agent stage a fresh Claude Code harness subagent (`claude-opus-5-5`) with no inherited conversation, at its packet's declared effort (authors `high`, reviews `xhigh`); packet by exact path and SHA-256; worker-owned scratch; git and `advance` reserved to the driver; the independence terms. |
| 0001-0006 | research, source-registration and their reviews | Host notes; earlier results and receipts read-only; defect classes earlier reviews blocked on; repairs not to overcorrect; registrations requested by research named as requests. |
| 0007-0020 | study, concise study and homily stages and their reviews | Accepted reviews read-only; corrections a later stage could undo; standing advisories not to inherit; example wordings to be checked at the source. |
| 0021-0024 | build, web and install stages | The contribution-line check; checkpoint commits; the installer brief (`record` and `check`, not `prune`; serial scoped binding refreshes; only the Claude cell, marker and inventory rows; other providers' cells preserved and not read). |

None of the recorded interventions supplied a content conclusion; each finding reached its
owner through the packet's own route.

Host events, each disclosed by the worker concerned. Derive-homily 0 saw the titles of GPT's
three editions for this Sunday in a print-catalogue listing, after the speech was finished, and
opened nothing; it also listed another worker's scratch path and discarded the output. The first
concise review read 120 lines of the study author's production notes. One web review search for a
record name did not exclude the 1962 leaf and returned a count only. The first concise review
downloaded the two registered Aquinas pages to scratch, checked their hashes and deleted them.
Several reviews read the user's global guidance outside the checkout where their instructions
required it.

## Findings that did not gate

Across ten cold reviews the run raised 23 distinct blocking findings, all repaired. Standing
advisories are recorded in the leaf's `evaluations/blocking-findings-v1.toml` and the review
results:
- research: three from research-review 1 (`RES-CLAIM-WITNESSES`, `RES-BEDE-GIFT`, `RES-ISAIAH-61-SINGERS`);
- study: STU-26 to STU-29;
- concise: SYN-08 to SYN-12;
- homily: HOM-07 to HOM-09;
- web: WEB-01 and WEB-02.

Worth a first revision, in this order:
- **HOM-08.** The ending offers courage to "someone afraid to meet him" without saying why, so a
  person in grave sin could hear encouragement to receive Communion before confession. The repair
  ties it to the robe and to confession, which the speech has already taught.
- **STU-26.** The opening says the Gospel "ends there" at John 1:26; the reading runs to 1:28.
- **STU-28.** The title "One Voice" names Augustine's view, which that interpretation does not depend on.
- **HOM-07, HOM-09, SYN-08 to SYN-12, STU-27, STU-29, WEB-02:** wording, loci and citation details.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The generated chronology prints "(research pending)" for John 1:6-8 and an internal record name (`responsa-i-ix`) in the date appendix (WEB-01). | generate-web 0; web-review 0 | Shared generated text. |
| The sealed research still says Cyril of Jerusalem gives candidates Isaiah 61:10 to say, and `interpretations.md`'s comparison keeps answers the study dropped. | author-study 1; research-review 1 | Sealed research; the study is correct. |
| `src/sources/calendars/postconciliar/propers.yaml` (`advent-3`) gives the Communion antiphon as Isaiah 35:4 without the Missal's "Cf.". | resolve-context 0 | Shared calendar record. |
| `commentary-work-index discover` misses a held Aquinas on 1 Thessalonians; the Aquinas John locus pattern admits one lecture digit; Cyril of Jerusalem and Eusebius cannot be admitted until two shared records change. | research 0; source-registration 0 | Shared source library. |
| The U.S. altar book's Preface rubric, the printed U.S. Lectionary and the 2008 Missal page images were not read. | resolve-context 0 | No access; no page or text was needed from them. |
| Twelve other Claude readers (the study and synthesis of pc-s01, s02, s51, s52, s54 and s55) carry a new "Last revised" stamp; their text is unchanged. | install-publication 0 | They cite two edition registry files that this run updated. Not a defect; their recorded inspections name earlier conversion hashes. |

## After acceptance

The run was archived, merged with `origin/main` and published as PROJECT-WORK.md records.
