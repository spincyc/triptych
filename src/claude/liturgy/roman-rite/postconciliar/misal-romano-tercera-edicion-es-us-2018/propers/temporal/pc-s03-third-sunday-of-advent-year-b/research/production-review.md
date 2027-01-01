# Production and review record

## Author-study, iteration 0

Authored 24 December 2026 in `proper-study` v23, run `df1e59e41a15df72`,
seeded at commit `bcec332000c78ce713125e28f3ed4ecb6e65a300`, by
`claude-opus-5-5` in a fresh Claude Code harness subagent (dispatched reasoning
effort high), continued once across an automatic context summary. The stage
found a partial draft left by an earlier, interrupted worker of the same stage
(`publication.toml`, `proper-components.toml`, `format.tex`,
`generation-metadata.tex` and sections 00, 05, 10, 20 and 30); it was revised
throughout and completed, and this worker stands behind every line. The study
is *III Domingo de Adviento, ciclo B*, formula `PC-S03-B`, under the *Misal
Romano*, tercera edición (es-US), and *Leccionario* no. 8, for 13 December
2026, written natively in Spanish for an adult Hispanic parish assembly in the
United States. No prior, carried or advisory finding was forwarded to the
stage. No research record was changed.

### What the study contains

- **Opening** (`sections/00-apertura.tex`): the Sunday's name and its command,
  the three readings, the shared Missal texts, the three interpretations in
  one paragraph with Jerome's disagreement on Is 61, 2 named, and a `maptable`
  of the twelve appointed texts.
- **Appointed texts** (`sections/05-textos.tex`): the Torres Amat notice
  (public-domain study text, not the proclaimed text; italics kept); Torres
  Amat at every Scripture text and at the sources of both antiphons, labelled
  as sources; Latin incipit and Spanish description for the Collect, Prayer
  over the Offerings, Preface, Prayer after Communion and solemn blessing. One
  `proper-<key>` label at each of the twelve keys. Every Torres Amat block was
  compared word for word with the registered verse text (verse-initial
  capitals restored where verses are joined). Is 61, 2 stops at «año de
  reconciliacion con el Señor»; Lc 4, 19's «y el dia de la retribucion» and
  Jn 1, 27's «el cual ha sido preferido á mí» are printed with the caution
  that the *Nova Vulgata* and the proclaimed Spanish lack them.
- **Each text in its setting** (`sections/10-cada-texto.tex`): Universal Norms
  39 and *Praenotanda* 67 and 93; each text's literary context, collation
  points and first witnesses.
- **Three interpretations**, under the lane keys of `research/interpretations.md`,
  each with its difficulty and its four senses, every appointed element
  placed where its argument uses it:
  `one-voice` (difficulty: how the assembly can say the «I» of Is 61, 1);
  `unknown-in-your-midst` (difficulty: Jn 1, 26, how the one who stands among
  them is unknown, and why John says so to the envoys);
  `before-the-judge` (difficulty: the day of vengeance is not proclaimed;
  whether judgment may be preached from this Sunday).
- **Comparison** (`sections/50-comparacion.tex`): a `comparisontable` of seven
  rows and four paragraphs.
- Generated date appendix; **liturgical resolution**
  (`sections/85-resolucion-liturgica.tex`, a `branchtable` with Spanish
  identifiers covering every branch of `research/context.md`, the Gloria, the
  Creed and the omitted memorial of Saint Lucy); **scope appendix and
  Referencias** (`sections/90-alcance-y-referencias.tex`, with the licence
  attributions of `research/scope.md` section 8).
- Publication declaration, schema-2 component manifest (lane `one-voice` now
  also names Gregory the Great among its authors, for *Hom.* 7.2 on voice and
  Word), `format.tex`, `web-edition.toml` (eligible, no inspection recorded)
  and the generation record's contribution line. `main.tex` and
  `generated/scriptural-date-location.tex` were written by `tools/tpt
  document-types refresh`.

### Size

Substantive exposition (opening, each text, three interpretations and
comparison, tables included, block quotations excluded): about 11,200 words;
the prose of the appointed-texts section adds about 1,500. With block
quotations, the resolution and scope appendices and the references, the
section files hold about 17,600 words. No print proof was made.

### Bounds observed

- Quotations follow the voices of `research/renderings.toml`: Sabbatismus
  (CC BY-SA 4.0) as attributed blocks, unaltered except for bracketed
  omissions or a bracketed subject; BAC (Augustine), Ramírez Torres
  (Chrysostom) and Editorial Tradición (Aquinas) only as brief inline
  quotations with translator and locus, keeping *vosotros*; own renderings
  labelled «traducción propia del latín/griego», within each key's extent.
  The *Catecismo* (nn. 678-679) is paraphrased, not quoted, because its text
  could not be compared with the restricted registered page in this stage.
- Jerome on Is 61, 2 is cited for his own construction (year and day together,
  the time of the preaching in the flesh); his polemical alternative is named
  and not stated. Aquinas on Is 61 is not counted with Cyril on Luke and Bede;
  Bede's day of retribution is said to comment the Clementine lemma.
- Jerome, Aquinas and Augustine on Is 35, 4 are given only their first-coming
  reading; every join of the Communion antiphon to the judge who comes again,
  of the Missal's shared texts to the Year B readings, of Augustine's voice
  and Word with his one voice of head and body, of Ep. 130.18 with 1 Ts 5, 23,
  and of the sacrament with the one in the midst, is stated as the study's.
- Chrysostom's lamp at 1 Ts 5, 19 is taken from the study text and from him,
  with the note that the proclaimed Spanish does not keep the image.
- The Spanish response is described as having the sense of Lc 1, 47; the
  study never says the assembly sings Isaiah's words, nor that every parish
  sings the same response.
- *Superseded; corrected on 31 December 2026 (`research/scope.md` sections 3.1 and
  4.9).* Aquinas gives **five** ways of the Lord's nearness in the Latin the study
  follows (Dessain 1857, and Marietti 1929), the fifth *Item ad remunerandum*, with
  Is 14, 1. The 2008 Spanish (Verbo Encarnado) was read and is neither keyed nor
  quoted (binding 130). The published Spanish that is keyed is Editorial Tradición's
  (`aquinas-phil-4-prope-es`), a protected text, quoted no further than that key
  quotes it.
- Bernard is named a Doctor, not a Father; his middle coming is kept apart
  from the Gospel scene.

### Checks run

From the checkout root, one at a time:

- `tools/tpt document-types refresh --leaf …`: rewrote `main.tex` and the
  generated appendix; `--check`: current.
- `scripts/_proper_study.py check --provider claude --document … --phase
  content --edition research --require-presentation --require-format
  --require-authority --require-orientation --require-orientation-v4 --mode
  source`: pass.
- `tools/check-content-preflight --edition research`, one check at a time:
  `spanish-verb-forms`, `english-leakage`, `citation-format`,
  `quotation-sources` (33 block quotations, each naming a recorded rendering),
  `house-voice`, `structural-meta-labels`, `section-references`,
  `references-used` (27 entries; it first refused the Bede entry's compound
  locus, rewritten as «Lc 1, 48 y Lc 4, 19»), `unquoted-not-quoted`,
  `restricted-not-reproduced`, `relation-coverage`, `bindings-valid`,
  `identifiers-resolve`, the three chronology checks, `proposal-fields` (not
  in scope for schema 2) and `provenance-matches-run` with this run's
  identity: pass.
- `tools/source-library validate --bindings research/source-bindings.toml`
  (127 bindings): valid, after one full `validate` by the shared warm script.
- `scripts/_proper_study.py source-dispositions`: fails on a library payload
  outside this leaf, not on the study:
  `src/sources/works/gregory-the-great/homiliae-in-evangelia/editions/2026-09-17-wikisource/artifacts/wsexport-complete-epub-50cc6f72/gregory-whole.epub`
  is recorded as tracked storage but is absent from the checkout. Reported for
  routing; nothing under `src/sources/` was changed.
- `tools/tpt web-edition` into the run's author-study iteration-0 probe root:
  converts; the Markdown has no raw TeX command and carries the
  `proper-<key>` anchors.

Owed to the coordinator under the maintainer's ruling that no site building,
tests, release or deployment run before the text is accepted: `make
check-sources`, browser-data products and the public site; no test suite or
inventory refresh was run.

## Author-study, iteration 0, run `fee263a21c9e312f` (31 December 2026)

proper-study v26, seed commit `a64d1f7167a65210443d0614fe7df59de4cda875`. The
entry above describes the study of an earlier run, which was sent back. The
study now in `sections/` was written afresh from `research/` and `propers/`;
none of that earlier text was used. The entry above is kept as its record.

### What the study contains

- Opening with the map of the twelve texts; the texts in the Torres Amat, or in
  Latin incipits with a description; each text in its setting; the
  interpretations `one-voice`, `unknown-in-your-midst` and `before-the-judge`,
  each with four senses; a comparison; the appendices on the celebration and
  its options and on scope, and the Referencias. The appendix of dates and
  places is generated.
- Every one of the twelve elements is used in the argument of each
  interpretation.

### Size

Words of the study itself, counted without block quotations, labels and
comments: opening 805, appointed texts 899, each text 1,609, `one-voice` 1,959,
`unknown-in-your-midst` 2,071, `before-the-judge` 2,045, comparison 728; in all
about 10,100, of which about 9,200 outside the section of the appointed texts.
Block quotations add about 1,900, and the two written appendices about 2,100.
A trial print has 32 pages.

### Bounds observed

- The first reading is said to stop at the year of favour in the Spanish only.
  No judgment is drawn from the unread clause; it is drawn from John's answer,
  1 Thess 5:23 and the Preface. The authors' disagreement on the day of
  recompense is stated, each in his own name.
- Is 35:4 is read of the first coming with Irenaeus, Cyril of Jerusalem,
  Jerome, Hilary and Augustine; Rupert and Durandus alone carry the antiphon to
  the second.
- Cyril of Alexandria's sentence on Lk 4:19 is introduced as a fragment of the
  Greek catenae, beside his different reading in the commentary on Isaiah.
- The *Directorio homilético*, no. 89, is used under its own name, as guidance
  for those who preach.
- The polemic listed in `research/scope.md` section 4.7 is not quoted; the
  scope appendix says where it stands and gives the Church's teaching.
- The Augustine of the BAC and the Aquinas of Editorial Tradición are quoted
  only briefly and inside the text.
- Eusebius, Theodoret's other places, Albert on Lk 4:19, Honorius, Basil and
  Paul VI are in the research and not in the study, for length.

### Source limits

The Spanish *Misal*, the printed Mexican *Leccionario* and the Spanish book of
blessings were not seen. The Latin of the prayers was read again in the 2002
Missal, and nos. 678-679 of the *Catecismo* on the Holy See's page, both
identical to their registered digests. The rows and source notes of the
generated appendix of dates are in English, as the generator gives them.

### Owed in the research records

- `research/scope.md` sections 3.6 and 4.2 and binding 46: that Cyril on Luke
  is known from catena fragments, that Payne Smith's English has the sentence
  on 4:19, and what stays uncertain.
- `research/scope.md` section 3.14 and binding 175: the *Directorio
  homilético*, nos. 87-89, on John the Baptist on these Sundays.

### Checks run on this text

All exit 0: `tools/tpt document-types refresh --check`;
`scripts/_proper_study.py check` (content, research edition, source mode);
`tools/check-proper-components`; `tools/check-generation-metadata`; the
eighteen checks of `tools/check-content-preflight --edition research`,
`provenance-matches-run` with this run's identity among them; `tools/tpt
web-edition`; `git diff --check`; a trial print with no undefined reference and
no overfull line. `tools/document-schema check` exits 2 on one point only, that
`synthesis.tex`, which a later stage writes, does not exist yet.

## Research, iteration 0, run `7ff544146f4176e5` (1 January 2027)

Workflow `proper-study` v27, commit `41a7754ea1c93fd54f5f6c4da3bceaf6a9f3deab`.
Model `claude-opus-5-6`, dispatched reasoning effort high, in a Claude Code
subagent, continued once across an automatic context summary. No finding was
forwarded to the stage.

**Written.** `source-pack.toml` is new: 64 passages, of which 9 are withheld for
rights. `context.md` (800 words), `interpretations.md` (about 2,250),
`scope.md` (about 2,100), `propers/verified.md` (833) and `instance/manifest.md`
(501) replace much longer records. `renderings.toml` goes from 98 entries to 67:
12 of Torres Amat, 18 of published translations and 37 of the study's own.
`review-dependencies.toml` keeps 16 paths. Only the opening comment of
`chronology-inputs.toml` changed, and the generated chronology was made again.

**Decided.** The three interpretations of the handoff hold and keep their keys.
Seven leads were corrected or narrowed and one was dropped (`scope.md` §3).

**Read.** The Latin Missal, the *Ordo lectionum*, the United States calendar for
2027, the *Nova Vulgata*, the *Directorio homilético*, the *Catecismo*, Francis's
*Angelus* of 17 December 2017 and the passages of the source pack, in the
registered texts. Every row of the table of dates was read against its verses,
and none needed correction. The witnesses to Jn 1:6-8 give no date for John's
sending, and the row says so.

**Limits.** The Spanish *Misal* and the printed *Leccionario* are not held. The
USCCB's page of Spanish readings had refused an earlier run and was not asked
again. Digital Latin and Greek texts were used with their misprints marked; page
images were not compared again.

**For the next stages.** `source-bindings.toml` and `source-dispositions.toml`
still describe the earlier, larger record. The present sections were written
from it and name some rendering keys that no longer exist.

## Source registration, iteration 0, run `7ff544146f4176e5` (1 January 2027)

Workflow `proper-study` v27. Model `claude-opus-5-6`, dispatched reasoning effort
high, in a Claude Code subagent. No finding was forwarded to the stage.

**Written.** `source-bindings.toml` and `source-dispositions.toml` were written
anew. They went from 324 bindings to 111 and from 333 rows to 113. What is left is
the books that settle the Mass and its texts, the sources of `source-pack.toml`
and `renderings.toml`, and what settled a right. Every source already had a
record, so nothing was added or changed under `src/sources/`. The sources of
`scope.md` §8 are no longer bound.

**Checked here.** The hashes of the 17 files the research stage fetched match
their records. The published Spanish of 18 renderings was matched to the
registered texts. The collation of Torres Amat has a row for each of the 38 verses
used, and none of the edition's five tables of corrections touches them. The
*Catecismo*, the *Directorio homilético*, the calendar, the *Ordo* and the Latin
Missal were read again at the places bound.

**Corrected.** The locus of `aug-s171-3` in the source pack: its words all stand in
section 3 of the sermon.

**Limits.** The bindings say which readings are an earlier run's: the United States
General Instruction, the day's Spanish readings, the 2008 variations to the Missal,
the Greek New Testament, the restricted Spanish translations with their notice of
rights, CSEL 44 and two texts of Aquinas on Paul.

## Research, iteration 1, run `7ff544146f4176e5` (1 January 2027)

Workflow `proper-study` v27. Model `claude-opus-5-6`, dispatched reasoning effort
high, in a Claude Code subagent. Five blocking findings and five advisories of the
first research review were forwarded.

**Changed.** Each sentence was compared again with its source before it was
rewritten.

- Chrysostom on Phil 4:4-6: the pack now has his words on those who mourn, on joy
  in affliction and on the second consolation. The Difficulty of
  `unknown-in-your-midst` no longer offers mourning for sin as an answer to the
  bereaved.
- The *Directorio homilético*, 95, gives the Sunday's name and not the rose colour.
- The rights table follows the rights record of each artifact: three rows replace
  the two that were wrong.
- Jerome on Eph 5:20 is now the study's own version. Augustine, Tractate 4.6, and
  Chrysostom on Jn 1:26 were translated again. `renderings.toml` keeps 67 entries:
  12 of Torres Amat, 17 of published translations and 38 of the study's own.
- Irenaeus III.9.3, Durandus and Rupert are each given their own clause. The quotation
  from Durandus now runs to his «with trust».
- The advisories were also met: the claim of `before-the-judge` names those whom
  John calls, and warnings were added to six entries of the pack and to
  `scope.md` §6.

**Length.** `scope.md` about 2,300 words, `interpretations.md` about 2,330.

**For the next stages.** `source-bindings.toml` still describes Sabbatismus on Eph
5:20 as the rendering's witness; that text is now only the reason for not quoting
it. The present sections were written before this record and quote it.

## Author-study, iteration 0, run `7ff544146f4176e5` (1 January 2027)

Workflow `proper-study` v27. Model `claude-opus-5-6`, dispatched reasoning effort
high, in a Claude Code subagent, continued once across an automatic context summary.
No finding was forwarded to the stage.

**Written.** All the files in `sections/` were written anew from `interpretations.md`
and `source-pack.toml`, and replace the study of run `fee263a21c9e312f`. The blocks of
Torres Amat were kept and matched again to the registered verse text. The component
manifest now counts only the texts each section argues from
(`argued-elements-v1`). `publication.toml`, `generation-metadata.tex` and
`web-edition.toml` follow.

**Length.** 8,506 words of exposition, by the preflight count.

**Read beyond the excerpts of the pack.** These details were read in the registered
text of a packed passage and are not in its excerpt: Gregory VII.1 (the question of
the two sayings, and the angel's words to Zechariah) and VII.3 (the custom of the
sandal); Jerome on Is 61:1 (the same speaker as before; the Jordan); Irenaeus III.9.3
(captives of sin) and II.22.2 (the year of twelve months); Augustine, Tractates 2.8
(the wounded heart) and 4.7 (the herald's cry), Sermons 171.1-3 (the Samaritan; the
guilt not taken) and 21.2 (the publican), and 293.3 (whoever said he was the Christ would be believed); Cyril of Alexandria on Lk 4:18 (the Spirit
his by nature); Cyril of Jerusalem, Catechesis 22.8 (not always in white); Chrysostom
on 1 Thess 5:19 (water, dust and earthly cares) and on Phil 4:5 (gentleness to
enemies); Bernard, Vigil IV.1 and IV.10.

**Limits.** The Spanish *Misal* and the printed *Leccionario* were not seen. The
Spanish proclaimed is known from an earlier run's reading of the USCCB page. Cyril of
Alexandria on Lk 4:19 is in the pack and was not used. The contribution line of run
`fee263a21c9e312f` stays in `generation-metadata.tex` as the record of the earlier
text.

**Open, in a file of another stage.** `source-bindings.toml` gives eight restricted
artifacts the role `translation-control`: six pages of the BAC's Augustine, Chrysostom
on John by Ramírez Torres, and Aquinas on Philippians of 1978. The preflight check
`restricted-not-reproduced` refuses that role. The study prints nothing from them.
