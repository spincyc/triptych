# Every cycle the Claude production of the 1962 Holy Family entered

Two runs of `proper-study` v26, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/11-holy-family`, date 2027-01-10,
language en-US. The first, `a189111654698929`, was seeded on 30 December 2026 and
stopped that evening at its fifth research review. The second,
`3ce678a2dc28bca0`, was seeded late the same night on the first run's research and
was accepted at `3f19718f90` on
31 December 2026.

Terminal disposition of the second run **ACCEPTED**, with no escalations:
42 packets, 42 submitted results and no recorded intervention.
This file is the account of why the runs went round, which the run directories do not
state. The engine's own records of both are archived in the leaf under
`evaluations/proper-study-results/`, written by `tools/proper-study-run-archive`. The
paths of scratch folders are masked in them; each receipt lists the places where a
file differs from the engine's own.

The guide serves the feast of the Holy Family in the 1962 Missal, kept on
10 January 2027. It publishes three texts. The word counts are the production
record's own:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study | about 12,000 | opening, settings, interpretations and comparison, with headings, citations and tables; not the appointed texts or the appendices |
| Concise study | about 5,650 | with citations and headings |
| Homily | 1,507 | the spoken text |

The homily is estimated there at eleven to twelve and a half minutes. It was not
spoken aloud or timed. Every other provider's leaf for this identity was closed to
every worker.

## Commits

| Commit | What |
| --- | --- |
| `947972bf60` | The source registrations, with their Scripture links. |
| `3a8962e598` | The reviewed text of the study, the concise study and the homily, with their research. |
| `6de28c51a8` | The installation: three release records, both catalogue pages, the reviews' record and the web inspection. |

In the runs' own checkout these were the 35 commits from `4e623a1521` to
`3f19718f90`.

## Why there were two runs

The engine stops a run and leaves the choice to a person when a review has failed five
times in a row with only new findings. The first run reached that point in research:
each round answered every finding, and each new reviewer found something else. The
fifth finding was a serious one. The record set Fathers on both sides of the question
whether the Child came to know what he had not known, and had not asked what the
Church teaches about Christ's human knowledge. The maintainer was asked, and chose a
new run on the existing research which would first supply that. Its research passed at
the first review.

## Where the rounds went

| Stage | First run | Failing | Second run | Failing |
| --- | ---: | ---: | ---: | ---: |
| research, source-registration, research-preflight | 5 each | 0 | 1 each | 0 |
| research-review | 5 | 5 | 1 | 0 |
| author-study, study-preflight | | | 5 each | 0 |
| study-review | | | 5 | 3 |
| derive-synthesis, synthesis-preflight | | | 3 each | 0 |
| synthesis-review | | | 3 | 2 |
| derive-homily, homily-preflight | | | 2 each | 0 |
| homily-review | | | 2 | 1 |
| every other stage | one | 0 | one | 0 |

Eleven rounds failed, all on defects that independent reviewers found: five in the
first run, in 8 blocking findings, and six in the second, in 20.

## The cycles, in order

First run:

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the record left out the section in which Augustine himself answers whether the dwelling of Psalm 26 is had in this life. |
| 2 | research-review 1 | research | **RES-101:** on "advanced in wisdom" (Luke 2:52) it gave a true learning to Aquinas alone and did not say that he claims Ambrose for it. |
| 3 | research-review 2 | research | **RES-201:** it reported that Chrysostom says nothing on Luke 2:51 in a homily where he argues from the verse. **RES-202:** it said that Augustine does not speak of Luke 2:52; he does. |
| 4 | research-review 3 | research | **RES-01:** a text of Cyril was called missing from the library, which holds it. **RES-02:** Basil was set aside as citing the verse in passing, although he allows from it that ignorance be said of Christ. **RES-03:** a letter of Ambrose was quoted and not registered. |
| 5 | research-review 4 | research | **RES-LK252-CHURCH-TEACHING:** the record had not asked what the Church teaches on Christ's human knowledge. The run stopped here. |

Second run:

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 6 | study-review 0 | study | Eleven findings. Eight were reports of authors that said more, less or other than the source: Bede (**STU-001, STU-005**), Chrysostom (**STU-002**), John Paul II (**STU-003**), Ambrose (**STU-004**), Pius XI (**STU-006**), Bellarmine (**STU-007**) and Rupert (**STU-008**). **STU-009:** five quotations stood in the study's own English although a published translation is held. **STU-010 and STU-011:** the study talked about its own procedure, and about how texts were digitized. |
| 7 | study-review 1 | study | **STU-101:** on Luke 2:52, two Fathers were credited with an explanation they do not give, and Aquinas was left out of the group to which he belongs. Author-study 2 repaired it, and study-review 2 passed. |
| 8 | synthesis-review 0 | study and concise study | **SYN-001:** Aquinas was said to be alone in calling the advance a learning. **SYN-002:** the Mass's first words were never told. **SYN-003:** both studies mistook what Jerome disputes with Helvidius. The last sent the run back to the full study. |
| 9 | study-review 3 | study | **STU-201:** the account of the Epistle left out charity and stopped a verse before its end. Author-study 4 repaired it, and study-review 4 passed. |
| 10 | synthesis-review 1 | concise study | **SYN-101:** four phrases of the prayers were credited to the Lasance missal, which does not have them. **SYN-102:** a link led nowhere. Derive-synthesis 2 repaired both, and synthesis-review 2 passed. |
| 11 | homily-review 0 | homily | **HOM-001:** the homily asked why Jesus left the temple and passed over the sentence of the Gospel that answers it. **HOM-002:** the preacher kept telling the assembly whose idea each link was. Derive-homily 1 repaired both, and homily-review 1 passed. |

## Host events

The engine holds no note, so this paragraph is the coordinator's account. The
artifact and publication gates ran with unfinished sibling guides moved aside for
the length of the checks and put back. No round failed because of the machine.

## Findings that did not gate

Eighteen advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`. The reviews do not rank them; the order below
is this account's.

- **STU-302.** Bede is said to blush at his own pride. He writes of our pride and
  describes it; the shame is the study's.
- **STU-301.** One reference to Bede on Proverbs gives the wrong book number.
- **SYN-201.** Jerome is reported on how people took Jesus for Joseph's son, without
  his next remark.
- **SYN-202.** A sentence that reports Rupert also ties his examples to this Mass's
  chants, which he does not do.
- **SYN-203 and SYN-204.** The concise study announces a disagreement that it has not
  yet told, and does not say that "mind" translates *sensus*.
- **HOM-101 to HOM-106.** Two short words without a clear referent, two abrupt
  passages, "benignity" left unexplained, "searched for three days" said loosely, and
  two phrases of the note.
- **RES-INT-001, RES-INT-002 and RES-SRC-001.** The research omits a reason of rank that
  Augustine gives, two witnesses to one spiritual sense, and an encyclical of Leo XIII
  that speaks of this Gospel.
- **RES-SCO-001.** More than half of the scope record tells the history of the rounds.
- **STU-303.** One sentence says that something matters before it says what.
- **WEB-01.** A paragraph of the appendix points to a heading that the page does not
  have.

## After acceptance

**What differs from the reviewed files.** No text of the study, the concise study
or the homily does. Two of the 349 bindings, and the disposition rows that repeat
them, have a new fingerprint: `main` already held the same passages of Augustine,
*Sermo* 51.30, and of Honorius, *Gemma animae* IV.110, and describes them or their
editions in other words.

**The web page.** The web review read the converted expansive study, SHA-256
`6640533f635064cd4933906ac9ab02b3c102d0d12cac7caa3138352f354c0b3b`. The pages of
the concise study and the homily had no web review; the converter's checks are
all that covers them.

**Print.** For the landing, `tools/native-print-compile` typeset all three editions
on 31 December without a failure. Nobody looked at the pages made for the landing,
so this is not a print-layout approval.

The deployment gates and the push belong to the landing. They were still to do
when this was written, and are not recorded here.
