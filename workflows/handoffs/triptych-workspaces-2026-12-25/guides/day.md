# Christmas, Mass during the Day (years A, B, C), English

State on 25 December 2026. Paths are from the repository root; short paths are from the leaf.

| | |
| --- | --- |
| Leaf | `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-day/` |
| Branch | `feature/claude/propers/christmas/day` |
| Commit | `f1b0247581b8ff2d3ceb120c9316010521ab3512` |
| Earlier commits of the guide | `cc2df38ddf` (sources) |
| Workflow run | `eee861d17127ce09`, `proper-study` version 24 |
| Stage reached | `resolve-context`, iteration 0; only the scope gate has run. An earlier run, `3bc815e717e2b6c9`, stopped before `research-review` 0 |
| On `main` | no part of the guide |

The branch and the saved run record are only in the workspace `triptych/main`: see the [overview](../README.md#branches-that-hold-unfinished-work).

## Reviews

None has ever been held, and there is no findings file. In the earlier run, context, research, source registration and
`research-preflight` passed. There are three interpretations (the Word seen, the child who is king, born of God), 330 bindings and
359 disposition rows: 222 admitted, 79 deferred, 57 not commentary, 1 lead. No study has been written.

## The open task: remove the archived readings page

**Not tracked anywhere else.** The research rests in many places on an archived copy, dated 13 November 2025, of the U.S. bishops' readings
page for this Mass. The live page refused the request (HTTP 403). The maintainer decided on 25 December that this copy comes out.

The rule:

- Do not fetch, look for or reconstruct that copy, or any other state of the page, in English or Spanish, from any archive or mirror. The library
  also registers a state of 16 December 2026. Nobody read it for this guide, so do not cite it.
- Every fact the copy supported now rests on a source that was really read, or it goes. Say once in each record that needs it that the
  live page refused the request and was not read.
- The *Ordo lectionum Missae* of 1981, no. 16, was read on the page image. It gives the readings, the psalm with its response at verse 3c, the
  Alleluia verse without a citation, and the two forms of the Gospel. The national calendars give the readings, the forms and
  the number.
- The wording of the U.S. Lectionary has therefore not been read at all. Every statement about the United States text, the proclaimed
  reading or the response as sung in the United States must go or be restated from texts that were read. Say once that the
  guide does not know how the proclaimed English differs from its study text. Check each argument that leaned on such a statement.
- The U.S. **Missal** is another book. It was read, and statements about it stand.
- Do not write the history of this decision into the guide's records.

Known places, not a complete list; read every record of the leaf through:

| Stage | Files |
| --- | --- |
| `resolve-context` | `research/context.md` near lines 16-18, 82-87, 124, 126, the boundary checks, 234, 299, 346; `propers/verified.md` near 11, 189, 274; `instance/manifest.md` near 53; this Mass's row in each table of `propers/registry/` |
| `research` | `research/scope.md` section 2.2 and near 395-396, 418; `research/interpretations.md`, for example on Hebrews 1:6 and John 1:13; `research/chronology-inputs.toml` near 17 and 79, and all that is generated from it |
| `source-registration` | `research/source-bindings.toml` near 2402 (binding 300); the row `usccb-readings-page-2025` in `research/source-dispositions.toml`; the numbers of all later rows; the source record `src/sources/works/united-states-conference-of-catholic-bishops/daily-readings/editions/2025-11-13-page-for-2026-12-25-day/`, to be deleted |

The chronology record pins `propers/verified.md` by hash, so regenerate it after the change.

## Next step

Do the removal through `resolve-context`, `research` and `source-registration`, then `research-preflight`, then the first cold `research-review`.
The reviewer opens no state of the readings page. Three captures of chapters II, VII and VIII of the General Instruction, which are
records of `main`, stay bound, and the reviewer does not download them. The guide's other recorded sources may be downloaded again.

## Owed, and known limits

- The printed U.S. Lectionary, no. 16, has not been seen.
- The Würzburg and Murbach lists, the antiphoner in PL 78 and the Ambrosian Missal were read in machine text only. No Greek
  witness for *Dies sanctificatus* was found.
- Places the interpretations use that have no checked passage yet: Augustine, sermons 187.4, 189.3, 190.2 and 194.4; Leo, sermon 25.2;
  Ephrem, *Nativity* II and XV; Bonaventure and Aquinas on John.
- The library's records for Cyril of Jerusalem's *Catecheses* and for Guéranger's *Liturgical Year* name a second, collective author,
  which does not resolve in the author registry. No passage from either can be admitted until that is mended.
- The author registry lacks Tertullian, Cyprian, Novatian, Lactantius, Cassian, Dionysius, Aphrahat, Nicetas, Gertrude, Newman, Haydock,
  John of the Cross and Benedict XVI.

## Two ways to resume

**A. Continue the run on its own branch.** Check out the branch. Put the saved run record at
`build/tpt-runs/eee861d17127ce09/`. Do not merge or rebase `main` into the branch first: `main` is at version 26, and the
engine refuses a version 24 run as soon as the workflow files change. Little is gained: the current run has passed only its scope gate, and its record was not in the copies saved on 24 December.
When the run is accepted, carry its commits to `main` by cherry-pick, in order. Three accepted Claude guides landed that way.
This record was not tested on another checkout.

**B. Seed a new version 26 run on `main`.** Use this if the run record or the branch is gone. **This is the better route for this guide**, since every stage from `resolve-context` on has to be done again in any case.
The review counters start again at zero. Every stage runs again, the four cold reviews included. Never edit the
old run's files to make them fit version 26.

While the guide is unfinished, `main.tex` must not be in the leaf on `main`: the site build takes a leaf with `main.tex` for a
finished publication and fails. On the branch this leaf has only the one-line placeholder. Before seeding, put back a one-line `main.tex`: `% Proper-study source owner reserved; author-study supplies the document.` 
