# Spanish research

Begin from `ARGS.research_handoff` and the counterpart's research records it
pins. Re-verify at its source every locus, attribution and claim you keep; a
counterpart's verification is never yours. Keep the claim skeleton's
interpretations — the section architecture depends on them — unless your
evidence refutes one, which you report as a finding rather than silently
replace.

Acquire Spanish witnesses for every quotation the studies may use, in this
order: the Holy See's published Spanish for magisterial texts (the
*Catecismo de la Iglesia Católica*, the Second Vatican Council, encyclicals,
the *Instrucción General del Misal Romano*, the *Directorio homilético*); an
identified published Spanish translation of a Father, Aquinas or another
author, registered with its translator, edition and rights; otherwise the
registered original-language witness (Latin, Greek, Hebrew) from which the
study will make its own labelled rendering. Never acquire or quote a Spanish
version made from an English translation. Scripture is quoted from the
registered Torres Amat verse texts
(`artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.*`).
They keep the 1884 spelling and the Vulgate numbering: quote them exactly as
printed, and cite the passage with both numberings.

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
- `source_id` and `locus`: the registered witness and the place in it;
- `translator`: only on a published translation;
- for an own rendering: `original_source_id`, `original_language` (`la`,
  `grc`, `hbo`, `arc` or `syc`) and `original_locus`;
- `notes`, if needed.

The printed label of an own rendering says «traducción propia» (or «del
estudio») and names the original language.

Record in `research/scope.md` which counterpart leads you re-verified,
changed or dropped. Record there too every quotation for which no Spanish
witness exists.
