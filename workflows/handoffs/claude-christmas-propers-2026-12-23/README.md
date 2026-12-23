# Handoff: Claude's Christmas propers, 23 December 2026

Work stopped at the maintainer's request on 23 December 2026. Everything done
so far is on `feature/triptych/propers`. **No study, concise study or homily
has been written yet, and nothing here is accepted.** What exists is research
for seven of the twenty guides, and faster source checks.

## The assignment

The maintainer asked for all twenty guides: the 1962 Missal and the Novus Ordo,
in English and Spanish, for the Vigil of the Nativity, the Nativity, the
Octave, Mary, Mother of God, and the Holy Family. Each is one `proper-study`
run (workflow version 23) that yields an expansive study, a concise study and a
homily. The instruction for finished work was to push to `main`. The commit
that authorizes publication as each guide is accepted is `3984e5fea1`; the
scope is in `PROJECT-WORK.md` and `guidance/liturgy/propers-production-plan.md`.

| Guide | Date | English | Spanish |
| --- | --- | --- | --- |
| 1962 Vigil | 24 Dec 2026 | `t05`: research review next | not started |
| 1962 Nativity, three Masses in one guide | 25 Dec 2026 | `t06`: rerun the research gate | not started |
| 1962 Octave | 1 Jan 2027 | `t08`: finish research | not started |
| 1962 Holy Family | 10 Jan 2027 | `t11`: source registration next | not started |
| Novus Ordo Vigil | 24 Dec 2026 | `s05v`: rerun the research gate | not started |
| Novus Ordo Night, Dawn, Day | 24-25 Dec 2026 | not started; they wait for `s05v` | not started |
| Novus Ordo Holy Family, Year B | 27 Dec 2026 | `s06b`: rerun the research gate | not started |
| Mary, Mother of God | 1 Jan 2027 | `s07`: research review next | not started |

The first guides are due on 24 December. As things stand they will be late.

## Where each run stopped

The `.md` file named for each run holds its stage notes: what was found, what
was registered, and what the next stage owes.

- **[`t05`](t05.md)**: the research gate passed. The review was dispatched and
  stopped within minutes, with no result. Dispatch it afresh.
- **[`s07`](s07.md)**: the same; its review had run longer but reported
  nothing. Dispatch it afresh.
- **[`s05v`](s05v.md), [`s06b`](s06b.md)**: registration passed; the research
  gate was stopped partway. Run it again.
- **[`t06`](t06.md)**: the gate failed only on
  `GATE-SOURCE-PROJECTION-CURRENT`, and sent the run back to source
  registration, pass 1. The projection has since been regenerated in its
  worktree. Submit pass 1, then run the gate.
- **[`t08`](t08.md)**: research is written and a result file exists, but
  `commentary-work-index discover` had been skipped. The worker was rerunning
  it when stopped. Finish that search and update the result before submitting.
  Registration then owes disposition rows for bindings 1, 45, 49, 53, 56,
  63-65, 72, 75 and 78-95, so its `source-dispositions` check fails until then.
- **[`t11`](t11.md)**: registration had fetched pages for Bede *Hom.* I.12 and
  Augustine *Sermo* 51 but had written nothing. Start that stage again.

## Continuing the runs

On the machine that did this work, the workspace's `.scratch/runs/<run>` holds
a worktree for each run on the local branch `run/<run>`, with its ledger in
`build/tpt-runs/<run id>/`. `tools/tpt proper-study <document> status` reads
it. All seven branches are committed. `.scratch/driver` holds the helper
scripts (`bin/step`, `bin/gate`, `bin/nextbrief`), the notes given to each
stage, and the written briefs. In the stage notes, `driver:` means that
directory; the downloads and receipts they cite there are not in Git.

The ledgers are not in Git. From any other clone, seed a new version 23 run for
each guide and use the leaf's records and these notes as its starting point.

- `research-preflight` needs a current reader projection. Run
  `tools/tpt source-reader structure --strict` after registration, or it fails
  as `t06` did.
- Write and review in separate cold sessions.
- `s05n`, `s05a` and `s05d` start only after `s05v`'s research review passes,
  from a base that has its shared formulary record.
- A Spanish run starts only after its English guide is accepted, with a handoff
  from `scripts/_proper_study.py handoff`.
- `t05`: nine source images are ignored by Git (six new, three from the 1862
  Pustet Missal) and exist only in that run's worktree. They need delivery
  entries before `t05` is published; the command is in its notes.
- `t05`: quote Gregory of Nyssa's two entrances (Psalm 23:7) from the Greek.

## The merge on this branch

The seven runs were merged here so that one branch holds everything. They
overlapped in a few shared records:

- The two Vigil guides registered neighbouring parts of the same third Bernard
  sermon, under two different work records:
  `sermones-in-vigilia-nativitatis-domini` (`t05`) and `sermones-de-tempore`
  (`s05v`). Both are kept. Choose one work record and retire the duplicate.
- Cassiodorus on Psalm 97 (sections 8 and 9) and Psalm 88 (sections 16 and 19)
  was registered by both `t06` and `t08`. `t06`'s wording is kept.
- The Nova Vulgata page of Hebrews was registered by both `s06b` and `s07`.
  `s06b`'s wording is kept, so on this branch `s07`'s source check reports
  `sources[71]` as changed evidence. Reread it and renew that row. It is
  unaffected in `s07`'s own worktree.

**Checked on the merged branch:** `source-dispositions` passes for `t05`,
`t11`, `s05v` and `s06b`; it fails for `s07` and `t08` for the reasons above.
**Not checked:** `t06`'s dispositions after the merge (they passed on its own
branch), the whole-library and whole-Catena validation, and the deploy gates.
`docs/catena-collection.md` and `docs/septuagint-index.md` need regenerating.

## The faster source checks

Three commits, `3aacd2e23a`, `4450b89564` and `3c16118d2f`, let a guide's
checks read only the records it names. Checking one guide's sources went from
over 10 CPU minutes and 3-4.5 GB to 6-8 CPU seconds and about 0.2 GB.

- The old and new results were compared record by record on 11,425 ids and 101
  binding files, with no differences. **The full verdicts of every guide, old
  against new, were not compared.** Do that before this reaches `main`.
- The affected test suites passed, except three `test_document_schema` tests
  that fail the same way without these commits. The suites were not all rerun
  after the last change to `_document_schema._canonical_source_path`.
- `source-reader structure` is still heavy, about 200-300 CPU seconds and 2.2
  GB, and each research gate runs it twice. That is the next thing to improve.
- Whole-library commands overload a small host when several run at once.

## Decisions for the maintainer

These are errors in records that other providers' guides also use. None has
been changed. They are best put to the maintainer as one question.

- `src/sources/calendars/postconciliar/propers.yaml`: at the Vigil, a stale
  note that the antiphons were not read, *Cf.* missing from both, and the longer
  Gospel described as the shorter; at Holy Family B, the psalm and the shorter
  Colossians reading do not follow the U.S. text; at Mary, Mother of God, the
  Preface wording, the antiphon order, and a missing *Communicantes* and
  blessing.
- `src/sources/calendars/roman-1962/propers.yaml`: the dawn Introit lacks Luke
  1:33; Titus 2:11-15 is given whole for the night Mass and the Octave, though
  the lesson stops within verse 15; Holy Family is numbered 44 and should be
  11, and its *coelestibus* incipit needs correcting.
- `roman-1962-proper-latin-provenance-v1.toml`: three Holy Family rows cite the
  1862 Pustet Missal, which lacks this Mass; the Octave's seven scriptural
  elements have no rows.
- `roman-1962-proper-translations-v1.toml`: the English of the dawn Secret was
  made by this project.
- The passage `temporal-octava-nativitatis-domini-orations` names only the
  Secret in its locus.
- The Catena edge for Theodoret, *Quaestiones in Numeros* 11, omits Numbers
  6:22-27; Gregory's *Hom.* 6.1-6 (Latin Wikisource) is entered under two passage
  records;
  Coxe's Psalm 117 has sections under two editions; the English *De
  praedestinatione sanctorum* lacks its translator's name; John of Damascus has
  no author-standing row.

## Before pushing to `main`

A push to `main` deploys the site. Follow `AGENTS.md`: review the outgoing
range, then run `make check-deployment-sources`, `make public-site` and
`public-alpha verify --deployment-target github-pages`, and check the Pages run
afterwards. Archive each accepted run with `tools/proper-study-run-archive`.
