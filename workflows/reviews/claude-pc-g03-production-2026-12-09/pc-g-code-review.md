# Independent code review of the `PC-G` family

Commit reviewed: `0f7fffa893` ("Add the PC-G family of General Calendar
solemnities that never replace a Sunday"), against its parent `3287877391`
and nothing later. Reviewer: a fresh Claude agent that had not written the
change. Disposition: **PASS**, no blocking findings, three advisories.

## Findings

| ID | Where | Severity | Finding | Disposition |
| --- | --- | --- | --- | --- |
| CR-PCG-001 | `src/index/` | advisory | The registry and resolver are reader-index inputs, so `tools/corpus-index check` reports stale reader derivations after the commit (it is a Pages gate). | Owed: refresh the corpus and reader indexes in a follow-up commit before the work lands, with `--full` after any merge. |
| CR-PCG-002 | `scripts/_proper_study.py`, `scripts/_workflow.py` | advisory | The registry and `scripts/_proper_chronology_inputs.py` are sealed research-review inputs. A postconciliar run on another branch that is already past research review will see them as changed when it takes this commit. The tracked chronology snapshots still name the old registry digest; the chronology-currency gate passes before and after. | The `PC-G03` run is seeded on top of this commit. Other lanes' active postconciliar runs are to be checked before this reaches `main`. |
| CR-PCG-003 | `scripts/_proper_study.py` (`postconciliar_shared_owner`), `tools/tests/test_workflow_proper_study.py` | advisory | Research binding accepts any `general-calendar/shared/formularies/<stem>` owner the edition row names without comparing the stem to the registry; only chronology's disposition check refuses a sibling owner. `PC-R` has the same gap, so the extension skipped no `PC-R` guard. The added `PC-G` owner case passes on the parent too. | Not changed in this work: it predates `PC-G` and chronology already refuses the mismatch before acceptance. |

## What was verified

- All 221 registry keys resolve in their own family and are refused in the
  other; a `PC-G03` slug under `temporal/` or `ritual/`, cycle, Sunday,
  Vigil and Day suffixes, `PC-G00` and `PC-G04`, the keys `PC-G03-A` and
  `PC-G03-ABC-O-SUNDAY`, and other parents' formulas against the `PC-G03`
  leaf are refused.
- Edition dispositions that are Qualified, duplicated, mis-slugged, name a
  sibling owner, escape with `..`, use a symlinked owner or lack the owner
  are refused; Adopted and Published are admitted. `PC-S`, `PC-T`, `PC-R`
  and the `PC-R08` fork are unchanged.
- Only `scripts/_proper_chronology_inputs.py` and `tools/source-inventory`
  filtered by family letter; every other consumer goes by path.
- No pipeline, fragment or schema bytes changed; `workflows/OPERATOR.md` is
  outside the workflow digest, so no version bump is needed.
- Tests on the five touched files: 95 run with 5 errors at the parent, 104
  run with 99 passed and the same 5 errors at the commit (all 5 need the
  browser-product cache, then unbuilt). All 9 new tests fail on the
  parent's code; with the new registry text but the old code, 8 still fail.
- Registry counts 184 + 3 + 2 + 16 + 3 = 208 (214 with the 22-target
  shape), working inventory 214 or 220; no identity renumbered or reused;
  slugs follow the U.S. Missal titles as `PC-R01` and `PC-R05` do; of the
  fixed-date General Calendar solemnities exactly these three belong to
  neither `PC-S` nor `PC-R`.

Not checked by the reviewer: tests needing the browser-product cache, the
full deployment-source gates and site build, other branches' runs, and the
Missal and Lectionary titles against fetched pages.
