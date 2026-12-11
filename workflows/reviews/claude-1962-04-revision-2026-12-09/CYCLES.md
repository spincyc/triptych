# The Claude 1962 Fourth Sunday of Advent revision

Run `307e03ee211a6724`, `proper-study` v21, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent`, date
2026-12-20, audience "adult parish assembly", research handoff
[`HANDOFF.md`](HANDOFF.md). Seeded at `d631329666`. Terminal disposition
**ACCEPTED**, with no escalations: 37 packets, 37 accepted
results and 25 recorded interventions. The first run's account (`525a632191b82a44`,
`proper-study` v20) is
[`../claude-1962-04-production-2026-12-06/CYCLES.md`](../claude-1962-04-production-2026-12-06/CYCLES.md).

This run's engine record is archived under
`evaluations/proper-study-results/307e03ee211a6724/`. Each intervention recorded the
worker's whole dispatch envelope, which named the checkout and scratch paths
on the host, so the archive refused it until 10 December 2026, when
`tools/proper-study-run-archive` gained `--redact-interventions`. The archive
replaces the checkout root, the two host scratch directories and home-relative
paths with placeholders in each intervention's text and in one result's
strings, and `redaction-receipt.json` records every change with the native and
archived hashes; nothing else in the record changed. The
first run is archived beside it, under
`evaluations/proper-study-results/525a632191b82a44/`.

On 9 December 2026 the maintainer asked for the major issues the Advent IV
work had left standing to be fixed. For this leaf, those are the advisories
the first run published that put an error of fact, quotation, attribution,
doctrine or rights before a reader. The run ran beside the second Claude
postconciliar Year B revision (`de812c4c88951050`) in the same checkout,
each worker closed to the other leaf. No GPT or Gemini leaf exists for this
identity.

## Before seeding

| Commit | Change |
| --- | --- |
| `a8661ded34` | `author-standing-v1.toml` rows for Alphonsus Liguori, Hippolytus and Pius XI (no change to this leaf's authors). |
| `d631329666` | The leaf's date page, annotations and table regenerated as `orientation-v4` (reader-form references and written-out source names); [`HANDOFF.md`](HANDOFF.md). |
| `ceddb02867` | Browser products recorded over those records. |

## Commits of the run

| Commit | What |
| --- | --- |
| `04ee4cdac0` | Research and source registration: RES-021 repaired in `propers/retrieved.txt`; the Council of Orange (Denzinger 373-375) bound as context (89); the 9 December state of Anthony of Padua's Fourth Sunday sermon registered as a new restricted Basilica Latin edition (90); Augustine on Ps 79 and the Clementine and Douay Ps 56:7-8 bound (91-93). |
| `d196d11e71` | The reviewed study, concise study and homily. |
| `98787b9564`, `745fe38442` | Build-artifacts' note and generate-web 0's receipt. |
| `d706df0597` | The web-review repair (below), committed before homily review 1 so the edition revisions were clean (stamp `2026-12-09T17:47:26Z`). |
| `097e1e9ae3` | Homily review 1's findings record. |
| `f3b16108e4`, `700449ca4d` | Build-artifacts 1's note and generate-web 1's receipt (conversion `d2828100…`). |
| `63f9b6d675` | Web review 1's findings record. |
| `5e559a78da` | The installation. |

## The repair cycles

**Web review 0** returned CHANGES_REQUIRED on **WEB-005**: restatement recurred
through the document. "Each Text in Its Setting" quoted again, nearly word for
word and without pointing back, passages the Appointed Texts or an
interpretation already quoted (the Introit's omitted clause three times, Ps
18:2, Jerome on Isa 45:8, Ambrose II.9, Gregory 20.2, Chrysostom XI.3, Guéranger
and Schuster). Author-study 1 left each of the nine passages in one place and
removed ten further repeats it found on a sentence-by-sentence reading.

**Study review 1** then returned CHANGES_REQUIRED on **STU-016**: the repair had
put eighteen pointers in place of the quotations, seven of them sending the
reader forward or across to another interpretation instead of saying anything.
Author-study 2 removed the forward and cross pointers and every back-pointer,
citing the work where a sentence now stands alone, and cleared STU-017 (a
setting sentence that restated the note under the Gospel). Study review 2
passed. Derive-synthesis 1 brought the concise study into line (each passage
quoted once, no pointers) and cleared SYN-006; derive-homily 1 found the
speech shared none of the changed sentences and cleared HOM-010 in the note.
Synthesis, homily and web review 1 passed.

## What became of the first run's standing findings

| Finding | Outcome |
| --- | --- |
| WEB-003 (Anthony's *Paratum cor meum* given the English-Bible verse, Heb. 57:7) | Repaired by author-study 0: Ps 56:8, Heb. 57:8, checked in the tracked Clementine verse text by study review 0. |
| STU-012 (1)-(3) (Jerome, Bernard and Ambrose credited beyond their words) | Repaired by author-study 0; each point checked at its source by study review 0. |
| STU-014 (Schuster's sentence quoted with words changed and cut) | Repaired: Schuster is quoted in his own words, in the study and the concise study. |
| WEB-004 (the rights paragraph's unexpanded "U.S.C.") | Repaired: the statute is spelled out in the study and concise rights notes. |
| SYN-002 (Gregory's sentence on the Gentiles left without his name), SYN-004 (Ambrose's present tense put into the future) | Repaired by derive-synthesis 0; confirmed by synthesis review 0. |
| HOM-001 (the Collect quoted with a clause missing) | Repaired: the Collect is quoted whole, matching Lasance. |
| HOM-002, HOM-005 (the asking before grace) | Repaired: the asking is what grace moves a proud man to do; the restatement is cut. |
| HOM-003 (Jerome's explanation) | Repaired: given as he develops it. |
| HOM-004 (Gregory's rough ways) | Repaired: tied to Gregory 20.6 and the Gospel's "rough ways plain". |
| HOM-007 (the Offertory's "Hail, Mary" put into the angel's mouth) | Repaired: Gabriel's greeting is given as Luke has it in the Douay (Lk 1:28, 1:42), and the joining of the name to the Offertory antiphon. |
| HOM-008 (the speech said both that Paul brought the proud down and that only the Lord does) | Repaired: Paul prepares the way; only the Lord brings low. |
| HOM-006, HOM-009 | Repaired by derive-homily 0; homily review 0 found all nine homily advisories cleared. |
| RES-021 (the pull's page boundary) | Repaired by research 0; confirmed by research review 0. |
| STU-013, STU-015, SYN-003, SYN-005 | Repaired locally (Aquinas among the third lane's authors; the first run's contribution lines; the exalted/filled restatement cut; SYN-005's wording). |

## Findings this run raised that stand

| Finding | What it says |
| --- | --- |
| STU-018, SYN-007 | The study's setting of the Alleluia says "every phrase of the Alleluia's verse can be found in Scripture", and the concise themes say the same. The research records the verse's clauses only as echoes (Hab 2:3, Heb 10:37, Ps 39:18, Ps 69:6, Dan 9:19); no Clementine verse reads *noli tardare* or *relaxa facinora*. A small overclaim of fact, one clause in each edition; the Appointed Texts note itself is right ("Its clauses recall Hebrews 10:37"). Raised at study review 2 and synthesis review 1 as advisories, after which no author stage ran. |
| WEB-006 | The generated evidence notes print the Catholic Encyclopedia article as ’David, King,’ with two closing marks. The shared passage record writes the locus with straight apostrophes and the generator passes them to TeX; the fix is in `scripts/` or in a shared record that other providers' leaves bind, so it needs that authority. |

## Host events

- `make check-publication-inventories` failed throughout on the Gemini
  publication inventory, inherited from `origin/main`. `check-commentary-corpus`
  (stale corpus) and `check-catena-accounting` (seven Alphonsus Liguori
  passages from `origin/main` with no fragment edge or disposition) also failed
  at the base; none was this run's to repair.
- The run was held at generate-web 1 until the postconciliar run's
  installation and publication gates finished, so that no uncommitted file of
  this leaf stood in the tree while they ran.
- The source-family migration ledger's catalog snapshot and the corpus index
  went stale with the run's new source records; both are refreshed at
  reconciliation.
