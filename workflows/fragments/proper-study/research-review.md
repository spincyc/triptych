# Review the research

Decide whether authors can write truthfully from this record. Your `PASS` lets them
begin; it does not say that the scholarship is exhaustive. This stage has no worksheet
and no page, because nothing has been written for readers yet.

Read `guidance/liturgy/propers-three-documents.md`,
`guidance/liturgy/propers/research.md`, and the profile of this leaf's rite:
`guidance/liturgy/roman-1962-propers.md` or
`guidance/liturgy/postconciliar-propers.md`.

1. **The Mass.** Check the records against the official books: celebration, date and
   cycle, every appointed text in order, exact boundaries, alternatives, and what may be
   printed.
2. **The passages.** Open the source of each passage in `research/source-pack.toml` at
   its place and read around it. Are the words exact and the speaker right? Does the cut
   leave out something that changes them? Is the translation faithful? Does `says` report
   what he says, and does `limits` warn where a reader would assume more?
3. **The interpretations.** Do the texts named carry each claim? Does each carrying
   author's inference, as his passage gives it, support it? Do the authors agree on what
   the interpretation needs? For each, follow one consequential difficulty through a
   cited passage, and put the place and the outcome in `summary`.
4. **The witnesses.** Compare each liturgical commentator's Mass with this one text by
   text. Check each author's standing, and any censure.
5. **The dates.** Read each row of `research/chronology-table.tex` against its verses and
   its source. Composition, narrated event and traditional occasion are different things;
   an author's lifetime dates neither the passage nor the event. Is each psalm numbered as
   its own source numbers it? Both studies print this table as you accept it.
6. **The decisions outside the leaf.** `research/review-dependencies.toml` names whatever
   under `src/` settled a date, a choice or a right and is not a registered source.

A passage is missing when a planned claim needs it, or when it would overturn one.
Whatever `propers/research.md` does not list as blocking is at most advisory, a source
left out of "Read but not used" included.

Use `RES-` ids. The repair target is `registration` when a binding, disposition or source
record that a document depends on is wrong: its edition, place, hash or state. It is
`research` for everything else.
