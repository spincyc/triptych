# Holy Family, Year B, English

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b/` |
| Branch | `feature/claude/propers/christmas/holy-family-b` |
| Commit | `d0498adbdbb5067081ac9511075bd2e36f7f5132` |
| Earlier commits of the guide | `4a435d1c8b` (sources) |
| Workflow run | `87e69df1bbc191a8`, `proper-study` version 24 |
| Stage reached | `generate-web`, iteration 0: nothing converted yet |
| On `main` | an earlier state of the research, without `main.tex`, since 26 December. `4d5d59c73b` changed it on 28 December: settle that by hand when the branch lands |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

## Reviews

All four content reviews passed: `research-review` 6, `study-review` 2, `synthesis-review` 1, `homily-review` 1. `build-artifacts` and
`artifact-gates` passed too. No blocking finding is open. **This guide and the Christmas Mass at Dawn are the two nearest to
publication.** The Mass falls on Sunday 27 December 2026.

`research-review` used 7 of its 10 rounds. If research is reopened in this run, three are left.

A check of the bytes on 25 December showed that all four accepted reviews still match the branch, and that every file they cover is
committed.

## Open findings

All are **tracked**, in full, in `evaluations/blocking-findings-v1.toml`: 18 advisories, none blocking. `research/production-review.md` explains
the choices made. Those with most substance:

- `SYN-010`: a count of "six chapters" should be five and the rest of chapter 15.
- `SYN-009`: Simeon was not waiting in the Temple, and Luke does not call him old.
- `STU-022`: Aquinas only quotes Basil at that place.
- `STU-018`: the comparison of the Presentation with Isaac is the study's own.
- `HOM-008`: the records do not yet hold the two printed forms of Bede's words on Luke 2:35 (PL 92, col. 346, and PL 94, col. 340).
- `RES-033`: reading statements at bindings 17, 19, 20, 23 and 132 and in `research/scope.md` section 4 are out of date.
- `SYN-012`: the concise study is over length, about 5,700 words. Do not add to it.
- `SYN-013`: rows of the date table run past the second page.

The rest: `HOM-006`, `HOM-007`, `HOM-009`, `RES-032`, `RES-034`, `STU-019` to `STU-021`, `SYN-011`, `SYN-014`. Changing the study, concise study or homily
makes its accepted review stale, so decide first whether an advisory is worth a new cold review.

Nothing of substance is known only outside Git.

## Next step

1. `generate-web`: convert only the full study, run `snapshot-web`, convert a second time and compare the two, and read the
   page against the TeX. The only tracked change is `research/web-artifact.json`.
2. `web-review`, cold.
3. `install-publication`. Add the library entry, and in the Spanish library page change the Claude cell of the same row to
   `Previsto · [en inglés](…)`, or `public-alpha check` refuses the guide.
4. `publication-gates`. Run its commands by hand first and advance only when all pass. They read every guide in the checkout
   and fail on unfinished siblings that have `main.tex` and no `web-edition.toml`; that is not a fault of this guide, but a failed
   gate can send the run back several stages. Move those siblings aside for the gate and put them back straight after.
5. Archive the run and write `CYCLES.md`. Do not put the trailer `Edition-Revision: none` on a commit that has guide text.

## For the maintainer

The date table's overrun does not block publication: another published guide runs to four pages. The one-line spacing fix used
for the Mass at Dawn recovers only a line or two and is not enough here.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/87e69df1bbc191a8/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 24 run as soon as the workflow files change. All four accepted reviews stay valid there. **This is the right route for this guide.** Copied onto `main`, the leaf would lose its accepted research review, because 5 shared files that the review covers differ there; final acceptance would then be refused even with the version 24 workflow files put back.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.
Loading the record and recompiling the current packet were tested on a copy, and the packet hash was the same.
Advancing the run was not tested.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. All accepted reviews would have to be earned again.
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. This leaf has a real `main.tex`, not yet published. Keep it on the branch until the run is accepted.
