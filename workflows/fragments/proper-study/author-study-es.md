# Write the expansive study in Spanish

Write every reader-facing word in Spanish, natively, from the reviewed research
records, the renderings record and the handoff's claim skeleton. Do not open the
counterpart's `sections/`, `synthesis` or `homily` files or its generated
entrypoints; its `publication.toml` and `proper-components.toml` are open to
you only for the architecture they declare. Declare the same component keys and
kinds in the same regions and order and the same lanes and element keys; give
the files Spanish names if you wish, and write Spanish headings that describe
what each interpretation finds.

In `publication.toml` the metadata fields (`pdftitle`, `pdfsubject`, `title`,
`subtitle`, `source-line`, `occasion-line`) are Spanish; the subtitle keeps
the Latin title of the Sunday; the source line names the *Misal Romano* and
the *Leccionario* number. The document type adds the Spanish captions and
notices itself; add none of your own.

Cite Scripture in the Spanish liturgical style with Spanish book names
(*Is 63, 16b-17. 19b; 64, 2b-7*; *Sal 79 (80)*). Quote in « », with “ ”
nested. Set every block quotation in `spanishwitness` with its renderings key
and a printed label that names the witness, and for an own rendering says that
it is the study's own rendering from the original language. Give each oration
by its Latin incipit and a Spanish description, never a Spanish text. Put the
Torres Amat notice where Scripture first appears and in the scope appendix,
and the used references under `\section*{Referencias}`.

Write as a theologian writing in Spanish for U.S. Hispanic Catholics, not as a
translator: Spanish syntax and idiom, no calques, no English word order, no
false friends (*realizar* for "realize", *eventualmente* for "eventually",
*asistir* for "assist"), no *vosotros*. The Spanish preflight checks are
`spanish-verb-forms`, `english-leakage`, `citation-format` and
`quotation-sources`; run them before submission.
