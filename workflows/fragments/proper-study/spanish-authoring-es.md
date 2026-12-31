# Spanish prose and quotations

Read `guidance/editorial/spanish.md`. It is the standard for the Spanish, for the author
and for the reviewer.

- **Translate from the original.** The `english` of a passage in the source pack is a
  working help for the reader of the record. Print an identified Spanish witness, or the
  guide's own Spanish made from `original`.
- **Set each block quotation** as
  `\begin{spanishwitness}{<printed label>}{<key in research/renderings.toml>}`. The label
  names the witness, and for the guide's own version adds the language it was made from:
  *traducción propia del latín*. Put « » inside such a version only around words the author
  himself quotes.
- **Say what the *Leccionario* reads only from the USCCB's Spanish page for the date.** If
  `research/scope.md` records that the page could not be read, make no statement about the
  proclaimed wording.
- **Use the Church's Spanish names** for the parts of the Mass, from
  `src/sources/inventories/liturgical-terms-es-us-v1.toml`: `[[mass_parts]]` for a
  postconciliar Mass, `[[mass_parts_1962]]` for a 1962 one.
- **Label the four senses** `Literal`, `Alegórico`, `Moral` and `Anagógico`, and head the
  references `\section*{Referencias}`. The document type adds the fixed Spanish captions and
  notices.
