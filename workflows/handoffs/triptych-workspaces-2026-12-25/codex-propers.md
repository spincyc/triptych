# Codex propers (`feature/triptych/propers`)

**On `main`:** every commit, up to `fa82dc30d0`. Sixteen of the 22 winter guide
sets, from the Epiphany Vigil to the Fifth Sunday in Ordinary Time, are accepted
and archived. The deliverable is `gpt-epiphany-to-lent-2027`, and the entry in
`PROJECT-WORK.md` is "From the Epiphany Vigil to the First Sunday of Lent in
2027".

## Six guides still to write

Each is a `research-only` leaf on `main`, without a manuscript. The reviewers'
findings are in its `evaluations/blocking-findings-v1.toml`. What was only on
the workstation is now in [codex/](codex/).

| Key | Guide | Date | Old run | Where it stopped |
| --- | --- | --- | --- | --- |
| t12es | 1962 Baptism of the Lord, Spanish | 13 Jan 2027 | `3723b020a9892ebf` | registration done, never submitted |
| t19es | 1962 Sexagesima, Spanish | 31 Jan 2027 | `1f3e839c95af137b` | registration done, never submitted |
| t21es | 1962 Lent I, Spanish | 14 Feb 2027 | `15c090091793e348` | registration done, never submitted |
| t21en | 1962 Lent I, English | 14 Feb 2027 | `4b9bee7e2da3517f` | registration done, never submitted |
| p11en | U.S. Lent I Year B, English | 14 Feb 2027 | `c1c4ca8efb29e029` | registration done, never submitted |
| p11es | U.S. Lent I Year B, Spanish | 14 Feb 2027 | `5165cdd4113a8fef` | research passed; study not begun |

These were version 22 runs and `main` is at version 26, so they cannot be
continued. The run records were not kept.

**Next step:**

1. Bring `codex/commentary-additions.patch` onto `main`. The five registrations
   depend on it. Seven of its nine files applied to `404b8b8039`;
   `fragment-loci/Matt.yaml` and `docs/catena-collection.md` conflict. Recompute
   the review counts and hashes, and regenerate `docs/septuagint-index.md`.
2. Seed new runs for t12es, t19es, t21es, t21en and p11en. Give each its
   committed research, `codex/registrations/<key>.json` and
   `codex/research-answers/<key>.json` as leads. Each needs a new cold research
   review.
3. Start p11es once the structure of the p11en study is stable.

Paths under `.scratch/` in those files no longer exist.

## Corrections to published guides

`codex/published-guide-corrections.patch` changes 54 files of the winter guides.
These are the unapplied "follow-up proposals" that `PROJECT-WORK.md` mentions. It
applied cleanly to `404b8b8039`.

`codex/reviews-of-corrections/` holds the reviews of the version before it. The
research of t12en and t20es and the study of p30es passed. The studies of t18en
(two blocking findings) and t19en (one) did not, and this patch was written to
answer them. **No review of the present patch was finished.** It needs one for
each changed text before it is applied, and then new reader pages.

**Decision for the maintainer:** should these corrections go ahead?

## Smaller items

- `codex/spanish-footnote-tooltip.patch` puts the tooltip of a footnote's return
  link into Spanish. It was tested, never applied, and applied cleanly.
- Two hashes are stale in the chronology of the English Epiphany Vigil. Run
  `tools/tpt proper-chronology`.
- The English Sexagesima page has a scroll area without a name.

The two older handoffs, `gpt-nativity-propers-2026-12-16` and
`gpt-sunday-propers-2027-01-17`, were starting briefs. Both are complete.
