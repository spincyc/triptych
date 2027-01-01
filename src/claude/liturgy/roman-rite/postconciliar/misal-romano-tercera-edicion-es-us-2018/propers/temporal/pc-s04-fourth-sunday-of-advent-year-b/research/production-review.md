# Production and review record

## Author-study, iteration 0

Authored 31 December 2026 in `proper-study` v26, run `0543817b2a6c3b8f`, seeded at
commit `cc4eff993c`, by `claude-opus-5-6` in a fresh Claude Code harness subagent
(dispatched reasoning effort high). The study is the *IV Domingo de Adviento, ciclo B*
under the *Misal Romano*, tercera edición (es-US), and *Leccionario* no. 11, for
20 December 2026. It was written in Spanish from the start for an adult in a Hispanic
parish in the United States. No finding was carried into the stage, and no research
record was changed.

### What the study contains

- **Opening** (`sections/00-apertura.tex`): the Mass, its three difficulties, and a
  `maptable` of the twelve appointed texts.
- **Appointed texts** (`sections/05-textos.tex`): the study-text notice; Torres Amat at
  each reading and at the source verses of the two antiphons; Latin incipit and Spanish
  description for each prayer, the Preface and the blessing. One `proper-<key>` label
  for each of the twelve keys.
- **Each text in its setting** (`sections/10-cada-texto.tex`). Cyrus and Ahaz are told
  there before anything is said of Christ.
- **Three interpretations**, with the keys of `research/interpretations.md`:
  `house-for-ever`, `mystery-made-known`, `dew-and-the-opened-earth`. Each uses all
  twelve texts and closes with its own four senses.
- **Comparison** (`sections/50-comparacion.tex`): a table of eight rows and short
  paragraphs on what the three share and where they part.
- Generated date appendix, liturgical resolution with the twelve branches of
  `research/context.md`, scope appendix and *Referencias*.
- `publication.toml`, `proper-components.toml` (schema 2), `format.tex`,
  `generation-metadata.tex` and `web-edition.toml` (eligible, reviewed 2026-12-31).

### Word count

Counted by a script that strips the TeX commands and counts words of letters only:
about 10,250 words in the opening, the texts, the settings, the three interpretations and the
comparison, block quotations excluded; about 13,250 with them. The appendices are not counted.

### Bounds observed

- Disagreements are left standing: Augustine, Lapide, Torres Amat and Bellarmine on
  Solomon; Jerome, Aquinas and Lapide on Is 45:8; the *virtus Altissimi*; the content of
  the mystery; Mary's vow, resolve or purpose; whom Lk 1:27 calls of David's house.
- Is 7:16 is called the hard verse, and Jerome's answer is given as his.
- Chrysostom and Ambrosiaster are reported as dissenting on Mary's question, with the
  Church's teaching beside them (*Lumen gentium* 63; Catechism 506).
- Irenaeus III.21.6 is used for the unlooked-for birth only. The sign from below and from
  above is Aquinas's.
- Nothing is said of the Spanish heard at Mass. The USCCB page was refused to research
  and was not asked again.
- Links between the texts that bear no author's name are said, once in the comparison and
  once in the scope appendix, to be the study's own.
- The scope appendix names the cited works that stand beside words against the Jews, and
  gives the Church's teaching (Catechism 597–598; *Nostra aetate* 4).

### Source limits

The Spanish *Misal*, the printed Mexican *Leccionario* and the United States Spanish
General Instruction were not read. 2 Samuel was not read in Hebrew. Liguori and Leo's
Letter 28 were read in English. Lapide, Albert, Luis de León and Rupert are reported and
not quoted.

### Owed

- The role of the two restricted BAC bindings, told under the checks below.
- The six advisories of the research review still stand in the research records:
  RES-IRENAEUS-IS-7-11, RES-SWEEP-ATHANASIUS-AD-MARCELLINUM,
  RES-BOUND-HOMILIES-ON-LC-1-34, RES-STALE-IRENAEUS-STATUS, RES-BERNARD-2-1-NOTE-LATIN
  and RES-DISPOSITION-IRENAEUS-21-9-CRITERIA.
- `research/source-bindings.toml` has no binding for the Catechism page with nos.
  597–598 (registered artifact `p122a4p2-sp-html-b8fd3cb3`), which the scope appendix
  cites. The page was read at this stage on 31 December 2026 and matched its registered
  hash.
- The generated chronology table is printed in English, and its label at Is 45:8 says
  *salvation* where the antiphon has the Saviour.
- No print proof was made. A trial TeX run outside the repository gave 32 pages with no
  undefined reference and no overfull line.

### Checks on this text

Work was stopped on the coordinator's word before the last round of checks ended.

Run on the present text: `document-types refresh` and its `--check`, the research-edition
component check in source mode, `check-generation-metadata` and `git diff --check`, all
exit 0. `document-schema check` exits 2, because `synthesis.tex` is declared and a later
stage writes it.

Run on the text before its last edit, and not since: `check-web-edition`, the trial web
conversion, and the content preflights `quotation-sources`, `unquoted-not-quoted`,
`house-voice`, `spanish-verb-forms`, `english-leakage`, `citation-format`,
`section-references`, `references-used`, `structural-meta-labels`, `identifiers-resolve`,
`bindings-valid`, `proposal-fields`, `relation-coverage` and the three chronology checks,
all exit 0. `restricted-not-reproduced` exited 1: `research/source-bindings.toml` binds the
two restricted BAC pages of Augustine on Ps 88 (augustinus.it) as `translation-control`.
The last edit replaced the one phrase taken from them with the study's own rendering of
*loquor, sed tua loquor* and took them out of the *Referencias*. The role still has to be
changed in the research record, and the check will fail until it is.
