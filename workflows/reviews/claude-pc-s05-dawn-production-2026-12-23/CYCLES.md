# Every cycle the Claude postconciliar Mass at Dawn production entered

Run `7fee0ad035669186`, `proper-study` v24, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn`,
date 2026-12-25, audience "adult parish assembly". It was seeded at
`3cd1ad8752` on 2026-12-24T05:23Z and accepted at 2026-12-30T21:01Z.

Terminal disposition **ACCEPTED**, with no escalations: 50 packets,
50 submitted results and 26 recorded interventions. This file is the account of
why the run went round, which the run directory does not state. The engine's own
record is archived in the leaf under
`evaluations/proper-study-results/7fee0ad035669186/`, written by
`tools/proper-study-run-archive`. No path had to be redacted.

The guide serves the Mass at Dawn of the Nativity of the Lord, under the 2011
Missal and the United States calendar (*Ordo lectionum Missae* no. 15), in every
year of the cycle: Isaiah 62:11-12, Psalm 97 (96):1, 6, 11-12, Titus 3:4-7 and
Luke 2:15-20. It publishes three texts. The word counts are the production
record's own:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study | about 10,000 | the exposition, without the Scripture texts and appendices |
| Concise study | about 1,500 and 3,900 | the themes, and the commentary |
| Homily | 1,442 | the spoken text |

The homily is estimated there at eleven to twelve minutes. It was not spoken
aloud or timed.

This was the first run for this identity. The author stages could read Claude's
own research for the Vigil and for the 1962 Nativity as leads, to be checked at
the source. Reviewers could not. They were given no author's account and no list of expected faults. GPT's
and Gemini's leaves for this identity were closed to every worker.

## Commits

| Commit | What |
| --- | --- |
| `d98284ba5c` | The source registrations: passages, page images, the Nova Vulgata and Hebrew books read for this Mass, a work record for Augustine's *Sermon* 193, and their Scripture links. |
| `2ca90e09a0` | The reviewed text of the study, the concise study and the homily, with their research and the registry rows. |
| `8e7cb084cf` | The web receipt and the web review's record. |
| `7077393c0b` | The installation: three release records, the two catalogue pages and the web inspection. |

In the run's own checkout these were `914c3d4375`; `4e5c4a309a`, `02cfff26ce`,
`d202a6ad1b`, `588a245b78`, `d3b2bd7621`, `a483dbc2eb` and `98c082fc6e`;
`4eb7414724`; and `c20dd831a5`.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 2 each | 0 |
| research-review | 2 | 1 |
| author-study, study-preflight | 3 each | 0 |
| study-review | 3 | 1 |
| derive-synthesis, synthesis-preflight | 3 each | 0 |
| synthesis-review | 3 | 1 |
| derive-homily, homily-preflight | 4 each | 0 |
| homily-review | 4 | 2 |
| build-artifacts, artifact-gates, generate-web | 2 each | 0 |
| web-review | 2 | 1 |
| every other stage | one | 0 |

Six rounds failed, all on defects that independent reviewers found. No gate
failed. The reviews made 21 blocking findings.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | Nine findings. **RES-01, RES-02:** witnesses named as read, and the General Instruction and Code of Canon Law that decide the permitted choices, were not bound. **RES-03, RES-05:** Cyril was made to say that the reward is no wage, and Bellarmine's sentence that the light is a reward of the just was left out. **RES-04:** the third reading was decided by Chrysostom on verses that this Mass does not read. **RES-06:** the record did not say that Jerome, Cyril, Theodoret, Eusebius and Augustine see Zechariah 9:9 fulfilled at the entry into Jerusalem. **RES-07:** the second reading leaned on one Greek form of Luke 2:17 and did not report the other. **RES-08:** seven liturgical commentators were described in one sentence that was not true of each. **RES-09:** Photius was used without a note of his standing. Research 1 and source-registration 1 repaired all nine, and research-review 1 passed. |
| 2 | study-review 0 | study | **STU-001, STU-002:** the study kept making itself the subject, and kept restating a quotation as a maxim. **STU-003:** Cyril of Jerusalem was made to say the reverse of what he says about the name Jesus. **STU-004:** the study's own link to baptism was credited to Aquinas. **STU-005:** a reader could not tell whose English a quotation was. Author-study 1 repaired them, and study-review 1 passed. |
| 3 | synthesis-review 0 | synthesis | **SYN-001:** Theodoret's words on verse 11 of the psalm were given for another verse. **SYN-002:** Aquinas's meaning for the hour was given as its origin. **SYN-003:** two claims were not in the expansive study. **SYN-004:** the second question was raised and only half answered. Derive-synthesis 1 repaired them, and synthesis-review 1 passed. |
| 4 | homily-review 0 | homily | **HOM-001:** in four places the speech credited an author or a text with the editor's own inference. Derive-homily 1 repaired it. |
| 5 | homily-review 1 | homily | **HOM-009:** the speech was about a light, and never said that the light is Christ or spoke his name. Derive-homily 2 repaired it, and homily-review 2 passed. |
| 6 | web-review 0 | study | **WEB-001:** the page said that the liturgical year ends on 21 November 2027. It ends on Saturday 27 November; the 21st is its last Sunday. Author-study 2 corrected the sentence. The study, the concise study and the homily were then reviewed again, and web-review 1 passed. The concise study and the homily did not change. |

An earlier study reviewer had reported the same date as an advisory (STU-013).
It was not acted on until the web review required it.

## Host interventions and events

The 26 notes are in the archive. None of them tells a worker what to conclude
about a text. These bear on how far the record can be relied on:

- **The bishops' readings page.** The site refuses automated requests. The
  context stage had read an Internet Archive copy of the page for 25 December
  2025. That copy was withdrawn before research began (note 0002), with
  everything that rested on it. The psalm and the Alleluia rest on the *Ordo*
  alone.
- **Nine absent page images.** Files that Git ignores were copied from another
  checkout of this repository, after each was checked against its recorded hash
  (note 0003).
- **The length of the concise study.** The first proof ran to 13 pages because
  the generated date table ran over its page by three lines. The space between
  that table's rows was tightened in the leaf's own settings (notes 0013 to
  0015). It affects print only.
- **The production record.** It was closed to homily-review 2, because it tells
  the earlier findings. A separate fresh reader checked it for facts, and six
  statements were corrected.

**Pause and resumption.** The run was paused on 24 December before
`generate-web`, at a committed checkpoint, and resumed on 30 December with one
fresh agent for each stage. The session that resumed it ended without warning
during web-review 1. That unfinished review was set aside, and a new reviewer
did the whole stage. The engine holds no note after the pause, so this paragraph
and the next are the coordinator's account.

Before the terminal gate, unfinished sibling guides were moved aside for the
length of the checks and put back. The first run of the public-alpha check
failed: the Spanish catalogue did not list the new English guide as planned. The
line was added and the check passed. The other three publication checks passed
the first time.

## Findings that did not gate

Nineteen advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`. The reviews do not rank them; the order
below is this account's.

- **HOM-301.** The homily asks each listener to go to one person first. It does
  not say that this is not asked of someone whose "one person" is violent or
  unsafe (`sections/homily/10-homily.tex` lines 100-102).
- **WEB-001 and SYN-205.** The study cites Ambrose, *On the Gospel of Luke*
  II.54, for words that stand in II.53 (`sections/30-word-seen-and-told.tex`
  line 71). The concise study has the right number.
- **WEB-003 and SYN-203.** Both studies say that Aquinas thinks first of Cyrus.
  On the verse this Mass reads he writes "God or Cyrus".
- **STU-OFFERINGS-PERSON-001.** Two short phrases about the Prayer over the
  Offerings can be heard as if God shone in a man who is someone else
  (`sections/20-light-for-the-just.tex` line 76 and
  `sections/40-saviour-to-zion.tex` line 122).
- **WEB-002.** The title of Preface III is given in part, beside the full titles
  of the other two.
- **SYN-201 and SYN-202.** Bede's "private person" is one with nobody in his
  charge, and not one who lives alone. That the shepherds went back to their
  work is an inference, and not Luke's report.
- **RES-13 to RES-16.** Four statements in the research are inexact: which of
  Bede's works says that Mary told no one; what the library search listed; "Cf."
  missing from two rows of the date table; and which quotations were left
  unbound.
- **STU-YEAR-B-RECORD-001.** The manifest still ends Year B on 21 November 2027.
- **HOM-302 to HOM-304, SYN-204 and SYN-206.** Points of style, and the length
  of the concise study's text.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The generated date table omits "Cf." where a citation has two parts. | RES-15 | A fault of the shared generator, which is sealed into every open run. |
| The printed United States Lectionary was not inspected, so the guide does not say how the proclaimed English differs from its study text. | `research/context.md` | No claim depends on it. |
| The shared record of the Nativity formulary does not yet collate the Mass at Dawn. The leaf's `propers/verified.md` does. | the registry row | The shared record was closed while the four Nativity runs were open. |

## After acceptance

**What differs from the reviewed files.** No text of the study, the concise study
or the homily does. In the research, six bindings and their disposition rows have
new fingerprints, because `main` had since corrected the descriptions of
Eusebius's *Commentary on Isaiah* and Origen's *Homilies on Numbers* and had its
own record of one page of Bede. The passages themselves are unchanged. The
landing corrected the guide's two rows in the edition's registry, which still named the
bishops' readings page as a witness for the psalm and the Alleluia. In the
library, one page image of Bede's homilies had been registered twice; `main`'s
record of it was kept. Three verified passages, two of Alphonsus and one of
Schuster, are recorded as waiting for a corrected edition or work record before
they can be linked to Scripture. Four page images that Git ignores are listed for
delivery from an offline pack.

**The web page.** The web review read the converted expansive study, SHA-256
`ef55a0060d2b233c4d88344d57de3b37d5fdaaf5263722411ea68f5b7ec514bd`. The pages of
the concise study and the homily had no web review, and the built site was not
seen.

**Print.** For the landing, `tools/native-print-compile` typeset all three
editions on 30 December with no failure: the study in 28 pages, the concise
study in 12 and the homily in 4, all on letter paper. The study has one line
2.5 pt too wide. Nobody looked at these pages, so this is not a print-layout
approval.

The deployment gates and the push belong to the landing. They were still to do
when this was written, and are not recorded here.
