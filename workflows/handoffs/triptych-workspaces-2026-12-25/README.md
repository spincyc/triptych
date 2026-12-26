# Handoff: all Triptych workspaces, 25 December 2026

All Triptych work resumes in one place: the maintainer's `wt` workspace
`triptych/main`. The other local workspaces are to be deleted. This says where
each one stopped and what to do next. Checked against `main` at `404b8b8039`.

The workspace holds a clone, `spincyc/triptych`, with every unfinished branch
below, and a folder `resume/` beside the clone with what cannot go into a public
repository. **Neither is on GitHub.** `wt tidy` leaves `resume/` alone; it
deletes everything under `.scratch/`.

## Where each workspace stands

| Workspace | State | Next | Note |
| --- | --- | --- | --- |
| Claude propers, Claude Spanish | **Nine guides unfinished**, on branches | Publish Holy Family, Year B, for 27 December, then Dawn | [Claude](claude-propers.md) |
| Codex propers | **Six guides unfinished**; corrections to 54 published files not reviewed | Bring over the commentary additions, then seed five runs | [Codex](codex-propers.md) |
| Catena | Published; the closing commit was never made | Apply the patch, then add the ledger entry | [Catena](catena.md) |
| Missal reader | Published; decisions are waiting | Look at the live site in all three Missals | [Missal reader](missal-reader.md) |
| Gemini propers | Finished | Add the missing entry to `PROJECT-WORK.md` | [Gemini](gemini-propers.md) |
| Magnificat, two advent-puzzle clones | Finished | Nothing | [Catena](catena.md#magnificat-icon-featuremagnificat) |

## Branches that hold unfinished work

They are local branches of the clone in `triptych/main`. They are not on `main`,
because the site builder fails on a guide that is half written.

To go on with a guide, give its branch a checkout of its own and put its run
record there. For Holy Family, Year B, from the root of the clone:

```sh
git worktree add .scratch/holy-family-b feature/claude/propers/christmas/holy-family-b
mkdir -p .scratch/holy-family-b/build/tpt-runs
cp -a ../../resume/run-records/87e69df1bbc191a8 .scratch/holy-family-b/build/tpt-runs/
```

Tested on 25 December: `tools/tpt proper-study <guide> replay 87e69df1bbc191a8`
gives the recorded packet hash. Commit there often: `wt tidy` deletes the
checkout, but not the branch.

The checks need the pinned Python packages; any other Markdown makes them fail.
`main` and every branch below pin the same versions, so one environment serves
them all. From the root of the clone:

```sh
python3 -m venv ../../.scratch/venv
../../.scratch/venv/bin/pip install -r requirements-public-alpha.txt -r requirements-tools.txt
export PATH="$PWD/../../.scratch/venv/bin:$PATH"
```

| Branch | Commit | Note |
| --- | --- | --- |
| `feature/claude/propers/christmas/holy-family-b` | `d0498adbdbb5067081ac9511075bd2e36f7f5132` | [note](guides/holy-family-b.md) |
| `feature/claude/propers/christmas/dawn` | `f4dc5e2a4be82f22c2acc01a98199ce7fa4d7c20` | [note](guides/dawn.md) |
| `feature/claude/propers/christmas/nativity-1962` | `14c33a883fb3018abc7f7d9beb3cc0f89012673a` | [note](guides/nativity-1962.md) |
| `feature/claude/propers/christmas/night` | `1d046965af16d5dc7375c2ee578cf04edf228774` | [note](guides/night.md) |
| `feature/claude/propers/christmas/octave-1962` | `61af6e0655341e8d0984e3e110d10c775da1e39d` | [note](guides/octave-1962.md) |
| `feature/claude/propers/christmas/day` | `f1b0247581b8ff2d3ceb120c9316010521ab3512` | [note](guides/day.md) |
| `feature/claude/propers/spanish-advent/third-sunday` | `f3fb330f1e83c6c9621ff49335dbd171959d3049` | [note](guides/spanish-advent-3.md) |
| `feature/claude/propers/spanish-advent/fourth-sunday` | `cecad912c16f8db860c0705094770980de38dc71` | [note](guides/spanish-advent-4.md) |
| `feature/triptych/propers` | `e09748423a7f74ed62ca3b5597557716c35b56dc` | [note](guides/holy-family-1962.md) |

## Decisions for the maintainer

1. The participation-aid review had to be complete before 29 November and is not
   recorded. Only the maintainer can accept it.
2. The site measured 848.5 MB against a limit of 850 MB. Raise the limit or trim
   the site before the next sizeable addition.
3. Publish the option lists of the 1981 Lectionary, the twenty prayers of
   1932-1950, and the 350 Latin titles of the 2002 Missal?
   [Missal reader](missal-reader.md#decisions-for-the-maintainer)
4. Publish Haydock's notes on 28 books? [Catena](catena.md)
5. Go on with the Codex corrections to published guides?
   [Codex](codex-propers.md#corrections-to-published-guides)

## Kept outside Git

In `resume/` of the workspace. Its README lists the files.

| Folder | Needed for |
| --- | --- |
| `run-records/` | Going on with a Claude guide on its own branch. **Without them Holy Family B and Dawn lose four accepted reviews each.** |
| `packs/0030-vigil-nativity/` | Eight page images and a PDF behind guides on `main` |
| `packs/0036-dawn/` | Four page images of the Dawn branch, which no record of `main` declares yet |
| `octave-1962-images/` | The next step of the 1962 Octave, source registration |
| `missal-reader-held/` | Decision 3: two patches and the lists of near matches |
| `saved-sources/` | 405 pages and books that source records name by hash, from sites that may change. Never publish them. |
| `catena/`, `codex-log/` | The Haydock transcription, for decision 4; the Codex coordinator's log |
| `gemini-reviews/` | The full text of two reviews that `main` has shortened |
| `claude-log/` | The coordinator's log, briefs and reports behind the guide notes |

**Evidence packs.** `src/sources/artifact-delivery.json` names 25 packs as
offline only. The ten public ones were checked on GitHub on 25 December and match
their hashes. Of the 25:

- 13 were found and match their hashes: 0030 (two), 0031 to 0034, and seven
  earlier ones. None of them is on GitHub.
- `0011-05e4f8d0` was not found, but Git holds all its files.
- `0017-fc34acbc` and `0018-fd655a82` were found by name and size in a backup of
  24 November.
- **Nine were not found:** `0012-f0a3cc74`, `0012-04d04fc3`, `0014-4cec21bc`,
  `0015-89abd362`, `0024-9a044d88`, `0024-b69ee2a9`, `0029-168430dc`,
  `genesis-rb8316-0001-619626b5` and `rabanus-prael-1532-0001-185acbaa`. Eight of
  their files have no recorded address. They were missing before this clean-up.
