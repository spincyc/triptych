# The Spanish edition

`ARGS.language` is `es-US`: this leaf is a Spanish guide for Hispanic Catholics in the
United States, written in Spanish from its own research. Where this packet says English
for the language of the guide or its study translation, read Spanish. Where it says
Douay–Rheims, read the Torres Amat Bible.

Read also the section "Published text in Spanish (es-US)" in
`guidance/liturgy/postconciliar-propers.md`. It holds the rules both rites share. For a
1962 leaf, read the section of the same name in `guidance/liturgy/roman-1962-propers.md`
too, which says what differs.

The counterpart is this provider's English guide to the same Mass. This command names it
and prints the structure that both share:

```sh
python3 scripts/_proper_study.py handoff --provider {provider} --document {proper}
```

Keep the same component keys and kinds in the same regions and order, the same
interpretations and the same element keys. The counterpart's research records are leads, to
be checked again at their sources. Leave its `sections/` and entrypoints unopened, so that
the Spanish is written and judged as Spanish.

`research/renderings.toml` records the witness behind each block quotation.
