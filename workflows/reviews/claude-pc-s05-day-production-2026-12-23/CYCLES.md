# Every cycle the Claude production of the Mass during the Day entered

Run `733b18d881ec677a`, `proper-study` v26, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-day`,
date 2026-12-25, audience "adult parish assembly". It was seeded at
`58af5fc897` on 2026-12-30T15:15Z and accepted at 2026-12-31T09:02Z.

Terminal disposition **ACCEPTED**, with no escalations: 53 packets,
53 submitted results and no recorded intervention. This file is the account of
why the run went round, which the run directory does not state. The engine's own
record is archived in the leaf under
`evaluations/proper-study-results/733b18d881ec677a/`, written by
`tools/proper-study-run-archive`. The path of one scratch folder is masked in it;
its receipt lists the places where a file differs from the engine's own.

The guide serves the Mass during the Day of Christmas in the *Roman Missal*,
third edition, for the dioceses of the United States: Isaiah 52:7-10, Psalm 98,
Hebrews 1:1-6 and John 1:1-18 or its short form. It publishes three texts. The
word counts are the production record's own:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study | about 9,370 | the exposition, from the opening through the comparison, without the map and notices |
| Concise study | about 1,430 and 4,570 | the themes, and the commentary with its table |
| Homily | 1,397 | the spoken text |

The homily is estimated there at eleven to twelve minutes. It was not spoken
aloud or timed.

The leaf already held research that this provider had saved on 24 December
(`6b54df5525`). The run tested it and rebuilt it on sources that were read. Every
other provider's leaf for this identity was closed to every worker.

## Commits

| Commit | What |
| --- | --- |
| `80f214e95b` | The source registrations, with their Scripture links. |
| `1b63f07b36`, `9b64dc2d39` | One copy of a source and one link that would have stood twice on `main` are removed. |
| `47132af23f` | Four reviews of whole works renewed for the new links to Psalm 2:7. |
| `c743086b8c` | The generated source lists. |
| `8c85fbddfc` | The reviewed text of the study, the concise study and the homily, with their research and the web record. |
| `ed55db469a` | The installation: three release records, the two catalogue pages, the web reviews' record and the web inspection. |

In the run's own checkout these were the 30 commits from `4ca1ad220c` to
`a6a994075f`.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 5 each | 0 |
| research-review | 5 | 4 |
| author-study, study-preflight | 2 each | 0 |
| study-review | 2 | 1 |
| derive-synthesis, synthesis-preflight | 3 each | 0 |
| synthesis-review | 3 | 2 |
| derive-homily, homily-preflight | 2 each | 0 |
| homily-review | 2 | 1 |
| generate-web, web-review, install-publication | 2 each | 0 |
| publication-gates | 2 | 1 |
| every other stage | one | 0 |

Nine rounds failed: eight on defects that independent reviewers found, in 16
blocking findings, and one on a date that was entered too late.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the word *fines* of the Communion antiphon was credited to Isaiah, though the leaf held it in an older Latin text of the psalm. **RES-002:** Bernard was said to join the Alleluia verse to a psalm that he does not name. **RES-004:** the record said that every source read was bound; several sections of Augustine and other held passages were not accounted for. |
| 2 | research-review 1 | research | **RES-201:** what the record said of six liturgical commentators, in one row for all, was false of three of them. |
| 3 | research-review 2 | research | **RES-BEDE-TODAY** and **RES-DURANDUS-TODAY:** on "this day have I begotten thee" Bede was reported from his later work alone, and Durandus's explanation of this very Epistle was left out. **RES-TEXT-TABLE:** two statements about the wording of the versions were wrong. |
| 4 | research-review 3 | research | **RES-SCHUSTER-MIDNIGHT-INTROIT:** a sentence of Schuster on the Gradual was given as his explanation of the Introit. Research 4 repaired it, and research-review 4 passed. |
| 5 | study-review 0 | study | **STU-001:** Augustine's reason why Christ is called an angel was exchanged for another. **STU-002:** Bellarmine's "habitual faith" was made a faith "out of habit". **STU-003:** the study said that a first child is so called because others follow, which the homily it cites denies. Author-study 1 repaired them, and study-review 1 passed. |
| 6 | synthesis-review 0 | synthesis | **SYN-001:** prayers whose English is protected were given in an English of the study's own. **SYN-002:** a verse was put into Chrysostom's proof that he does not quote there. **SYN-003:** in shortening, the words on faith were lost from a sentence about Communion. |
| 7 | synthesis-review 1 | synthesis | **SYN-010:** Luke's words were set against Isaiah's, though Luke is quoting Isaiah. Derive-synthesis 2 repaired it, and synthesis-review 2 passed. |
| 8 | homily-review 0 | homily | **HOM-001:** a sentence denied God's adoption to people who quarrel. Derive-homily 1 repaired it, and homily-review 1 passed. |
| 9 | publication-gates 0 | web page | **STALE-WEB-REVIEW:** the date of the web declaration was added when the guide was installed, and the web review seals that date. The page was made again and is the same byte for byte; a second independent review passed it. |

## Host events

The engine holds no note, so this paragraph is the coordinator's account. The
session ended without warning on 30 December before this run was seeded; nothing
of the run was lost. Before the artifact and publication gates, unfinished
sibling guides were moved aside for the length of the checks and put back.

## Findings that did not gate

Fifteen advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`. The reviews do not rank them; the order
below is this account's.

- **STU-008.** Chrysostom calls it harder for God to become man than for man to
  be called God's son "as far as human reasoning goes". The study leaves those
  words out.
- **STU-009.** The study credits Rupert of Deutz with one link between the texts
  of this Mass. He makes more of them, on the Mass as he had it.
- **SYN-014.** The concise study gives Leo a conclusion that is its own: that a
  congregation singing the psalm's response sings about itself.
- **STU-007.** Cassiodorus is said to call the psalm's promise Isaiah's; a reader
  may think that he quotes the first reading, and he quotes Luke 3:6.
- **HOM-008.** One paragraph of the homily promises that the first reading helps
  someone who looks back on a life gone wrong, and does not say how.
- **STU-006 and STU-010.** John the Baptist is said to interrupt the prologue's
  descent twice, though the second time stands after it. A warning to preachers
  denies what nobody has said.
- **SYN-013.** The concise study mentions the older Mass on which Rupert writes,
  which its form leaves to the full study.
- **WEB-01.** In the quotation from Athanasius, *Against the Arians* II.59, the
  inner quotation opens with a closing mark.
- **WEB-03 and WEB-04.** The References say that the introductions of the New
  American Bible, Revised Edition, are described only, while the date evidence
  quotes two of them. They name no edition for Haydock's notes.
- **RES-schuster-alleluia-setting**, **RES-to-day-list-chrysostom-theodoret** and
  **RES-registration-headers-incomplete.** A sentence of the research leaves out
  the setting that Schuster gives the Alleluia, one of its lists lacks three
  entries, and the headers of its two source lists stop one stage early.
- **HOM-007.** Settled in the landing, see below.

## After acceptance

**What differs from the reviewed files.** No text of the study, the concise study
or the homily does. Eight of the 502 bindings, and the disposition rows that
repeat them, differ. Seven have a new fingerprint, and three of these also a new
address, because `main` already held the same texts of Cassiodorus or describes a
page image or a passage of Bede and Leo in other words. One, the Latin volume of
Leo's sermons, now names *Sermon* 26.5 among its places, which HOM-007 asked for.
The disposition row for Methodius, *Symposium* VIII.9, points to the copy that
`main` holds.

**The shared Christmas registers.** This guide, the Mass during the Night and the
Mass at Dawn each brought their own rows to the two registers of the feast's
texts. The landing joins them.

**The web page.** The two web reviews read the converted expansive study, SHA-256
`635e5490a76f78614f0fafc0a844e98868e8bc17533bf8ce356155087de0499e`. The pages of
the concise study and the homily had no web review; the converter's checks are
all that covers them.

**Print.** For the landing, `tools/native-print-compile` typeset all three
editions on 31 December without a failure: the study in 30 pages, the concise
study in 13 and the homily in 4, all on letter paper. The print contract allows
the concise study 12. One table cell of the study is 2.5 points too wide. The
worker who validated the sources had looked at every page of an earlier proof of
the same lengths. Nobody looked at these, so this is not a print-layout approval.

The deployment gates and the push belong to the landing. They were still to do
when this was written, and are not recorded here.
