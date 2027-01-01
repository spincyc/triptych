# Production and review record

## Research, iteration 0

1 January 2027. Run `94eb685728f648aa` of `proper-study` v27. Worker: Claude Opus 5.6
(`claude-opus-5-6`), a Claude Code harness subagent; the packet asked for high effort. One
worker did the stage, without sub-agents. No review has been made of this work.

**What was written.**

| File | Change |
| --- | --- |
| `research/source-pack.toml` | New: 99 passages |
| `research/interpretations.md` | Rewritten: 2,322 words (20,129 before) |
| `research/scope.md` | Rewritten: 2,201 words (18,903 before) |
| `research/context.md` | Rewritten: 750 words (5,448 before) |
| `research/renderings.toml` | The 29 rows of Torres Amat kept; the others replaced by one row for each passage of the pack that has Spanish, under the same key (117 rows in all, 131 before) |
| `research/review-dependencies.toml` | The same 20 paths, with a shorter note |
| `propers/verified.md` | A note on this version, and one reference |

The records they replace came from a v26 run that no review accepted. They were the source of
the facts about the Missal, the date and the scans, and a list of leads.

**How the pack was made.** A script cut each original from the text of its bound source between
two named points, so no original was typed by hand. The exceptions are `missal-1962-place`, from
`propers/verified.md`, and `aquinas-st3-28-1`, copied from the bound text. The Spanish marked
"own" is this worker's, made from the Latin or the Greek. The Holy See's pages were fetched again
on 1 January 2027; six were identical to the registered copies, and the page with no. 503 of the
*Catecismo* is 14 bytes longer.

**What the earlier review had found, and the answer.**

- `two-fathers` had one carrying author. Its claim is now what Augustine and Aquinas both argue:
  God alone begot Christ, the marriage was true by the union of souls, and the child is its good.
  "Truly father, by charity" is left to Augustine and the Church.
- The carriers of `hidden-king` disagreed about growth. Its claim is now what all four hold, and
  the growth of what is human is given to Athanasius and the Church alone.

**Checks.** `_source_pack.py check --phase research` ended with exit 0: 99 passages, 82 compared
with held texts, and 16 notes that the Holy See's pages are registered as restricted. They are
quoted briefly, with their source. `_proper_study.py check --phase research` ended with exit 0,
without the flag that tests source dispositions. The renderings check found no problem in 117 rows. Both
`proper-chronology` commands ended with exit 0 and changed nothing; each row was read against
its verses.

**Limits.** The page images of the Missal, of Torres Amat and of Migne were not opened again.
Nobody has yet compared the Spanish renderings with their originals except their maker.

## Source registration, iteration 0

1 January 2027. The same run. Worker: Claude Opus 5.6 (`claude-opus-5-6`), a Claude Code harness
subagent; the packet asked for high effort. One worker did the stage, without sub-agents.

**What was changed.**

| File | Change |
| --- | --- |
| `research/source-bindings.toml` | 148 bindings in place of 386: the sources of the pack and of the renderings, the Missal, the decrees, the Bible texts, and the older Mass's commentators whom the scope names. Contexts and roles follow the present plan |
| `research/source-dispositions.toml` | One row for each binding: 82 admitted, 23 deferred, 43 not commentary |
| `research/source-pack.toml` | `aquinas-st3-28-1` now names a passage of its own. The decree of 1921 has its pages, AAS 13:543-544. Two `limits` changed: one gave a binding number that no longer exists, the other described the source that was replaced |
| The source library | New: the passage of *Summa* III, 28, 1, corpus, with its row in `held-passage-review.yaml`; and the page of the *Catecismo* with nos. 484-511 as served on 1 January 2027, by identity and hash, its text not kept |

**The 240 bindings left out.** The guide does not use them. Their records stay in the library.
Twenty-two had deferred rows, a queue for a later library pass; the earlier version of
`research/source-dispositions.toml` in the repository's history lists them.

**What was read.** The article of Aquinas, whole; no. 503 of the *Catecismo*; the Hebrew of
Isaiah 45:15. The Holy See's seven pages were hashed again, and every piece of the 16 passages
quoted from them was found in them by script. The other contexts rest on the readings of
31 December 2026 and on the pack.

**Limits.** `research/renderings.toml` still names the whole text of *Summa* III, 27-39 as the
original of `aquinas-st3-28-1`, so that text stays bound beside the passage. The older bytes of
the *Catecismo* page are not kept, so what changed in it is not known. No page image was opened.
