# Christmas, Mass at Dawn (years A, B, C), English

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn/` |
| Branch | `feature/claude/propers/christmas/dawn` |
| Commit | `f4dc5e2a4be82f22c2acc01a98199ce7fa4d7c20` |
| Earlier commits of the guide | `4e5c4a309a` (study), `02cfff26ce` (concise study), `914c3d4375` (sources) |
| Workflow run | `7fee0ad035669186`, `proper-study` version 24 |
| Stage reached | `generate-web`, iteration 0: nothing converted yet |
| On `main` | no part of the guide |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

## Reviews

All four content reviews passed: `research-review` 1, `study-review` 1, `synthesis-review` 1, `homily-review` 2. `build-artifacts` and
`artifact-gates` passed too. No blocking finding is open and no review attempt is at risk. **This guide and the Holy Family,
Year B, are the two nearest to publication.**

A check of the bytes on 25 December showed that all four accepted reviews still match the branch, and that every file they cover is
committed.

## Open findings

**Tracked**, in full, in `evaluations/blocking-findings-v1.toml`: 18 advisories, none blocking. The one that is a plain error of fact is
`STU-013`: section 85, lines 19-20, takes 21 November 2027 for the end of the liturgical year. That is only its last Sunday; the year
ends on 27 November. The others: `RES-13` to `RES-16`, `STU-012`, `STU-014` to `STU-016`, `SYN-010` to `SYN-014`, `HOM-015` to `HOM-018`.
Changing the study, concise study or homily makes its accepted review stale, so decide first whether an advisory is worth a new
cold review.

**Not tracked anywhere else.** `research/production-review.md` was checked against the guide: 223 statements, 6 of them wrong. They
still stand in the file:

1. Lines 163-164 say that the page count is unproved because the homily has no entry file. That reason is out of date: `homily.tex`
   exists and the print tool has built from this leaf. What is true is that no print of the full study has been asked for since.
2. Lines 60-61 say that no author is cited who is not in `source-bindings.toml`. That holds for the exposition only. The date appendix
   and the references also cite the Catholic Encyclopedia (Corbett, Souvay, Prat), Haydock, the NAB introductions and the
   Biblical Commission's responses of 1912. These come in through `research/chronology.toml` and are not among the 272 bindings.
3. Lines 202-203 report that the speech calls the brightness in the field a light. It no longer does: it speaks of the brightness of
   God and keeps "light" for Christ. The statement also conflicts with line 287.
4. Line 222 says that the psalm and the antiphon may be replaced. Since iteration 2 the speech mentions no Entrance Antiphon. Its
   removal is also missing from the list at lines 294-295.
5. Lines 226-229 say that the note tells whose the link is between the dawn and the man made just while it was still dark. The study makes this
   link, but the homily's note (`homily/90-note.tex`, lines 34-36) calls it the homily's own step. Record and note disagree.
6. Lines 118-122 describe the fifth point (`STU-016`) as one kind of fault. It was three separate sentences: one closing restatement, one
   phrase repeated from an earlier section, and one comparison credited to the Gospel that the study itself draws.

Statements in the same file that nobody can check from the repository: comparisons made by eye (lines 151-157, 166-167, 172, 184-187, 241-242,
271-272, 299-303) and claims of rereading (236-239).

## Next step

First correct the six statements in `research/production-review.md`. No accepted review covers that file. Then:

1. `generate-web`: convert only the full study, run `snapshot-web`, convert a second time and compare the two, and read the
   page against the TeX. The only tracked change is `research/web-artifact.json`.
2. `web-review`, cold.
3. `install-publication`. Add the library entry, and in the Spanish library page change the Claude cell of the same row to
   `Previsto · [en inglés](…)`, or `public-alpha check` refuses the guide.
4. `publication-gates`. Run its commands by hand first and advance only when all pass. They read every guide in the checkout
   and fail on unfinished siblings that have `main.tex` and no `web-edition.toml`; that is not a fault of this guide, but a failed
   gate can send the run back several stages. Move those siblings aside for the gate and put them back straight after.
5. Archive the run and write `CYCLES.md`. Do not put the trailer `Edition-Revision: none` on a commit that has guide text.

## Owed when the guide lands

- The rows for this Mass in `propers/registry/formula-dispositions.md` and `occurrences-2026.md` still name the bishops' readings page.
  That page was withdrawn from the guide, which rests on the *Ordo lectionum Missae* of 1981, no. 15, alone. Correct the rows.
  The registry files were also changed by the Night and Day branches. Merge by hand.
- Four page images that Git ignores belong to source records of this branch: leaves 102, 103 and 104 of the Pustet Missal of 1862, and
  leaf 67 of Wilson's *Gregorian Sacramentary* of 1915. Their records hold the SHA-256. The strict source build needs the
  files in place.
- Look again at Morin leaf n057 and PL 30 leaves n248 and n254 for the same reason.
- The date page was brought back to two pages by a `preamble` under `[document.synthesis]` in `publication.toml`. Do not edit the
  generated date page by hand.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/7fee0ad035669186/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 24 run as soon as the workflow files change. All four accepted reviews stay valid there. **This is the right route for this guide.** Copied onto `main`, the leaf would lose its accepted research review, because 13 shared files that the review covers differ there; final acceptance would then be refused even with the version 24 workflow files put back.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.
Loading the record and recompiling the current packet were tested on a copy, and the packet hash was the same.
Advancing the run was not tested.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. All accepted reviews would have to be earned again.
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. This leaf has a real `main.tex`, not yet published. Keep it on the branch until the run is accepted.
