# Every cycle the Claude postconciliar Holy Family Year B production entered

Run `87e69df1bbc191a8`, `proper-study` v24, provider `claude`, identity
`liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`,
date 2026-12-27, audience "adult parish assembly". It was seeded at
`3e73679d11` on 2026-12-23T22:18Z and accepted at 2026-12-30T16:17Z.

Terminal disposition **ACCEPTED**, with no escalations: 57 packets,
57 submitted results and 42 recorded interventions. This file is the account of
why the run went round, which the run directory does not state. The engine's own
record is archived in the leaf under
`evaluations/proper-study-results/87e69df1bbc191a8/`, written by
`tools/proper-study-run-archive` with checkout and worker scratch paths redacted.

The guide serves the Mass of Sunday 27 December 2026, under the 2011 Missal and
the United States calendar (*Ordo lectionum Missae* no. 17). It covers both sets
of readings: Sirach 3:2-6, 12-14, Psalm 128 and Colossians 3:12-21 or 3:12-17;
and, for Year B, Genesis 15:1-6; 21:1-3, Psalm 105 and Hebrews 11:8, 11-12,
17-19. The Gospel is Luke 2:22-40, or 2:22, 39-40. It publishes three texts:

| Text | Words | What was counted |
| --- | ---: | --- |
| Expansive study, *Two Birds and a Firstborn* | about 10,000 | the settings, the three interpretations and the comparison |
| | about 4,400 | the opening and the appointed texts, with the Scripture they quote |
| | about 2,500 | the two appendices and the References |
| Concise study | about 6,400 | page 1, the themes, and the commentary with its table |
| | about 930 | the scope note and References |
| Homily, *The Children Promised to Abraham* | 1,498 | the spoken text |

The words were counted for this account by script on the landed TeX files, with
comments and markup removed. The generated date table is left out, and so is
the homily's note. The production record gives 9,980, 6,357, 934 and 1,498 for
the first, fourth, fifth and last rows by its own counts. The homily is
estimated there at 11.5 to 12.5 minutes. It was not spoken aloud or timed.

An unfinished run under version 22 (`d970b2ffa223b599`) and one under version 23
(`58f4a59d93749888`) had left research in this leaf. The author stages used it
as evidence to be checked. No acceptance was inherited. Reviewers were not given
the handoff notes or the earlier run's findings. GPT's and Gemini's leaves for
this identity were closed to every worker.

No site build, test suite or repository-wide check was to run before the homily
was accepted. The whole-library source validation at registration was the
exception. The concise study was compiled in scratch to count its pages.

## Commits

| Commit | What |
| --- | --- |
| `bf00641f19` | The source registrations: Basil's *Letter* 260 in English, ten pages of the Catechism, *Mulieris dignitatem*, *Arcanum*, *Casti connubii*, *Familiaris consortio*, *Amoris laetitia*, and five passages of the *Summa*. It also changes the shared formulary record and one registry row. It was on `main` before the rest. |
| `79068c9238` | The reviewed text of the study, the concise study and the homily, with their research. |
| `3e4572a9f1` | The web receipt and the web review's record. |
| `c9ba4fbe1b` | The installation: three release records, the two catalogue pages and the web inspection. |

In the run's own checkout these were `4a435d1c8b`, `c53cd75fea`, `bbd147a8ec`
and `a54170bd7b`.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 7 each | 0 |
| research-review | 7 | 4 |
| author-study, study-preflight | 3 each | 0 |
| study-review | 3 | 2 |
| derive-synthesis, synthesis-preflight | 2 each | 0 |
| synthesis-review | 2 | 1 |
| derive-homily, homily-preflight | 2 each | 0 |
| homily-review | 2 | 1 |
| every other stage | one | 0 |

Eight rounds failed, all on defects that cold reviewers found. No gate failed.
The reviews made 21 blocking findings. Six of the eight rounds went back to
research, two of them from the study's review.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the records said that Lapide finds Baruch 3:38 behind Hebrews 1:1; his Latin does not say so. **RES-002:** summary lines credited lists of Fathers with what only one of them says. **RES-003:** two difficulties the readings turn on were never tested: the command to offer Isaac against the promise, and pardon for honouring a father. **RES-004:** nothing said that Colossians 3:18 tells wives to be subject, or that this needs explaining. **RES-005:** the records said that the Fathers agree that the sign of Luke 2:34 is the cross; the *Catena aurea* prints other senses. Research 1 repaired all five. |
| 2 | research-review 1 | research | **RES-010:** Basil was reported as taking the sign simply as the cross. He begins there and ends with Christ himself as the sign opposed. Research 2 corrected the report wherever it was used, and research-review 2 passed. |
| 3 | study-review 0 | research | **STU-004:** the study left Mary's doubt as one open option and never said what the Church holds. This finding sent the run back to research. For the study: **STU-001:** the note on Sirach 3:15 had the Greek on the wrong side. **STU-002:** Simeon's canticle was printed and never explained. **STU-003:** Ambrose, Bede and Cyril were credited with things they do not say. **STU-005:** the prose kept stopping to report on its own evidence. **STU-006:** the third interpretation ended in a roll call of texts. Research 3 recorded the *Catechism* and Aquinas on Mary's faith. The study was not revised until the research passed again. |
| 4 | research-review 3 | research | **RES-021:** Bede's homily for the Purification speaks of Christians who fall and who deny the cross by their deeds; the records had left this out. **RES-022:** the proclaimed text of Luke 2:35 has no word "soul", though Ambrose and Bede argue from it, and the list of differences did not say so. Research 4 repaired both and read every bound author again at the verses the readings turn on. |
| 5 | research-review 4 | research | **RES-027:** the report of *Casti connubii* 74-76 stopped halfway through a sentence. It gave the equal rights Pius XI grants and left out the "certain inequality" he then requires. Research 5 reread every text of Church teaching that the records cite, and research-review 5 passed. Author-study 1 then repaired the study's five findings and its part of STU-004. |
| 6 | study-review 1 | research | **STU-014:** the notes on Colossians 3:20 and Psalm 105:4 misreported the texts they compare, and the research had the same errors. **STU-013**, for the study: each interpretation left out one appointed text. Research 6 corrected the records, and research-review 6 passed. Author-study 2 repaired the study, and study-review 2 passed. |
| 7 | synthesis-review 0 | synthesis | **SYN-001:** the concise study said that Church teaching was on Colossians 3:18; most of it is on Ephesians 5. **SYN-002:** it did not say that Bede's verse, Ecclesiasticus 3:20, is not read at this Mass. **SYN-003:** texts of the Mass were put in only to be mentioned, and broke the argument. Derive-synthesis 1 repaired all three, and synthesis-review 1 passed. |
| 8 | homily-review 0 | homily | **HOM-001:** the homily gave Bede's account of the sword and of what Mary knew, and nowhere said that other Fathers read the verse otherwise. Derive-homily 1 added Ambrose, Cyril and Basil to the note, and homily-review 1 passed. |

Before research 4 the driver noted that three reviews had each found a new
omission of the same two kinds: a bound author's other words on a verse, and a
difference between the proclaimed text and the study translation. It asked that
worker to close the kinds and not only the instances (note 0015).

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage was to run as a fresh Claude Code harness subagent (`claude-opus-5-6`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Git and `advance` were reserved to the driver, and the closed material was named. |
| 0001, 0004, 0007, 0012, 0015, 0018, 0023 | research 0-6 | Host notes. Research 0 was given three findings of the version 22 review as defects to check. |
| 0002, 0005, 0008, 0013, 0016, 0019, 0024 | source-registration 0-6 | Host notes on which bindings and rows had changed. |
| 0003, 0006, 0009, 0014, 0017, 0020, 0025 | research-review 0-6 | Host notes for cold reviewers. |
| 0010, 0021, 0026 | author-study 0-2 | Host notes, standing advisories not to inherit, and defect classes from earlier guides. |
| 0011, 0022, 0027 | study-review 0-2 | Host notes for cold reviewers. |
| 0028-0031, 0033 | derive-synthesis 0-1 | Host notes. The first draft ran to 14 pages against a range of 10 to 12, and its author shortened it to 13 and then 12. 0029 records a repair in the checkout, given below. |
| 0032, 0034 | synthesis-review 0-1 | Host notes, with the length. The revised concise study also measured 12 pages. |
| 0035-0038 | the homily and its reviews, 0-1 | Host notes. No argument or wording was prescribed. |
| 0039 | build-artifacts 0 | Source outputs only. The `reviewed` date was set to 2026-12-24. |
| 0040, 0041 | generate-web 0 | 0040 says that the driver is building the shared browser data. 0041 corrects it: the build never ran, no sibling guide was moved, and no worker was started. |

None of the notes tells a worker what to conclude about a text.

Some reviewers were told of an open point, with no view on it. Each led to a
finding:
- research-review 0: two records differed on Lapide at Baruch 3:38 (RES-001);
- research-review 4: two places that source-registration 4 had reported
  (RES-027 and RES-028);
- research-review 6: an out-of-date pointer (RES-032);
- synthesis-review 0: the date table runs onto a second page (SYN-008);
- homily-review 0: a Latin word in Bede on Luke 2:35 (HOM-002);
- homily-review 1: a homily in PL 94 that the research does not record (HOM-008).

Host events in the run's notes:
- **Usage limit.** Study-review 0 wrote its whole result and was cut off before
  its return message. What it might have disclosed is not known. The driver
  checked the result's form and several findings, and submitted it unaltered.
  Its packet is dated 01:15Z and its result 05:22Z on 24 December.
- **Returned before submission.** Research 1 had left a wording about Basil at
  Luke 2:35 for the reviewer. The driver sent it back to the same worker to
  settle from the witness.
- **Ten errors outside this guide.** The whole-library validation failed on one
  stale binding of the `pc-s07` guide and nine absent files that Git ignores.
  They were repaired in the checkout during derive-synthesis 0 (note 0029).
- **Closed or unopened material seen.** Research 2 mistyped a search that ran
  over the whole checkout; about ten lines were seen, all code.
  Source-registration 0 saw part of another guide's command in a process list.
  Source-registration 5 ran one file-name search over closed leaves, which
  printed only this leaf's names. Author-study 0 saw file names in two
  `evaluations/` directories and one line of another guide's references.
  Research 4 opened helper scripts of two earlier reviewers, and author-study 2
  helper files of the last author. The notes say that none was used, or that
  they held no findings.
- **A live page.** Study-review 1 fetched the bishops' readings page once before
  it saw that an earlier refusal was recorded. It deleted that copy and used
  the archived one.
- **A wrong variable.** It pointed one clean-up command of research-review 5 at
  names that did not exist. Nothing was removed.

**Pause and resumption.** The run was paused on 24 December before
`generate-web`, at a committed checkpoint. It was resumed on 30 December in a
new coordinator session, with its own branch and checkout and one fresh cold
agent for each stage. The engine holds no intervention after the pause, so this
and the next paragraph are the coordinator's account.

Before the terminal gate, unfinished sibling guides that have no
`web-edition.toml` were moved aside for the length of the checks and put back.
Nine page images that Git ignores, registered by other guides, were restored
from an offline pack, because the browser data could not be built without them.
The four publication checks then passed.

The result of install-publication lists three checks as owed because of an
unfinished sibling guide, and says that the web inspection does not describe the
reviewer's method. The production record and `web-edition.toml`, as committed,
say that the checks passed with those guides set aside, and describe the method.
The committed files are the ones to follow.

## Sources the run settled

- **Basil, *Letter* 260, sections 6-9,** registered in Jackson's English and
  read beside the Greek and Houghton's English of the scholia.
- **Mary's faith at the cross:** *Catechism* 149, and Aquinas, *Summa
  theologiae* III, q. 27, a. 4, ad 2, who answers Basil's letter by name.
- **Church teaching on husbands and wives,** from Leo XIII to Francis, each
  reported with its conditions. The study does not reconcile the older teaching
  with the later.
- **Bede on Luke 2:35,** seen on both printed pages: PL 92, col. 346, has
  *devitaturum*; PL 94, col. 340, has *devicturum*. The homily's note gives both.
- **Bindings.** The reviewed research has 210, with 240 disposition rows: 138
  admitted, 22 deferred, 6 rejected, 68 not commentary and 6 leads.

## Findings that did not gate

Twenty advisories stand, recorded in the leaf's
`evaluations/blocking-findings-v1.toml`: RES-032 to RES-034, STU-018 to STU-022,
SYN-009 to SYN-014, HOM-006 to HOM-009, WEB-001 and WEB-002. The reviews do not
rank them; the order below is this account's.

- **STU-019.** The study has Bede say that "the most unhappy fall" is that of
  one who has seen the light. His Latin has no superlative and ranks no falls
  (`sections/40-sign-and-sword.tex` line 22).
- **WEB-002.** The study says that people who gave the Lord only the look of a
  body could not have sung that God was seen on earth. Being seen is what they
  would grant; only Preface III answers them (the same file, lines 49-52). The
  concise study was corrected (SYN-005).
- **STU-018.** Ambrose and Bede are given as the reason for comparing Abraham's
  offering with the Presentation. They support only that the child is the
  promised heir (`sections/30-heir-of-the-promise.tex` lines 97-100).
- **SYN-009.** The concise study has Simeon waiting in the Temple and calls him
  old. Luke says that he came there by the Spirit, and gives no age for him
  (`sections/concise/04-themes.tex` lines 15 and 71).
- **STU-021, STU-022 and STU-020.** The decree of 1981 says "fully complete",
  not "more complete" (`sections/10-texts-in-setting.tex` line 11). That Aquinas
  "had Basil's letter before him" is more than the place shows
  (`sections/40-sign-and-sword.tex` line 90). The Latin of Luke 2:22 may mean
  "his" or "her" (`sections/05-appointed-texts.tex` line 324).
- **SYN-010.** Both studies count six chapters between Genesis 15:6 and 21:1.
  There are five and the rest of chapter 15.
- **WEB-001.** The References say that the New American Bible introductions are
  "described only"; the page quotes the one to the Psalms
  (`sections/90-apparatus.tex` line 140, and the rights paragraph).
- **HOM-006 and HOM-007.** The speech does not say what likeness the Fathers saw
  in Isaac's return, or who the virgin and the married woman are
  (`sections/homily/10-homily.tex` lines 79 and 57).
- **SYN-011 and SYN-012.** Two sentences of the concise study have unclear
  references, and one remark of Chrysostom is told twice. Themes and commentary
  have about 5,700 words, against a guide figure of 3,200 to 4,500.
- **HOM-009.** The note cites two long homilies of Chrysostom without sections.
- **HOM-008 and RES-032 to RES-034.** The research does not record the two
  printed forms of Bede's sentence, has a short pointer and stale statements of
  who read what, and does not note that the United States response of Psalm 105
  is shorter than the *Ordo*'s. The study does note it.
- **SYN-013 and SYN-014.** The generated date table; see the next section.

Derive-synthesis 1 also reported two small faults left in the expansive study.
Chrysostom does not say "outright" that many who fear God are childless; he
grants an objection (`sections/20-under-the-law-in-the-house.tex` line 199). And
Ambrose's list of witnesses is given as if whole
(`sections/30-heir-of-the-promise.tex` line 117).

**RES-009 is accepted, not open.** Bede on Luke 2:22-40 and his homily I.15,
and Aquinas on Hebrews 11, rest on transcriptions, uncorrected OCR and a
restricted page. The reviewer checked fresh copies against their registered
hashes and asked for no change. Their rows stay deferred.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The generated date table has twenty rows and runs onto a third page. The themes then start on page 4 and the commentary on page 6; the profile fixes pages 3 and 5. The whole is still 12 pages. | SYN-008, SYN-013 | Shared projection or profile. To be settled before native print. |
| The table answers Genesis 15:1-6 only with "A.D. 1598", the date of a printed Vulgate. It does not explain the Vulgate numbering of Ecclesiasticus. | RES-014, SYN-008, SYN-014 | Shared chronology records and generator. |
| `src/sources/calendars/postconciliar/propers.yaml`, mass `holy-family`: it keeps the *Ordo*'s Psalm 104:5-6 where the United States text has verses 6-7, has no shorter Colossians, and says that neither antiphon was read. | `research/context.md`; the record | Shared calendar record. The guide states the right text from its own witnesses. |
| The printed United States Lectionary was not inspected. The early sources of the prayers and antiphons were not traced. | `research/context.md` | Not needed for any claim the guide makes. |
| The Vatican's address for the English *Casti connubii* serves two byte states by turns, with the same text. | source-registration 5 | The record names an archived capture of the registered state. |
| Two generated lists, `docs/catena-collection.md` and `docs/septuagint-index.md`, were out of date in the run's checkout. | source-registration 4 | Repository-wide lists. Their state on `main` was not checked for this account. |

## After acceptance

**What differs from the reviewed files.** `main` had a later reading of Cornelius
a Lapide on Sirach 3:16 in the Vivès edition (`4d5d59c73b`, 28 December). The
landing kept it: binding 211, its disposition row, one row of
`research/scope.md` and the matching passage of `propers/verified.md`. So the
landed research has 211 bindings and 241 rows, and those four files are not byte
for byte what research-review 6 sealed. No text of the study, the concise study
or the homily differs from what was reviewed.

**The web page.** The web review read the converted expansive study, SHA-256
`e29c5ed6c55233ae42844322979dfb0eacc2f5e97095db1863d9a9e20aa65a40`. The pages of
the concise study and the homily were not inspected, and the built site was not
seen.

**Print.** During the run only the concise study was measured, at 12 pages in
scratch. For the landing, `tools/native-print-compile` typeset all three
editions on 30 December with no failure: the study in 32 pages, the concise
study in 12 and the homily in 5, all on letter paper. The study has one line
2.5 pt too wide, at *Communicantes* in its table of texts, and its last page
holds only the rights note. The study and the concise study were looked at only
as small images of whole pages, and the homily's pages were not looked at. This
is not a print-layout approval.

The source inventory, the deployment gates and the push belong to the landing.
They were still to do when this was written, and are not recorded here.
