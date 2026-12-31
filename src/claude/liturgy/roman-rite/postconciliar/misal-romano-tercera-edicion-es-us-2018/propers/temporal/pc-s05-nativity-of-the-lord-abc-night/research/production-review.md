# Production and review record

## Author-study, iteration 0

Authored 31 December 2026 in `proper-study` v26, run `4d76da7fe9920798`, seeded
at commit `3a7a3feff6835583d8b98ca45b491625096a866d`, by `claude-opus-5-6` in a
fresh Claude Code harness subagent (dispatched reasoning effort high). The study
is *Natividad del Señor, Misa de la noche*, `PC-S05-ABC-NIGHT`, under the *Misal
Romano*, tercera edición (es-US), and *Leccionario* no. 14, for 25 December 2026.
It was written in Spanish from the first draft. No finding was carried into the
stage; four research advisories were (below). No research record was changed.

### What the study contains

- **Opening** (`sections/00-apertura.tex`): the three distances the texts keep
  among themselves, one paragraph on the three interpretations, and a `maptable`
  of the sixteen appointed texts.
- **Appointed texts** (`sections/05-textos.tex`): Torres Amat for every Scripture
  text, as a study text and not the proclaimed one; Latin incipit and a Spanish
  description for the antiphon *Gaudeamus*, the prayers, the three prefaces, the
  *Communicantes* and the blessing. Isaiah 9:4 (9:5 in Torres Amat) is left out
  with an ellipsis, as in the readings page.
- **Each text in its setting** (`sections/10-cada-texto.tex`): the old Roman
  lists, the literal context, and the differences between the text heard and
  Torres Amat, the Vulgate, the Hebrew or the Greek that bear on an argument.
- **Three interpretations**, each using all sixteen texts and closing with its
  four senses: `born-today`, `two-appearings`, `child-who-rules`.
- **Comparison** (`sections/50-comparacion.tex`), generated date appendix,
  liturgical resolution, scope appendix and *Referencias*.
- Publication declaration, component manifest, `format.tex`, `web-edition.toml`
  (eligible, no inspection claimed) and the generation record.

The exposition (`00` to `50`) has about 12,260 words, counted after removing TeX
commands and including tables and quotations.

### Research advisories

- **RES-201.** *Non erubuit* is given as a paraphrase of Augustine, *In Ioannem*
  3, 6; the quotation is 2, 15 and the eye-salve 2, 16. Ambrose is cited as
  *De fide* V, 1, 25-26.
- **RES-202.** The Collect's *cuius* and *eius* are said to admit God or the
  light. No step of an argument rests on either.
- **RES-203.** Of the commentators on the older first Mass only Honorius, Rupert
  and Schuster are used, for elements that Mass shares with this one.
- **RES-204.** The opening and the scope appendix say that the date table follows
  the order of the books of the Bible and numbers Isaiah as the Vulgate does.

### Limits

- The readings page of the USCCB answered a script with HTTP 403 on 31 December
  2026. The request was not repeated. The study's wording was therefore not
  compared by script with the proclaimed readings; what it says of them rests on
  the research records.
- No printed copy of the Spanish Missal or of the Mexican Lectionaries was seen.
- The date appendix is generated and its table and notes are in English.
- No PDF was built or inspected at this stage, and no web page was inspected in a
  browser. The Markdown edition was generated and read.

### Checks on the final text

The quotations labelled Sabbatismus were compared by script with the stage's
source passages, and those of Torres Amat with `src/sources/bibles/torres-amat`,
in both cases ignoring case, punctuation and italics. All matched. The own
renderings were made from the same source passages and have had no second
comparison.

| Check | Exit code |
| --- | --- |
| `tools/tpt document-types refresh --check` | 0 |
| `scripts/_proper_study.py check` (content phase, research edition, source mode) | 0 |
| `tools/tpt web-edition` | 0 |
| `check-content-preflight`: references-used, identifiers-resolve, bindings-valid, restricted-not-reproduced, relation-coverage, unquoted-not-quoted, structural-meta-labels, house-voice, section-references, spanish-verb-forms, english-leakage, citation-format, quotation-sources, chronology-record-current, chronology-annotations-current, chronology-claims-supported | 0 each |
| `check-content-preflight`: provenance-matches-run | 0 |
| `tools/check-generation-metadata` | 0 |
| `tools/tpt check-proper-components --phase content --edition research` | 0 |
| `tools/tpt check-web-edition` | 0 |
| `tools/tpt document-schema --phase content check` | 2 |

`document-schema` reports one error: `synthesis.tex`, whose components
`proper-components.toml` lists for the concise study and which a later stage
writes, does not exist yet. `check-web-edition` had exited 1 until the
declaration's `reviewed` date was added.

`citation-format` had exited 1 on an earlier draft for three psalm citations
without both numbers; they were corrected.

## Author-study, iteration 1

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude
Code harness subagent (dispatched reasoning effort high), after the first cold
review of the study. The review had six blocking and two advisory findings. The
whole study was searched for the cause of each one. No research record was
changed, and no block quotation was changed.

- **STU-001.** The words *tua gratia largiente*, which are not in the 2002 Prayer
  over the Offerings, and their paraphrase are gone from both places. The
  priority of grace now rests on Titus 2 and on Jerome. Every other Latin word
  the study quotes from the Missal was compared with the 2002 text; one further
  slip was corrected («esta noche» had been given as words of the
  *Communicantes*).
- **STU-002.** The Latin of Augustine on Psalm 2 (*Enarrationes* 2, 6) is
  credited to Corpus Corporum and Latin Wikisource, CC BY-SA 4.0. The licences of
  all bound sources were gone through; credits were added for the Latin of Jerome
  on Isaiah and on Titus and of Lapide, which the study only consulted.
- **STU-003.** Schuster is no longer cited. The Latin and Greek editions with
  English titles are marked in *Referencias* as Latin or Greek texts.
- **STU-004.** The comparison table names its rows by their content, and the
  remarks on the study's own argument are gone from sections 20 to 50.
- **STU-005.** What a prayer, a reading or an author says is separated from the
  link this study draws, in all three interpretations.
- **STU-006.** Statements about the wording of a text name the text that has it:
  Greek, Vulgate, Torres Amat or the proclaimed reading.
- **STU-007.** Irenaeus is cited as III, 10, 4, with the other numbering given once
  in *Referencias*.
- **STU-008.** Repeated tellings (Honorius, Benedict XVI on the coronation rite,
  Bernard's objector, the road to Calvary) are told once or shortened.

The exposition (`00` to `50`) has about 11,990 words by this iteration's count,
which gives 12,020 for the text of iteration 0; that iteration's own count, made
with another script, was 12,260.

### Limits

- The readings page of the USCCB was asked once more and again answered HTTP 403.
  What the study says of the proclaimed readings rests on the research records.
- The own renderings have had no second comparison at this iteration.
- No PDF was built, and no web page was inspected in a browser.

### Checks on the final text

The checks listed for iteration 0 were run again on the repaired text with the
same results: each exited 0, except `tools/tpt document-schema --phase content
check`, which exited 2 for the one reason given there, that `synthesis.tex` does
not exist yet. The block quotations were compared by script with those of
iteration 0 and are identical.

## Author-study, iteration 2

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude
Code harness subagent (dispatched reasoning effort high), after the second cold
review of the study, which had one blocking and six advisory findings. No research
record was changed.

- **STU-101.** The child of Isaiah 9 is said to be Christ by Jerome, Ambrose, Cyril
  of Alexandria and Aquinas, each with his place, and Aquinas's report of the Jewish
  explanation keeps its extent. On «primogénito» Lapide has the rights of the
  firstborn and Benedict XVI the title of honour. Every sentence about «los Padres»,
  «los autores», «los comentaristas» or «todos», and every sentence or table cell
  that names two authors together, was then compared with the passages. Changed for
  the same cause: the Fathers on Psalm 2 as a whole (now Hilary); the reading
  «juzgar» in Psalm 95 (Augustine, Theodoret, Cassiodorus); who asks which birth the
  *hoy* names; Hilary as one of several; the two comings in Titus (Chrysostom, Cyril
  of Jerusalem, Bernard); Jerome's two explanations of grace; the two comings of the
  psalm; good will (Leo, Augustine, Gregory); the comparison table, where a sentence
  of Bernard's had been given to Augustine too; and, in the scope appendix, what Leo
  and Ambrose each join.
- **STU-102 to STU-107.** Repaired as the review asked. The Collect is said to ask
  for the joy of heaven only, since what is known on earth is there already given.
  Four own renderings changed: Aquinas on Isaiah 9 has «el principado», without a
  possessive; Augustine, sermon 193, 2, goes on to the war of flesh and spirit; his *Enarrationes* 95, 14 and Ambrose on Luke II, 41 lose a full stop
  where the Latin sentence continues.

By one count applied to both texts, the exposition (`00` to `50`) went from 11,717
to 11,813 words. That count is stricter than the one of iteration 1, which gave
about 11,990 for the same earlier text.

### Limits

- The readings page of the USCCB was not asked for again. What the study says of the
  proclaimed readings rests on the research records.
- Benedict XVI's homily of 24 December 2010 was fetched again from the Holy See and
  has its registered SHA-256.
- Three passages were not reread at this iteration: Bernard, *Super missus est* 3, 14;
  Aquinas, *Summa* III, q. 35, a. 8, ad 1; and Irenaeus III, 10, 4. The review had
  found the study in agreement with them, and the sentences that rest on them are
  unchanged.
- No PDF was built, and no web page was inspected in a browser.

### Checks on the final text

The checks listed for iteration 0 were run again on the repaired text. Each exited 0,
except `tools/tpt document-schema --phase content check`, which exited 2 because
`synthesis.tex` does not exist yet. By script, every block quotation is the same as at
iteration 1 except the three named above.

## Author-study, iteration 3

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude
Code harness subagent (dispatched reasoning effort high), after the third cold
review of the study, which had one blocking and three advisory findings. No research
record was changed, and no block quotation was changed.

- **STU-COMPARACION-DISCREPANCIAS.** The comparison names only disagreements that
  sections 20 to 40 report: the *hoy* of Psalm 2 (Hilary's Resurrection had been left
  out too), the coming in Psalm 95, the shoulder and the zeal. Paul is given what
  Titus 2 says. Also corrected there: where «nos» is heard, what Leo and Aquinas say
  of the shoulder, who the child is in the second interpretation, what Bernard joins,
  and in which interpretation «se dió á sí mismo por nosotros» is used.
- **The same cause elsewhere.** The opening, its map, the four senses of each
  interpretation, the comparison and the scope appendix were compared line by line
  with the sections, passages and verses they sum up. Changed in the map: Psalm 2,
  the second antiphon, the Collect, Isaiah, Titus, the Prayer over the Offerings,
  the Prayer after Communion and the blessing. Changed in the senses: Isaiah, Augustine (twice) and the «ought» in
  the first; Paul's command and Bernard in the second; Isaiah, Ambrose, Gregory and
  the anagogical sense in the third.
- **Denials and contrasts.** Taken out where the author does not make them: Leo,
  Augustine beside Arius, Paul (twice), Gregory on the two lists.
- **Verses.** Torres Amat has the trees rejoice in Psalm 95; the shepherds were near
  Bethlehem; the sign is a child in a manger; God broke the yoke of Isaiah 9.
- **STU-MAPA-TERCERA-SUPLICA, STU-FRASES-DE-DOBLE-SENTIDO, STU-LEON-NEGACION.**
  Repaired as the review asked.

By one count applied to both texts, the exposition (`00` to `50`) went from 11,620 to
11,681 words. That script gives fewer words than the one of iteration 2, which gave
11,813 for the same earlier text.

### Limits

- The readings page of the USCCB was not asked for. What the study says of the
  proclaimed readings rests on the research records.
- The Latin of the Missal was not opened again; the map was compared with the
  descriptions in section 05. Benedict XVI, the *Directorio homilético*, the
  *Catecismo*, Lapide and Honorius were not reread, and nothing said of what they
  teach was changed.
- No PDF was built, and no web page was inspected in a browser.

### Checks on the final text

The checks listed for iteration 0 were run again on the repaired text. Each exited 0,
except `tools/tpt document-schema --phase content check`, which exited 2 because
`synthesis.tex` does not exist yet.

## Derive-synthesis, iteration 0

Written 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the accepted expansive study.
No section of that study and no research record of evidence was changed.

### What the concise study contains

- Page 1: the map of the sixteen appointed texts, with the alternatives named, and four
  rows for the senses.
- The generated Scriptural Date and Location page.
- The themes: the texts in the order of the Mass, and then the claim of each of the
  three interpretations and the authors who join two of them.
- The commentary, on eight subjects: who the child is; *hoy*, the time between and the
  kingdom without end; the Lord who comes in Psalm 95 (96); the manger; for whom he is
  born; the shoulder and the cross; what is asked of the faithful; peace and glory.
- The scope appendix, licence credits and Referencias, limited to the places cited.

The themes have 1,445 words and the commentary 2,982, together 4,427, counted with `wc`
on the two source files without their comment lines; markup and references are included.

The four sentences on which the last study review made suggestions were not carried over.
The concise study uses the wording the review proposed, and for the priority of grace it
cites Benedict XVI, homily of 24 December 2010.

### Limits

- By script, every block quotation and every phrase in quotation marks stands word for
  word in the expansive study. The registered passages of the principal quotations and
  reports were read; Hilary's exclusion of the Virgin birth was taken from the study.
- Benedict XVI's homily of 24 December 2010 was fetched again from the Holy See and has
  its registered SHA-256.
- `tools/print-document` exits 2 for this leaf while `homily.tex` does not exist. A
  disposable trial print was made with pdfLaTeX, outside the repository tree of sources.
  It has 12 pages. Page 1 holds the map and the four senses.
- In that print the generated date sheet takes two pages, 2 and 3: the last row, Titus 2,
  and the legend fall on the second. The themes are therefore on pages 4 and 5 and the
  commentary begins on page 6, one page later than the print profile sets. The sheet is
  generated from the chronology record and was not altered here. A print export will
  need this settled first.
- No web page was inspected in a browser.

### Checks on the final text

| Check | Exit code |
| --- | --- |
| `tools/tpt document-types refresh --check` | 0 |
| `scripts/_proper_study.py check` (content phase, synthesis edition, source mode, with the pipeline's requirements) | 0 |
| `tools/tpt check-proper-components --phase content`, synthesis and research editions | 0 each |
| `check-content-preflight --edition synthesis`: references-used, identifiers-resolve, bindings-valid, restricted-not-reproduced, relation-coverage, unquoted-not-quoted, structural-meta-labels, house-voice, section-references, spanish-verb-forms, english-leakage, citation-format, quotation-sources, chronology-record-current, chronology-annotations-current, chronology-claims-supported, provenance-matches-run | 0 each |
| `tools/check-generation-metadata` | 0 |
| `tools/tpt check-web-edition` | 0 |
| `tools/tpt document-schema --phase content check` | 2 |

`document-schema` reports one error: `homily.tex`, whose components
`proper-components.toml` lists and which a later stage writes, does not exist yet.

## Derive-synthesis, iteration 1

Written 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the first cold review of the
concise study (eight blocking and two advisory findings). No section of the expansive
study and no research record of evidence was changed.

### What changed

- The commentary was written again from notes on each of its eight subjects: what is
  difficult in the words, which interpretation takes it up, and what changes for someone
  who hears the Mass. A closing section says once what the three interpretations share,
  where they differ, which authors join two of them and how they complete one another
  (SYN-001, SYN-008).
- St Ambrose's argument from *Expositio evangelii secundum Lucam* II, 36-37, is quoted
  again with his question about the rule of the whole world, followed by the Goths and
  the Armenians and by the peace that an edict cannot give (SYN-002, SYN-010).
- Every sentence that reports an author was compared with the expansive study and, for
  the principal reports, with the registered passage. Arius's purpose is told in the
  study's own voice. The scholium under the name of Titus of Bostra is no longer cited
  (SYN-003). Benedict XVI on grace and freedom was replaced by the expansive study's
  sentence on the teaching of the Church (SYN-004).
- The note on renderings names St Augustine and St Ambrose for the short phrases quoted
  inside a paragraph; no such phrase of St Gregory of Nyssa remains (SYN-005).
- The four names in the proclaimed reading are counted without a count of their words
  (SYN-006). The sentences that introduce the three interpretations, and others whose
  noun had been left out, were rewritten for the ear (SYN-007). Bellarmine's third
  explanation is named by its content (SYN-009).
- To make room, these are no longer cited here: Irenaeus, Theodoret, Honorius, the
  Titus of Bostra scholium, Augustine's Letter 127 and *Enarrationes* 95, 15, Bernard's
  first Epiphany sermon and *Homilies on "Missus est"* III, 14, and the Homiletic
  Directory, n. 116. The appendix, the credits and the Referencias were cut to match.
- The overview row for the allegorical sense adds the census of Augustus as a figure of
  Christ's (Ambrose).

The themes have 1,303 words and the commentary 3,196, together 4,499, counted as in
iteration 0.

### Limits

- By script, every block quotation and every phrase in quotation marks stands in the
  expansive study word for word; cuts inside a block are marked.
- Several sentences still share a run of eleven or more words with the expansive study,
  mostly references, quotations and short reports of an author.
- No printed Spanish Missal or Lectionary was seen. The readings page of the USCCB was
  not requested again.
- `tools/print-document` was not used, because `homily.tex` does not exist yet. A
  disposable trial print was made with pdfLaTeX outside the repository tree of sources,
  with a placeholder in place of the revision stamp. It has 12 pages. Page 1 holds the
  map and the four senses.
- As in iteration 0, the generated date sheet takes two pages, 2 and 3; the themes are on
  pages 4 and 5 and the commentary on pages 6 to 10. The heads of that sheet's table
  print in English (*Passage*, *Context*, *Date*) from the shared table file, which this
  stage does not own.
- No web page was inspected in a browser.

### Checks on the final text

| Check | Exit code |
| --- | --- |
| `tools/tpt document-types refresh --check` | 0 |
| `scripts/_proper_study.py check` (content phase, synthesis edition, source mode, with the pipeline's requirements) | 0 |
| `tools/tpt check-proper-components --phase content`, synthesis and research editions | 0 each |
| `check-content-preflight --edition synthesis`: references-used, identifiers-resolve, bindings-valid, restricted-not-reproduced, relation-coverage, unquoted-not-quoted, structural-meta-labels, house-voice, section-references, spanish-verb-forms, english-leakage, citation-format, quotation-sources, chronology-record-current, chronology-annotations-current, chronology-claims-supported, provenance-matches-run | 0 each |
| `tools/check-generation-metadata` | 0 |
| `tools/tpt check-web-edition` | 0 |
| `tools/tpt document-schema --phase content check` | 2 |

`document-schema` reports the same single error as in iteration 0: `homily.tex`, which a
later stage writes, does not exist yet.

## Derive-synthesis, iteration 2

Written 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the second cold review of the
concise study (two blocking and five advisory findings). No section of the expansive
study and no research record of evidence was changed. The structure and the order of the
subjects are those of iteration 1.

### What changed

- The formula «En la interpretación del «hoy» / de las dos venidas / del rey», which stood
  twenty times in the commentary, no longer opens any sentence. The verse, the author or
  the reason introduces each answer. The «hoy» interpretation is named twice: where it
  starts from the Father's word to his Son, and in the closing section (SYN-101).
- The ten kinds of sentence that the review listed were rewritten, and the map, the
  overview, the themes and the commentary were read again sentence by sentence for others.
  Among those found: «tener por propios los bienes del prójimo», Hilary who «excluye el
  parto de la Virgen», «dicha» beside «alegría», «el que» after «los dos nacimientos», and
  pronouns with two possible nouns (SYN-102).
- Gregory the Great on the manger has again the step of the expansive study: Christ lies
  where the animals eat, to feed the faithful (SYN-103).
- The report of the Homiletic Directory, n. 117, begins from the «hoy» of the Christmas
  Masses, as in the expansive study. The Directory's own words «nacido hoy» are not quoted,
  because the expansive study does not quote them (SYN-104).
- A sentence that compares the authors was added under the manger and under «Para quién ha
  nacido» (SYN-105).
- The sentence on grace and the will is that of the expansive study, word for word, and
  still has no reference, because that study gives none (SYN-106).
- Cyril of Alexandria on the shoulder is cited at I, 5, 21 (SYN-107).

The themes have 1,321 words and the commentary 3,191, together 4,512, counted as in
iterations 0 and 1.

### Limits

- By script, every block quotation and every phrase in quotation marks in the overview,
  the themes and the commentary stands in the expansive study word for word; cuts inside a
  block are marked.
- The authors' registered passages were not opened again. Reports were compared with the
  expansive study.
- A disposable trial print was made with pdfLaTeX outside the repository tree of sources,
  with a placeholder in place of the revision stamp. It has 12 pages, without overfull
  lines. Page 1 holds the map and the four senses. The generated date sheet takes pages 2
  and 3, the themes pages 4 and 5, and the commentary pages 6 to 10, as before.
- No web page was inspected in a browser.

### Checks on the final text

| Check | Exit code |
| --- | --- |
| `tools/tpt document-types refresh --check` | 0 |
| `scripts/_proper_study.py check` (content phase, synthesis edition, source mode, with the pipeline's requirements) | 0 |
| `tools/tpt check-proper-components --phase content`, synthesis edition | 0 |
| `check-content-preflight --edition synthesis`: references-used, identifiers-resolve, bindings-valid, restricted-not-reproduced, relation-coverage, unquoted-not-quoted, structural-meta-labels, house-voice, section-references, spanish-verb-forms, english-leakage, citation-format, quotation-sources, chronology-record-current, chronology-annotations-current, chronology-claims-supported, provenance-matches-run | 0 each |
| `tools/check-generation-metadata`, this guide | 0 |
| `tools/tpt check-web-edition`, this guide | 0 |
| `tools/tpt document-schema --phase content check`, this guide | 2 |

`document-schema` reports the same single error as in iterations 0 and 1: `homily.tex`,
which a later stage writes, does not exist yet.

## Derive-synthesis, iteration 3

Written 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the third cold review of the
concise study (one blocking and six advisory findings). No section of the expansive
study and no research record of evidence was changed. The structure, the order of the
subjects and the way the authors' reasons are compared are those of iteration 2.

### What changed

- **Psalm 95 (96), 13.** The sentence that made joy or fear depend on which coming is
  meant is gone. St Bernard hears reasons for trembling in the verse and shows the child,
  as in the expansive study. After St Augustine's counsel stand his question, what sort of
  love of Christ it is to fear his coming, and his answer, that the Judge will find full of
  joy those who believed in his first coming (SYN-201).
- **The same cause elsewhere.** The sentences of the overview, the themes and the
  commentary in the study's own voice were listed, each with the line of the expansive
  study that says the same. Those without such a line were replaced by what that study
  says there, or left out. Among them: the antiphon that speaks of one birth or the other
  (the Resurrection was missing); the starting point of the «hoy» interpretation; what one
  celebrates who hears Paul; the faithful who sing of what has happened to them; the sign
  that is nothing like what was announced; Leo's faithful who «no solo reciben al niño»;
  «nosotros» as subjects of the king; the child who already bears the Passion; three
  motives for a changed life, where the expansive study gives three things asked; the
  glory that is still lacking; and «las tres interpretaciones se completan».
- **Arius and Augustine.** The commentary says that Augustine's «hoy» gives the Son no
  beginning, because it is eternity (SYN-202).
- **Two authors side by side.** Aquinas and Cyril on the zeal: the closing sentence is
  gone, and Cyril's report has again the freedom given to all the earth. Augustine and
  Bernard on the child, and Leo and Jerome on those who are called: the sentence now says
  the difference (SYN-203).
- The map and the commentary say that the solemn blessing asks for peace and good will
  (SYN-204). The sign in the themes is a child in a manger (SYN-205). The *Communicantes*
  is explained at its first mention in the running text, and «Plegaria Eucarística I» and
  «Canon romano» are joined there, in the map and in the appendix (SYN-206). The paragraph
  on Leo and Cyril of Jerusalem opens with its point (SYN-207).

The themes have 1,336 words and the commentary 3,247, together 4,583, counted as in the
earlier iterations; without markup, about 4,555.

### Limits

- By script, every block quotation and every phrase in quotation marks in the overview,
  the themes and the commentary stands in the expansive study word for word; cuts inside a
  block are marked.
- The registered passage of St Augustine on Psalm 95 (96), section 14, was read again for
  the order of his sentences. The other registered passages were not opened; reports were
  compared with the expansive study.
- A disposable trial print was made with pdfLaTeX outside the repository tree of sources,
  with a placeholder in place of the revision stamp. It has 12 pages, without overfull
  lines. Page 1 holds the map and the four senses; a first wording of the map ran over to a
  second page and was shortened. The generated date sheet takes pages 2 and 3, the themes
  pages 4 and 5, and the commentary pages 6 to 10, as before.
- No web page was inspected in a browser.

### Checks on the final text

| Check | Exit code |
| --- | --- |
| `tools/tpt document-types refresh --check` | 0 |
| `scripts/_proper_study.py check` (content phase, synthesis edition, source mode, with the pipeline's requirements) | 0 |
| `tools/tpt check-proper-components --phase content`, synthesis edition | 0 |
| `check-content-preflight --edition synthesis`: references-used, identifiers-resolve, bindings-valid, restricted-not-reproduced, relation-coverage, unquoted-not-quoted, structural-meta-labels, house-voice, section-references, spanish-verb-forms, english-leakage, citation-format, quotation-sources, chronology-record-current, chronology-annotations-current, chronology-claims-supported, provenance-matches-run | 0 each |
| `tools/check-generation-metadata`, this guide | 0 |
| `tools/tpt check-web-edition`, this guide | 0 |
| `tools/tpt document-schema --phase content check`, this guide | 2 |

`document-schema` reports the same single error as in the earlier iterations: `homily.tex`,
which a later stage writes, does not exist yet.

## Derive-homily, iteration 0

Written 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), from the accepted expansive and
concise studies. Neither study was changed, and no research record of evidence.

### What the homily says

- **Audience**: a Hispanic parish assembly of adults in the United States, at the Mass
  of Christmas night, many of whom may not have come for a long time.
- **Argument**, from `child-who-rules`: the sign given to the shepherds is a newborn
  child, and Isaiah says that this child bears the power on his shoulders. Leo saw those
  shoulders under the cross. From `two-appearings` it takes Bernard on the fear of the
  Lord who comes and on mercy before judgment; from `born-today`, *hoy* and *nosotros*.
- **The decisive detail**: the first reading speaks twice of shoulders, the people's
  under the rod (Is 9:3) and the child's under the rule (9:5). The page of readings, the
  Hebrew and the Vulgate all have it. Before it, the hearer has a helpless child and a
  title of king; after it, a king who takes the weight on himself. Both applications
  rest on this: to bring one's sins to confession, and to take a part of another's load.
- **The practice asked for**: to ask one person of the family or the street what weighs
  most on them, and to take on one part of it.
- **Fathers named**: Leo (Sermon 59, 4), Bernard (Nativity 1, 3-4) and Gregory the Great
  (Homily 5, 3), one thought each and none quoted word for word. The other explanation
  of the shoulder, strength (Jerome's second, Cyril of Alexandria's own), is in the note.
- **Links that are the homily's own** are listed in its terminal note.

The spoken text has 1,315 words, counted without the comment lines: about nine and a
half to ten minutes at 130 to 140 words a minute. This is a calculation; no reading aloud
was timed or heard.

### Limits

- The registered Spanish passages of Leo, Bernard and Gregory were read beside the
  speech. The USCCB page was fetched again and has its recorded SHA-256
  (`37095cfc…`). By script, the speech has one run of six words or more in common with
  that page, the set phrase «paz a los hombres de buena voluntad».
- The two prayers used, the Collect and the Prayer over the Offerings, are described from
  the Latin, only by what they ask. The printed Spanish *Misal* was not seen.
- A disposable print of the homily was made with `tools/print-document`: 4 pages, of
  which the speech takes the first two. It is not a reviewed export.

### Checks on the final text

| Check | Exit code |
| --- | --- |
| `tools/tpt document-types refresh --check` | 0 |
| `scripts/_proper_study.py check` (content phase, homily edition, source mode, with the pipeline's requirements) | 0 |
| `check-content-preflight --edition homily`: references-used, identifiers-resolve, bindings-valid, restricted-not-reproduced, relation-coverage, unquoted-not-quoted, structural-meta-labels, house-voice, section-references, spanish-verb-forms, english-leakage, citation-format, quotation-sources, chronology-record-current, chronology-annotations-current, chronology-claims-supported, provenance-matches-run | 0 each |
| `tools/tpt check-proper-components --phase content --edition homily` | 0 |
| `tools/check-generation-metadata`, this guide | 0 |
| `tools/tpt check-web-edition`, this guide | 0 |
| `tools/tpt document-schema --phase content check`, this guide | 0 |

## Generate-web, iteration 0

Done 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high). This entry records the conversion
only. No section of the three documents and no research record of evidence was changed.

- The expansive study was converted from its committed sources with `tools/tpt web-edition`,
  three times, with the same bytes. Its revision stamp is 2026-12-31T08:21:50Z. The SHA-256 of the
  Markdown, `583675340140803f47ee6982806b298d7d8f0df12b327ae97f6b6a146063b8c0`, is in
  `research/web-artifact.json`.
- `web-edition.toml` lost a comment that belonged to the author-study stage. Its values,
  `reviewed` among them, are as they were.
- By script, the words of the nine authored sections stand in the Markdown in the same
  order. The only differences are link addresses, running heads and the headings of two
  tables, which the shared format supplies.
- The readers of the concise study and the homily were not converted at this stage.

| Check | Exit code |
| --- | --- |
| `scripts/_edition_revision.py show`, for each of the three editions (`uncommitted: false`) | 0 each |
| `tools/tpt web-edition`, expansive study | 0 |
| `scripts/_proper_study.py snapshot-web` | 0 |
| `tools/tpt check-web-edition`, this guide | 0 |
| `tools/tpt document-schema --phase content check`, this guide | 0 |

## Author-study, iteration 4

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the web review of the study,
which had one blocking and four advisory findings. No argument, no research record of
evidence and neither companion was changed.

- **WEB-001.** Seven block quotations stopped in mid-sentence without a mark. Six now end
  with «[…]»: Leo, sermons 29, 1 and 59, 4; Augustine, *Enarrationes* 95, 14 and sermon
  193, 2; Bernard, *Super missus est* III, 14; Ambrose on Luke II, 41. Bernard, Nativity
  4, 3, runs on to the end of its sentence. Every other quotation of the study that comes
  from a Father was compared with its registered passage at its beginning, inside and at
  its end, and Torres Amat with his registered verses. One more unmarked cut was found:
  Augustine, sermon 193, 2, begins in mid-sentence, and is now marked there too. Two
  blocks of Leo and one of Gregory of Nyssa begin in mid-sentence as the continuation of
  the study's own sentence, and stay so. Psalm 95 (96), 1-3 ends with the semicolon of
  its verse, and leaves out the title that Torres Amat prints before verse 1.
- **WEB-002.** The four names of Isaiah 9:5 are called double, and are no longer said to
  have two words each.
- **WEB-003, WEB-004.** The references link part 10 of the Latin Wikisource text for
  Augustine on Psalm 95, and the Sabbatismus page of Irenaeus. Both pages were opened.
- **WEB-005.** The protocol number of the *Misal* is in ordinary type, in both places.

By one count applied to both texts, the exposition (`00` to `50`) went from 12,323 to
12,330 words; that script gives more words than the one of iteration 3.

`research/web-artifact.json` still describes the conversion made before these changes.
No PDF was built, and no web page was inspected in a browser.

### Checks on the final text

The checks listed for iteration 0 were run again on the repaired text, with
`tools/tpt document-types refresh --check`. Each exited 0, `tools/tpt document-schema
--phase content check` included, now that the companions exist.

## Derive-synthesis, iteration 4

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the expansive study had been
changed in author-study iteration 4. Only the commentary and the scope appendix of the
concise study were changed, where those changes reach them.

- **Quotations.** Every block quotation and every phrase in quotation marks was compared
  with its registered passage, or with Torres Amat's registered verse, at its beginning,
  inside and at its end. Bernard, Nativity 4, 3, runs on to the end of its sentence.
  Ambrose on Luke II, 41, and Leo 59, 4, end with «[…]», and Augustine, sermon 193, 2,
  begins with it, as in the expansive study; the shorter extract of sermon 193 ends where
  its sentence ends. One more cut was found: Augustine, *Enarrationes* 2, 6, stops before
  the main clause of the Latin sentence, which the expansive study gives whole. It is now
  marked.
- **Left without a mark.** Leo 29, 1 and 26, 2 begin as the continuation of the study's own
  sentence, with nothing left out between, and end with their sentence. Phrases built into
  a sentence of the study have no cut inside them.
- **Links.** The reference to the *Enarrationes* and the licence credit give part 1 of the
  Latin Wikisource text for 2, 6 and part 10 for 95, 14.
- **No change needed.** The themes give the number of the names in Isaiah 9 and do not
  count their words. The commentary says of Titus 2 only that the two things are said with
  words of one root.

The themes have 1,336 words and the commentary 3,260, together 4,596, counted as in the
earlier iterations; four of them are omission marks.

A disposable trial print was made with `tools/print-document`: 12 pages, without overfull
lines, with the map and the four senses on page 1, the generated date sheet on pages 2 and
3, the themes on 4 and 5 and the commentary on 6 to 10, as before. No web page was
inspected in a browser.

### Checks on the final text

The checks listed for iteration 3 were run again on the repaired text. Each exited 0,
`tools/tpt document-schema --phase content check` included, now that the homily exists.

## Derive-synthesis, iteration 5

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the fourth cold review of the
concise study, which had one blocking finding. Two passages of the commentary were changed.
The expansive study, the homily and the research records of evidence were not.

- **SYN-401.** St Gregory of Nyssa (*In inscriptiones Psalmorum* II, 9) was read again in
  the registered Greek. The return from captivity and the rebuilding of our nature explain
  the title of Psalm 95 (96); in the words «canto nuevo» he hears the mystery of the New
  Covenant announced. The concise study had given the return as his reason for the newness.
  It now reports both things, each as he says it.
- **The same cause elsewhere.** Every other report of an author in the overview, the themes,
  the commentary and the scope appendix was put beside the expansive study and the registered
  passage. One more sentence said something else: St Leo's first Christmas sermon was said to
  end with «Reconoce, oh cristiano, tu dignidad», but further sentences follow in the same
  chapter. The commentary now says, as the expansive study does, that he speaks so in ending.
- **Read again for this.** Augustine, *Enarrationes* 2, 6 and 95, 14, *In Ioannis evangelium*
  2, 15-16, sermon 193, 2; Ambrose, *De fide* III, 7-8 and V, 1, on Luke II, 36-41; Gregory of
  Nyssa II, 8; Hilary on Psalm 2, at the verse; Bellarmine; Cassiodorus; Bernard, Vigil 6, 3,
  Nativity 1, 3-4 and 4, 3, Circumcision 2, 4-5; Leo 21, 3, 26, 2-5, 29, 1 and 59, 4;
  Chrysostom on Titus, at the verse; Cyril of Jerusalem 15, 1-2; Cyril of Alexandria on
  Isaiah I, 5, 21-22; Jerome on Isaiah 9 and on Titus 2; Gregory the Great 5, 3 and 8, 1-2;
  Aquinas on Isaiah 9 and on Titus 2; Lapide on Luke 2, 7. The homily of Benedict XVI of
  2010, *Catecismo* 1165 and *Directorio homilético* 117 were fetched again, and each file has
  its registered SHA-256.

The themes have 1,336 words and the commentary 3,272, together 4,608, counted as in the
earlier iterations.

A disposable trial print was made with `tools/print-document`: 12 pages, without overfull
lines, with the parts on the same pages as before. No web page was inspected in a browser.

### Checks on the final text

The checks listed for iteration 3 were run again on the repaired text. Each exited 0,
`tools/tpt document-schema --phase content check` included.

## Derive-homily, iteration 1

Repaired 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the expansive study (author-study
iteration 4) and the concise study (derive-synthesis iterations 4 and 5) had been changed.
The homily had passed its own review with nine advisory findings. Neither study was changed,
and no research record of evidence.

- **The studies' changes.** None of them reaches a sentence of the homily or its note. The
  homily has no block quotation. Of the passages whose cuts are now marked, its note cites
  Leo 29, 1 and 59, 4 and Augustine 193, 2, and quotes none of them. It gives no count of the
  names in Isaiah 9, no protocol number, and nothing from Gregory of Nyssa.
- **Reports of authors.** Each was read beside its registered passage: Leo 29, 1 and 59, 4;
  Bernard, Nativity 1, 3-4; Gregory the Great 5, 3; Augustine 193, 2; Ambrose, *De fide* III,
  7, 53; Jerome and Cyril of Alexandria on the shoulder; Aquinas on Isaiah 9:6. Two were made
  exact. Gregory says what good will is, and no longer that whoever does one of two things has
  it. The note says that Cyril finds the cross convincing, though he prefers strength.
- **HOM-001.** Those who cannot kneel at the Creed are asked for a profound bow.
- **HOM-002, HOM-004.** «Según él» is gone, and so are the two credentials «que fue papa» and
  the definition of a sceptre.
- **HOM-003, in part.** The speech says that the Lord's coming was heard in the psalm and that
  Bernard recalls that psalm. His next sentence, on a child's crying, is not added: neither
  study has it.
- **HOM-005.** The step into the first reading no longer repeats its verb. «Lo llama Dios» has
  Isaiah as its subject, since it could be heard as said of God.
- **HOM-006.** The note says that one sentence of Bernard follows the published translation
  almost word for word.
- **HOM-008.** The priest is spoken of in the third person throughout the counsel on confession.
- **HOM-007, HOM-009.** Left: they concern only the note, and no statement there is false.
- **Abbreviations of the note.** USCCB, CC BY-SA, CC0, «Sal» and «lect.» are written out. The
  licence credit now names Jerome's translation too.

The spoken text has 1,303 words, counted as at iteration 0: between a little over nine minutes
and ten at 130 to 140 words a minute. This is a calculation; no reading aloud was timed or heard.

A disposable trial print was made with `tools/print-document`: 4 pages, without overfull lines,
the speech on the first two. The USCCB page was not fetched again.

### Checks on the final text

The checks listed for iteration 0 were run again on the repaired text, and `scripts/_proper_study.py
check` also in its artifacts phase. Each exited 0.

## Generate-web, iteration 1

Done 31 December 2026 in the same run by `claude-opus-5-6`, in a fresh Claude Code
harness subagent (dispatched reasoning effort high), after the expansive study had been
changed in author-study iteration 4. This entry records the conversion only, and replaces
what the entry for iteration 0 says of the stamp and the SHA-256. No section of the three
documents, no research record of evidence and no value of `web-edition.toml` was changed.

- The expansive study was converted from its committed sources with `tools/tpt web-edition`,
  more than once, with the same bytes. Its revision stamp is 2026-12-31T13:28:48Z. The SHA-256
  of the Markdown, `7acb367184ae7bb6e5b4d06e4cd25cab7fd4d8cf169f18f381cd8f32111d3469`, is in
  `research/web-artifact.json`.
- Beside the conversion of iteration 0, the Markdown differs only where author-study
  iteration 4 changed the study, and in the stamp.
- By script, the words of the nine authored sections stand in the Markdown in the same
  order, and every phrase set in italics there is in italics in the Markdown. The only
  differences in words are link addresses, internal labels, running heads and the headings
  of two tables, which the shared format supplies.
- The readers of the concise study and the homily were not converted at this stage.

| Check | Exit code |
| --- | --- |
| `scripts/_edition_revision.py show`, for each of the three editions (`uncommitted: false`) | 0 each |
| `tools/tpt web-edition`, expansive study | 0 |
| `scripts/_proper_study.py snapshot-web` | 0 |
| `tools/tpt check-web-edition`, this guide | 0 |
| `tools/tpt document-schema --phase content check`, this guide | 0 |

## Publication

31 December 2026. Install-publication, iteration 0, run `4d76da7fe9920798` of
proper-study v26, by Claude Opus 5.6 in a fresh Claude Code session. No finding was
handed to it. It changed no sentence of the study, the concise study or the homily, and
no research record but this one.

**Reviews.** The dispositions are those in the run's own record. The hash is the start of
the SHA-256 that the run records for the last result.

| Review | Iterations | Last result |
| --- | --- | --- |
| Research | 0 changes required; 1 pass | `f6cb9430fca62af1` |
| Expansive study | 0, 1 and 2 changes required; 3 and 4 pass | `3d029fff726a2b8d` |
| Concise study | 0, 1 and 2 changes required; 3 pass; 4 changes required; 5 pass | `5f82fb8cd338cdd1` |
| Homily | 0 and 1 pass | `d1a6ff9feef58ceb` |
| Source checks before the web page | 0 and 1 pass | `8d6a7c139b783c84` |
| Web page of the expansive study | 0 changes required; 1 pass | `159943554f4968e1` |

The inputs of the five reviews were computed before the first edit of this stage and again
with the catalog, the release records and the inspection in place. Both times each of the
five sets was the one that the run recorded for the last pass.

**Web page.** The expansive study was converted again from its committed sources before
anything was edited. The result is the reviewed page byte for byte, SHA-256
`7acb367184ae7bb6e5b4d06e4cd25cab7fd4d8cf169f18f381cd8f32111d3469`, as in
`research/web-artifact.json`. `web-edition.toml` records the passed web review as the
inspection of that page, with its limits. The web pages of the concise study and the homily
have had no web review; only the converter's checks cover them.

**Release records.** The study, the concise study and the homily each have one, made with
`tools/tpt release-bindings add-publication`, with the status `alpha` under the standing
authorization `perpetual-public-repository-2026`.

**Catalog.** In `es/library/novus-ordo-liturgy.md`, in the row «La Natividad del Señor», the
line *Noche* of the Claude cell, until now `Previsto` with a link to the English study, links
the three Spanish web pages. The catalog has one publication marker for this guide, in
Claude's name because ChatGPT is the primary provider. No other line, cell, row or marker was
changed, and the English catalog was not touched.

**Advisories.** Fourteen stand, none of them blocking: four on the research, two on the
study, three on the concise study, three on the homily and two on the web page.
`evaluations/blocking-findings-v1.toml` has them all. They are left as they are, because this
stage may not change a reviewed text.

**Print.** No print export was asked for, and none was made.

**Checks.** With these edits in place and before this section was written, the following
exited 0 for this guide: the publication-phase check of `scripts/_proper_study.py`,
`tools/tpt web-edition check --leaf` for all three web pages, `check-web-edition`,
`document-library check`, `document-schema check --phase content`,
`document-types refresh --check`, `check-generation-metadata` on each of the three outputs
and, for the whole repository, `release-bindings status`. `tools/tpt public-alpha check`
exited 1 in this checkout, because the browser data have not been built here. With the
browser data of another checkout of this repository it exited 0. The checks of the whole
site and the deployment have not been run.
