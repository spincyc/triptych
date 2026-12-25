# Catena Omnia, magnificat, and the two advent-puzzle clones

## Catena Omnia (`feature/catena`)

**On `main`:** everything the session committed, as `83628fcc23`: 113,789
passages, 19 commentaries of Bede and Rabanus, the new reading page and search,
and the lower memory use.

**Finished but never committed.** The push went out while the last checks ran,
so the closing commit was not made. Its parts are in [catena/](catena/):

| File | What to do with it |
| --- | --- |
| `catena-finish.patch` | Repairs five outdated expectations in `tools/tests/test_commentary_index.py` and one phone rule in `catena.css`. It applies to `404b8b8039`. The tests were not run there and the page was not looked at. |
| `entry-final.md` | The ledger entry for `PROJECT-WORK.md`. Bring its "Open" list up to date first. |
| `entry-final.toml` | The row `catena-reader-and-data-2026-12-23` for `promised-deliverables.toml`. It marks all requirements as passed; check `reading-page` after the CSS change. |

`guidance/web-data.md` still has calculated site figures. At `83628fcc23` the
site measured 11,754 files and 839.6 MB (557.2 MB compressed). Measure again.

**Next step:** apply the patch, run `tools.tests.test_commentary_index`, look at
`/catena/` at phone width, add the entry and the row, and run
`tools/tpt check-promised-deliverables`.

**Open, confirmed on `main` at `404b8b8039`:**

- 695 groups of passages are published twice. `catena/duplicates.json` names the
  copy to keep in each and says why.
- The note on the Lapide Genesis Latin claims "zero English-in-Latin splices"
  and the Exodus note "100% verbatim". The session found both misleading.
- Gemini's two Holy Family Year B studies still cite Lapide Latin on Ecclus 3
  that has been withdrawn.
- The Source Library shows no notice on a withdrawn translation.

**Open by the session's account, not rechecked:** about 115 Lapide fragments may
hold a reworded clause; Rabanus on Josue lacks its prologue and breaks off at
24:33; 17 Spanish translations are counted as separate passages; the weakest
books are 2 Mach, Neh, 2 Par, Esth and Bar.

**Doubtful Latin.** `catena/latin-doubts/` lists readings the translators of
Bede and Rabanus doubted and how each was rendered. Proved misprints are already
in `catena-text-marks-v1.toml`; these are not proved. A person should look.

**The review of 23 December** in `catena/review-2026-12-23/` describes
`fa82dc30d0`. Much of it has been fixed since. Its coverage report ranks what to
acquire next.

**Decisions for the maintainer:**

1. Publish Haydock's notes on 28 books (11,028 notes, about 4.1 MB)? The
   scripts, corrections and proposed records are in `catena/haydock/`. It needs
   his author-standing row accepted and room under the site size limit. The
   source is the `johnblood` transcription at commit `c35674e763ca`, kept in
   `resume/catena/`; the scripts build the output again from it.
2. Add author-standing rows for MacEvilly, Piconio, Maldonatus, Andrew of
   Caesarea, Oecumenius, Arethas, Aphrahat and Berengaudus?
3. No person has reviewed the new English. The pages say it is machine made.

## Magnificat icon (`feature/magnificat`)

Finished. Version 5 of the icon and its dossier are on `main` under
`src/gemini/theology/mariology/magnificat-icon/`. The ten commits found only on
`origin/feature/magnificat` hold superseded versions 1-4.

## The advent-puzzle clones

Nothing of Triptych is unfinished in either. Both heads, `4f8928e0e2` and
`8a32387e26`, are in `main`. The puzzle itself belongs to another repository.
