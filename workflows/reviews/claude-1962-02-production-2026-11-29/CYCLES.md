# Every cycle the Claude 1962 Second Sunday of Advent production entered

Run `4b0244162b1e2201`, `proper-study` v20, provider `claude`, identity
`liturgy/roman-rite/1962/propers/temporal/02-second-sunday-of-advent`, date
2026-12-06, audience "adult parish assembly". It was seeded at `8a0c44c6bb`,
the authorization commit, on top of `origin/main` `a24472a132`.

Terminal disposition **ACCEPTED**, with no escalations: 54 packets, 54
submitted results and 22 recorded interventions. The engine's own record is
archived in the leaf under
`evaluations/proper-study-results/4b0244162b1e2201/`, written by
`tools/proper-study-run-archive`. This file is the driver's account of why the
run went round, which the run directory does not state.

Sunday, 6 December 2026 is the Second Sunday of Advent, a Sunday of the I
class: violet, Mass *Populus Sion*, station at Santa Croce in Gerusalemme. St
Nicholas (III class) falls on the same day and is not commemorated (Rubricae
generales 15, 95, 111 a); the FSSP France and ICRSP France Ordos for the date
agree. The mode is complete, and ten appointed elements are keyed.

No other provider's leaf for this identity existed when the run was seeded.
Another provider's publication of it reached `main` during the run. This
production is independent of it: every brief closed the other providers'
propers leaves, their release records and their review records, and no
worker opened them.

## Commits

| Commit | What |
| --- | --- |
| `8a0c44c6bb` | The production-plan authorization line and paragraph bounding this production to identity `02` for provider `claude`, with publication to main authorized; the work-register section and the promised deliverable. |
| `147e7b7418` | Source registrations, committed after artifact-gates 0: metadata-only dated editions and 6 December passages for the FSSP and ICRSP France Ordos; verified passages with fragment-loci edges for Gregory, Augustine, Bellarmine, Chrysostom, Cyril, Bede and Ambrose; the Clementine Isaiah search copy; and the chronology event for the embassy of John from prison. |
| `03c965607d` | The leaf: the reviewed source checkpoint. All three editions carry the stamp `2026-11-30T03:52:51Z`. |
| `0d5b84a1d7` | Generate-web 0's receipt and the engine's evaluation record. |
| `7a2f96f779` | The installation. |

## Before seeding and during the run

The browser products for the authorization commit were built cold in a clean,
detached worktree (13 products, 31,292 files, 324 s). The pinned pandoc 3.11
and Markdown 3.10.3 were installed outside the checkout, and the native TeX
runtime cache (`wasmtex-2026-47ff73bab1a2e548`, 3048 payloads) was verified
before seeding. At the base `make -k check-sources` passed with no failures.

## Where the rounds went

| Stage | Results | Failing rounds |
| --- | ---: | ---: |
| research, source-registration, research-preflight | 4 each | 0 |
| research-review | 4 | 3 |
| author-study, study-preflight | 5 each | 0 |
| study-review | 5 | 4 |
| derive-synthesis, synthesis-preflight | 2 each | 0 |
| synthesis-review | 2 | 1 |
| derive-homily, homily-preflight | 3 each | 0 |
| homily-review | 3 | 2 |
| every other stage | one | 0 |

Ten cycles, all real defects that cold reviewers found. No seal went stale and
no stage reopened an upstream owner. Three of the study cycles were caused by
repairs: a roll-call repair left bare lists, the next repair replaced them with
a fixed formula and dropped texts from two interpretations, and the formula's
repair framed the study's own links in authors' names. The driver's envelope
notes contributed to the first two (below). The web review passed on its first
try.

## The cycles, in order

| # | Stage that found it | Owner | What it was |
| ---: | --- | --- | --- |
| 1 | research-review 0 | research | **RES-001:** the dated occurrence rested on the FSSP and ICRSP Ordos read live but neither registered nor bound, and the facsimile occurrence pages were unbound. **RES-002:** Honorius, *Gemma animae*, and Guéranger's *Liturgical Year* expound this formulary and were not searched. **RES-003:** no medieval Doctor was sampled as an exegete of any appointed passage. **RES-004:** two synthesis lines credited Jerome and Ambrose with readings their own passages contradict (Jerome reads Mt 11:6 of the messengers; Ambrose's pen is the believer). Research 1 and source-registration 1 repaired all four. |
| 2 | research-review 1 | research | **RES-007:** three artifacts read in iteration 1 (Amalarius PL 105, the Catena on Luke, PL 92) had no binding or disposition, and one binding called a read witness unread. Research 2 bound them, and source-registration 2 admitted Bede on Luke 7 through a checked derivative. |
| 3 | research-review 2 | research | **RES-011:** the lead map claimed Ambrose *In Lucam* V.93-109 checked, but nothing recorded V.109, which bears on the forerunner of the passion. Research 3 read V.109-111 and weighed them in interpretations 1 and 4; source-registration 3 admitted V.93-111; research-review 3 passed. |
| 4 | study-review 0 | study | **STU-001:** each interpretation closed on a sweep of the remaining texts that gave each an invented role and credited authors with the study's links. **STU-002:** repository and digitization terms in the scope appendix and References. **STU-003:** Durandus's two glosses on the Gradual verse merged into one; a Rupert claim unsupported. |
| 5 | study-review 1 | study | **STU-001** stood: the sweeps had become one-clause roll calls. **STU-008:** Honorius on the Offertory misquoted and his Collect gloss mistranslated. |
| 6 | study-review 2 | study | **STU-013:** the STU-001 repair marked every join with one formula ("X does not speak of ...; the study sets A beside B"), eleven times. **STU-014:** interpretation 1 dropped the Alleluia, Offertory and Communion, and interpretation 4 the Secret. |
| 7 | study-review 3 | study | **STU-017:** three rewritten sentences opened on an author's name and then stated the study's own link inside that frame. Author-study 4 repaired the three sentences and nothing else; study-review 4 passed. |
| 8 | synthesis-review 0 | concise study | **SYN-001:** authorities and verbal echoes set beside claims with no reason given, twice under claims they do not support, implying a consensus the sources do not state. Derive-synthesis 1 repaired six instances; synthesis-review 1 passed. |
| 9 | homily-review 0 | homily | **HOM-001:** "St Matthew has already told us why John was in prison" is false before Mt 14:3-4. **HOM-002:** the scandal of a Christ who did not save himself was stated but never answered, and the Fathers were cut before their answers. **HOM-003:** production vocabulary in the printed note. |
| 10 | homily-review 1 | homily | **HOM-007:** a note sentence told the reader the lectionary history of Gregory's homily and narrated its own restraint. Derive-homily 2 deleted it; homily-review 2 passed. |

## Host interventions and events

| # | Stage | What |
| ---: | --- | --- |
| 0000 | resolve-context | The dispatch envelope. Every agent stage ran as a fresh Claude Code harness subagent (`claude-opus-5-5`) with no inherited conversation, at its packet's declared effort: authors `high`, reviews `xhigh`. Each worker received its packet by exact path and SHA-256, a result path and a worker-owned scratch directory, the pinned environment, provenance, the reservation of git and `advance` to the driver, no tool or shared-calendar edits, and the independence terms. |
| 0001-0008 | research 0-3, source-registration 0-3 | Host notes (products for the base, working projections at the producers' default destination, base state, toolchain); the accepted earlier results and receipts as read-only context. 0002 records the driver's restoration of `src/sources/chronology/profile-contract-rereview-manifest.tsv`, which research 0 had regenerated by accident (a lane artifact read by no gate, whose `--check` also fails at the base). 0004 notes that a browser-products process on the host belonged to another workspace. 0007 names the twice-caught "checked or searched without a record" pattern. |
| 0009-0013 | author-study 0-4 | The provenance-line and cross-reference reminders and the review results as read-only context. 0010 said to keep every element engaged in each interpretation; 0011 corrected it, because it may have read as licensing the leftover lists of STU-001; 0012 withdrew the wording of both notes, which with one reviewer rewrite likely hardened into STU-013's formula. 0013 noted that the remaining findings were local to three sentences. |
| 0014-0015 | derive-synthesis 0-1 | The accepted reviews, the corrections a compression could undo, the defect classes earlier concise studies blocked on, and in iteration 1 that SYN-003 and SYN-005 also stand in the sealed study, which is closed to the stage. |
| 0016-0018 | derive-homily 0-2 | The accepted reviews and standing advisories, the settled corrections, earlier Claude homily defect classes, and in iterations 1-2 that the findings were local. |
| 0019 | build-artifacts 0 | The driver's check of the contribution line for every authoring iteration; host paths kept out of tracked files; edition sources closed. |
| 0020 | generate-web 0 | The checkpoint commits, a clean tree, and the edition sources closed. |
| 0021 | install-publication 0 | The installer brief: browser-products `record` and `check`, not `prune`; serial scoped binding refreshes; only the Claude cell of row 02 of `library/traditional-latin-mass.md` and this provider's inventory rows; the primary-provider marker rule; the other providers' cells preserved as the branch had them. |

Driver additions the engine did not record as interventions: the constant host
note given to every review (products, projections read-only, base state,
toolchain, the manifest note, the unhydrated Gregory EPUB sidecar `50cc6f72`
under which only source-mode research checks pass), and the checkpoint note
given again to web review. None of them, and none of the recorded
interventions, supplied a content conclusion; each finding reached its owner
through the packet's own route. The author-study 1 and 2 notes did shape the
form of the repairs, as recorded above.

Host events. Research 0's worker ran a search with an empty path variable,
which printed lines from other providers' files; it disclosed this in
`research/scope.md`, and nothing in the run relies on it. One mid-run
`check-document-schemas` failed with "browser product inputs changed", as
expected before products were re-recorded at installation.

`tools/proper-study-run-archive` refused the archive. Its privacy audit read
the glob segments in research 0's notes (`gpt-*/CYCLES.md`,
`pustet-*/p400-091`) as root paths, because `*` was not in the lookbehind of
its first path pattern. As `workflows/OPERATOR.md` provides, the tool was
changed only after acceptance: a slash after `*` now reads like a slash after a
word character, with tests that `/tmp/*/x` and a slash after a space still
refuse. The run was then archived with `--redact-worker-scratch`, and a second
export to a scratch directory matched the leaf copy byte for byte. The
driver confirmed that the archive names no host path.

## Sources the run settled

- **Latin.** The 1962 typical edition governs. The Offertory reads *conversus*;
  the Pustet 1862 image reads *convertens*, so the Latin is published from Mame
  1922. Augustine's argument on Ps 84:7 rests on *convertens*, and the studies
  limit it accordingly.
- **Occurrence.** The FSSP France *Ordo du mois* and the ICRSP France Ordo for
  December 2026, registered as metadata-only dated editions with 6 December
  passages.
- **Registered by the run (`147e7b7418`):** Gregory Hom. in Ev. 6 on Matthew 11;
  Augustine on Psalms 49 and 84 (Latin) and 49 and 121 (Coxe); Bellarmine on
  Psalms 49, 84 and 121; Chrysostom Homilies 27-28 on Romans 15; Cyril on Luke
  Sermons 37-38; Bede and Ambrose on Luke 7 through checked derivatives; the
  Clementine Isaiah search copy with one negative-search receipt; the
  chronology event `life-of-christ.embassy-of-john-from-prison` (A.D. 27, Maas,
  *Catholic Encyclopedia* 8, p. 380).

## Findings that did not gate

Across fifteen cold reviews the run raised eighteen distinct blocking
findings, all repaired. Standing advisories are recorded in the leaf's
`evaluations/blocking-findings-v1.toml` and the review results:
- research: RES-014, RES-015;
- study: STU-019;
- concise: SYN-006 to SYN-011;
- homily: HOM-010;
- web: WEB-001 to WEB-003.

Worth a first revision, in this order:
- **WEB-001 (also SYN-003, SYN-011).** The expansive study says parenthesized
  psalm numbers are Hebrew but prints English verse numbers (`Ps 79:2 (80:1)`,
  `Ps 84:7–8 (85:6–7)`; the Hebrew are 80:2 and 85:7–8). The concise study
  corrected this and now differs from it.
- **WEB-002.** The expansive study says Schuster links the Introit to the
  station name *Sancta Hierusalem*; he makes that link only for the Alleluia and
  the Communion. The concise study is correct.
- **WEB-003.** `disciples'''` in `sections/20-forerunner-unto-death.tex` line 85
  renders as `disciples”’`.
- **RES-014.** Ambrose *In Lucam* V.107 reads the soft garments as the body put
  off in the passion; the records give only V.108. **RES-015:** a stale count in
  `research/scope.md` §14 (82 bindings, 89 rows).
- **HOM-010.** The homily's note omits that the Epistle paragraph draws on
  interpretation 2's material (Chrysostom on Rom 15:3-4).
- **STU-019.** The iteration-4 entry in `research/production-review.md`
  misattributes a repair.
- **Sealed research rows.** `research/interpretations.md` gives per-text links
  that differ from the final interpretations 1 and 4.

## What this run leaves for the owner

| Item | Evidence | Why it is not done here |
| --- | --- | --- |
| The station control lacks Advent II. | resolve-context 0 | Shared calendar record. |
| The proper-chronology loci take the Introit as Isa 30:30 only and the Gospel as composition only. | resolve-context 0 | Shared chronology corpus. |
| `commentary-work-index` and the formulary loci have no advent-2 locus; the Latin ledger lacks advent-2 rows. | resolve-context 0; research 0 | Shared source library. |
| The chronology corpus dates Psalm 49 to the Nativity, a referent the commentators dispute. | author-study 0; web-review 0 | Shared chronology corpus. |
| No attribution rows for the Asaph and sons-of-Core psalms. | research 0 | Shared chronology corpus. |
| The generated date appendix prints "Project Gutenberg eBook 1581" and, for undated events, "research pending", which is production wording for readers. | study-review 1; web-review 0 | Shared chronology generator. |
| `print-document` refuses one edition while its sibling `.tex` files are absent, and the synthesis preflight sweep stops at `chronology-claims-supported` without `homily.tex`. | author-study 0; derive-synthesis 0 | The print and preflight tools. |
| The concise study's page 11 running head. | derive-synthesis 0 | The document class. |
| The house-voice screen does not catch "the study" naming itself as subject. | study-review 2 | The preflight screen. |
| No work record for Hilary's *Commentarius in Matthaeum* (held only inside PL 9) or for the Matthew exposition printed in PL 92 under Bede's name; the Bede Corpus Corporum edition note about the PL 92 page images is stale; the Gregory Hom. 6 English in the Bute 1908 Breviary names no translator and cannot be attached to the admitted Latin. | source-registration 0-3 | Shared source library. |
| No standing-inventory rows for Anthony of Padua and Alphonsus, and Anthony's `locus_pattern` is too narrow. | research-review 0; research 1 | Shared source library. |
| The Gregory *Homiliae in Evangelia* EPUB sidecar `50cc6f72` is unhydrated, so print-mode research checks fail; source mode passes. | source-registration 1 | Shared source library. |
| The 1962 First Sunday of Advent leaf shows the same unregistered-Ordo pattern RES-001 caught here. | research-review 0 (observation) | Another leaf. |

## After acceptance

Main gained thirty commits during the run. They include another provider's
publication of this identity, an Immaculate Conception publication, a
converter change to italics in multi-paragraph `latinproper` blocks, and a
change to `scripts/_proper_chronology_page.py`. A trial merge before
acceptance conflicted in the work register, the production plan, the
promised deliverables, `fragment-loci.yaml`, and thirteen shared source
records both runs registered at the same paths with metadata-only
differences. The branch is reconciled with main after the archive commit, as
the 01 run's was, so the reviewed conversion stands for the commit the run
accepted. Publication to main is authorized for this production.
