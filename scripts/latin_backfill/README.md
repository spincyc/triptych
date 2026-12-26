# The 1962 Latin backfill toolkit

The first four scripts landed 1,034 Latin bodies in
`src/sources/calendars/roman-1962/propers.yaml` on 2026-09-03/04. The `chant_*`
scripts landed the sung propers of the same calendar on 2026-12-23. All are kept
because the same work remains for the whole postconciliar calendar, and because
rebuilding them from the commit history would be slower than reading them.

They are deliberately NOT registered tools. Each is a step in a human-driven
sequence rather than one question with a byte-stable answer, and `tmt.json` is
for the latter. Run them from the repository root.

## The sequence

    python3 scripts/latin_backfill/apply_lane.py  <lane>     # proposal -> source records
    python3 scripts/latin_backfill/land.py        <lane>...  # records  -> calendar + ledger
    python3 scripts/latin_backfill/reconcile.py             # ledger <-> calendar

A research lane writes `.scratch/backfill/<lane>/proposal.json`: one entry per
oration, carrying the 1962 reading, the public-domain antecedent's locus, the
differences between them, and a verdict. `apply_lane` turns the `matched`
entries into the passage, artifact and ledger records the source library
requires; `land` writes the bodies into the calendar and the rows into the
provenance ledger; `reconcile` puts the two back into agreement afterwards.

`orthography.py` normalises consonantal i to the calendar's declared j, by an
explicit map that REFUSES a word it has not been taught rather than guessing.
That refusal is a feature: it caught `Iob`, `iucundemur`, `Iosaphat` and a dozen
more, one lane at a time.

## The sung propers

    python3 scripts/latin_backfill/chant_collation.py WITNESSES DRAFT TABLE
    python3 scripts/latin_backfill/chant_landing.py   TABLE BATCH

A chant slot held only a citation, and a Bible verse is not the Missal's chant.
The route is the same as for the orations, 103(b) with a public-domain witness,
but the bodies are many and short, so the collation is by script.

`chant_segments` cuts the 1962 text layer at its printed headings, which gives a
first draft of each chant. **A person then reads every draft on the 1962 page
image** and corrects it; about one draft in six needed a correction, most often
a lost first letter, a comma, or an apparatus number inside the text. The
collation compares the corrected wording with the text layers of the Pustet
1862, Desclee 1889, Mame 1922 and Lasance/Walsh 1945 printings.
`chant_witnesses` names those files, checks their hashes and leaves out the later
leaves bound into the Desclee copy. `chant_landing` turns a slot from `scripture`
to `mixed`: it keeps the citation, adds the text, and writes the projection
artifact, both passages, the ledger row and the typed English gap.

What the collation step may not decide:

  * a layer that has another real word at some place is reported in `slips`, and
    is a witness only after a person has read that place. `que` for `quae` is
    recognition; `conspexerunt` for `inspexerunt` is another word, and that
    Tract stays unresolved;
  * a printing is a witness only for texts older than its registration. The
    Lasance/Walsh copy prints the 1950 Assumption Mass on ordinary numbered
    pages, so its page number alone proves nothing;
  * a Mass prints some chants under conditional rubrics. The draft must come from
    the page of the Mass that owns the slot, not from the best-matching copy.
    Seven July-to-February Alleluias were first landed with the pair printed for
    votive Masses in Paschal time. When a text does not fit the slot's citation,
    doubt the text before the citation.

The slots left open, each with its reason, and the citations corrected on the
way are in `src/sources/inventories/roman-1962-chant-text-collation-v1.toml`.

## The English of the sung propers

    python3 scripts/latin_backfill/chant_english.py READINGS BATCH

The English is that of the Lasance/Walsh hand missal, from the 1946 printing of
the 1945 revision: a book printed in 1946 cannot hold later matter, and its
lettered inserts are left out. A script finds each chant by its Latin and drafts
the English from the text layer. **A person or agent then reads every text in
full on the page image**; about one draft in three needed a correction. One
reading serves every appointment whose 1962 Latin is the same text.

`chant_english` writes a batch as one transcription artifact, one passage for
each place read and one for each slot, and turns the slot's typed gap into an
entry. It stops if the calendar's Latin is no longer the Latin that was compared.
A chant whose facing Latin has another word, or whose English leaves out a
clause, is not bound: the gap stays and says why. Differences that do not change
the chant (an alleluia more or less, a printer's slip) are named in the entry.

## What each guard is for, and what it cost to learn

`apply_lane` refuses to land a body that fails
`scripts/_latin_body_damage.py`, which `check-calendar-masses` also runs. It
imports that module rather than keeping a copy: the two drifted once, the
applier still refusing a question mark after the committed screen had learned
to allow a real one.

It also checks each body against the calendar's own `incipit` for that proper,
which is how a body landed against the wrong slot is caught, and resolves the
`occurrence` of a proper whose name repeats — palm-sunday prints seven
Procession Antiphons and the ledger keys on which one.

`land` replaces either an unavailable `text_status` block or a body this
backfill already landed, the second being the repair case. It retypes an
`absent` verdict from `rights-withheld` to `witness-gap` ONLY where the ledger
row is a bare stub: a row carrying a collated finding is destroyed by the
retype, and that discarded St Albert's `collated-exact` reading of the 1962
facsimile before it was caught.

`reconcile` uses the checker's own `body_owners` walk rather than re-deriving
it, because a hand-rolled walk missed a form-bearing proper and dropped a row
the checker then demanded. It collapses duplicate keys in favour of the landed
row over a leftover stub, and names any row it drops that carried a collated
finding.

## What is NOT in here, and belongs to the repository proper

  * `scripts/_latin_body_damage.py` — refuses a body that is a recogniser
    reading rather than a page reading. Run by `check-calendar-masses`.
  * `tools/audit-latin-body-substitutions` — finds the damage that screen
    cannot: a token that becomes a known word under one substitution. Reports,
    never edits.

## The rules these scripts assume

All in `guidance/propers-for-agents.md`:

  * a transformation changes how a word is spelled; a variant changes which
    word is said;
  * an order is not a contribution, and neither is filling a rubrical blank;
  * reproduce the conclusion the target prints, at the length it prints it;
  * a chant body carries the sung words, not the Missal's printed citation.

And the rights position they rest on is
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`:
17 U.S.C. 103(b) plus a public-domain witness, never an assertion about the
1962 book.

## Latin that the pre-1955 calendar states itself

    python3 scripts/latin_backfill/pre1955_rites.py BATCH.json

Where the 1962 book has another rite, `roman-pre-1955` states the older Latin in
its own `propers.yaml`. This script writes the records for those texts: the 1922
transcription, the page passages of both printings, the provenance rows and any
English, from Lefebvre 1925 or Lasance 1946. It refuses a text whose words differ
between the calendar and 1922. A place that gets its own English here no longer
takes the 1962 English.
