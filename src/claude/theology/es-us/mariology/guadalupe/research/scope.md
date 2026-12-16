# Scope — Guadalupe (U.S. Spanish edition, Claude)

Leaf: `src/claude/theology/es-us/mariology/guadalupe`, document type
`theology-reference-v1`, profile `guidance/theology/mariology.md`. Terms of
the work: native U.S. Spanish, the English counterpart's architecture,
quotations from Spanish witnesses or from the original with labelled own
renderings, no translation of prayer texts.

## Reader and register

A U.S. Hispanic Catholic adult. Native Spanish prose, addressed with
*ustedes* where the reader is addressed; no *vosotros* in the leaf's own
prose (Torres Amat, Paul VI and other witnesses keep theirs inside
quotations). No secular-audience apologetics.

## Question

What the Church has done about the Tepeyac tradition, what the documents can
and cannot prove about December 1531, how the historicity dispute stands,
what the canonization of Juan Diego commits the Church to, what is known
about the image, what the Nahuatl text is, how the devotion was received by
the Holy See up to 16 December 2026, and what binds a Catholic.

## Architecture kept from the English counterpart

The counterpart's nine body parts, scope appendix and references, in the same
order and with the same roles:

| Counterpart role | Spanish file | Spanish heading |
| --- | --- | --- |
| Status first | `00-el-juicio-primero.tex` | Lo que la Iglesia ha hecho |
| Documentary strata | `10-estratos-documentales.tex` | Los estratos documentales |
| Problem of silence | `20-el-problema-del-silencio.tex` | El problema del silencio |
| Historical dispute | `30-la-disputa-historica.tex` | La disputa sobre la historicidad |
| Juan Diego | `40-juan-diego.tex` | San Juan Diego |
| The image | `50-la-imagen.tex` | La imagen |
| The Nahuatl text | `60-el-texto-nahuatl.tex` | El texto náhuatl |
| Ecclesial reception | `70-la-recepcion.tex` | La recepción eclesial |
| What approval binds | `80-lo-que-obliga-la-aprobacion.tex` | Lo que obliga y lo que no |
| Scope appendix | `90-alcance-estatuto-y-salvedades.tex` | Apéndice: alcance, vigencia y salvedades |
| References | `99-referencias.tex` | Referencias |

File names, headings and every sentence are new Spanish; the counterpart's
`sections/` were not read (only word-counted on 14 December).

## Deviations from the counterpart, with reasons

- Spanish file names and headings, per the brief.
- Block quotations use `spanishwitness` (the es-US contract) instead of the
  counterpart's own boxes, and are set only from public-domain prints,
  Torres Amat and own renderings from Latin. Modern Holy See Spanish texts,
  registered restricted, are quoted briefly inline.
- Nahuatl is printed in a leaf-local `textonahuatl` block or inline in
  `\nah{}`, with the author's Spanish glosses inline and labelled «traducción
  propia del náhuatl», recorded in `research/renderings-nahuatl.toml`: the
  contract's own-rendering languages do not include Nahuatl, so Nahuatl cannot
  be set in `spanishwitness`. No Nahuatl passage is translated whole.
- §00 adds Benedict XIV's brief of 1754, read in the 1785 *Colección*, as the
  first act in the series.
- §70 adds Paul VI's 1976 brief for the diocese of Orange, California, for
  the U.S. reader.

## Out of scope

The shrine's history after 1976 except for Holy See acts; Guadalupe in art,
literature and politics; technical studies of the cloth; a full translation
of the Nican mopohua.
