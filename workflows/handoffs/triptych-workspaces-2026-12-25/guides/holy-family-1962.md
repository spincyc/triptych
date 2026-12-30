# Holy Family, 1962 Missal, English

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/1962/propers/temporal/11-holy-family/` |
| Branch | `feature/triptych/propers` |
| Commit | `e09748423a7f74ed62ca3b5597557716c35b56dc` |
| Earlier commits of the guide | `1f24b29f3c`, already on GitHub, holds the same leaf with its placeholder `main.tex` |
| Workflow run | `a6bf0c92ed8c49e4`, `proper-study` version 23 |
| Stage reached | `source-registration`, iteration 0: packet sent out, no result |
| On `main` | the same research as on the branch, without `main.tex`, since 26 December. Work from `main` |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

The Mass falls on 10 January 2027. No other branch worked on this guide after `1f24b29f3c`. The branch also has a tracked note on it,
`workflows/handoffs/claude-christmas-propers-2026-12-23/t11.md`.

## Reviews

None in this run. Context and research passed as author stages. The research has 98 bindings and four readings. An older version 22 run
(`cc7705b5ed2c972f`) had one `research-review`, which asked for changes. No study has been written.

## Open findings

**Tracked, but older than the present research.** `evaluations/blocking-findings-v1.toml` holds the version 22 review:

- `RES-001`, blocking: Cyril and Bede were set against each other at Luke 2:52 on a point they share.
- `RES-002`, blocking: Bellarmine was made to read the house of Psalm 26 as the Church in this life. He reads it only as heaven.
- `RES-003`, blocking: two phrases were put in quotation marks as Chrysostom's and are not in the bound translation.
- `RES-004` to `RES-006`, advisory: who says "first" at Luke 2:49; Bede on Proverbs 23:25; the rule behind the Gloria.

The research was redone on 23 December. A text search suggests that `RES-003`, `RES-005` and `RES-006` are repaired: the two phrases are gone, Bede's son
is the baptised believer, and the Breviary rule is cited (`research/scope.md` section 14). The other three were not checked, and no review has confirmed any. Check
all six before the next review.

**Tracked, as work for the next registration**, in `research/scope.md` section 16.2, with address, size and SHA-256 for each file:

- Register Bede, *Hom.* I.12 (PL 94, cols. 63-68, leaves n37-n39), with checked passages on Luke 2:42-52.
- Register Augustine, *Sermo* 51.16-21 and 51.30 (PL 38, leaves n177, n178, n181, n182) under `work.augustine.sermo-51`. The host of its present
  Latin text refused automated access. Binding 56 belongs to *Sermo* 185 and can only be context.
- Register Cassiodorus on Psalms 26 and 83, or drop him. Until then the study may not quote him, and the fourth reading stands without him.
- Checked passages on Luke 2:52 are wanted from Athanasius, *Contra Arianos* III.51-53, and John of Damascus, III.22 (bindings 58 and 59).
- Confirm disposition rows 55-98, which are provisional: 39 admitted, 5 deferred.

**Also open, tracked in `scope.md`:** John of Damascus has no row in `author-standing-v1.toml`, so he carries no reading. Bede on Luke 2:22 (PL 92, col. 341) and
the leads of sections 3.1 and 10 are unread.

**Shared records with faults:** `propers.yaml` gives the Holy Family registry number 44 where it is 11; one incipit is spelled *coelestibus*; three provenance rows cite the
Pustet Missal of 1862, which does not have this Mass. The formulary query was not run again.

Nothing of substance is known only outside Git.

## Next step

Seed a new version 26 run. Repeat context and research quickly from the existing records, do the registration above, then `research-preflight` and the first
cold `research-review`.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/a6bf0c92ed8c49e4/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 23 run as soon as the workflow files change. Little is gained: only context and research had passed. Checked on 30 December: the engine refuses this record on the branch too, because the workflow files there have changed.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. **This is the right route for this guide.**
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. The placeholder was removed from this leaf in the last commit for that reason. Before seeding, put back a one-line `main.tex`: `% Proper-study source owner reserved; author-study supplies the document.` 
