# Spanish research

This fragment governs both postconciliar
(`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/...`)
and 1962 (`liturgy/roman-rite/1962/es-us/...`) Spanish proper studies.

Begin from `ARGS.research_handoff` and the counterpart's research records it
pins. Re-verify at its source every locus, attribution and claim you keep; a
counterpart's verification is never yours. Keep the claim skeleton's
interpretations — the section architecture depends on them — unless your
evidence refutes one, which you report as a finding rather than silently
replace.

## Rite-specific verification

- **Postconciliar (`misal-romano-tercera-edicion-es-us-2018`):** verify the
  day's readings, psalm response, and proclaimed Spanish sense directly on
  `bible.usccb.org/es` for the target date; never describe what the proclaimed
  Spanish *Leccionario* says by inferring or translating from Latin or Torres
  Amat — if a proclaimed Spanish reading could not be inspected on
  `bible.usccb.org/es`, record that limitation honestly in `research/scope.md`.
  Reuse an existing registered `usccb/liturgical-calendar-2027` passage for the
  *Títulos litúrgicos* entry before registering a new one.
- **1962 (`liturgy/roman-rite/1962/es-us/...`):** verify every appointed Latin
  element of the 1962 *Missale Romanum* (*Introito*, *Colecta*, *Epístola*,
  *Gradual*/*Aleluya*/*Tracto*/*Secuencia*, *Evangelio*, *Ofertorio*, *Secreta*,
  *Prefacio* where proper, *Comunión*, *Poscomunión*) against the registered
  1962 Latin witness, record its scriptural boundaries in Spanish citation
  style with Vulgate/dual psalm numbering, and never copy a copyrighted Spanish
  hand-missal text.

## Witnesses, Torres Amat collation, and patristic context

Acquire Spanish witnesses for every quotation the studies may use, in this
order: the Holy See's published Spanish for magisterial texts (the
*Catecismo de la Iglesia Católica*, the Second Vatican Council, encyclicals,
the *Instrucción General del Misal Romano*, the *Directorio homilético*); an
identified published Spanish translation of a Father, Aquinas or another
author, registered with its translator, edition and rights; otherwise the
registered original-language witness (Latin, Greek, Hebrew, Aramaic, Syriac)
from which the study will make its own labelled rendering. Never acquire or
quote a Spanish version made from an English translation, and never bind an
unofficial English web transcription (such as an English *Book of Blessings*
page) as a proxy in a Spanish leaf.

- **Torres Amat collation and italics:** Scripture is quoted from the
  registered Torres Amat verse texts
  (`artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.*`).
  They keep the 1883–84 spelling and the Vulgate numbering: quote them as
  printed and cite the passage with both numberings. Before quoting, check the
  latest registered scan collation and correction artifacts
  (`scan-collation-*`, `scan-corrections-*`) for that edition so printed
  readings prevail over transcription typos, and verify Torres Amat's italic
  editorial glosses against the 1883–84 scans so supplied words are kept in
  italics and never attributed to the sacred text.
- **Read whole patristic homilies and pericopes:** read the surrounding homily,
  book, or pericope before binding or quoting a patristic witness — never rely
  on isolated search snippets without verifying argument, speaker, textual
  boundaries, and relevant ecclesiastical censures (such as Origen and
  Theodoret of Cyrus per the Second Council of Constantinople).

## `research/renderings.toml`

Write `research/renderings.toml`, the record the `quotation-sources` check
reads. Its header is:

```toml
schema = 1
record_type = "proper-study-renderings"
document = "{proper}"
language = "es-US"
```

Write one `[[renderings]]` entry per quotation the studies may use. Each entry
has:

- `key`: the slug a `spanishwitness` names;
- `voice`: `published-translation`, `own-rendering` or
  `scripture-study-text`;
- `language = "es"`;
- `source_id` and `locus`: the registered witness and the place in it (a
  `published-translation` or `scripture-study-text` actually set in a
  `spanishwitness` block must not point to a `restricted` artifact);
- `translator`: only on a published translation;
- for an own rendering: `original_source_id`, `original_language` (`la`,
  `grc`, `hbo`, `arc` or `syc`) and `original_locus`;
- `notes`, if needed.

The printed label of an own rendering says «traducción propia» (or «del
estudio») and names the original language. An `own-rendering` is the study's
own Spanish: where the original addresses hearers in the plural, render it in
*ustedes* (`spanish-verb-forms` reads `own-rendering` bodies); only verbatim
`published-translation` and `scripture-study-text` witnesses keep *vosotros*.

Record in `research/scope.md` which counterpart leads you re-verified,
changed or dropped. Record there too every quotation for which no Spanish
witness exists.
