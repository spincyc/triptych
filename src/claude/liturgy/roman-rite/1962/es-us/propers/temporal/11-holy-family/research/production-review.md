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

## Research, iteration 1

1 January 2027. The same run. Worker: Claude Opus 5.6 (`claude-opus-5-6`), a Claude Code harness
subagent; the packet asked for high effort. One worker did the stage, without sub-agents. It
answers the first research review: RES-001 to RES-006, and the advisories RES-007 to RES-009.

**What was changed.**

| Finding | Repair |
| --- | --- |
| RES-001 | Bede's psalm is tied to the yearly journey to the Passover, and his comment on Lk 2:49 is set apart. The excerpt now begins with the sentence on the journey |
| RES-002 | The homily on Psalm 83 has tents, courts and house in heaven; its excerpt now includes that sentence. Jerome on Isaiah 54 is the contrary voice, and with him Bernard on the Dedication, 4.4, whose tents are also this life's |
| RES-003 | What Augustine says of the house and the nest is separated from the study's inference; the excerpt of 83, 7 now shows that the nest is the faith of the Church |
| RES-004 | The claim of `two-fathers` ends at the true marriage and its child. That both are rightly called parents is left to Augustine. Bede is named in the excerpt of III, 28, 1 ad 1. The excerpts of *De nuptiis* I.12 and III, 29, 2 were lengthened to show the two halves |
| RES-005 | «como sus padres no asentían a ello» |
| RES-006 | The row of Isaiah 45:15 names Jerome, Cyril, Eusebius, Aquinas and Cornelius. The rows of Colossians 3 and of Psalms 26 and 83 had the same fault and were corrected |
| RES-007 to RES-009 | Short statements trimmed, two excerpts lengthened, the Gloss named, `scope.md` and two rows of `renderings.toml` brought into line |

**What was read.** In the held texts, with what stands around them: every passage changed here;
Cyril, Eusebius (two works) and Aquinas on Isaiah 45; the *Expositiones* under Athanasius's name
and Jerome's *Commentarioli* on the two psalms; Theodoret on Ps 26:4 and 83:2-4. The search
`discover` was run again for five passages.

**Length.** `interpretations.md` 2,467 words; `scope.md` 2,410.

**Checks.** `_source_pack.py check --phase research` (99 passages, 82 compared with held texts),
`_proper_study.py check --phase research`, `source-dispositions` and `bindings-valid` (148) ended
with exit 0. Both `proper-chronology` commands ended with exit 0 and changed nothing.

**Limits.** No page image was opened. `research/source-bindings.toml` belongs to the next stage and
was not changed. It still binds the whole text of *Summa* III, 27-39, which no rendering names
now, and its note on Bede's homily says that he goes to the eternal house "from the temple".

## Research, iteration 2

1 January 2027. The same run. Worker: Claude Opus 5.6 (`claude-opus-5-6`), a Claude Code harness
subagent; the packet asked for high effort. One worker did the stage, without sub-agents. It
answers the second research review: RES-010, and the advisories RES-011 and RES-012.

**What was changed.**

| Finding | Repair |
| --- | --- |
| RES-010 | The difficulty of `two-fathers` now has two parts: the marriage itself, denied by Bernard and put in doubt by Jerome's words, and the name of father. New passage: Aquinas III, 29, 2 ad 1, who answers Jerome and not Bernard. The excerpts of Bernard II.15 and Jerome 19 were lengthened, and their `says` and `limits` rewritten. The same cause stood in `bernard-easter-1-11`, where *desponsatio* was called a marriage; it is now a betrothal |
| RES-011 | Two new passages from Bede's homily I.12: on Lk 2:52 in `hidden-king`, and on Lk 2:51 in `one-thing-asked` |
| RES-012 | What is Athanasius's in the answer about growth is separated from what is the Church's. Lk 2:41 is marked as not read in this Mass |
| RES-013 | Not done here: both notes are in `research/source-bindings.toml`, which source registration owns |

**What was read.** *Summa* III, 29, 2 whole; Bernard, *Missus* II.12-16;
Jerome against Helvidius 4 and 19; Bede's homily I.12 whole, all in the held Latin; Bernard II.12,
13 and 15 in the published Spanish.

**Length.** `interpretations.md` 2,500 words, which is the limit; some repeated statements were cut
to make room. `scope.md` 2,431.

**Checks.** `_source_pack.py check --phase research --only passages` ended with exit 0: 102 passages,
84 compared with held texts. Without `--only` it ends with exit 1 for one reason: the new passage of
Aquinas has no binding yet. `_proper_study.py check --phase research` ended with exit 0, and the
renderings record (120 rows) has no problem. Both `proper-chronology` commands ended with exit 0
and changed nothing.

**Limits.** No page image was opened. The new Spanish of Aquinas, Bede and Jerome has been compared
with the Latin only by its maker.
