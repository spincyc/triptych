# Claude propers and the Claude Spanish library

This replaces `workflows/handoffs/claude-christmas-propers-2026-12-23/`, which
exists only on the local branch `feature/triptych/propers`. That one calls four guides "research
here". Three of them have since gone much further on other branches.

## Where the Christmas guides stand

| Guide | Date | English | Spanish |
| --- | --- | --- | --- |
| 1962 Vigil; U.S. Vigil Mass; Mary, Mother of God | 24 Dec, 24 Dec, 1 Jan | on `main` | not begun |
| [Holy Family, Year B](guides/holy-family-b.md) | 27 Dec 2026 | all four reviews passed; web page next | not begun |
| [Mass at Dawn](guides/dawn.md) | 25 Dec | all four reviews passed; web page next | not begun |
| [1962 Nativity](guides/nativity-1962.md) | 25 Dec | study repaired, to be reviewed again | not begun |
| [Mass during the Night](guides/night.md) | 25 Dec | study failed review twice | not begun |
| [1962 Octave](guides/octave-1962.md) | 1 Jan 2027 | research done, not reviewed | not begun |
| [Mass during the Day](guides/day.md) | 25 Dec | research to be redone in part | not begun |
| [1962 Holy Family](guides/holy-family-1962.md) | 10 Jan 2027 | research done, not reviewed | not begun |

A Spanish guide starts only after its English guide is accepted, from
`scripts/_proper_study.py handoff`.

Two Spanish guides for Advent are also unfinished:
[Third Sunday, Year B](guides/spanish-advent-3.md) and
[Fourth Sunday, Year B](guides/spanish-advent-4.md). The other Spanish works of
this wave are on `main`: the Advent and Christmas handbooks and Our Lady of
Guadalupe.

**Do not merge `main` into these branches, or rebase them onto it.** A run is
bound to the workflow files it began with. Checked on 30 December against
`d7cea07591`: `main` can continue none of the nine saved runs. Eight still match
their own branch. The ninth, the 1962 Holy Family, matches neither, so it needs a
new run on `main`, which now holds all its research. Nothing on
`feature/triptych/propers` is needed for it any more.

**Do not copy an unfinished leaf with a `main.tex` onto `main`.** The site
builder takes it for a finished publication and stops. On 25 December a trial
landing of all eight guides failed three deployment gates.

## Found on the way

Errors in records that several guides share. Nobody has changed them. Recheck
each on `main` first.

- `src/sources/calendars/postconciliar/propers.yaml`. At the Vigil: a stale note
  that the antiphons were not read, *Cf.* missing from both, and the longer
  Gospel described as the shorter. At Holy Family B: the psalm and the shorter
  Colossians reading do not follow the U.S. text. At Mary, Mother of God: the
  Preface wording, the antiphon order, and a missing *Communicantes* and
  blessing.
- `src/sources/calendars/roman-1962/propers.yaml`. The dawn Introit lacks Luke
  1:33. Titus 2:11-15 is given whole for the night Mass and the Octave, though
  the lesson stops within verse 15. Holy Family is numbered 44 and should be 11.
- `roman-1962-proper-latin-provenance-v1.toml`: three Holy Family rows cite the
  Pustet Missal of 1862, which lacks this Mass; the Octave's seven scriptural
  elements have no rows.
- `roman-1962-proper-translations-v1.toml`: the English of the dawn Secret was
  made by this project.
- The passage `temporal-octava-nativitatis-domini-orations` names only the Secret.
- Catena: the edge for Theodoret, *Quaestiones in Numeros* 11, omits Numbers
  6:22-27; Gregory's *Hom.* 6.1-6 is under two passage records; Coxe's Psalm 117
  has sections under two editions; the English *De praedestinatione sanctorum*
  lacks its translator's name.
- Bernard's third sermon for Christmas Eve is registered under two works,
  `sermones-in-vigilia-nativitatis-domini` and `sermones-de-tempore`.
- *Crastina die* is credited to Durandus, though Sicard is older.
- John of Damascus has no row in `author-standing-v1.toml`.
- Genesis 15 is dated "A.D. 1598" in the shared chronology.

Work owed on the published U.S. Vigil guide, in order: `STU-401`, `STU-402`,
`SYN-302`, `SYN-301`, `HOM-101`, `HOM-102`, `WEB-005`, `RES-301` to `RES-305`,
`HOM-103`. They are in the guide's `evaluations/blocking-findings-v1.toml`.

Gaps in the tools: the house-voice check has no rules for U.S. Spanish phrases,
and "Cf." is dropped when a citation is split.

## Landing a guide

- When two branches have changed the same Scripture list under
  `src/sources/commentary/fragment-loci/`, merge by whole entries. Then look for
  two entries with one `passage_id`: a text merge does not see them. The trial
  landing produced five.
- The Night, Dawn and Day branches all change `propers/registry/`. Merge by hand.
- Ambrose, *De fide*, is registered a second time on a branch, as
  `2026-12-24-npnf2-10-ccel`. `main` has the same book as `1896-npnf2-10-ccel`.
- `Edition-Revision: none` must stand directly above `Co-Authored-By`, without a
  blank line, or Git does not read it and the page dates change.
- Bring a guide over by cherry-pick, not by copying its files. The "last revised"
  dates come from the commits.
