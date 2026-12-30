# Every cycle the Claude 1962 Nativity production entered

Run `573d0c47447a3668`, `proper-study` v24, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord`,
date 2026-12-25, audience "adult parish assembly". It was seeded at
`6d1ed804ef` on 2026-12-24T06:51Z and accepted at 2026-12-30T23:03Z.

Terminal disposition **ACCEPTED**, with no escalations: 45 packets,
45 submitted results and 19 recorded interventions. This file is the account of
why the run went round, which the run directory does not state. The engine's own
record is archived in the leaf under
`evaluations/proper-study-results/573d0c47447a3668/`, written by
`tools/proper-study-run-archive`.

The guide serves Christmas Day under the 1962 Missal, with its three Masses, at
midnight, at dawn and in the day: 35 appointed texts, among them the Preface and
Communicantes that the three Masses share and the prayers of St Anastasia at
dawn. It publishes three texts. The word counts are the production record's own:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study | about 13,500 | the exposition, without the appointed texts, their notes and the appendices |
| Concise study | about 1,550 and 4,850 | the themes, and the commentary |
| Homily | 1,438 | the spoken text, for the Mass in the day |

The homily is estimated there at eleven to twelve minutes. It was not spoken
aloud or timed. Both studies are longer than the planning range, because the day
has three Masses.

**An earlier run.** Run `32a48c776993d69a` had taken this identity through
research on 23 and 24 December. It stopped at its fifth research review, with one
finding standing, because its reviews did not end. This run was seeded over the
records it left. No acceptance was carried over. Its five open findings were
given to the first research stage as leads to verify, and to no reviewer.

GPT's and Gemini's leaves for this identity were closed to every worker.

## Commits

| Commit | What |
| --- | --- |
| `e9fb49e0bb` | Two registered texts on Psalm 2:7, Bellarmine's Latin and a stanza of Ephrem, with their Scripture links. One passage of Cassiodorus on Psalm 97 that repeated two others was removed. |
| `2529cc335f` | The reviewed text of the study, the concise study and the homily, with their research. It replaces the unfinished research that stood here. |
| `0ebcf982a1` | The web review's record. |
| `f78f20967c` | The installation: three release records, the two catalogue pages and the web inspection. |

In the run's own checkout these were `6d1ed804ef` and `e24ef2fb7b`; `f1d59e730e`,
`54ef5a5e1d`, `bd6118607a`, `0af5e90874`, `fa76e27845`, `20c5448ca4`,
`eebeec2d21`, `d3daa43bce`, `4dcea0847d`, `b93f5047ce`, `5235f7fd1d` and
`bd8e881700`; `dda1c8f3eb`; and `1fd39e46fe`.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 4 each | 0 |
| research-review | 4 | 3 |
| author-study, study-preflight | 4 each | 0 |
| study-review | 4 | 3 |
| derive-synthesis, synthesis-preflight | 2 each | 0 |
| synthesis-review | 2 | 1 |
| every other stage | one | 0 |

Seven rounds failed, all on defects that independent reviewers found. No gate
failed. The reviews made 18 blocking findings.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** some twenty witnesses were said to have been read and had neither a binding nor a disposition. **RES-002:** the claim that every library passage on the appointed verses had been read or accounted for was not true. Research 1 listed those passages by script and accounted for each; source-registration 1 wrote rows for the 134 bindings added. |
| 2 | research-review 1 | research | **RES-101:** two statements that a Father's text is not held were false, Ephrem's Nativity hymns among them. **RES-102:** on Psalm 2:7, the day's main difficulty, Cyprian, Tertullian and Hilary were left at second hand though the library holds them. **RES-103:** John Beleth's chapter on the day was held and not named. Research 2 searched the collected volumes for every appointed verse, and replaced claims of completeness by a statement of what was searched. |
| 3 | research-review 2 | research | **RES-201:** two sentences credited Bede with what Aquinas says about John 1:3-4. Research 3 repaired them and seven faults of the same kind, and research-review 3 passed. |
| 4 | study-review 0 | study | **STU-001:** a reader was told wrongly whose English a quotation was. **STU-002:** prayers, chants and St Anastasia were credited with the study's own inferences. **STU-003:** each interpretation ended with a roll call of the prayers. **STU-004:** the body reported on the study's own evidence. **STU-005:** the appendix claimed a collation of the Communicantes that was not made. |
| 5 | study-review 1 | study | **STU-101:** in all four interpretations some paragraphs set texts and authors side by side with no argument between them. Author-study 2 rewrote them. |
| 6 | study-review 2 | study | **STU-201:** the appendix said that Augustine on Psalms 2 and 117 had been read in Latin, and gave the English edition's number for Psalm 117 as the Latin one. Author-study 3 corrected both, and study-review 3 passed. |
| 7 | synthesis-review 0 | synthesis | **SYN-001:** the last prayer of the day was said to address the Saviour; it is addressed to almighty God. **SYN-002:** two contrasts between Fathers were new, and the places cited contradict them. **SYN-003:** shortening had changed what Hilary and Chrysostom hold. **SYN-004:** the step that makes Augustine's argument on Psalm 92 clear had been cut. **SYN-005:** Aquinas's three births were announced and four were listed. Derive-synthesis 1 repaired them, and synthesis-review 1 passed. |

The homily and the web page passed at their first review.

## Host interventions and events

The 19 notes are in the archive. None of them tells a worker what to conclude
about a text. These bear on how far the record can be relied on:

- **A file of another guide changed.** On 24 December the bindings of the guide
  for Mary, Mother of God changed in this checkout while a worker was running.
  The coordinator had copied them there (notes 0005 and 0006). They stayed out of
  this guide's commits.
- **Closed material seen.** At source-registration 3 the worker saw the ids and
  places of two findings through an unfiltered `git diff`, and did not use them
  (note 0011).
- **An open correction.** The research records say that a note denies *Sermo* 149
  to Severian of Gabala. The page shows that the volume's preface gives it to
  him. The accepted research was not reopened for this, and no published text
  uses the sermon (note 0014).

**Pause and resumption.** The run was paused on 24 December after author-study
1, and resumed on 30 December with one fresh agent for each stage. The session
that resumed it ended without warning while the concise study was being written.
A new worker checked the four unfinished sections against the study and rewrote
the whole. The engine holds no note after the pause, so this paragraph and the
next are the coordinator's account.

Before the terminal gate, unfinished sibling guides were moved aside for the
length of the checks and put back. The four publication checks passed.

## Findings that did not gate

Fifteen advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`. The reviews do not rank them; the order
below is this account's.

- **HOM-001.** The homily tells people who have gone back to sin that they can
  ask again to be freed, and goes on to Communion without naming confession
  (`sections/homily/10-homily.tex` lines 79-91).
- **HOM-002.** It says that all kneel "when we come to the birth of Christ" in the
  Creed. They kneel at *Et incarnatus est* (lines 84-85).
- **WEB-001.** The study cites Guéranger's p. 185 for what he says of the first
  and the third Mass. The third is on p. 225.
- **SYN-101.** The concise study makes the Postcommunion at dawn ask that the
  light stay new. The prayer does not mention the light.
- **SYN-105.** Both studies say that man "could not bear to look at" the light.
  Augustine says that he could not see it.
- **SYN-102.** The concise study follows Aquinas's Latin on the birth honoured at
  dawn, and its References name only the English translation, which differs.
- **HOM-003 and HOM-004.** "God was first born of them" can be misheard, and the
  homily's note claims as the preacher's own a connection that Augustine makes.
- **STU-301, STU-302, SYN-103 and SYN-104.** Points of style, and one article
  inside a quotation.
- **STU-303, RES-301 and RES-302.** Three statements in the records are inexact
  or incomplete: where Bellarmine's Latin was read, which rubric provides for
  three Masses, and two library passages that were neither bound nor named.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The concise study's date page takes three printed pages, because the day has 29 dated passages. The print contract gives it one. | the production record's author proof | The page is generated, and no print edition was asked for. |

## After acceptance

**What differs from the reviewed files.** No text of the study, the concise study
or the homily does. In the research, two bindings of Eusebius's *Commentary on
Isaiah* and their disposition rows have new fingerprints, because `main` had
since corrected the work's description and the edition's note. The passages
themselves are unchanged. In the library, one passage of Cassiodorus was removed
because two others hold the same text; the guide binds his whole exposition of
the Psalm and does not name the passage that was removed.

**The web page.** The web review read the converted expansive study, SHA-256
`1265476e7aecf87853590ab88522e8a590f0325ff98e06b1c979be8c362e8f03`. The pages of
the concise study and the homily had no web review.

**Print.** For the landing, `tools/native-print-compile` typeset all three
editions on 30 December with no failure: the study in 45 pages, the concise
study in 14 and the homily in 3, all on letter paper. Nobody looked at these
pages, so this is not a print-layout approval.

The deployment gates and the push belong to the landing. They were still to do
when this was written, and are not recorded here.
