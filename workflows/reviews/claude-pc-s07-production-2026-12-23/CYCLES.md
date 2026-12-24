# Every cycle the Claude Mary, the Holy Mother of God production entered

Run `c3a7f3ae92330242`, `proper-study` v24, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s07-mary-holy-mother-of-god-abc`,
date 2027-01-01, audience "adult parish assembly", research handoff
`workflows/handoffs/claude-christmas-propers-2026-12-23/s07.md`. It was seeded at
`3e73679d11`.

Terminal disposition **ACCEPTED**, with no escalations: 32 packets,
32 submitted results and 25 recorded interventions. The engine's
own record is in the leaf under
`evaluations/proper-study-results/c3a7f3ae92330242/`. The archive tool at first
refused it, for the reason given in the last table below. This file is the
driver's account of why the run went round, which the run directory does not
state.

The Mass is Lectionary no. 18 under the 2011 Missal and the United States
calendar, on Friday, 1 January 2027: Numbers 6:22-27; Psalm 67; Galatians 4:4-7;
Luke 2:16-21. The inventory has fourteen elements. The guide gives three
interpretations: *Made of a Woman*, *His Name Was Called Jesus* and *Mary Kept
All These Words*.

Two earlier runs worked on this leaf, `0e0ad05fb611bf9b` and
`cc0ceefc7f798c67` (v23). Neither was accepted. Their research, brought in from
the Christmas handoff, was the starting point of this run and was read again
from its sources; no acceptance was carried over.

GPT's and Gemini's guides to this Mass were published before the run was seeded.
Every brief closed them, in both languages, with every production and review
record of this identity and the prose of the other Claude Christmas guides in
progress. Cold reviewers were also refused the handoff notes, earlier results
and the author's production record.

## Commits

| Commit | What |
| --- | --- |
| `7aa8cb71e1` | Source registrations: Ambrose, *De fide* V; Athanasius, Letter 59 to Epictetus; Bernard's sixth sermon for the Vigil of the Nativity in Latin and English; Cyril's third sermon on Luke at the circumcision; Gregory of Nazianzus, Oration 38; their edges in Hebrews, Isaiah and Luke; the containment rows. |
| `a822019051` | The leaf: the reviewed source checkpoint, stamp `2026-12-24T10:19:35Z`, with this Mass's printed page in the 2027 occurrences record. |
| `11cc1689cf` | The web receipt and the engine's findings record after the web review. |
| `a50f336800` | The installation: inspection record, production audit, three release records, catalog cell and marker. |
| `415eb519be` | The Claude cell of the Spanish catalog links the English guide beside the planned tag. |

This record was committed on its own; the run archive followed once the tool
admitted it.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 3 each | 0 |
| research-review | 3 | 2 |
| author-study, study-preflight | 2 each | 0 |
| study-review | 2 | 1 |
| every other stage | one | 0 |

Three cycles, all of them real defects that cold reviewers found. No gate failed
and no seal went stale. The nine blocking findings were all repaired in the next
round, and none came back.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-01:** Isaiah's names were said to be given to the circumcised child by Ambrose, Bede and Bernard; only Bernard, with Aquinas, seeks the Name of Jesus among those titles. **RES-02:** the record stated as a rule that a source read and not used is not bound, where the guidance requires a binding and a disposition for every source read. **RES-03:** the search had missed two held witnesses to the first interpretation's question, Athanasius to Epictetus 5 and Chrysostom's fourth homily on Matthew, and had not listed other held passages. **RES-04:** the Greek of Galatians 4:4 was recorded as unread though the library holds it, and "made" was put down to the Latin; the Greek has the same participle twice. Research 1 repaired all four and widened the bindings accordingly. |
| 2 | research-review 1 | research | **RES-10:** Bellarmine's words on the fruit of the earth in Psalm 67 were reported from a passage that had no binding and that the record listed as unread. Research 2 bound it and went through the whole record for other cases of the kind; eleven bindings were added. Research-review 2 passed. |
| 3 | study-review 0 | study | **STU-01:** the third interpretation never said what joins Mary's pondering to her motherhood of the faithful, so it read as two essays. **STU-02:** the study said that nothing depended on choosing between Bede and Lapide on what Mary compared, though three of its own uses follow Bede. **STU-03:** the comparison table credited the Communicantes with a title, "Mother of the Saviour", that the prayer does not give. **STU-04:** "this study" stood as the subject wherever two texts were joined. Author-study 1 repaired all four; study-review 1 passed. |

The concise study, the homily and the web conversion passed their first cold
review.

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-6`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Each worker received its packet by exact path and SHA-256, a result path, a scratch directory of its own, the pinned environment, the reservation of git and `advance` to the driver, and the independence terms. |
| 0001-0009 | the three research rounds | Host notes; earlier results as read-only input for the authors and closed to the reviewers; repairs to reach every instance of a defect. |
| 0010-0015 | author-study 0-1, study-review 0-1 | Host notes; six classes of defect from the first study reviews of other guides, given to the authors only, with no wording prescribed; the dispatch facts the contribution record needed. |
| 0016-0019 | the concise study and homily, and their reviews | Standing advisories to be checked at the witness and not carried over; the approved English not to be reproduced. |
| 0020-0022 | build-artifacts, artifact-gates, generate-web | The two pre-checks described below and the `reviewed` date. |
| 0023-0024 | web-review, install-publication, publication-gates | Host notes; the commits; the four gate commands run by hand first. |

None of the recorded interventions supplied a content conclusion; each finding
reached its owner through the packet's own route.

Host events:
- **Missing payloads.** Commands that read the whole library could not load in
  this checkout, because nine binary files of another Christmas guide that Git
  ignores were absent. The driver copied them from the checkout that holds them;
  each matched its registered SHA-256. They are not this guide's sources.
- **Usage limit.** The host cut off research 2's worker after it had written its
  complete result. The driver ran the binding validation and the research-phase
  check again, both passed, and submitted that result.
- **The `reviewed` date.** `web-edition.toml` reached build-artifacts without the
  date `tools/check-web-edition` requires. The web review's seal binds the date,
  so it could not wait for installation. The worker reviewed the declaration and
  added it, and the four content seals were the same before and after.
- **Unfinished siblings.** Checks that read every guide in the checkout fail on a
  guide with a `main.tex` and no `web-edition.toml`. Six unfinished Christmas
  guides were moved out of the checkout from before artifact-gates until
  publication-gates had passed, and then put back.
- **Pre-checks.** The strict source projection and its replay were run by hand
  before artifact-gates, and the four publication commands before
  publication-gates, because a failure there reopens about nine stages even when
  its cause lies outside the guide.
- **The Spanish catalog.** `public-alpha check`, run by hand, first failed: once an
  English guide is linked in a catalog, the same cell of the Spanish catalog must
  link it beside the planned tag. The installer corrected the cell before its
  result was submitted. While doing so it ran `make check-site-languages` once, a
  test suite the brief had ruled out; it changed no tracked file.
- **The inspection record.** The driver added the reviewing model to
  `inspected_by`, a dispatch fact the review result did not state.
- **Closed records.** The generate-web worker's search printed two lines of
  `research/production-review.md`, which was closed to it; it used neither. The
  build-artifacts worker's private-text search covered the findings record
  without printing or reading it.
- **Refused pages.** The live USCCB readings page for 1 January 2027 answered 403
  on 24 December; the study's notes of difference were checked against the 2026
  page of the same Lectionary number, whose hash matched, and the copy was
  deleted. The USCCB page of chapter II of the General Instruction answered 403.

## Findings that did not gate

Across eight cold reviews the run raised nine blocking findings, all repaired.
Standing advisories are in the leaf's `evaluations/blocking-findings-v1.toml` and
the review results: RES-20 to RES-25, STU-11, STU-20 to STU-26, SYN-001 to
SYN-005, HOM-001 to HOM-006 and WEB-01 to WEB-05.

Worth a first revision, in this order:
- **STU-20.** The study says that the Missal notices the civil new year "in one
  place only", the title of the solemn blessing; the blessing's own first part
  asks protection through the whole year (`sections/10-texts-in-setting.tex`).
- **STU-22.** Bede's homily for the Circumcision is cited as I.11 in Migne, where
  it is Homily X of the first book (`sections/40-mary-kept-all-these-words.tex`).
- **STU-23.** The study says the Collect "also calls him" Life; the Collect calls
  him the author of life (`sections/20-made-of-a-woman.tex`).
- **STU-24 and SYN-003.** Aquinas's first reason for the circumcision is credited
  with an inference that is the study's own (`sections/50-comparison.tex`;
  `sections/concise/10-commentary.tex`).
- **STU-26.** One table cell describes the Communion Antiphon in words that are the
  approved English but for a comma (`sections/00-opening.tex`).
- **SYN-001.** The concise study's sentence on the Preface follows the Latin so
  closely that it is nearly a translation (`sections/concise/04-themes.tex`).
- **HOM-004 and HOM-003.** The homily gives Bernard's puzzle about the circumcision
  before the hearer has been told of its link with sin, and Cyril's answer without
  the comparison that makes it one. **HOM-001:** the paragraph on the Eucharist
  asks one hearing to hold too many steps.
- **WEB-01 to WEB-05.** Five gaps in the study's appendices and references: a
  missing volume, an abbreviation used before it is expanded, an unnamed
  translator, one book under two titles, and an entry with no edition.
- **STU-11.** The study names Nestorius and the title Mother of God and never says
  that the Council of Ephesus settled the question in 431; a source has to be
  registered first.
- **STU-21, STU-25, SYN-002, SYN-004, SYN-005, HOM-002, HOM-005, HOM-006** and
  **RES-20 to RES-25** are smaller matters of attribution, completeness and
  phrasing.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The shared calendar's two entries for this Mass (`src/sources/calendars/postconciliar/propers.yaml`) have the older embolism *Et te in sollemnitate*, call the antiphon *Salve, sancta Parens* the alternative, and omit the proper *Communicantes* and the solemn blessing. | resolve-context; the handoff notes | Shared record, reserved to the maintainer. The guide follows its own witnesses. |
| The edge of Theodoret, *Quaestiones in Numeros* 11, omits Numbers 6:22-27, which the question expounds (RES-05). | research-review 0 | Shared commentary edge, reserved to the maintainer. |
| `author-standing-v1.toml` has no row for Cassian, Theophilus of Alexandria, Sedulius or Paul VI. | research 1-2 | Shared registry. |
| `docs/catena-collection.md` and the generated inventories no longer count the new passages and edges. | source-registration 2 | Refreshed once per push. |
| `research/context.md` does not list Galatians 4:6 and Psalm 67:5 among the differences between the study text and the proclaimed text; the study states both correctly. | author-study 0-1 | Sealed research record; for a revision. |
| `scripts/_proper_study.py source-dispositions` without `--mode source` fails on a Git-ignored PDF this checkout lacks. | research 1 | Host payload; the run's checks use source mode. |
| `tools/proper-study-run-archive` refused this run. The admitted Catena edge of Ambrose on Psalm 38 describes the Greek word as `'palaestae'/wrestling`, and the privacy check takes the slash after the closing quotation mark for the start of a machine path. The text stands in the review inputs of research-review 1 and 2, whose bytes are sealed. It is the only refusal: a scratch trial that exempted a whole quoted word followed by one plain word archived all 32 results and 32 packets. The tool now accepts a quoted word joined to its one-word gloss, and the run was archived with that version. | the driver, after acceptance | Tooling. |
| `scripts/_site_parity.py` adds nothing for a `<br>`, so a Spanish cell written `Años A, B y C<br>Previsto` is read as `CPrevisto` and refused. The colon form passes. | install-publication 0 | Tooling. |
| `tools/web-edition check --leaf` reads the declaration of every leaf before it selects one, and stops on any unfinished guide without `web-edition.toml`. | build-artifacts 0 | Tooling. |

## Owed to the push

`make check-sources`, the publication and source inventories, `tools/browser-products
record` and `check`, the deployment gates, and a native print of the three
editions. The concise study's twelve-page limit and its fixed first four pages
were estimated from its length and never measured in print; the margin is thin.
The homily's 11 to 12 minutes are an estimate from 1,475 words, not a timed
reading.
