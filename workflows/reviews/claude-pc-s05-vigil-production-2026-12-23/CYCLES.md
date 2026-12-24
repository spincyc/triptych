# Every cycle the Claude postconciliar Vigil Mass of the Nativity production entered

Run `73fdef372529b9c5`, `proper-study` v24, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-vigil`,
date 2026-12-24, audience "adult parish assembly". It was seeded at
`3e73679d11` on 2026-12-23T22:18Z and accepted at 2026-12-24T13:36Z.

Terminal disposition **ACCEPTED**, with no escalations: 59 packets,
59 submitted results and 50 recorded interventions. The
engine's own record is archived in the leaf under
`evaluations/proper-study-results/73fdef372529b9c5/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

The guide serves the evening Mass of 24 December 2026, under the 2011 Missal
and the United States calendar (*Ordo lectionum Missae* no. 13): Isaiah 62:1-5;
Psalm 89:4-5, 16-17, 27, 29 with verse 2a; Acts 13:16-17, 22-25; Matthew
1:1-25, or 1:18-25. It publishes three texts: an expansive study of about
10,700 words, a concise study of about 7,000 and a homily of 1,436 spoken
words, about 11 to 12 minutes by estimate and not timed.

An earlier session had taken this identity through research under versions 22
and 23 on another machine and stopped. Its records and stage notes were
evidence for the author stages only. No acceptance was inherited, and no
reviewer was given the notes, the handoff README or any earlier finding. GPT's
and Gemini's leaves for this identity were published before the run was seeded.
Every brief closed them, their release records and their review records.

By the maintainer's direction, no site build, test suite, release or print step
ran before the three texts were accepted. The one exception, one print proof of
the concise study, is recorded below.

## Commits

| Commit | What |
| --- | --- |
| `bfcce73714` | Source registrations: Sicard's *Mitrale* V.5, Durandus and Augustine's *Sermo* 51, with their Scripture edges, and one corrected sentence in the shared note on Rupert, *De divinis officiis* III.13. |
| `3cd1ad8752` | The research, after research-review 2. |
| `4290473c2b` | The research after research-review 3: 4 Esdras 16:53, and Ambrose II.2 beside II.5. |
| `dd82644faf` | The reviewed source checkpoint of all three texts, stamp `2026-12-24T11:26:52Z`. |
| `943dc44c05` | The web receipt and the engine's evaluation record. |
| `7144c476f7` | The installation. |

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 4 each | 0 |
| research-review | 4 | 2 |
| author-study, study-preflight | 5 each | 0 |
| study-review | 5 | 2 |
| derive-synthesis, synthesis-preflight | 4 each | 0 |
| synthesis-review | 4 | 2 |
| derive-homily, homily-preflight, homily-review | 2 each | 0 |
| build-artifacts | 2 | 0 |
| artifact-gates | 2 | 1 |
| every other stage | one | 0 |

Six rounds failed on defects that cold reviewers found. One failed on a gate,
for a cause outside the guide. No seal went stale.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the third reading joined two phrases of Bernard's Vigil sermon III.10 that he sets against each other. **RES-002:** Gregory the Great's correction of his own image was left out: the marriage of God and man in Mary's womb is not a union of two persons. **RES-003:** Augustine's *Sermo* 51 was recorded as unobtainable although the library held it, and other held works were passed over. **RES-004:** two of the four senses did not have the sense they were called. |
| 2 | research-review 1 | research | **RES-101:** the record said that no other author joins these texts; three passages it had itself bound do. **RES-102:** Sicard's section on the Mass was said to have been read and to add nothing; the reading had stopped two lines before it begins. **RES-103:** Bede and Rabanus were classed with a view of Joseph they do not hold. Research 2 repaired all three, and research-review 2 passed. |
| 3 | study-review 0 | study | **STU-001:** the third interpretation never treated the Responsorial Psalm. **STU-002** and **STU-003:** the notes on translations credited the study with renderings that are others', and described the project's own library to the reader. **STU-004:** Hilary and Bede were reported as saying what they do not say. **STU-005:** a sense at the end of the second interpretation came from nowhere in it. **STU-006:** the interpretations kept stopping to talk about themselves. |
| 4 | study-review 1 | study | **STU-101:** a conclusion about the marriage of Christ and the Church was credited to Ambrose and Aquinas together. Aquinas supports it; Ambrose explains the marriage of Mary and Joseph another way, which the study had left out. Author-study 2 repaired it, and study-review 2 passed. |
| 5 | synthesis-review 0 | study | **SYN-001:** the expansive study gave the wrong difference between its study text and the proclaimed text at Isaiah 62:5. Author-study 3 corrected it, and study-review 3 passed. |
| 6 | synthesis-review 1 | synthesis | **SYN-101:** the concise study named two places where its Isaiah differs from the proclaimed text and left out the one that matters most, verse 4. **SYN-102:** it labelled its own inferences by talking about itself. Derive-synthesis 2 repaired both, synthesis-review 2 passed, and homily-review 0 passed at the first round. |
| 7 | artifact-gates 0 | research, by the gate's fixed route | **GATE-SOURCE-PROJECTION-STRICT:** the strict source projection reads the whole library. Nine files that Git ignores and that records call tracked had never been supplied to this checkout. No record was wrong. The files were put in place, each matching its record, and the projection then built. |

The seventh cycle cost ten worker stages, because the gate routes to research
and no engine command runs a gate again. The driver had known of the ten
library faults since source-registration 0 and had recorded them as outside the
guide without asking what this gate would make of them. The check should have
been run once, outside the run, before the gate was advanced; before the second
round it was. The coordinator is changing the gate's route for
later workflow versions.

Every author stage of that cycle confirmed the text and took up standing
advisories, and every review was a full cold review. No reviewer was told why
its stage was running again. All four passed, and together they left twelve
advisories.

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-6`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Each worker received its packet by exact path and SHA-256, a result path, its own scratch directory, the pinned environment, the reservation of git and `advance` to the driver, no tool or shared-calendar edits, and the independence terms. |
| 0001-0011 | research 0-2, source-registration 0-2, research-review 0-2 | Host notes. Research 0 was given four findings of an earlier version 22 review as defects to check. 0007 corrects 0006: reviewer 1 was not given reviewer 0's result. 0010 carries one exact correction to the shared Rupert note, supplied by the coordinator and checked against Rupert's text. |
| 0012-0024 | the studies and their reviews | Host notes, standing advisories not to inherit, and defect classes from earlier guides, with no wording prescribed. |
| 0025-0026 | derive-synthesis 2 | The one print proof: 13 pages, against a range of 10 to 12. The generated date table runs about 108 points onto a second page, because seven passages of Matthew 1 repeat the same row; the authored text fits. The coordinator took the table's layout. No reviewer was told of it. |
| 0027-0030 | the homily and build-artifacts 0 | Host notes. |
| 0031, 0033 | artifact-gates 0 | The cause of the seventh cycle. 0033 corrects a statement in 0031: one of the nine files, page 100 of the 1862 Missal, is bound by this guide. |
| 0032-0042 | the seventh cycle | What had moved in the research, the standing advisories as claims to test, and cold reviews with host facts only. |
| 0043 | artifact-gates 1 | The strict projection and its check exited 0 outside the run before the gate was advanced. |
| 0044-0049 | web, installation and publication gates | Six unfinished sibling guides were set aside in the checkout while the shared browser data were built. 0047 corrects the place the driver had named for the publication authorization. 0048 opens one cell of the Spanish catalog to the installer: linking an English reader requires a fallback link in the same provider's Spanish cell. 0049 records that the four publication checks passed by hand before the gate was advanced. |

None of the interventions supplied a content conclusion for this guide.

Host events, each disclosed by the worker concerned or found by the driver:
- **Pause.** The run stood still for about four hours at a host usage limit
  after research-review 2. No worker was live.
- **What two reviewers were told.** Research-review 0 was told that no earlier
  review existed, although a version 22 run had reviewed an older state of the
  records.
- **Closed material seen by accident.** Synthesis-review 2 read the general
  rules in another guide's reviewer envelope. Synthesis-review 0 ran one listing
  from the wrong directory and saw about ten file names. Several workers saw the
  file name in the leaf's `evaluations/`; none opened it. Two author stages
  opened scratch scripts of an earlier author, which held no review material.
- **The production record.** `research/production-review.md` recounts earlier
  rounds. Reviewers who needed it read it last, after drafting their findings.
- **Oversize output.** The harness saved long command output to a directory
  closed to the workers. None opened it.
- **Refused fetches.** The bishops' readings page refused two author stages
  (403) and answered the reviewers who followed them, who settled the open
  points. Google Books and Open Library refused; nothing rests on either.

## Sources the run settled

- **Sicard, *Mitrale* V.5,** read whole on page images and transcribed: the
  oldest witness found here for the Vigil's *Crastina die*, earlier than
  Durandus.
- **Augustine, *Sermo* 51,** in the held English and Latin: Joseph is Christ's
  father by his marriage to Mary.
- **4 Esdras 16:53,** on p. 1233 of Hetzenauer's 1914 Clementine Vulgate: the
  nearest wording found for the Alleluia verse. The study claims likeness only
  and leaves the source open.
- **Bindings.** 177: 107 admitted to the *Catena*, 51 not commentary and 19
  deferred for reasons their rows state.

## Findings that did not gate

Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results. These are open:
- research: RES-301 to RES-305;
- study: STU-401, STU-402 and WEB-005, and HOM-103, which judges a sentence of
  both studies sound as it stands;
- concise study: SYN-301, SYN-302;
- homily: HOM-101, HOM-102;
- shared chronology records and generator: WEB-001 to WEB-004.

**HOM-007 is accepted, not open.** The homily ends its quotation of Isaiah 40:5
before the verse's object. The workflow has a fourth severity, `accepted`, for a
defect that is real and not worth a repair round; it needs a reason and no
owner. The reviewer's reason: the sentence before the quotation already names
the glory of the Lord, so the listener is not misled, the study prints the verse
whole, and mending it would load the last lines of the speech. HOM-102 notes the
same cut and is open, so a first revision may look at both together.

Worth a first revision, in this order:
- **STU-401.** Chrysostom's remark that David's name was very dear to Paul's
  hearers is placed on the verses read at the Vigil. He makes it later, on Acts
  13:34-35 (`sections/20-son-of-david.tex` lines 35-41). The concise study was
  corrected.
- **STU-402.** The options table says that the Alleluia verse may be replaced by
  one common to the season; the places it cites do not say so
  (`sections/85-liturgical-resolution.tex` lines 43-45).
- **SYN-302.** "Each of these men ... is given a service close to him" takes in
  the centurion, to whom no one gives one
  (`sections/concise/10-commentary.tex` lines 226-230).
- **SYN-301.** The note on Isaiah 62 announces three places and then gives four
  differences, each correct (`sections/concise/04-themes.tex` lines 32-39).
- **HOM-101 and HOM-102.** The note omits that Bernard does name Joseph at
  III.10; and "until that morning" can be taken for Christmas morning.
- **WEB-005.** The list of chronology sources is narrower than the evidence.
- **RES-301 to RES-305.** Coarse places for Ambrose on Ruth; Ambrose II.6 on
  the word "just"; a stale header; two rows with a missing locus.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The generated date table runs onto a second page, so the concise study would print at 13 pages. The Christmas guide `pc-s06` may be affected too. | print proof before derive-synthesis 2 was advanced | `src/common/chronology-passage-table.tex`; the coordinator has it. It must be settled before native print. |
| The date page drops *Cf.* when one element's citations split into rows (WEB-001), prints a sentence about the psalm's speaker after "Place:" (WEB-002), does not name the response verse (WEB-003), and tells the reader that no date "has yet" been drawn (WEB-004). | research-review 0; web-review 0 | Shared chronology records and generator. The "Place:" words are the label of `israel.exile.third-captivity` in `src/sources/chronology/orientation.yaml`. |
| `src/sources/calendars/postconciliar/propers.yaml`, mass `nativity`, form `vigil`: a stale note that the antiphons were not read; both antiphon references lack *Cf.*; and the longer Gospel's basis calls it the shorter form. | author stages' reports; the record | Shared calendar record. The guide states the right text from its own witnesses. |
| The chronology corpus labels Matthew 1:25 "Mary gives birth in Bethlehem". Its basis is the next verse, 2:1, which this Mass does not read. | author stages' reports; the record | Shared chronology record, `src/sources/chronology/orientation.yaml`. |
| `source-containment-v1.toml` says that the Lyon 1612 text holds Durandus's work "and nothing else"; it prints Beleth too. | source-registration 0 | Shared library record. |
| The shared formulary record for the four Masses names only Durandus as an older witness of *Crastina die*, though Sicard is earlier; names only Zechariah 3:9 for its wording (RES-304); and lists the early source of Preface I as outstanding, though it is in Wilson 1915, pp. 9 and 11. | source-registration 2; study-review 2; research-review 3 | Each was sealed or outside the owning stage when it was found. The Night, Dawn and Day guides read this record. |
| Two work records hold neighbouring parts of the same third Bernard Vigil sermon. | handoff README | The coordinator chooses one. |
| One Gregory EPUB is marked tracked, is ignored by Git and is absent from this checkout. The checks pass in source mode. | every round | Shared library record. |
| `web-edition check --leaf` reads every guide's declaration first, and fails if any unfinished guide lacks one. | build-artifacts 1 | `tools/web-edition`. |
| A gate that fails for a cause outside the guide reopens every accepted review. | artifact-gates 0 | Workflow; being changed for later versions. |

## After acceptance

The archive was written with two options: `--redact-worker-scratch`, because
results name the driver's worker scratch directory, and
`--relativize-artifact-paths`. A dry run to scratch came first, and the leaf's
copy is identical to it. No other option was needed.

On the branch prepared for publication, six of this guide's binding
fingerprints were renewed. The accepted 1962 Vigil had registered the same four
page images, Sicard's leaves n113 and n114 and Durandus's n49 and n50. The
coordinator reports that the image hashes, sizes, columns and chapter limits
agree. This branch keeps the fingerprints its reviews sealed.

These steps cover the whole repository and are owed to the push that carries
this guide:
- the publication and source inventory refreshes, with the new Sicard,
  Durandus, *Sermo* 51, Hetzenauer and *Gregorian Repertory* records and the
  Rupert note;
- `make check-sources`, with the *Catena* and containment checks;
- `tools/browser-products record` and `check`, and the deployment gates in
  `AGENTS.md`;
- a look at the built site page, which the web review did not see;
- native print, after the date table's layout is settled.

One print measure exists, of the concise study before its last revision: 13
pages. The study and the homily have not been printed. No file that Git ignores
needs packing for this guide: its new page images are registered as `remote`.

Publication to `main` is authorized for this guide once the run is accepted, the
record archived and the deployment gates passed. The coordinator makes that
push; this run made none.
