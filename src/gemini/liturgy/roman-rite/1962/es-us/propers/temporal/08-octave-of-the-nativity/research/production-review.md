# Production Self-Review & Cold-Review Remediation Log

- **Document:** `liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity` (`es-US`, Google Gemini)
- **Occasion:** La Octava de la Natividad del Señor (*In octava Nativitatis Domini*, I clase, Estación en Santa María en Trastévere; viernes 1 de enero de 2027, *Missale Romanum* de 1962, pp. 33--34, unidades marginales 226--235)
- **Initial authoring date:** 2026-12-21
- **Cold-review remediation date:** 2026-12-21 (remediating all 5 Blocking and 8 Advisory findings recorded in untouched `research/cold-review.md`)
- **Leaf path:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity`

---

## 1. Cold-Review Remediation Ledger (Blocking 1--5 & Advisory 1--8)

Every finding in `research/cold-review.md` (archived verbatim from the independent native-Spanish blind review) was verified directly against tracked witnesses in `src/sources/` and remediated cleanly inside this leaf root:

### Blocking Findings (1--5)

| # | Cold-Review Defect | Verified Remediation |
| --- | --- | --- |
| **1** | Direct quotation in `«...»` translated from an English-only source (St. Robert Bellarmine / O'Sullivan 1866: `«no con la espada, sino con la cruz»` in `sections/08-comparison.tex` L9 and `research/scope.md` L9). | Removed `«...»` in both `sections/08-comparison.tex` and `research/scope.md`, expressing Bellarmine's point in indirect Spanish prose and crediting his explicit citation of St. Augustine (`son victorias ganadas no con la espada sino con la cruz, como recuerda Belarmino citando a san Agustín`). Audited all 17 section files to confirm zero other English-only authors (Bellarmine, Alphonsus, Schuster, Guéranger) appear in quotation marks. |
| **2** | Six verified 1962 Latin pointing/conclusion discrepancies (`et, intercedente`, `Iesum Christum, Filium tuum:`, Secreta `Per Dominum nostrum Iesum Christum`, Preface stray `semper,`, Introit `nomen eius, magni`, Epistle `pro nobis, ut`) plus count slip (`dos rasgos` for three) in `sections/02-appointed-text.tex`. | Aligned all six Latin texts in `sections/02-appointed-text.tex` verbatim to `propers/verified.md` and tracked 1962 controls (`et, intercedente`; `Iesum Christum, Filium tuum:`; `Per Dominum nostrum Iesum Christum [Filium tuum: ...]` with matching prose description; `nos tibi semper et ubique`; `nomen eius, magni`; `pro nobis, ut`) and corrected `dos rasgos decisivos` to `tres rasgos decisivos`. |
| **3** | Internal digitization, collation, and workflow/audit jargon leaked into reader-facing prose and apparatus (`colacionada a 200 y 400 ppp`, `verificado así en PL 24 frente a la errata de imprenta IDES`, `La colación directa`, `testigo histórico auxiliar` / `testigos de apoyo`, `síntesis editorial` / `síntesis de conjunto`, `autores portadores`, `en latín verificado`, `textos OCR` / `capas OCR latinas` / `capa latina`), plus factual ambiguity in `sections/15-concise-apparatus.tex` L5 grouping Bede/Sicard/Rupert with the four English-only authors. | Eliminated all digitization, collation, OCR, and workflow/role terms across `sections/02, 03, 04, 05, 06, 07, 09, 10, 14, 15`; moved the Sabbatismus `IDES`/`IOES` note cleanly into `sections/09-scope.tex`; rewrote `sections/15-concise-apparatus.tex` L5 to separate clearly the four English-edition authors (always indirect Spanish prose) from Bede, Sicard, and Rupert (summarized in prose in the concise edition and quoted directly from Latin in the expansive study); trimmed repetitive guardrail recitations in `sections/10-references.tex` and `sections/15-concise-apparatus.tex`. |
| **4** | Banned Spanish AI jargon (`horizonte` ×5, `tejerse`, `convergencia luminosa`, `regla hermenéutica`, `síntesis fecunda`, `carriles aislados`, `choca y dialoga`, `Tal insistencia litúrgica no es accidental`), interpretive `lectura` collisions (`La primera lectura... La segunda lectura`, etc.), self-narration (`guían el presente estudio`, `este trabajo`, `elemento por elemento`, `ya vimos`, `como citamos`), and English book titles (`The Sacramentary`, `The Liturgical Year`, `The Incarnation, Birth, and Infancy of Jesus Christ`) in Spanish body prose. | Replaced all 5 occurrences of `horizonte` (`01`, `06`, `09`, `13`, `21`) and every flagged cliché across `03`, `04`, `05`, `07`, `08`, `14`; removed every interpretive `lectura` collision (leaving only literal Mass-reading uses and Bernard's verbatim Sabbatismus quote); eliminated all self-narration and back-references (`01`, `03`, `04`, `05`, `06`, `07`); replaced English book titles in Spanish body prose (`03`, `04`, `05`, `06`, `07`, `14`) with natural Spanish/original names (*Liber Sacramentorum*, *El Año Litúrgico*, meditaciones sobre la Circuncisión), confining the consulted English public-domain editions cleanly to *Referencias*. |
| **5** | Unexpanded abbreviations (`LXX`, `PL`, `PG`, `CSEL`, `ST`) on first use in `main` and/or `synthesis`, plus unused Reference loci in `sections/10-references.tex` (`y Sermón en la Octava` of St. Bernard; uncited *Hadrianum* `fols. 9, 83v y Suplemento fol. 159`). | Replaced raw `LXX` in map tables (`01`, `11`) with `Setenta` and expanded `Setenta (Septuaginta, LXX)`, `Patrologia Latina (PL)`, `Patrologia Graeca (PG)`, `Summa Theologiae (ST)`, `Corpus Scriptorum Ecclesiasticorum Latinorum (CSEL)`, `Orden de San Benito (O.S.B.)`, and `Compañía de Jesús (S.J.)` on first use in both `main` and `synthesis`; removed the uncited Bernard division (`y Sermón en la Octava`) and uncited *Hadrianum* folios from `sections/10-references.tex` (and `sections/09-scope.tex` / `research/scope.md`). |

### Advisory / Minor Findings (1--8)

| # | Advisory Item | Verified Remediation |
| --- | --- | --- |
| **1** | Augustine `Enarr. in Ps. 88`, § 15 (`exhibendo veritatem imples promissa tua`) rendered with `realizas`. | Refined to `y manifestando tu verdad cumples tus promesas?` in both `sections/03-detailed-commentary.tex` and `sections/14-concise-commentary.tex`. |
| **2** | Hosea 12 verse numbering (`Os 12, 11` Hebrew vs. Vulgate `Os 12, 10`) in `sections/05-lane`. | Updated to `(Os 12, 10; hebreo 12, 11)`. |
| **3** | Homily terminology & oral polish (`20-homily.tex` & `21-homily-note.tex`): postconciliar collision `oración después de la Comunión`, `veintidós palabras`, slightly defensive Marian clause, missing Jerome/Cyril and Bede provenance in note. | Replaced with `la Poscomunión`, `una escena de un solo versículo`, and affirmative Marian wording (`Honrar a María es glorificar el sí humilde con que acogió al Salvador...`); added concise attributions for St. Jerome, St. Cyril of Alexandria, and St. Bede the Venerable in `sections/21-homily-note.tex` (note summary and `\section*{Referencias}`). |
| **4** | Homily PDF 7-line spill onto page 3 before terminal note on page 4. | Gently tightened ~65 spoken words cleanly in `sections/20-homily.tex` (**1,521 spoken words**, squarely inside 1,300--1,700) and balanced `sections/21-homily-note.tex` so `homily.pdf` now settles cleanly on **3 full pages** (pp. 1--2 spoken homily, p. 3 note + references + timestamp + rights box). |
| **5** | Scratch PDFs missing rendered UTC revision timestamp (`\tptrevisionstamp`). | Rebuilt all three final PDFs (`main`, `synthesis`, `homily`) via `tools/print-document build`, populating rendered UTC timestamps on the final page and PDF `ModDate` metadata cleanly. |
| **6** | Torres Amat Gradual label (`Sal 97 (98), 3b-4a y 2` while quoting full v. 4) and `glosa(s) explicativa(s)` wording in `02-appointed-text.tex`. | Updated Gradual label to `Sal 97 (98), 3b-4 y 2` (in `sections/02-appointed-text.tex` and `research/renderings.toml`) and replaced `glosa(s) explicativa(s)` with `añadido explicativo` / `aclaraciones de traductor` (and `glosa` -> `explica` in `06-lane`). |
| **7** | Semantic macro misuse (`\latin{...}` on Greek/Hebrew transliterations). | Replaced `\latin{...}` with `\emph{...}` on all Greek and Hebrew transliterations across `sections/02`--`09`, `13`, `14` (and replaced `\latin{Ángel del gran consejo}` in `03` with `«Ángel del gran consejo»`), reserving `\latin{...}` strictly for Latin. |
| **8** | Tiny omitted clause in Bede `In Lucam` I (`beda-in-lc-2-21-octava`, `04-lane` L68: `in quibus maxime luxuria regnat`). | Restored exact clause `, en los que sobre todo reina la lujuria.` in `sections/04-lane-eighth-day-circumcision-and-saving-name.tex`. |

Additionally, post-remediation `check-content-preflight --edition synthesis` surfaced a standalone psalm-numbering phrasing mismatch in `sections/13-concise-themes.tex` L7 (`sigue la Vulgata` vs. `es la de la Vulgata`), which was resolved cleanly without altering the exact 11-page layout.

---

## 2. Final Compiled PDFs & Web Editions

### Compiled PDFs (via `tools/print-document build`, 0 Errors / 0 Undefined Refs / 0 Overfull `\hbox`)

| Edition | Pages | Contract Target | Pagination & Metadata Notes |
| --- | ---: | --- | --- |
| Expansive Study (`main.tex`) | **42** | 20--50 pp. | Rendered UTC revision timestamp & `ModDate` verified; 0 errors, 0 overfull `\hbox`, 0 undefined refs. |
| Concise Comparative Study (`synthesis.tex`) | **11** | 10--12 pp. | Exact `interpretive-pagination-v1` anchors verified in `synthesis.aux`: `inventory` + `overview` + all 4 senses on **p. 1**, `chronology` on **p. 2**, `themes` on **pp. 3--4**, `commentary:start` on **p. 5**; rendered UTC timestamp & `ModDate` verified; 0 errors, 0 overfull `\hbox`. |
| Parish Homily (`homily.tex`) | **3** | 3--6 pp. | **1,521 spoken words** (matches `sections/21-homily-note.tex`); zero orphan tail — spoken homily fills **pp. 1--2**, notes/references/timestamp/rights box fill **p. 3**; 0 errors, 0 overfull `\hbox`. |

### Web Editions (Audited via `tools/web-edition` + `Python-Markdown`, Recorded in `web-edition.toml`)

| Edition | Rendered Words | Fragment Links | Raw TeX / Empty `<th>` | Markdown SHA-256 |
| --- | ---: | :---: | :---: | --- |
| Main (`08-octave-of-the-nativity`) | **24,389** | 0 / 0 | 0 / 0 | `61a49d8187e3e13a03f5efa31533b789ea20a825cea422ef776448bfcf3c6219` |
| Synthesis (`08-octave-of-the-nativity-synthesis`) | **6,470** | 0 / 0 | 0 / 0 | `253fd2aced3736dca633d31ec5a92037b2ed526b12561a68baa96d1d284c6204` |
| Homily (`08-octave-of-the-nativity-homily`) | **2,166** | 0 / 0 | 0 / 0 | `94c1efb1a8ab46a597a8ddd774194f770028e815d214b735676ff1db560f6250` |

---

## 3. Post-Remediation Verification Gates (All Exit 0)

1. `tools/tpt proper-chronology record --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity --check` — **EXIT 0** (`current`)
2. `tools/tpt proper-chronology annotations --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity --check` — **EXIT 0** (`current`)
3. `tools/check-proper-identity --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity` — **EXIT 0**
4. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity --phase scope` — **EXIT 0**
5. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity --phase content` — **EXIT 0**
6. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity --phase artifacts` (with `synthesis.aux` and compiled `print-document` PDFs) — **EXIT 0**
7. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity` (default/leaf, `--edition research`, `--edition synthesis`, `--edition homily`) — **EXIT 0** across all 4 scopes (69 bindings, 0 restricted, 36 recorded renderings across 42 block quotes, 0 English-mediated quotes, 0 `vosotros` leaks, 0 English leakage, 0 house-voice errors, 0 unused references)
8. `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity` — **EXIT 0**
9. `tools/document-schema check --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity` — **EXIT 0** (`1 documents, 3 outputs: 0 source schema errors.`)
10. `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-the-nativity` — **EXIT 0** (`1 eligible, 0 conditional, 0 ineligible.`)
