# Missal reader (`feature/missal-reader`)

**On `main` and deployed:** all of the session's code and texts, as
`404b8b8039`. The Pages run succeeded on 25 December. The session meant to look
at the live site in all three Missals afterwards; nothing shows that it did.

The branch `origin/feature/missal-reader` (`3b89c2a05b`) is superseded. It
contains history that an authorized clean-up removed
(`workflows/reviews/missal-reader-resume-2026-10-25/RECORD.md`). Do not merge it.

**Next step:** look at the live site in the three Missals, then settle decisions
1-4 below. Work for 2 and 3 is ready to apply.

## Decisions for the maintainer

1. **Participation-aid review.** It had to be complete before 29 November 2026, and only the
   maintainer can accept it (`day-reader-participation-aid-review-v1.toml`).
2. **Option lists of the 1981 Lectionary** for weddings, funerals and other
   ritual and votive Masses. A patch with marriage and three funeral Masses is in
   `resume/missal-reader-held/`. If it is applied, it still needs its own section, prayer
   links, about 13 citation-numbering rows and a new "not here yet" sentence.
3. **Twenty prayers of 1932-1950.** `_finite_20261029_claims` in
   `scripts/_proper_qualified_latin.py` refuses them. The code, texts and
   instructions are in `resume/missal-reader-held/popes-ready/`. One agent read all twenty; there was no
   second reader.
4. **350 Latin day titles of the 2002 Missal.** Removing `withheld:` in
   `postconciliar/titles.yaml` publishes them.
5. **Near matches** between the 2002 Missal and older books, and the unsettled
   copyright notices of 1970 and 1975. The lists are in
   `resume/missal-reader-held/near-matches/`.
6. **Site size:** 848.5 MB by the session's last measure, against the limit of
   850 MB in `release/pages-budget.toml`. The next sizeable addition will
   probably fail the check.
7. **Smaller:** rights to the Lasance insert pages 1168a and 1230a-e; "you" or
   "Thee" in study English; notes that double as rights notices; prayer endings
   written out by rule; which Missal and language a first visit opens; a dark
   theme; removal of the old alias pages; two wording changes to the vision
   document; whether the Order of Mass page needs its own participation review.

Decisions 1-4 were confirmed open on `main` on 25 December.

## Open work

By the session's account; not rechecked.

- **1570 Canon:** an independent reading against the page images.
- **Present Missal:** Confirmation, Masses for needs, and votive Masses with
  their own readings are not begun. 293 of 688 Latin texts have no recorded
  opening words. No old source is confirmed for Lent 5 option 2 (John 8:10-11),
  Ordinary Sunday 3 (Ps 33:6) or St John (John 1:14, 16).
- **Pre-1955 Missal:** St Clement probably needs his own older prayers; about 230
  texts lack accents; the order of commemorations on 7 December and some last
  Gospels are unsettled.
- **1962:** `PROJECT-WORK.md` speaks of sixteen unresolved saints' chants. The
  lane counted those in the pre-1955 work and settled at least one. Recount. The
  note on the `votive-pope-election` Introit says all other words agree with
  Tours, but Tours lacks "meam".
- **Spanish** is missing for the older Missals' Propers.
- **Terminal reader:** Compare cannot choose among several Masses of one day.
- **Tests that also failed on the older `main`:** `test_missal_coverage`,
  `test_rg110_assembly`, `test_day_missal_integration`,
  `test_oration_conclusion_reader`, and one case in `test_mass_ordinary`.
