# Octave of the Nativity (1 January), 1962 Missal, English

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/1962/propers/temporal/08-octave-of-the-nativity/` |
| Branch | `feature/claude/propers/christmas/octave-1962` |
| Commit | `61af6e0655341e8d0984e3e110d10c775da1e39d` |
| Earlier commits of the guide | the branch starts from `5b67c13085` |
| Workflow run | `929f8f74a4c63973`, `proper-study` version **26** |
| Stage reached | `source-registration`, iteration 0: packet written, no work done |
| On `main` | no part of the guide |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

## Reviews

None in this run. Context and research passed as author stages. An older version 22 run had one `research-review`, which asked for changes.
No study has been written.

## Open findings

**Tracked, but out of date.** `evaluations/blocking-findings-v1.toml` still holds the version 22 review: `RES-001` to `RES-004` blocking, `RES-005` to
`RES-008` advisory. `research/scope.md`, section 16, says how each was repaired. No review has confirmed it. The next `research-review` replaces the file.

**Tracked, as work for the present stage.** `research/scope.md`, section 13, items 6 and 7, lists the page images to register, each with item, leaf,
size and SHA-256, so they can be fetched again. Section 18 lists the bindings that changed.

**Not tracked anywhere else:**

- Disposition rows that are stale: 1, 45, 49, 53, 56, 60, 61, 72, 75; perhaps also 40, 50, 73 and 88.
- Disposition rows that are missing: 63-65 and 78-172. There are 172 bindings. `source-dispositions` fails until this is done; that is expected.
- The opening column of one witness on Hebrews 1:1 was read in machine text only.
- Theodore of Mopsuestia and the Greek catenae on Titus were not looked for. Passages on the feast of the Holy Name were not opened.

## Next step

1. `source-registration` 0. Theophylact (PG 123 and 125) needs an edition record before his leaves can be registered, and the study may not quote him
   until then. Register the other leaves. Make checked passages for the places the study is likely to quote: Bernard, *In Circumcisione* I.4,
   II.2-3, III.3; Sicard, *Mitrale* V.7; Bernold, *Micrologus* 39; Berno on the Introit. End with one full
   `source-library validate`.
2. `research-preflight`, then a cold `research-review` 0.
3. Study, concise study, homily, build, web, publication.

## Owed when the guide lands

- Augustine on Psalm 97.1-4 is registered twice, here and in the 1962 Nativity guide. Keep one record.

## Two ways to resume

**A. Continue the run.** Put the saved run record at `build/tpt-runs/929f8f74a4c63973/`, on the branch **or on `main`**. This is the only one of the
unfinished Claude runs that `main` can continue as it stands: both are at version 26 with identical workflow files. On a copy, the engine loaded the
record against `main` and accepted its workflow. Advancing was not tested. The leaf and its shared source changes must be there
too. If `main` moves to a later workflow version, this route closes, except on the branch.

**B. Seed a new version 26 run on `main`.** Little is lost: only context and research would be repeated, and no review has been held.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. On the branch this leaf has only the one-line placeholder. Before seeding, put back a one-line `main.tex`: `% Proper-study source owner reserved; author-study supplies the document.` For route A on `main`, put the same line back before continuing.
