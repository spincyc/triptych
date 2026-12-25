# Fourth Sunday of Advent, Year B, Spanish (United States)

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b/` |
| Branch | `feature/claude/propers/spanish-advent/fourth-sunday` |
| Commit | `cecad912c16f8db860c0705094770980de38dc71` |
| Earlier commits of the guide | `7670a55122` (sources) |
| Workflow run | `86728406da1ee331`, `proper-study` version 23 |
| Stage reached | `research-preflight`, iteration 3: the gate has not been run |
| On `main` | no part of the guide |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

The Sunday, 20 December 2026, has passed, so there is no date to meet. When to finish it is the maintainer's choice.

## Reviews

`research-review` was held three times (0, 1, 2) and asked for changes each time. No study has been written.

**Risk.** Three failed rounds are used: one repeated a finding and two found only new ones. The run stops after four of either kind, or ten in all.
The working ledger treated `research-review` 3 as the last this run could afford. A new run starts from zero.

## Open findings

**Tracked**, in full, in `evaluations/blocking-findings-v1.toml`:

- `RES-SPA-TA-001`, blocking: at Psalm 88:2 the Torres Amat print has «A hijos» without the accent. Research and source registration, iteration 3, repaired it
  with new collation and correction tables, and bindings 31 and 32 point to them. No review has confirmed it.
- `RES-SPA-CTX-001`, advisory: the context said the text was not collated. Addressed.

**Not tracked anywhere else:**

- The header of `research/renderings.toml`, about lines 106-109, still says that the cumulative table records Psalm 88:2 as agreeing with the print. The
  corrected table says that it differs. Only a research pass can change this file. **Settle it before the next review**, which
  would otherwise find it.
- Rows left deferred include Lapide on Isaiah 7:1 and on Luke 1:38: no edge to the verse, and the text is cut short.
- The web text of Cyril used here changed at its host after it was registered. This is recorded.
- The rights in the PDF of the third volume of the Spanish *City of God* of 1893 were not settled, so it was not kept.
- Other Spanish guides that quote Torres Amat at Psalm 88:2 should be checked for the same accent.

There are 153 bindings and 182 disposition rows: 91 admitted, 45 deferred, 38 not commentary, 8 leads.

## Next step

1. A small research pass to correct the header of `research/renderings.toml`.
2. `source-registration` if a pin changes, `research-preflight`, a cold `research-review`.
3. Study, concise study, homily, build, web, publication.

## Owed when the guide lands

The source-family ledger refresh, the source inventory (refresh, classify, check) and the source check.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/86728406da1ee331/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 23 run as soon as the workflow files change. The run then goes on at `research-preflight`, but the header above is still wrong, and one more failed review may stop the run.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.
Loading the record and recompiling the current packet were tested on a copy, and the packet hash was the same.
Advancing the run was not tested.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. **This is the better route here:** no review has passed, so nothing accepted is lost, the header can be corrected in the new research stage, and the counters start again.
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. On the branch this leaf has only the one-line placeholder. Before seeding, put back a one-line `main.tex`: `% Proper-study source owner reserved; author-study supplies the document.` 
