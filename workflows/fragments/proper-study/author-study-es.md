# Write the expansive study in Spanish

Follow `workflows/fragments/proper-study/spanish-authoring-es.md` and
`guidance/editorial.md` (§ "Natural, authentically Catholic Spanish prose
(es-US)") throughout. Write every reader-facing word in Spanish, natively, from
the reviewed research records, the renderings record and (when present) the
handoff's claim skeleton. Do not open the counterpart's `sections/`,
`synthesis` or `homily` files or its generated entrypoints; its
`publication.toml` and `proper-components.toml` are open to you only for the
architecture they declare. Declare the same component keys and kinds in the
same regions and order and the same lanes and element keys; give the files
Spanish names if you wish, and write Spanish headings that describe what each
interpretation finds.

In `publication.toml` the metadata fields (`pdftitle`, `pdfsubject`, `title`,
`subtitle`, `source-line`, `occasion-line`) are Spanish; the subtitle keeps
the Latin title of the Sunday or feast; the source line names the *Misal
Romano* and the *Leccionario* number for postconciliar, or the *Missale
Romanum* (1962) for 1962. The document type adds the Spanish captions and
notices itself; add none of your own.

Cite Scripture in the Spanish liturgical style with Spanish book names
(*Is 63, 16b-17. 19b; 64, 2b-7*; *Sal 79 (80)* or *Sal 24 (25)*). Quote in
« », with “ ” nested. Inside each lane's `\begin{fourSenses}` block, use the
four ordered Spanish sense labels: `Literal.`, `Alegórico.`, `Moral.`, and
`Anagógico.`. Let the Fathers, Doctors, Councils, and saints speak directly:
set every block quotation in `spanishwitness` with its `research/renderings.toml`
key and a printed label that names the witness (and for an own rendering from
Latin, Greek, or Hebrew, states explicitly that it is *traducción propia del
latín/griego*). Never quote a witness through an English-mediated translation,
never omit primary-source quotations in favor of generic summary, never send
Spanish readers to English URLs or English books when Spanish or
original-language witnesses exist, and preserve every required third-party or
CC BY-SA attribution.

For appointed liturgical texts and Mass-part names
(`src/sources/inventories/liturgical-terms-es-us-v1.toml`):

- **Postconciliar (`misal-romano-tercera-edicion-es-us-2018`):** give each
  oration by its Latin incipit and a Spanish description, never a Spanish text;
  do not reproduce or closely paraphrase *Misal Romano* or *Leccionario*
  Spanish wording; never describe what the proclaimed Spanish *Leccionario*
  says by inferring from Latin or Torres Amat (verify on `bible.usccb.org/es`
  or state the limitation plainly); use the postconciliar Mass-part names
  (`[[mass_parts]]`) and *Instrucción General del Misal Romano* (IGMR).
- **1962 (`liturgy/roman-rite/1962/es-us/propers/...`):** present the verified
  1962 *Missale Romanum* Latin text as `guidance/liturgy/roman-1962-propers.md`
  requires, with Spanish descriptions of the orations, the public-domain Torres
  Amat Bible as the Spanish Scripture study text, and the 1962 Spanish
  Mass-part names (`[[mass_parts_1962]]`: *Introito*, *Colecta*, *Epístola*,
  *Gradual*, *Aleluya*, *Tracto*, *Evangelio*, *Ofertorio*, *Secreta*,
  *Prefacio*, *Comunión*, *Poscomunión*, *Último Evangelio*); never reproduce a
  copyrighted Spanish hand-missal or compose/translate a vocal prayer text.

Put the Torres Amat notice where Scripture first appears and in the scope
appendix, and the used references under `\section*{Referencias}`.

Write from *inside* the Catholic faith in natural, classic, elegant U.S.
Hispanic Catholic Spanish (*ustedes* in both prose and `own-rendering`
`spanishwitness` blocks — `spanish-verb-forms` reads `own-rendering` bodies;
only verbatim `published-translation` and `scripture-study-text` witnesses keep
*vosotros*) — never as a translator:

- **No Spanish AI jargon or synthetic clichés:** refuse *arquitectura*,
  *bisagra*, *horizonte*, *matriz* (outside a literal table), *andamiaje*,
  *en clave de*, *tensión fecunda*, *distinción luminosa*, *cierra/sella el
  arco*, *espejo teológico*, *articulan con total coherencia*, unsupported
  *deliberado* / *intención litúrgica deliberada*, *lectura* for interpretive
  lanes (use *interpretación* or *vía*), excessive *formulario* / *doce
  elementos* roll calls, and any repository path, collation note, or guardrail
  narration (*verificado palabra por palabra*, *sin colación local*, *expuesto
  analíticamente*, *testigos de apoyo*) in body prose.
- **No secular-audience apologetics or external-observer voice:** refuse *la
  teología católica sostiene/enseña que*, *para el lector secular moderno*,
  *para la sensibilidad contemporánea*, *sin caer en magia ni fatalismo*, and
  defensive disclaimers over fasting, penance, dogma, judgment, or 1962 rubrics.
- **No calques or false friends:** refuse English word order, *el hecho de que*
  calques, and false friends (*realizar* for "realize", *eventualmente* for
  "eventually", *asistir* for "assist", *aplicar*, *soportar*, *actualmente*,
  *introducir*).
- **Full expansive depth (HTML and print alike):** deliver full-study depth
  (roughly 6,000–10,000 words of substantive exposition; 20–50 pages if
  printed), never a thin 14–18-page outline.

The Spanish preflight checks are `spanish-verb-forms`, `english-leakage`,
`citation-format` and `quotation-sources`; run them before submission. Across
revision cycles, preserve all prior iteration labels in
`generation-metadata.tex` and all recorded word counts in
`production-review.md`.
