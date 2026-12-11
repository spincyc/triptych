# The second Claude 1962 Fourth Sunday of Advent revision

Run `440bb05ac989b61b`, `proper-study` v21, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent`, date
2026-12-20, audience "adult parish assembly", research handoff
[`HANDOFF.md`](HANDOFF.md). Seeded at `0a520b77f3`. Terminal disposition
**ACCEPTED**, with no escalations: 23 packets, 23 accepted results and 15
recorded interventions, each a one-line summary. The first revision's account is
[`../claude-1962-04-revision-2026-12-09/CYCLES.md`](../claude-1962-04-revision-2026-12-09/CYCLES.md).

This run's engine record is archived under
`evaluations/proper-study-results/440bb05ac989b61b/`, beside the earlier runs.
No record needed redaction: `redaction-receipt.json` lists every archived file
with equal native and archived hashes.

On 10 December 2026 the maintainer asked for the known issues the Advent IV
work had left standing to be fixed, without changing any GPT or Gemini file.
For this leaf, those are the advisories the first revision recorded after its
last author stage: the study and the concise study said that every phrase of
the Alleluia's verse is found in Scripture, which the research did not
support. The run ran beside the third Claude postconciliar Year B revision
(`5b57cb77a7471c9a`) in the same checkout, each worker closed to the other
leaf. No GPT or Gemini leaf exists for this identity.

## Before seeding

| Commit | Change |
| --- | --- |
| `506fc0f7bf`, `080017b667`, `e0ae738eb4`, `f5c4f68426`, `51230f75ec` | Shared chronology fixes: the review diff reads both revisions' own works; Maas named before each quotation in the Lucan-account basis; the Galatians date label restored to what its basis supports; `orientation-v4` reader forms amended (quoted titles, 2 Samuel); both Advent IV leaves' chronology snapshots refreshed. The amendment answered WEB-006 (below). |
| `4f3dfcc61c` | [`HANDOFF.md`](HANDOFF.md). |
| `0a520b77f3` | The Claude publication inventory refreshed for the archives of 9 December. |

## Commits of the run

| Commit | What |
| --- | --- |
| `6a4af44880` | The reviewed research, source registration, study and concise study, committed before generate-web so the edition revisions were clean (stamp `2026-12-10T19:26:50Z`); the homily is unchanged at `d706df0597`. |
| `3984cce6fa` | The installation: web review 0 recorded as the study reader's inspection, the Claude inventory refreshed, browser products recorded, and release bindings refreshed (scoped). |

## What the run did

**Research** searched the whole tracked Clementine and Douay Bibles for each
clause of the Alleluia's verse, *Veni, Dómine, et noli tardáre: reláxa
facínora plebis tuæ Israël*, and recorded what each clause shares with
Scripture (`research/scope.md` section 16). It corrected the verse note in
`propers/verified.md`, which had called *plebis tuæ Israël* psalm language,
widened the Anthony of Padua disposition row's extents to Lk 3:2-5 and
1 Cor 4:1-2, and bound the verses it read (bindings 94-113).

**Source registration** registered the 10 December state of Anthony's
*Dominica IV de Adventu* at the Basilica as a new restricted edition
(binding 114). Its first research preflight then failed on
`GATE-SOURCE-PROJECTION-CURRENT`: the shared working projection under
`.scratch/browser-data-work` had drifted with the concurrent run's source
records. Source registration 1 regenerated the projection, found no defect
in the registration and changed nothing; the preflight then passed.

**Author-study** repaired STU-018: the Alleluia setting now says only what
the search shows word for word, that *Veni, Dómine* stands in the
Apocalypse's "Come, Lord Jesus" (Apoc 22:20) and *plebis tuæ Israël* in
Simeon's "the glory of thy people Israel" (Lk 2:32). It names no source for
the verse and makes no negative claim about the Psalms or Isaiah. Following
the research review's observation, the subsection is now titled "Alleluia: a
plea that the Lord come and loose the crimes of his people".
**Derive-synthesis** repaired SYN-007 the same way in the concise study,
declining the finding's suggested "the prophets and the psalms" because the
search disproves it; the print export stays at twelve pages.
**Derive-homily** found that the speech says nothing of the Alleluia and left
it unchanged at 1,438 spoken words.

Every review passed on its first reading.

## What became of the standing findings the run was opened for

| Finding | Outcome |
| --- | --- |
| STU-018 (every phrase of the verse said to be in Scripture) | Repaired by author-study 0; confirmed by study review 0, which searched the Clementine and Douay again. |
| SYN-007 (the same claim in the concise study) | Repaired by derive-synthesis 0; confirmed by synthesis review 0. |
| WEB-006 (the Catholic Encyclopedia article printed as ’David, King,’ in the generated evidence notes) | Answered before seeding by the `orientation-v4` amendment's quoted titles: the generator now sets ‘David, King,’. Confirmed in the generated appendix by study review 0. |

## Findings this run raised that stand

None gated the run. One is a citation slip in reader-facing text.

| Finding | What it says |
| --- | --- |
| SYN-008 and WEB-007 | The second interpretation's Secret paragraph quotes Anthony's *Viam trium dierum pergemus in solitudinem et sacrificabimus Domino Deo nostro* as "the words Moses spoke to Pharaoh" and cites Exod 3:18, following the Basilica edition's "cf. Ex 3,18". The Latin is Exod 8:27 word for word, where Moses speaks to Pharaoh; at 3:18 the Lord tells Moses what to say, in other words. A reader who looks it up finds the same journey. The same citation stands in `sections/30-way-into-the-heart.tex`, the concise commentary and `research/scope.md`; one repair clears all three. |
| RES-022 | The Alleluia note in `propers/verified.md` and `scope.md` 16.2 say the last clause "is not the Psalms' language", more broadly than the search supports: Ps 84:3, *Remisisti iniquitatem plebis tuæ* (with Jacob in 84:2), is the nearest psalm wording in sense. The study and concise study make no such claim. |
| RES-023 | The search missed Isa 46:13, *salus mea non morabitur*, the Isaian promise nearest in sense to *noli tardáre*, which bears on Schuster's "inspired by Isaias". Research records only. |
| HOM-010 | Two sentences that close the homily's 1 Cor 4:5 paragraph repeat earlier points; "to one another" is looser than Chrysostom's picture of Corinthians ranking their teachers. |

Observations recorded beside them: the homily review notes that Claude's 1962
Advent I, Immaculate Conception and Advent IV homilies all close on "as the
Collect asked" or "asks"; the web review notes that, in the shared reader's
sidebar contents, the chapter toggle overlaps the end of the first line of
long entries (`src/web/browser/shared/publication-reader.css`).

## Host events

- The two concurrent runs shared the working source projection, which drifted
  whenever either run's source records changed; the 1962 research preflight
  failed once on it (above).
- Installation followed the Year B installation (`41e965d198`), which had
  already refreshed this leaf's committed sources in the release bindings and
  adopted the Anthony of Padua edition.
- `make check-publication-inventories` failed throughout on the GPT and Gemini
  inventories, which this work could not edit. `check-source-family-migration`
  and `check-corpus-index` went stale with the new records; they are refreshed
  at reconciliation.
