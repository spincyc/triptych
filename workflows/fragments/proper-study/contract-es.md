# Spanish (es-US) edition

`ARGS.language` is `es-US`: this run produces the Spanish edition of this
identity, whether postconciliar (`misal-romano-tercera-edicion-es-us-2018`) or
1962 (`liturgy/roman-rite/1962/es-us/propers/...`). Read
`guidance/liturgy/postconciliar-propers.md`, "Published text in Spanish
(es-US)", and `workflows/fragments/proper-study/spanish-authoring-es.md`
completely for the Spanish language, prose elegance, anti-jargon, quotation,
style, and screen rules, alongside the identity's own rite profile
(`guidance/liturgy/postconciliar-propers.md` for postconciliar or
`guidance/liturgy/roman-1962-propers.md` for 1962). In particular, every
"English" above that names the publication's language or its study translation
means Spanish here, and the "Douay–Rheims" study text means the Torres Amat
Bible, labelled as a public-domain study text rather than an official
proclaimed vernacular liturgical text.

The governing books depend on the identity's rite:

- **Postconciliar (`misal-romano-tercera-edicion-es-us-2018`)**: the *Misal
  Romano, tercera edición* for the dioceses of the United States, the
  *Leccionario* as used in the United States, and the United States calendar.
  Orations of the *Misal* appear only as their Latin incipit and a Spanish
  description; no *Misal* or *Leccionario* Spanish text is reproduced or
  closely paraphrased.
- **1962 (`liturgy/roman-rite/1962/es-us/propers/...`)**: the 1962 *Missale
  Romanum* and its 1962 Roman calendar, governed by
  `guidance/liturgy/roman-1962-propers.md`. Print the verified public-domain
  1962 Latin texts as that profile specifies, paired with Spanish descriptions
  of the orations and the public-domain Torres Amat Bible as the Spanish
  Scripture study text; never invent or reproduce a copyrighted Spanish
  hand-missal translation.

In both rites, the default audience is a U.S. Hispanic adult parish assembly;
every document addresses its readers as *ustedes*.

The counterpart is this provider's default-language study of the same identity
(`scripts/_site_languages.py counterpart`: under
`roman-missal-third-edition-en-us-2011` for postconciliar, or without the
`es-us/` collection infix under `liturgy/roman-rite/1962/propers/` for 1962).
Its research records are leads, never inherited verification: re-verify every
locus you use. Keep its section architecture — the same component keys and
kinds in the same regions and order, the same interpretations and element keys;
the gates refuse a departure. Never read, translate or paraphrase its study,
concise study or homily sections; the three Spanish documents are written
natively from this run's research.

Every quotation comes from an identified Spanish witness or is the study's own
labelled rendering from the original-language witness at its locus
(`guidance/editorial.md`, "Rights, quotation, and received prayer"); never a
Spanish rendering of an English translation. `research/renderings.toml`
records each quotation's witness, language and voice, and every block quotation
is `\begin{spanishwitness}{<printed label>}{<renderings key>}`. No text for
vocal prayer is composed or translated.
