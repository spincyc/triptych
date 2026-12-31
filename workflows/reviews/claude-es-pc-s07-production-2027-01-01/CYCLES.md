# Every cycle the Claude production of the Spanish Mary, Mother of God, entered

Run `71cd26158a656fc3`, `proper-study` v26, provider `claude`, identity
`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s07-mary-holy-mother-of-god-abc`,
date 2027-01-01, language es-US. It was seeded at `aebb0bf733` on
30 December 2026 and accepted at
`9409ab4f50` on 31 December 2026.

Terminal disposition **ACCEPTED**, with no escalations: 74 packets,
74 submitted results and no recorded intervention. This file is the account of
why the run went round, which the run directory does not state. The engine's own
record is archived in the leaf under
`evaluations/proper-study-results/71cd26158a656fc3/`, written by
`tools/proper-study-run-archive`. The paths of scratch folders are masked in it;
its receipt lists the places where a file differs from the engine's own.

The guide serves the solemnity of 1 January in the *Misal Romano, tercera
edición*, for Spanish-speaking parishes in the United States. It is written in
Spanish from its own sources and does not translate Claude's English guide to the
same Mass. It publishes three texts. The word counts are the production record's
own:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study | about 9,530 | the text without its quotations and without the section of appointed texts |
| Concise study | about 5,170 | the whole text with its quotations |
| Homily | 1,435 | the spoken text |

The homily is estimated there at a little over ten minutes. It was not spoken aloud
or timed.

Every other provider's leaf for this identity, and the prose of Claude's English
guide, were closed to every worker.

## Commits

| Commit | What |
| --- | --- |
| `f211507856`, `f1a99c8115`, `d6d422be32` | The source registrations, with their Scripture links. |
| `91ef075454` | The reviewed text of the study, the concise study and the homily, with their research, the shared record of the Missal's prayers and the registry pages. |
| `2b7bf3ead9` | The installation: three release records, the Spanish catalogue page, the reviews' record and the web inspection. |

In the run's own checkout these were the 45 commits from `4603139491` to
`9409ab4f50`.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 3 each | 0 |
| research-review | 3 | 2 |
| author-study, study-preflight | 6 each | 0 |
| study-review | 6 | 2 |
| derive-synthesis, synthesis-preflight | 6 each | 0 |
| synthesis-review | 6 | 3 |
| derive-homily, homily-preflight | 4 each | 0 |
| homily-review | 4 | 1 |
| build-artifacts | 3 | 0 |
| artifact-gates | 3 | 1 |
| generate-web | 2 | 0 |
| web-review | 2 | 1 |
| every other stage | one | 0 |

Ten rounds failed: nine on defects that independent reviewers found, in
19 blocking findings, and one because the accepted study had been changed on
purpose so that it could be printed.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** on what God gives with his Name, the record rested on Benedict XVI alone, although Bede and Bernard, whom it had already bound and read, answer the question. **RES-002:** the paragraph that carries the doctrine of the feast concluded that Mary is the mother of the one Person from a word said only of the flesh he took. Research 1 repaired both. |
| 2 | research-review 1 | research | **RES-I1-BEDE-NAME:** eight places made Bede teach that the child is named Jesus so that we may be saved by sharing his Name; his sentence says something else. Research 2 repaired it, and research-review 2 passed. |
| 3 | study-review 0 | study | **STU-LOCI:** many quotations gave no work or place. **STU-ROLL-CALL:** each interpretation closed by handing a sentence to every text not yet used. **STU-PROCESS:** the study talked about its own reading. **STU-PROCLAIMED-FACE:** it never said that the Spanish heard at Mass does not name God's face in two of the three places on which it builds. |
| 4 | study-review 1 | study | **STU-LANE-COVERAGE-SILENT-ELEMENTS:** none of the three interpretations took in the whole Mass. Author-study 2 repaired it, and study-review 2 passed. |
| 5 | synthesis-review 0 | study and concise study | **SYN-001:** a change of verb was credited to the antiphon although an old edition of the poem has it. **SYN-002:** what Bede says of the Church's pastors was said of every reader. **SYN-003 and SYN-004:** the concise study, and the full study before it, followed the Missal's Spanish too closely. **SYN-005:** the section on Communion was a string of names. The fourth sent the run back to the full study, which passed again at study-review 3. |
| 6 | synthesis-review 1 | concise study | **SYN-01:** one formula tied nearly every prayer to its paragraph. Derive-synthesis 2 repaired it, and synthesis-review 2 passed. |
| 7 | homily-review 0 | homily | **HOM-DOC-001:** the assembly could hear that Mary found it hard to believe in God's blessing. **HOM-PAS-001:** the Lord's death and resurrection were never mentioned. **HOM-SRC-001:** the note claimed as the homily's own what authors it cites had said. Derive-homily 1 repaired them, and homily-review 1 passed. |
| 8 | artifact-gates 0 | study | The first page build found that the full study did not typeset: one letter of a Hebrew name has no sign in the shared print format. It also reported that the study still called the solemn blessing a prayer to God. Both were mended in the accepted text, and the gate then rightly refused the review of the earlier text. Study-review 4 passed the mended one. |
| 9 | synthesis-review 3 | concise study | **SYN-I3-01:** a comparison that Lapide gives to Mary was given to Lapide. Derive-synthesis 4 repaired it, and synthesis-review 4 passed. |
| 10 | web-review 0 | study | **WEB-001:** in Hebrews 1:2 the translator's own added words were not marked as his. Author-study 5 repaired the one passage, and study-review 5, synthesis-review 5 and homily-review 3 passed. |

## Host events

The engine holds no note, so this paragraph is the coordinator's account. The
artifact and publication gates ran with unfinished sibling guides moved aside for
the length of the checks and put back. No round failed because of the machine.

## Findings that did not gate

Twelve advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`, and one finding is accepted there. The
reviews do not rank them; the order below is this account's.

- **HOM-301.** The homily explains the name Jesus as "God saves" and never says
  from what. The word sin does not occur in it.
- **HOM-302.** One sentence implies that believing cost Mary nothing. The Catechism
  says only that her faith did not waver.
- **STU-502.** The comparison lets Cyril say that the name above every name is
  Jesus. Bernard says so; Cyril does not in that place.
- **RES-AUG-GAL-RECIPERE.** Augustine insists that Paul wrote of receiving back
  what was lost in Adam; the research records the plain word.
- **RES-CYR-IS9-SHOULDER and RES-ORIGEN-CENSURE.** The research gives Cyril a sense
  that he reports of others, and does not note the censures of Origen and Didymus.
  No text of the guide rests on either.
- **STU-501.** The rule on brackets and italics does not say what italics without
  brackets mean in Torres Amat's verses; each note explains it.
- **HOM-303.** The homily's note rests one sentence on Catechism 149, whose page is
  not in the source library. The sentence is right.
- **SYN-501 to SYN-503.** Three stiff sentences, and a paragraph on the Communion
  antiphon that repeats two things.
- **WEB-002.** The converter sets one quotation of Bede after the list of the four
  senses, not inside it.
- **HOM-304, accepted.** The homily's note is about as long as the homily. Cutting
  it would reopen attributions that are settled.

The rows of the table of dates and places are in English, as the page says. They
come from the shared generator.

## After acceptance

**What differs from the reviewed files.** No text of the study, the concise study
or the homily does. Five of the 234 bindings, and the disposition rows that repeat
them, have a new fingerprint: `main` already held the same passages of Ambrose, *De
fide*, of Cassiodorus on Psalm 66, and of Bede, *Homiliae* I.6, and describes them
or their editions in other words.

**The web page.** The web review read the converted expansive study, SHA-256
`b17c114d61b229959b0b3bd68355204342f8f12a106fe44b17e19bf6ad692ed3`. The pages of
the concise study and the homily had no web review; the converter's checks are
all that covers them.

**Print.** For the landing, `tools/native-print-compile` typeset all three editions
on 31 December without a failure: the study in 36 pages, the concise study in 12
and the homily in 5, all on letter paper. Nobody looked at the pages made for the
landing, so this is not a print-layout approval.

The deployment gates and the push belong to the landing. They were still to do
when this was written, and are not recorded here.
