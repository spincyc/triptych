# Nativity of the Lord, three Masses, 1962 Missal, English

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord/` |
| Branch | `feature/claude/propers/christmas/nativity-1962` |
| Commit | `14c33a883fb3018abc7f7d9beb3cc0f89012673a` |
| Earlier commits of the guide | `54ef5a5e1d` (repaired study), `f1d59e730e`, `e24ef2fb7b`, `6d1ed804ef` |
| Workflow run | `573d0c47447a3668`, `proper-study` version 24 |
| Stage reached | `study-preflight`, iteration 1: the gate has not been run |
| On `main` | an earlier state of the research, without `main.tex`, since 26 December. The branch is ahead of it |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

## Reviews

| Review | Result |
| --- | --- |
| `research-review` 3 | PASS, and still valid on the branch |
| `study-review` 0 | CHANGES_REQUIRED. `author-study` 1 has repaired the text; no review has looked since |
| `synthesis-review`, `homily-review` | not reached |

Used at `study-review`: one failed round.

An earlier version 24 run, `32a48c776993d69a`, was blocked on 24 December at `research-review` 4: four rounds in a row found only new faults,
the last being Jerome on Titus 3:5 (`RES-401`). The present run was seeded fresh over the same leaf. `CYCLES.md` should say so when the guide
is archived; no acceptance passes from the old run to the new one.

## Open findings

**Tracked**, in full, in `evaluations/blocking-findings-v1.toml`. The five blocking ones are repaired in the text and wait to be confirmed:

- `STU-001`: whose English is used for Augustine on the Psalms, the published one or our own.
- `STU-002`: inferences credited to the prayers, the chants and St Anastasia.
- `STU-003`: a closing roll-call of the prayers.
- `STU-004`: the body reports on the study's own evidence.
- `STU-005`: the claim about the collation with the Ratisbon Missal of 1862, which covers 33 texts, not 35.

`STU-006` to `STU-010`, advisory, were acted on too. Still open:

- `RES-301`, advisory: `research/scope.md` section 1 cites no. 518 b of the general rubrics for the three Masses. The provision is the rubric on
  printed p. 17. Say which pass read the rubric pages, in agreement with `context.md`.
- `RES-302`, advisory: Eusebius, *In Isaiam*, unit 9-3, and Cyril of Alexandria, sermon 2, on Luke 2:12-13, are neither read nor bound. Read, bind
  and dispose of them, or name them as unread; then correct what `scope.md` says of Eusebius at Isaiah 9:6-7.

**Not tracked anywhere else.** The records are wrong on *Sermo* 149 in PL 52, cols. 598-599 (binding 312, deferred and unused). They say that a note
printed with the sermon denies the preface's attribution to Severian of Gabala. It does not. The volume's preface (foot of cols. 181-184)
gives the sermon to Severian without doubt. Note f at col. 598 only quotes the title found in some editions, and sends the
reader to the preface. So the volume gives it to Severian. This was checked on the page images; modern editions were not checked. Correct:

- `research/source-dispositions.toml`, row `chrysologus-sermo-149`: the reason, and the locus, which says cols. 598-600;
- `research/source-bindings.toml`, binding 312: the context;
- `research/scope.md`, lines 175, 533 and 999.

Then renew the row's `binding_sha256`. The published guide for the Vigil of the Nativity is reported to carry the same mistake in its own records.

Also known only from the run: the row for Psalm 88:12 and 15 in `scope.md` section 4.1 names the *Expositiones* ascribed to Athanasius and reports
nothing from them. The page images of the Pustet, Mame and Lasance books were not opened again.

These are changes to research. Making them now would make the accepted research review stale. Make them if research is reopened
for another reason; otherwise record them in `CYCLES.md`.

## Next step

1. `study-preflight`.
2. A cold `study-review` 1 at the highest effort the packet names. Ask the reviewer to number new findings from `STU-101`: the earlier run was
   confused by ids used twice.
3. Concise study, homily, build, web, publication.

The study has about 12,800 words and 342 bindings; a trial print ran to 44 pages.

## Owed when the guide lands

- Augustine on Psalm 97.1-4 is registered twice, here and in the Octave guide. Keep one record.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/573d0c47447a3668/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 24 run as soon as the workflow files change. The accepted research review stays valid there. On `main` it would not: 25 shared files that it covers differ.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.
Loading the record and recompiling the current packet were tested on a copy, and the packet hash was the same.
Advancing the run was not tested.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. Start from the leaf as it is on the branch; the study is written, so the first aim is a new research review.
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. This leaf has a real, unfinished `main.tex` on its branch. Leave it out of any copy placed on `main`, and keep the branch for it.
