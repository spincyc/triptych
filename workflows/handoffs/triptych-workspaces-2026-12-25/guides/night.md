# Christmas, Mass during the Night (years A, B, C), English

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-night/` |
| Branch | `feature/claude/propers/christmas/night` |
| Commit | `1d046965af16d5dc7375c2ee578cf04edf228774` |
| Earlier commits of the guide | `23df2f43b9` (research, iteration 4), `9151c7daf4` (study), `a2e64854b4` (sources) |
| Workflow run | `0415b4d7173bfca7`, `proper-study` version 24 |
| Stage reached | `source-registration`, iteration 4: packet written, no work done |
| On `main` | no part of the guide |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

## Reviews

| Review | Result |
| --- | --- |
| `research-review` 3 | PASS. Research changed after it, so it must be repeated |
| `study-review` 0 and 1 | CHANGES_REQUIRED both times |
| `synthesis-review`, `homily-review` | not reached |

Used at `study-review`: two failed rounds. Limits per review: 4 rounds that repeat a finding, 4 in a row that find only new ones,
10 in all.

## Open findings

**Tracked**, with the full problem and required result, in `evaluations/blocking-findings-v1.toml`:

- `STU-CASSIODORUS-PSALM`, blocking, open in the text. Sections 30 (lines 13, 36-38) and 90 (line 95) say that Cassiodorus takes
  Psalm 95 of the end of the world only. He counts it among the psalms on both comings (his sections 2, 4 and 8); only at
  verse 13 does he hear the judgment alone.
- `STU-CASSIODORUS-RECORD`, blocking. Research iteration 4 repaired it. The file still lists it because no review has looked since.
- `RES-015` and `RES-016`, advisory. Research iteration 4 repaired both.
- `STU-FORMA-GLOSS`, advisory, open: the Latin word *forma* is never put into English (sections 00 line 76, 05 line 211, and
  20, 30, 40, 50).
- `STU-FOLLOWED-HERE`, advisory, open: two sentences report the study's own procedure (20 line 52, 40 line 32).
- `STU-SIGN-WORDING`, advisory, open: section 10 line 106 should say that the sign is not a miracle.

**Not tracked anywhere else.** Research iteration 4 left these instructions for the author:

1. Section 30, line 13 is false. Say that Cassiodorus counts the psalm among those on both comings, that its first part announces
   the coming in the flesh, and that at the last verse he hears only the judgment. Lines 13-17 are right about verse 13.
2. Section 30, lines 36-38 are false. If he is right about the last verse, the psalm goes from the birth to the judgment.
3. Section 90, line 95 must cite his sections 2, 4, 8 and 17-18, not verse 13 alone.
4. Section 20, lines 49-50 set Guéranger against Aquinas and Rupert without qualification. He gives the first Mass to the birth in
   the flesh (p. 185), but in the same Mass he also hears the eternal birth (pp. 188 and 192).
5. Optional. Section 30, lines 19-26 are right about Augustine at 95.14; 95.4 may be added, and then cited in section 90.
   Section 30, lines 28-34 may add Bernard's first Christmas sermon, p. 383, on this verse. Section 90, line 34 may name Bernard
   beside Augustine and Benedict XVI. Section 40, lines 104-106 may add Benedict XVI's homily of 2007. Section 50, lines 30-37
   are right.

## Next step

1. `source-registration` 4, a small pass with nothing new to register. Reread bindings 57 (Guéranger), 60 (Bernard's Christmas sermons),
   131 (the *Expositiones* on Psalm 95) and 385 (Benedict XVI, 2007), and renew their pins. Write disposition rows for
   389 (Cassiodorus on Psalm 95: 95.2, .4, .7, .8, .15, .16, .17) and 390 (Augustine, *Enarrationes*, part 10: 95.1, .4-.8, .10, .11).
   There are 390 bindings. `source-dispositions` stops at binding 57 until this is done; that is expected. Check that no older row
   on the same commentaries draws a view of the whole psalm from one verse. The older Cassiodorus row on verse 13 stays.
2. `research-preflight`, then a cold `research-review` 4.
3. `author-study` 2 with the findings and instructions above, `study-preflight`, a cold `study-review` 2.
4. Concise study, homily, build, web, publication.

## Owed when the guide lands

- The shared Nativity formulary record needs this Mass's row and collation. Its finding 8 is wrong on one point: Sicard, *Mitrale* V.5, is
  older than Durandus, and for the Vigil's Alleluia verse 4 Esdras 16:53 is nearer than Zechariah 3:9.
- `propers/registry/` (README, formula dispositions, occurrences) was also changed by the Dawn and Day branches. Merge by hand.
- `author-standing-v1.toml` has no row for Benedict XVI, Leo XIII, Newman, Bruno of Würzburg, Cassian, Tertullian or Aphrahat.
- Possible duplicate source records with other guides: Sicard PL 213 leaves n113 and n114, Durandus 1612 leaves n49 and n50, Bernard
  (Dublin 1921).
- Not reread in research 4: Cyril of Jerusalem 15.1-2, Cassian 2.4, Maximus 10-11, homily III.31 in PL 94, Bede I.6-7,
  Chrysostom on John 11-12, Augustine's sermons 185-196, Bonaventure, Justin 35.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/0415b4d7173bfca7/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 24 run as soon as the workflow files change. The run then goes on at `source-registration` 4.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.
Loading the record and recompiling the current packet were tested on a copy, and the packet hash was the same.
Advancing the run was not tested.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. Start from the leaf as it is on the branch, and give the research and study authors the lists above.
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. This leaf has a real, unfinished `main.tex` on its branch. Leave it out of any copy placed on `main`, and keep the branch for it.
