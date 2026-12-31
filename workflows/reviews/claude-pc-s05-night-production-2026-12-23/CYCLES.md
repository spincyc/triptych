# Every cycle the Claude postconciliar Mass during the Night production entered

Run `0415b4d7173bfca7`, `proper-study` v24, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-night`,
date 2026-12-25, audience "adult parish assembly". It was seeded at
`3cd1ad8752` on 2026-12-24T05:23Z and accepted at 2026-12-31T01:05Z.

Terminal disposition **ACCEPTED**, with no escalations: 50 packets,
50 submitted results and 23 recorded interventions. This file is the account of
why the run went round, which the run directory does not state. The engine's own
record is archived in the leaf under
`evaluations/proper-study-results/0415b4d7173bfca7/`, written by
`tools/proper-study-run-archive`. The paths of two scratch folders are masked in it;
its receipt lists each place.

The guide serves the Mass during the Night of the Nativity of the Lord, under
the 2011 Missal and the United States calendar (*Ordo lectionum Missae* no. 14),
in every year of the cycle: Isaiah 9:1-6, Psalm 96 (95):1-3, 11-13, Titus 2:11-14
and Luke 2:1-14. It publishes three texts. The word counts are the production
record's own:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study | about 10,400 | the setting, the three interpretations and the comparison |
| Concise study | about 1,600 and 4,900 | the themes, and the commentary with its table and citations |
| Homily | 1,408 | the spoken text |

The homily is estimated there at eleven to twelve minutes. It was not spoken
aloud or timed.

This was the first run for this identity. Every other provider's leaf for it was
closed to every worker, and so were Claude's guides for Dawn and the Day and the
prose of Claude's other Christmas guides.

## Commits

| Commit | What |
| --- | --- |
| `ca64c8ff99` | The source registrations: Ambrose's *De fide* in five Latin texts, passages of Gregory of Nazianzus, Justin, Irenaeus, Methodius, Leo and others, five Christmas homilies of Benedict XVI, and their Scripture links. |
| `c77bf19550` | The reviewed text of the study, the concise study and the homily, with their research and the registry rows. |
| `6b37d48db3` | The web review's record. |
| `be9a219759` | The installation: three release records, the two catalogue pages and the web inspection. |

In the run's own checkout these were `a2e64854b4` and `6a7864ac8b`; `9151c7daf4`,
`23df2f43b9`, `66f223c6d5`, `dcb415d7b9`, `c1ebfdbacd`, `15a1ae3e83`,
`b3d2950ea1`, `d73c47ed8e`, `6be553c1e1`, `019bbf82cf`, `fa7c084aa6`,
`537228fd41`, `533b28fc36` and `0ab43b3df0`; `2dd56310cf`; and `850885b583`.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 6 each | 0 |
| research-review | 6 | 3 |
| author-study, study-preflight | 3 each | 0 |
| study-review | 3 | 2 |
| derive-synthesis, synthesis-preflight | 2 each | 0 |
| synthesis-review | 2 | 1 |
| every other stage | one | 0 |

Six rounds failed, all on defects that independent reviewers found. No gate
failed. The reviews made 17 blocking findings. Two of the three failed research
reviews followed a study review that had sent the run back to research.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the comparison of the liturgical commentators was wrong in four rows; Honorius, for one, was credited with explaining chants he explains for the Mass at Dawn. **RES-002:** Leo was said to put two ideas in the same order as the Prayer after Communion; he puts them in the reverse order. **RES-003:** eight bound passages appeared nowhere in the scope record, and two readings it reported had no binding. Research 1 and source-registration 1 repaired them, and research-review 1 passed. |
| 2 | study-review 0 | research and study | Eight findings. For research: **STU-CHRYSOLOGUS-149:** a sermon was credited to Peter Chrysologus that the cited volume gives to Severian of Gabala. **STU-ISAIAH-NAMES:** the study gave the Douay-Rheims six names for the child, where it prints five, and called each of the Lectionary's names two words long. **STU-PSALM2-SUNG:** two statements about what is sung are contradicted by the Antiphonary. For the study: **STU-BERNARD-EDITION:** the wrong English edition of Bernard was named. **STU-MACHINE-TRANSLATIONS:** readers were not told that some translations are machine-made and were not compared with the original. **STU-PSALM2-INFERENCE:** two arguments of Ambrose and Augustine lacked the step that makes them clear. **STU-REGISTER-SELF-NARRATION, STU-REGISTER-CLOSERS:** the prose reported on itself, and ended paragraphs with maxims. |
| 3 | research-review 2 | research | **RES-012:** the record said that Benedict XVI preached at this Mass three times. He preached at it every year from 2005 to 2012; three was the number read. Research 3 read the other five, and research-review 3 passed. |
| 4 | study-review 1 | research and study | **STU-CASSIODORUS-RECORD, STU-CASSIODORUS-PSALM:** Cassiodorus was made to say that Psalm 95 looks only to the end of the world. That is his comment on its last verse. He counts it among the psalms on both comings. |
| 5 | research-review 4 | research | **RES-I4-001:** the record rested a contrast on Ambrose reading "government" in one place and "beginning" in another. "Government" is the English translator's word; Ambrose's Latin has *principium* in both. Research 5 corrected it and compared the other translated witnesses with their originals. Research-review 5 passed, and author-study 2 brought the study into line; study-review 2 passed. |
| 6 | synthesis-review 0 | synthesis | **SYN-01:** Bernard's sentence that the Lord "emptied Himself of His Majesty and His power" had lost the qualification that he speaks of what was shown. **SYN-02:** the Communion Antiphon was said to give the reason for the birth; the verses before it do. Derive-synthesis 1 repaired both, and synthesis-review 1 passed. |

The homily and the web page passed at their first review.

## Host interventions and events

The 23 notes are in the archive. None of them tells a worker what to conclude
about a text. These bear on how far the record can be relied on:

- **A wrong limit from the driver.** Workers were first told to leave the
  edition's registry unchanged. The chronology tool needs the guide's own row
  there, so the first research worker stopped, and its blocked result was not
  submitted. The driver lifted the limit and returned the same worker (note
  0002).
- **Leads given while a worker ran.** The research worker was asked for two more
  searches (note 0003). Later it was told where to look for the authorship of the
  sermon printed as Chrysologus 149 (note 0016). No reviewer received that lead
  (note 0018).
- **Closed material seen.** The first study reviewer read the first 60 lines of
  the author's own production record. The reviewer disclosed it, and no finding
  rests on it (note 0012).
- **Files supplied from outside the run.** Nine source files that Git ignores
  were copied in, and one fingerprint in another guide's folder was corrected
  (note 0008).
- **A result returned before submission.** Source-registration 2 was sent back to
  its worker once, to bring one sentence of the interpretations into line with
  what the worker had found (note 0014).

**Pause and resumption.** The run was paused on 24 December before
source-registration 4, at a committed checkpoint, and resumed on 30 December with
one fresh agent for each stage. Source-registration 5 finished once on the
morning of 30 December and was reopened before submission, because texts read
only for comparison had no records. The session ended without warning during that
work, and a new worker completed the stage. The engine holds no note after the
pause, so this paragraph and the next are the coordinator's account.

Before the terminal gate, unfinished sibling guides were moved aside for the
length of the checks and put back. The four publication checks passed.

## Findings that did not gate

Twenty-six advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`. The reviews do not rank them; the order
below is this account's.

- **STU-210.** The study says that *Dominus dixit ad me* stands in the margin of
  the Hadrianum, the sacramentary sent to Charlemagne. The chant cues were added
  by another scribe to one ninth-century copy, and do not date the chant to the
  eighth century (`sections/10-texts-in-setting.tex` lines 41-43).
- **RES-501.** Cyril of Jerusalem is cited for the eternal sense of "this day" in
  Psalm 2:7. Two manuscripts read the reverse, and the record does not say so.
- **STU-202.** Augustine's "body made immortal", on Psalm 105, is the body of
  Christ, the Church. The study's sentence will be read of each person's body.
- **STU-205 and STU-206.** The blessing asks for God's peace and *his* good will;
  one section drops "his". And the Communion Antiphon does say whose glory it is;
  the words it leaves out say what kind.
- **STU-201.** The note on Luke 2:2 says that two texts state "only" that the
  enrolment took place under Quirinius. Both also call it the first.
- **HOM-003.** The homily tells people to confess grave sin before Communion, and
  its note gives no place where that teaching can be found.
- **HOM-001, HOM-002, HOM-004 to HOM-006.** One paragraph lists three facts about
  the Mass without saying what they have to do with the argument; one sentence
  follows the Prayer after Communion clause by clause; two citations are loose;
  one sentence has 42 words.
- **WEB-001.** Two works cited in the evidence for dates are missing from the
  list of chronology sources.
- **SYN-101 and SYN-102.** The concise study presents a link between the angels'
  peace and Isaiah's Prince of Peace as its own; Benedict XVI makes it. Jerome's
  two explanations of the shoulder have no reference.
- **RES-502 to RES-504 and STU-208.** The research understates what Gregory of
  Nyssa and Bellarmine say, does not name the Matins responsory behind the end of
  Preface II, and gives one range of Aquinas too short.
- **STU-203, STU-204, STU-207, STU-209 and SYN-103 to SYN-105.** Repetition, one
  crowded passage, and points of wording.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The concise study's date page takes one more printed page than the print contract gives it. | the production record's layout proof, and the print check below | The page is generated, and no print edition was asked for. |
| The shared record of the Nativity formulary does not yet collate the Mass during the Night. The leaf's `propers/verified.md` does. | the registry row | The shared record was closed while the four Nativity runs were open. |

## After acceptance

**What differs from the reviewed files.** No text of the study, the concise study
or the homily does. In the research, six bindings and their disposition rows
changed. Five have new fingerprints, because `main` had since corrected the
descriptions of Eusebius's *Commentary on Isaiah* or held its own record of the
same file of Leo's sermons and of the Latin Titus. The sixth, Ambrose's *On
Abraham* I.77 in English, now names the corrected translation with which `main`
replaced a faulty machine translation on 24 December. The guide read that passage
and rests nothing on it. Where the Night and `main` had both registered a source,
`main`'s record was kept.

**The web page.** The web review read the converted expansive study, SHA-256
`3b498efc76608b204e2b5f73382ee24da898c5a6e3472c8d21a98486bd1d1c34`. The pages of
the concise study and the homily had no web review.

**Print.** For the landing, `tools/native-print-compile` typeset all three
editions on 30 December with no failure: the study in 30 pages, the concise
study in 13 and the homily in 4, all on letter paper. The study has one line
2.5 pt too wide. Nobody looked at these pages, so this is not a print-layout
approval.

The deployment gates and the push belong to the landing. They were still to do
when this was written, and are not recorded here.
