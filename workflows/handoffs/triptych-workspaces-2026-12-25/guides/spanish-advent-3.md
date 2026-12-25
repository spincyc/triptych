# Third Sunday of Advent, Year B, Spanish (United States)

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s03-third-sunday-of-advent-year-b/` |
| Branch | `feature/claude/propers/spanish-advent/third-sunday` |
| Commit | `f3fb330f1e83c6c9621ff49335dbd171959d3049` |
| Earlier commits of the guide | `83d5c212df` (sources) |
| Workflow run | `df1e59e41a15df72`, `proper-study` version 23 |
| Stage reached | `research-preflight`, iteration 3: the gate has not been run |
| On `main` | no part of the guide |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

The Sunday, 13 December 2026, has passed, so there is no date to meet. When to finish it is the maintainer's choice.

## Reviews

| Review | Result |
| --- | --- |
| `research-review` 1 | PASS. Research changed after it, so it must be repeated |
| `study-review` 0 | CHANGES_REQUIRED |
| `synthesis-review`, `homily-review` | not reached |

Used at `study-review`: one failed round. Research iteration 2 and source registration iteration 3 passed after it.

## Open findings

All are **tracked**, in full, in `evaluations/blocking-findings-v1.toml`. Blocking, all still open in the study:

- `STU-001`: a fixed formula labels the study's own inferences. Mark an inference in ordinary words where it is drawn. The research record
  itself asks for the label (`research/interpretations.md`, line 74 and others), so change that wording too.
- `STU-002`: the study narrates its method and instructs the preacher.
- `STU-003`: maxims and closing lines that only restate.
- `STU-004`: the comparison table is unfair to two of the readings (section 50, lines 12, 42-44).
- `STU-005`: Augustine's reasoning is given to Gregory (section 40, lines 5-8; section 50, line 8).
- `STU-006`: Aquinas on Philippians 4:5 has a fifth way of nearness. Research iteration 2 repaired the record. Sections 10 (37-38), 30 (143-145) and
  50 (34-36) must now report it, or drop the remark that he does not count it.
- `STU-007`: Theodoret and Eusebius are said to have been read. They were not (section 90, lines 101-102).
- `STU-008`: repeated exposition.

Advisory: `STU-009` to `STU-016`, open. `RES-006`, on the published Spanish translation of Aquinas of 2008, was addressed by research iteration 2.

**Not tracked anywhere else:**

- `research/production-review.md`, line 94, says that the Spanish Aquinas of 2008 is not used and that he gives four ways. Both are superseded.
  Follow `research/scope.md`, sections 3.1 and 4.9. That translation is protected: quote its phrase on the fifth way no further than the
  rendering key does.
- An entry for PL 16, leaf 625, is owed in `source-containment-v1.toml`.
- The house-voice check has no rules for Spanish and passes this leaf without testing for `STU-001` to `STU-003`. A person or a reviewer must look.
- `tools.tests.test_torres_amat_usfm` expects one scan-collation table and already fails on `main`. It is not a fault of this guide.

## Next step

1. `research-preflight`, then a cold `research-review` 2. There are 131 bindings and 139 disposition rows.
2. `author-study` 1 for the findings above, `study-preflight`, a cold `study-review` 1.
3. Concise study, homily, build, web, publication.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/df1e59e41a15df72/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 23 run as soon as the workflow files change. The run then goes on at `research-preflight`.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.
Loading the record and recompiling the current packet were tested on a copy, and the packet hash was the same.
Advancing the run was not tested.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. **This is the simpler route here.** The research review must be repeated in any case, so the old run saves only the research and registration stages. Give the authors the lists above.
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. This leaf has a real, unfinished `main.tex` on its branch. Leave it out of any copy placed on `main`, and keep the branch for it.
