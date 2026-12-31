# Every cycle the Claude 1962 Octave Day of the Nativity production entered

Run `929f8f74a4c63973`, `proper-study` v26, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity`, date
2027-01-01, audience "adult parish assembly". It was seeded at `5b67c13085` on
2026-12-24T11:31Z and accepted at 2026-12-31T04:22Z.

Terminal disposition **ACCEPTED**, with no escalations: 43 packets,
43 submitted results and 3 recorded interventions. This file is the account of
why the run went round, which the run directory does not state. The engine's own
record is archived in the leaf under
`evaluations/proper-study-results/929f8f74a4c63973/`, written by
`tools/proper-study-run-archive`. The path of one scratch folder is masked in it;
its receipt lists the places where a file differs from the engine's own.

The guide serves the Mass of the Octave Day of the Nativity, 1 January, in the
1962 Missal: the Introit *Puer natus est nobis*, Titus 2:11-15 and Luke 2:21. It
publishes three texts. The word counts are the production record's own:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study | about 9,100 | the opening through the comparison, without the appointed texts, notes and appendices |
| Concise study | about 1,225 and 4,477 | the themes, and the commentary, without notes |
| Homily | 1,414 | the spoken text |

The homily is estimated there at eleven to twelve minutes. It was not spoken
aloud or timed.

The leaf already held a research record from this provider's earlier work, which
the first stage tested and extended. Every other provider's leaf for this
identity was closed to every worker, and so was the prose of Claude's other
Christmas guides then in progress.

## Commits

| Commit | What |
| --- | --- |
| `33a6fe5429` | The source registrations, among them Theophylact, Berno, Bonaventure, Albert and the Glossa on the Circumcision, with their Scripture links. |
| `79508f51db` | The reasons why two of those sources have no Scripture link. |
| `5e869f8a74` | The generated source lists. |
| `da6d17326b` | The reviewed text of the study, the concise study and the homily, with their research and the web record. |
| `bcb196ea36` | The installation: three release records, the two catalogue pages, the web review's record and the web inspection. |

In the run's own checkout these were `4cb823d8c6`, `729763d847`, `a82485d0f7`,
`92c4959407`, `aaa7599c36`, `9f2ee5bcdd`, `2a4032b325`, `be1c1fd188`,
`95e9133f04`, `e233a982b9`, `fda4f99189`, `aac625a5ef`, `6529efc725`,
`681e89e0de`, `a482011a8a`, `97d4ae6710`, `836a02b17f`, `cd22c3f596`,
`9b461890a2`, `348735ec54`, `4c0ab6fd6a` and `05bab08810`, and `a77b7021e5`.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 2 each | 0 |
| research-review | 2 | 1 |
| author-study, study-preflight | 4 each | 0 |
| study-review | 4 | 3 |
| derive-synthesis, synthesis-preflight | 3 each | 0 |
| synthesis-review | 3 | 2 |
| derive-homily, homily-preflight | 2 each | 0 |
| homily-review | 2 | 1 |
| every other stage | one | 0 |

Seven rounds failed, all on defects that independent reviewers found. No gate
failed. The reviews made 16 blocking findings. No round after the first went
back to research.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-DISCOVER-RECORD:** the record said that the search for commentaries named no work the library lacks; it names several. **RES-BERNARD-ANGEL:** a sentence of Bernard about our own moral circumcision was reported as if it spoke of the naming of the Child. **RES-SYNTHESIS-NAME:** Jerome, Cyril and Augustine were all made to explain the name Jesus; only Cyril does. **RES-UNBOUND-READ:** several texts that the record said were read had no binding. Research 1 repaired them, and research-review 1 passed. |
| 2 | study-review 0 | study | **STU-01:** finished paragraphs were closed with a maxim or flourish. **STU-02:** four reports of named authors left out a half or a condition; Aquinas, for one, was made to put the end of life only in the resurrection. **STU-03:** the study called "in our behalf" an addition of the hand missal's translator, though the Latin has *pro nobis*. |
| 3 | study-review 1 | study | **STU-10:** links that the study draws were credited to a text of the Mass, and once to Cyril. **STU-11:** the study discussed a verse that this Mass does not have, for the sake of a commentator on another Mass. |
| 4 | study-review 2 | study | **STU-15:** Augustine and Bellarmine both explain the Offertory's words by the half-verse that it leaves out, and the study did not give those words. **STU-16:** questions were put on authors who did not ask them. Author-study 3 repaired both, and study-review 3 passed. |
| 5 | synthesis-review 0 | synthesis | **SYN-002:** five times the commentary stopped to say what an author is not talking about. |
| 6 | synthesis-review 1 | synthesis | **SYN-006:** the authorship declarations stood in an order that the publication check refuses. Derive-synthesis 2 repaired it, and synthesis-review 2 passed. |
| 7 | homily-review 0 | homily | **HOM-001:** a paragraph was built on "the first instalment" of Christ's blood, which is the 1921 translator's image and not Bernard's. **HOM-002:** the child's age returned as a refrain. **HOM-003:** the homily's own advice, to go over the day each evening, was given to Bede. Derive-homily 1 repaired them, and homily-review 1 passed. |

The web page passed at its first review.

## Host interventions and events

The three notes are in the archive. None of them tells a worker what to conclude
about a text.

- **A result returned before submission.** The first research result went back to
  the same worker once: it had said that the library holds no readable Greek
  Testament, which it does, and had left held passages unread (note 0002).

**Pause and resumption.** The run was paused on 24 December and resumed on 30
December with one fresh agent for each stage. The session ended without warning
during research 1, and a new worker completed that stage. The engine holds no
note after the pause, so this paragraph and the next are the coordinator's
account.

Before the artifact and publication gates, unfinished sibling guides were moved
aside for the length of the checks and put back.

## Findings that did not gate

Eighteen advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`. The reviews do not rank them; the order
below is this account's.

- **Seen after the study was accepted.** Both studies still quote "the first
  instalment of His immaculate Blood" and argue from it, which the homily's
  review refused (HOM-001). The quotation is exact and its translator is named.
  Bernard's Latin says that the child already "began to work our salvation,
  shedding that blood for us", so the argument stands, but the image is the
  translator's. The same translator supplies the part "too tender" to treat.
  Neither is among the eighteen. They come first in a revision.
- **HOM-013.** The homily makes Bede say that "everything that can decay" will be
  taken away. He speaks of the corruptions of soul and body.
- **STU-22 and SYN-011.** The study says that Ambrose "goes on at once" to the
  birth. He speaks first of the presentation, of circumcision and of the eighth
  day.
- **WEB-002.** Two notes, on Bede and Augustine, give English made for this study
  without the mark that the appendix promises.
- **WEB-001.** What the study cites as Bernard's *Third Sermon on the
  Circumcision* has another heading in the English volume it cites. The pages
  are right.
- **HOM-014 to HOM-016.** One sentence of the homily points back to something not
  yet said; the evening practice stops at sorrow for sin and does not go on to
  practising the virtue; the note's list of the homily's own links leaves out
  three.
- **HOM-011.** The homily's note rests on the Catechism of the Council of Trent,
  which the research does not bind.
- **SYN-012.** In print the concise study takes 14 pages where the print contract
  allows 12. The generated date table runs onto a second page.
- **WEB-003 and WEB-004.** The shared date tool repeats "no date for this has yet
  been drawn from the sources", cites two works without their author, and dates
  a commentary of Cornelius a Lapide by its web edition.
- **RES-QUOTE-RULE and RES-DISCOVER-STALE.** The research states two rules for
  quoting the English of the Fathers, and one list in it is out of date.
- **STU-23 to STU-25 and HOM-017.** A link announced before its reason, Latin left
  untranslated in two places, one repetition, and an abbreviation explained late.

## After acceptance

**What differs from the reviewed files.** No text of the study, the concise study
or the homily does. Four bindings and their disposition rows have new
fingerprints: `main` holds other descriptions of the page images of Rupert (PL
170) and Honorius (PL 172), and of the works to which passages of Eusebius on
Isaiah and Clement on First Peter belong. The passages and the images are the
same. Where the Octave and `main` had both registered a source, `main`'s record
was kept.

**The web page.** The web review read the converted expansive study, SHA-256
`3be3dbbf57d6a8fcad50689b3c36ad1cbbe4bc8b346dba6649e477cd603aa86e`. The pages of
the concise study and the homily had no web review; the worker who converted the
study looked at both.

**Print.** For the landing, `tools/native-print-compile` typeset all three
editions on 30 December with no failure and no line too wide: the study in 26
pages, the concise study in 14 and the homily in 4, all on letter paper. The
worker who validated the sources had looked at every page of an earlier proof,
26, 14 and 4 pages long. Nobody looked at these, so this is not a print-layout
approval.

The deployment gates and the push belong to the landing. They were still to do
when this was written, and are not recorded here.
