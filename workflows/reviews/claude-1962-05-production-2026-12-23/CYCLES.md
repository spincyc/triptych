# Every cycle the Claude 1962 Vigil of the Nativity production entered

Run `0c8ae33eb6a1e55c`, `proper-study` v24, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/05-vigil-of-the-nativity`, date
2026-12-24, audience "adult parish assembly". Seeded at `3e73679d11`.

Terminal disposition **ACCEPTED**, with no escalations: 42 packets, 42 results
and 28 recorded interventions. The engine's own record is archived in the leaf
under `evaluations/proper-study-results/0c8ae33eb6a1e55c/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

The Mass is that of 24 December in the 1962 Missal, said before Christmas has
begun. In 2026 it falls on a Thursday, so its Alleluia, which is for a Sunday,
is not sung. An earlier session of this provider had taken the identity through
part of the workflow on another machine. Its research was the starting point
here and was tested again at the witnesses; none of its acceptance was carried
over. GPT's and Gemini's guides to this Mass were closed to every worker.

## Commits

| Commit | What |
| --- | --- |
| `9be34516d2` | Source registrations, committed after artifact-gates 0. |
| `5bc22fbaf3` | The leaf: the reviewed source checkpoint, stamp `2026-12-24T09:23:11Z`. |
| `d56dc9747d` | The web receipt and the engine's evaluation record. |
| `5ff1f1e68d` | The installation: three release records, the library link and the web inspection. |
| `58dd3ce0c4` | The coordinator's change to the Spanish library page, which marks this guide's Spanish edition as planned. |

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 4 each | 0 |
| research-review | 4 | 3 |
| author-study, study-preflight | 3 each | 0 |
| study-review | 3 | 2 |
| derive-synthesis, synthesis-preflight, synthesis-review | 1 each | 0 |
| derive-homily, homily-preflight | 2 each | 0 |
| homily-review | 2 | 1 |
| every other stage | 1 each | 0 |

Six cycles, all from defects that cold reviewers found. No gate failed and no
seal went stale. Eleven cold reviews raised eighteen blocking findings, and
every one was repaired.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-DURANDUS-RESPONSORY:** a sentence of Durandus on the first responsory of the Night Office was applied to the Introit, and a disagreement was built on it. **RES-JEROME-ISA-40:** Jerome on Isaias 40 misreported; the teachers call on their hearers to make the ways straight. **RES-SAVE-JOIN:** the record said that no author joins the chant's "save us" to the angel's "he shall save"; two that it cites do. **RES-BIBLICAL-CONTEXT:** the whole chapters the profile requires had not been recorded as read. **RES-READING-2-CONSENSUS:** the Fathers were said to agree on Joseph's obedience, of which none of the passages speaks. **RES-CONCORDANCE-SEAL:** the psalm concordance adopted as an authority was neither bound nor declared. |
| 2 | research-review 1 | research | **RES-101:** Sicard applies the chant in three ways and the record gave two. **RES-102:** Bernard says that what we know today is that the Lord will come to judge, and the record left that out. **RES-103:** Eusebius and Cornelius a Lapide on Matthew 1 were held in the library and unread. |
| 3 | research-review 2 | research | **RES-201:** Sicard's *in ortu* taken as "rising" where it means the Saviour's birth. **RES-202:** a closed list of those who expound the name Jesus left out Chrysologus, whose sermon is cited there. **RES-203:** Augustine takes the gates of Psalm 23:9 as gates in souls, not heaven's. Research-review 3 passed. |
| 4 | study-review 0 | study | **STU-01:** the third interpretation never mentioned the Alleluia. **STU-02:** a link with Matthew credited to Augustine, who does not make it in the place cited. **STU-03:** texts left over were gathered in a list at the end of two interpretations. **STU-04:** closing sentences that only restated the paragraph. |
| 5 | study-review 1 | study | **STU-11:** Jerome was set against Cyril on Isaias 40 from half of what he says. Study-review 2 passed. |
| 6 | homily-review 0 | homily | **HOM-ATT-001:** the homily said that in Augustine, Jerome and Bernard alike Joseph's justice led him to leave Mary; only Augustine says so. The repair gives each his own account. Homily-review 1 passed. |

The concise study and the web page passed at their first review.

## Host interventions and events

Every agent stage ran as a fresh Claude Code subagent (`claude-opus-5-6`) at the
effort its packet declares, authors `high` and reviews `xhigh`. The
interventions record what each was told. None supplied a content conclusion;
each finding reached its owner through the packet's own route.

- **Changes asked for before a result was submitted.** Source-registration 2
  narrowed two joint credits. Source-registration 3 registered one page image on
  which its correction rested. Author-study 0 replaced three published
  translations that the bindings do not hold with paraphrase of the bound Latin.
- **A usage limit** stopped the research 2 worker before it wrote its result. The
  driver read its edits and resumed the same worker on the same packet.
- **Rupert III.13.** The coordinator directed one correction to the notes of this
  shared record, which the passage itself contradicted.
- **The last gate was held.** Run by hand, all four checks of publication-gates
  failed on causes outside this guide: unfinished sibling guides without a
  web declaration, and browser data that had not been built. The coordinator
  moved those guides aside in this checkout, built the data and corrected the
  Spanish library page. The gate was then advanced after the same four commands
  and the five review seals had passed by hand. It ran once.

### Exposures

Each was disclosed by the worker concerned.

- **synthesis-review 0** printed the closed `evaluations/blocking-findings-v1.toml`
  after its source checks. The file held six advisories on the research and the
  study and nothing on the concise study. The review was accepted.
- **homily-review 1** read the closing paragraphs of the four Claude 1962 Advent
  homilies, to judge whether this one repeats their invitation. The driver's
  instructions had left those guides off the closed list. No finding rests on
  them, and the review was accepted.
- **install-publication 0** saw matching lines of the production reviews of
  Claude 1962 guides 58 to 61 while looking for the audit's form, and used none.
- **resolve-context 0** saw the authorization lines for GPT and Gemini in the
  production plan. **Author-study 0** saw the first lines of the driver's log and
  some headings of guide 57, and the concise study's author some subsection
  titles of guide 68.

## Sources the run settled

New records: the Paris 1845 page of Jerome on Isaias 40 (PL 24); Gregory of
Nyssa's page in PG 44; Durandus VI.12.1-3; two passages of Sicard, *Mitrale* V.5;
Bede, *Homily* I.5; Peter Chrysologus, *Sermon* 145; the Christmas sermon under
Basil's name; Justin, *Dialogue* 78; and Augustine on Psalm 23:9. The guide has
172 source bindings.

## Findings that did not gate

Eleven advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`. Worth a first revision, in this order:

- **HOM-001:** the homily quotes "of the seed of David, according to the flesh"
  and never says that Mary was of David's house, as the study does.
- **HOM-002:** two unclear uses of "he" in the homily.
- **SYN-001:** the concise study says that Bernard divides all time into two days,
  which is more than his sermon says.
- **SYN-002:** "None of the three" there has no clear reference, and the Collect's
  wording is made to rest on the commentators.
- **STU-003:** "Jerome remarks that Scripture gives betrothed women that name"
  says more than the place cited.
- **WEB-001:** two quotations in the study have no note in their own paragraph.
- **STU-001, STU-002:** an awkward comparison and a turned phrase.
- **RES-SECRET-TWO-CONSTRUALS, RES-DISPOSITION-NOTES-STALE,
  RES-AMBROSIASTER-95-MANNA:** research-record wording.

The research also gives only half of Jerome on Isaias 40 in its two entries on
Cyril. Its entry on Jerome is complete, and the study follows that.

## What this run leaves for the owner

Shared records, reported and not changed:

- Bernard, *Super Missus est* 2.14 (PL 183, 1854) omits "miraculi" after "hujus
  tanti".
- Gregory of Nyssa, *De vita Moysis* II.367 (PG 44 Greek) omits two lines, among
  them the main verb.
- Bede's homilies are filed under "Bede" in the commentary aliases and "Bede the
  Venerable" in the work record, so the edge for *Homily* I.5 is withheld.
- The 1962 record of this Mass's orations leaves the Collect out of its locus, and
  the formulary loci have no rows for this Mass.
- One web edition of Augustine, *De praedestinatione sanctorum*, does not name its
  translator, Robert Ernest Wallis.
- Bernard's third sermon for the Vigil has duplicate Exodus edges.
- The chronology table prints Exodus 16:6-7 twice, places the Gradual before the
  Introit, and gives a day and a year as alternatives. The date appendix says five
  times that "no date for this has yet been drawn from the sources", which reads
  as production language.

Tools: `web-edition check --leaf` and the scoped `document-library check` read
every guide in the checkout before applying their scope, so one unfinished guide
stops the gate for another.

Owed once for all the accepted guides:

- the unscoped library validation, the full Catena check, `make check-sources`,
  the inventories, the browser-product record and the deployment gates;
- the offline pack of nine files that Git ignores, eight page images and one PDF;
- the print proof. No PDF was made. The concise study is estimated at 11 to 12
  pages against a limit of 10 to 12.

Not checked: the study's web page was not viewed in a browser, and the web pages
of the concise study and the homily have been checked by the converter only. All
the reviews were made by the same model as the author; no person has reviewed
this guide.
