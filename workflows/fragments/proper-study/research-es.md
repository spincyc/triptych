# Spanish research

`ARGS.research_handoff` normally names a dossier made from the counterpart's records. Keep
its interpretations, because both editions share one structure, unless your evidence refutes
one: then return `BLOCKED` with that evidence. In `research/scope.md`, say which leads you
checked again, changed or dropped.

- **Title and readings, postconciliar.** Take the celebration's title from the *Títulos
  litúrgicos* list in the USCCB calendar for that year, under
  `[celebration_titles]` in `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`.
  Give each reading's *Leccionario* number. Read the day's page at
  `https://bible.usccb.org/es/bible/lecturas/MMDDYY.cfm`; if you cannot, record that the
  proclaimed Spanish was not inspected.
- **Title and readings, 1962.** Give the Latin title from the Missal and the Spanish title
  used in `es/library/traditional-latin-mass.md`.
- **Scripture.** Quote the registered Torres Amat verse texts
  (`artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.*`) in the
  spelling of 1883–84. Compare each verse with the latest `scan-collation-*` and
  `scan-corrections-*` artifacts, where the printed reading prevails. Keep the translator's
  supplied words in italics, since they are his and not the sacred text's. Record a missing
  verse as a gap.
- **Other witnesses.** For every quotation a document may print, find a published Spanish
  translation, or else the original from which the guide will make its own.

## `research/renderings.toml`

```toml
schema = 1
record_type = "proper-study-renderings"
document = "{proper}"
language = "es-US"

[[renderings]]
key = "<the key a spanishwitness names>"
voice = "own-rendering"            # or published-translation, scripture-study-text
language = "es"
source_id = "<the registered witness>"
locus = "<the place in it>"
original_source_id = "<own-rendering only: the original it was made from>"
original_language = "la"           # own-rendering only: la, grc, hbo, arc or syc
original_locus = "<own-rendering only>"
translator = "<published-translation only>"
notes = "<if needed>"
```

A witness set as a block quotation may not be a `restricted` artifact. Record in
`research/scope.md` each quotation for which no Spanish witness exists.
