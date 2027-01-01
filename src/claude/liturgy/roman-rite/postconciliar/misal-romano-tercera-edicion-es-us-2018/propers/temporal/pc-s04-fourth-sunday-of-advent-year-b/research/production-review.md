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

## Research, iteration 0 (`proper-study` v27)

Done on 1 January 2027 in run `a299a6db7a62c312`, seeded at commit `38e5b34b0a`, by
`claude-opus-5-6` in a fresh Claude Code harness subagent (dispatched reasoning effort
high). The run opened from the records of run `0543817b2a6c3b8f`, which had accepted
none of them.

### Written or changed

- `source-pack.toml` is new: 106 passages, with the original words, a Spanish
  translation where the rights allow, what each says and its limits. The words were
  copied by script from the library's held texts, and the check compares 90 of them.
- `context.md`, `scope.md` and `interpretations.md` were written again in short form.
  The three interpretations and their keys are kept.
- `renderings.toml` has 92 keys in place of 108. The keys that the study's drafts use
  are kept. The BAC keys and those that no interpretation needs are gone.
- In `propers/verified.md` and `instance/manifest.md` only the references, the dates of
  revision and the wording of the Sunday cycle changed. The chronology record was made
  again, and its rows read.

### Corrected

- Preface II: *praevenire* is to go out to meet, and *sustinuit* is more likely
  «awaited» than «bore».
- Irenaeus III.21.6 reads Isaiah's depth and height of Christ's descent and ascent. The
  sign from below and from above is Aquinas's.
- Chrysostom's dissent on Mary's question (Genesis 49, 2) is in the pack.

### Limits

The Spanish *Misal* and *Leccionario* were not read, and the bishops' page of readings
was not asked again. Catechism, councils, *Redemptoris Mater*, Aquinas on Romans, the
Latin Missal and the *Ordo* were fetched again, each with its registered hash. Most
other passages were read in the library's texts and not on a page image in this stage.
Chrysostom's Greek is machine-read. Bede, *Homiliae* I.6, a lead of the handoff, was not
read. No modern exegesis was read.

### Owed to source registration

- The two BAC pages of Augustine on Ps 88 are bound as `translation-control`. Nothing
  uses them now, and `restricted-not-reproduced` exits 1 until the role changes.
- The Catechism page with nos. 597-598 (`p122a4p2-sp-html-b8fd3cb3`), which `scope.md`
  cites, has no binding.
- The bindings and dispositions were made for the long records: 417 bindings stand
  behind 106 passages.
- The machine text of Chrysostom on Romans in Greek (the Aegean PDF) is registered as
  tracked, and the file is not in the checkout.

### Checks

Exit 0: the source pack (`passages`, `bindings`), `_proper_study.py check --phase
research --mode source`, `source-dispositions`, `bindings-valid`, `quotation-sources`,
both chronology checks, `check-generation-metadata` and `git diff --check`. Exit 1:
`restricted-not-reproduced`, for the cause above.

## Source registration, iteration 0 (`proper-study` v27)

Done on 1 January 2027 in run `a299a6db7a62c312` by `claude-opus-5-6` in a fresh Claude
Code harness subagent (dispatched reasoning effort high).

### Written or changed

- `source-bindings.toml` and `source-dispositions.toml` were written again for what the
  guide now relies on: 120 bindings in place of 417, and 121 rows. They hold the sources
  of every passage in the pack and of every key in `renderings.toml`, the Missal, the
  *Ordo*, the calendars and the Bibles, and what settled a wording or a caution. Authors
  the guide reports have the role `direct-witness`.
- No record was added under `src/sources/`: every source was registered already.
- New bindings: the Catechism page with nos. 597-598 and *Nostra aetate* 4. Both pages
  were fetched and read, and their hashes are the registered ones.
- The two restricted BAC pages of Augustine on Ps 88 are no longer bound.

### Corrected in the pack

- The six Augustine keys on Ps 88 name the exact passage in place of the whole file.
- `aug-civ-17-13-place`: all its words are in chapter 13.
- `jerome-is-7-14-now`: its last words are from the comment on v. 15, which is bound too.
- `chrysostom-rom-27-1-obedience`: «Ὑπακοῆς», in brackets before from the sense alone,
  is the reading of the Aegean Greek text, which was fetched and read there.
- `ambrosiaster-q51`: two stray backslashes of the transcription are gone.

### Checked against the bytes

The pack's Latin, Greek and Spanish words were compared by script with the bound
passages, and the Spanish of Sabbatismus with its own text; none is missing. The Catechism,
the councils, *Redemptoris Mater* 13, Aquinas on Rm 16, the *Ordo* (nos. 11, 67 and 93)
and the Missal were read in copies with the registered hash, and the pack's descriptions
agree with them.

### Limits

- The older draft sections cite some sources that the pack does not have, and these are no
  longer bound.
- The rows that queued other commentary for the shared corpus went with their bindings.
  They stand in the repository's history for a later library pass.
- Four Sabbatismus records (Jerome on Isaiah and on Ephesians, Leo, Chrysologus) give the
  licence and no `rights_jurisdiction`. Adding the field would move the fingerprints that
  other guides have pinned, so they were left.
- The file of the Aegean Greek is delivered by the artifact store. Its absence from the
  checkout is not a fault.
- `tools/check-content-preflight --check restricted-not-reproduced` refuses the older
  draft, and the refusal is mistaken. It reads the word «Romanos» in the heading of a
  passage of Chrysostom, translated here from the Greek, as the name of Aquinas's
  restricted commentary on Romans, the one bound source with that word in its identifier.
  Nothing of Aquinas is set there. No other source was bound only to quiet the check.

## Research, iteration 1 (`proper-study` v27)

Done on 1 January 2027 in run `a299a6db7a62c312` by `claude-opus-5-6` in a fresh Claude
Code harness subagent (dispatched reasoning effort high). It repairs the four blocking
findings of the research review and takes up its advisory.

### Changed

- **RES-001.** `bonaventure-lc-1-35` ends at «descendens a Patre luminum». Gideon is out of
  its words and of `says`; the limits say what his Gideon is a figure of. Interpretation 3
  and `renderings.toml` use him only for «comes from above».
- **RES-002.** That the response speaks to God is said only of the *Ordo*'s Latin, in
  `scope.md`, `ta-sal-88-2-5` and `ta-sal-88-2-3`. `bellarmine-ps88-2` spoke of «the
  mercies of the response» and now speaks of v. 2.
- **RES-003.** `renderings.toml` has the key `ta-sal-88-39-52`, with the italic «Señor» of
  v. 39. V. 50 was read word by word on the full-size image of leaf AI158 0052 and agrees
  with the transcription. The limits of both passages say that Torres Amat lacks
  *distulisti*. They name whose Latin has it, because the *Nova Vulgata* does not.
- **RES-004.** The pack, `renderings.toml` and interpretation 3 say where the words stand
  in Bernard's first homily.
- **RES-005 (advisory).** New passage `bede-hom-1-1-believing`, on Lc 1, 36. `lapide-2s7`
  now begins with his words on v. 12. Bernard, *Missus est* IV, 6, was read and left out:
  Bede answers on the same words, and his passage is bound.

The pack has 107 passages and `renderings.toml` 94 keys. Every changed passage was
compared again with the library's text of its source.

### Owed to source registration

- Lapide on 2 S 7, 12 (`chapter-7-verse-12`) is a registered passage without a binding. The
  key is bound through v. 14 of the same text.
- The binding of the Septuagint psalm says that it speaks to God «as the response does».
  That is true of the *Ordo*'s Latin response only.
- V. 50 of Psalm 88 has no row in a collation table.
