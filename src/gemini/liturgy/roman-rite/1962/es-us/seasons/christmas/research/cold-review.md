# Independent Cold Review — *Celebrar la Navidad: Manual del tiempo de Navidad en el rito romano de 1962* (`es-US`)

- **Document:** `src/gemini/liturgy/roman-rite/1962/es-us/seasons/christmas/`
- **Edition / Language:** Gemini (`liturgy-reference-v1`, `seasonal-handbook-1962`), U.S. Hispanic Catholic Spanish (`es-US`)
- **Review Date:** `2026-12-13`
- **Reviewer Role:** Independent blind-reader cold reviewer (zero authoring history on this leaf)
- **Verdict:** **`REPAIR REQUIRED`**

---

## Executive Summary

This handbook is a substantive, warm, doctrinally sound, and generally idiomatic U.S. Hispanic Catholic Spanish (*ustedes*) exposition of the 12-day 1962 *Tempus Nativitatis* (First Vespers of 24 December through None of 5 January). Its liturgical architecture under the 1960 *Codex Rubricarum* is overwhelmingly accurate (all 12 Latin Collects match the 1962 *Missale Romanum* word for word including conclusion lengths; the Saturday Marian Mass *Vultum tuum* with *Et te in veneratione*, Holy Innocents rubrics, three Christmas Masses, and *Alma Redemptoris Mater* seasonal shift are verified; zero newly composed vocal prayers or invented Spanish collect translations appear; and all 15 Torres Amat study blocks and 12+ spot-checked Greek/Latin own renderings are genuinely faithful to the primary witnesses without English mediation).

However, independent inspection of all 16 TeX sections, `publication.toml`, `format.tex`, `web-edition.toml`, `research/renderings.toml`, `research/source-bindings.toml`, the underlying artifacts in `src/sources/works/`, the generated web Markdown (`christmas.md`), and the compiled 46-page print PDF (`main.pdf`) surfaced **six concrete blocking defects** (CC BY-SA attribution omissions, `Referencias` missing from the print TOC, a mixed *vosotros*/*ustedes* phrase inside an `es-US` own rendering, verifiable liturgical/historical/canonical/arithmetic errors, and an internal audit leak plus orphan claims/citations). Once these six blocking items (and the prioritized polish items) are repaired and the PDF and web outputs regenerated, the handbook will be ready for release.

---

## Blocking Findings (`REPAIR REQUIRED`)

### B1. Missing Mandatory CC BY-SA 4.0 and CC BY-SA 3.0 Attributions for Two Licensed Digital Witnesses

- **Files / Lines:**
  - `sections/99-referencias.tex:41` (St. Augustine) and `sections/99-referencias.tex:51` (St. Gregory the Great)
  - `sections/95-acerca-de-este-libro.tex:16`
  - `research/renderings.toml:306, 336, 396`
- **Issue:** An artifact-level rights audit of all 150 bindings and 53 `spanishwitness` renderings confirms that **two Latin patristic witnesses used directly for block quotations are CC BY-SA licensed**, not raw public-domain scans:
  1. `artifact.augustine.in-iohannis-evangelium-tractatus.2026-sophia-scriptura-pl35-latin.complete-normalized-7305191e` — `rights_status = "licensed"`, **`license = "CC-BY-SA-4.0"`**, attribution: **Sophia Scriptura** (`https://sophiascriptura.com/fathers/augustine-tractatus-ioannem/`). Used for `agustin-jn-2-16` (`sections/06-misas-de-la-aurora-y-del-dia.tex:37–39`) and `agustin-jn-124-5` (`sections/07-el-cortejo-de-cristo.tex:47–49`).
  2. `artifact.gregory-the-great.homiliae-in-evangelia.wikisource-web-2026-09-17.complete-extracted-text-dc25dd69` — `rights_status = "licensed"`, **`license = "CC-BY-SA-3.0"`**, attribution: **Wikisource en latín** (contributor `Mizardellorsa`, `https://la.wikisource.org/wiki/Homiliarum_in_Evangelia`). Used for `gregorio-hom-8-1` (`sections/05-primeras-visperas-y-misa-de-medianoche.tex:44–46`).
  Yet `sections/99-referencias.tex:41` and `99-referencias.tex:51` declare both entries solely as `dominio público` without naming Sophia Scriptura, Latin Wikisource, contributor Mizardellorsa, their URLs, or their CC BY-SA licenses; and `sections/95-acerca-de-este-libro.tex:16` asserts globally that all block renderings derive from `ediciones históricas o críticas en dominio público`.
- **Concrete Fix:**
  1. In `sections/99-referencias.tex:41`, add explicit CC BY-SA 4.0 attribution for the Sophia Scriptura digitized Latin text of *In Iohannis Evangelium Tractatus* (`https://sophiascriptura.com/fathers/augustine-tractatus-ioannem/`, licencia CC BY-SA 4.0; texto latino subyacente de Migne PL 35 en dominio público).
  2. In `sections/99-referencias.tex:51`, add explicit CC BY-SA 3.0 attribution for the Latin Wikisource transcription of *Homiliae in Evangelia* (Wikisource en latín, colaborador Mizardellorsa, `https://la.wikisource.org/wiki/Homiliarum_in_Evangelia`, licencia CC BY-SA 3.0; texto latino subyacente de Migne PL 76 en dominio público) — or, alternatively, re-verify `gregorio-hom-8-1` directly against a tracked public-domain Migne PL 76 witness and rebind `renderings.toml` and `source-bindings.toml`.
  3. Update `sections/95-acerca-de-este-libro.tex:16` to note that the two digital Latin transcriptions (Sophia Scriptura, CC BY-SA 4.0, y Wikisource en latín, CC BY-SA 3.0) carry their respective licenses alongside the public-domain historical editions, and record the license notes in `research/renderings.toml:306, 336, 396`.

### B2. `Referencias` Omitted from Print PDF Table of Contents (`Índice`)

- **File / Line:** `sections/99-referencias.tex:1` (`\section*{Referencias}\label{app:referencias}`)
- **Issue:** Inspection of `.scratch/phase2/hb-tlm-chr/pdf-out/main.toc` and `main.pdf` page `i` (`Índice`) confirms that because `99-referencias.tex` uses starred `\section*{Referencias}` without a TOC entry, `Referencias` (pp. 41–44) is completely absent from the print Table of Contents (which stops at `C Acerca de este libro`). By contrast, the web Markdown (`christmas.md:1067`) promotes it to `## Referencias {#app:referencias}` inside `[TOC]`, creating a print/web mismatch.
- **Concrete Fix:** Change `sections/99-referencias.tex:1` from `\section*{Referencias}\label{app:referencias}` to `\section{Referencias}\label{app:referencias}` (matching the English 1962 seasonal handbooks `advent` and `christmas` and accepted by `tools/check-content-preflight` `SPANISH_REFERENCES = r"\\section\*?\{Referencias\}"`), or add `\phantomsection\addcontentsline{toc}{section}{Referencias}` immediately after `\section*{Referencias}` if unnumbered styling is preferred, then rebuild and confirm `Referencias` appears in `Índice` with a valid PDF link.

### B3. Mixed *vosotros* (`vuestra`) and *ustedes* (`miren`) Inside an `es-US` Own Rendering

- **File / Line:** `sections/06-misas-de-la-aurora-y-del-dia.tex:38` (`agustin-jn-2-16`)
- **Issue:** Inside the handbook's own `es-US` translation (`voice = "own-rendering"`, `language = "es-US"`) of St. Augustine's *Tract. in Ioann.* 2, 16 (*Intendat ergo Charitas vestra, et videte quod dico*), line 38 reads:
  > `Atienda vuestra caridad y miren lo que digo`
  `vuestra` belongs to the banned *vosotros* paradigm (`src/sources/inventories/liturgical-terms-es-us-v1.toml:362–367`), and pairing `vuestra` with the *ustedes* imperative `miren` in the same clause produces a jarring regional hybrid. The automated `spanish-verb-forms` check missed it solely because it exempts `spanishwitness` environments for historical quotations.
- **Concrete Fix:** Replace `Atienda vuestra caridad y miren lo que digo` with consistent `es-US` *ustedes* phrasing faithful to Augustine's Latin, e.g., `Atienda su caridad y miren lo que digo` or `Presten atención, amados hermanos, y miren lo que digo`.

### B4. Liturgical, Historical, and Canonical Factual Errors

1. **Vigil of Christmas misclassified as a *fiesta* (`sections/05-primeras-visperas-y-misa-de-medianoche.tex:3`):**
   - **Issue:** Line 3 calls 24 December `la Vigilia de Navidad en morado (fiesta de primera clase que, cuando el 24 de diciembre cae en domingo...)`. Under the 1960 *Codex Rubricarum* (RG 30 a, RG 91 row 5) and the 1962 *Missale Romanum* (p. 15, *In vigilia Nativitatis Domini, I classis*), 24 December is a **vigilia de primera clase**, not a *fiesta*.
   - **Fix:** Change `fiesta de primera clase` to `vigilia de primera clase`.

2. **Wrong Breviary date and unheld/unlisted *Liber Pontificalis* citation for St. Telesphorus (`sections/03-como-roma-formo-la-navidad.tex:33`, `sections/12-ferias-de-enero-y-umbral-de-epifania.tex:20`):**
   - **Issue:** `03:33` attributes the medieval legend of St. Telesphorus instituting Midnight Mass and the *Gloria* to `el Liber Pontificalis, en Sicardo de Cremona y en las antiguas lecciones del Breviario para el 5 de enero`, and `12:20` repeats `presente en el Liber Pontificalis, en Sicardo de Cremona y en antiguas lecciones del Breviario (Pustet 1888, pp. 22*--23*)`.
   - **Evidence:** Direct inspection of the bound passage record (`passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-hist-telesphorus-three-masses`) confirms two defects:
     - Pustet 1888 pp. `22*–23*` prints those lessons in the *Appendix Officia propria* for the Roman clergy under **`Die 12. Februarii`** (12 February), **not** 5 January.
     - That same record explicitly states: `the Liber Pontificalis is not held in this library`. Moreover, *Liber Pontificalis* is absent from `sections/99-referencias.tex` and `research/source-bindings.toml`, so citing it alongside held primary texts breaks source verification and references parity.
   - **Fix:** Correct `para el 5 de enero` in `03:33` to `del oficio propio del clero romano (12 de febrero)` (matching Pustet 1888 pp. `22*–23*`), and remove direct citation of the unheld `\work{Liber Pontificalis}` (grounding the medieval attribution cleanly in Sicardo de Cremona and the 1888 Roman clergy proper lessons, or citing Martindale 1908 only if verified there).

3. **Imprecise U.S. territorial law on January 1 / missing Diocese of Honolulu (Hawaii) exception (`sections/04-oracion-hogar-y-fiesta.tex:46`, `sections/95-acerca-de-este-libro.tex:65`):**
   - **Issue:** `04:46` states: `el 25 de diciembre es siempre día de precepto; respecto al 1 de enero, cuando cae en sábado o en lunes, la obligación de asistir a Misa se levanta ordinariamente en la mayoría de las diócesis estadounidenses (cf. notas del Liturgical Calendar de la USCCB de 2026), aunque conviene confirmar siempre el aviso de la propia diócesis, pues algunas provincias eclesiásticas conservan normas particulares.`
   - **Evidence:** Note 4 of the leaf's own bound `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.miscellaneous-notes` documents the **1992 Honolulu decree limiting the Diocese of Honolulu (Hawaii) to two holy days of obligation** in the entire year (**December 8 and December 25**), meaning **January 1 is never a holy day of obligation in Hawaii**, even when it falls Tuesday–Friday. Meanwhile, the provincial differences mentioned in Note 6 govern the *Ascension*, not January 1. Attributing the January 1 exception to `algunas provincias eclesiásticas` while omitting Hawaii misstates the actual U.S. territorial exception.
   - **Fix:** State plainly in `04:46` (and summarize in `95:65`) that in the Latin-rite dioceses of the continental United States, 25 December is always of obligation and 1 January is of obligation Tuesday–Friday (abrogated when it falls on Saturday or Monday), while **in the Diocese of Honolulu (Hawaii), under its 1992 particular decree, only 8 December and 25 December are holy days of obligation** (so 1 January is never of obligation there), retaining the pastoral advice to check local diocesan notices.

### B5. Internal Calendar-Arithmetic Contradiction (100 vs. 101 Seasons)

- **Files / Lines:**
  - `sections/12-ferias-de-enero-y-umbral-de-epifania.tex:10` vs. `12:11`
  - `sections/05-primeras-visperas-y-misa-de-medianoche.tex:3`
  - `sections/07-el-cortejo-de-cristo.tex:9`
  - `sections/08-domingo-dentro-de-la-octava.tex:3, 8, 9, 10`
  - `sections/11-santisimo-nombre-de-jesus.tex:8, 9`
- **Issue:** Python verification of all Christmas seasons from `2020/21` through `2120/21` confirms that `research/calendar-verification.md` and the table in `95-acerca-de-este-libro.tex:33–57` correctly count **101 seasons** (`15 + 14 + 14 + 14 + 14 + 15 + 15 = 101`, yielding **246** Mon–Fri ferias on Jan 2–5). Over **100** seasons (`2020/21–2119/20`), the feria count is **244**, not 246. Yet:
  - `12:10` falsely states `A lo largo de cien temporadas aparecen doscientas cuarenta y seis ferias de este tipo`, directly contradicting the very next bullet (`12:11`: `cincuenta y siete de ciento una temporadas`).
  - `05:3` (`catorce veces por siglo`), `07:9` (`cuarenta y cuatro veces por siglo`), `08:3,8–10` (`quince` + `cuarenta y cuatro` + `veintiocho` + `catorce veces por siglo` = **101**), and `11:8–9` (`cincuenta y ocho` + `cuarenta y tres veces por siglo` = **101**) all call counts out of **101** seasons `"por siglo"` (per 100 years).
- **Concrete Fix:** Correct `cien temporadas` in `12:10` to `ciento una temporadas`, and replace every `"veces por siglo"` phrasing that quotes a 101-season numerator with either `"en ciento una temporadas"` / `"de cada ciento una temporadas"` or — even better under `guidance/editorial.md` (§ *Weigh the subject*, keeping calendar arithmetic out of devotional prose) — plain proportions in the body (e.g., `en seis de cada siete años`, `aproximadamente una de cada siete temporadas`) while keeping exact 101-season totals in the Appendix C table (`95:28–58`).

### B6. Internal Audit Leakage and Orphan Claims / Unused Citations

- **Files / Lines:**
  1. `sections/95-acerca-de-este-libro.tex:64`: Prints `(Los cánones 806 \S~1 y 1247 del Código de 1917 no figuran entre las fuentes citadas aquí.)` directly in reader-facing prose. This is a textbook internal source-audit / negative-search leak (`guidance/editorial.md` § *State the finding, not the process that produced it* and § *Use the reader's words*); a reader has never seen those two canons mentioned and gains nothing from being told which canons were excluded from the bibliography.
  2. `sections/95-acerca-de-este-libro.tex:25`: Credits Martindale (1908) for `el pesebre de Greccio (1223)`, **but Greccio (1223) never appears anywhere in the handbook!**
  3. `sections/90-recorrido-diario.tex:40` and `sections/99-referencias.tex:55`: Cite St. John Chrysostom's `Homilías VIII--IX sobre san Mateo` / `Homiliae in Matthaeum 8--9`, **but Homily VIII on Matthew is never cited or discussed anywhere in the body** (`sections/07-el-cortejo-de-cristo.tex:63–67` uses only Homily IX, as confirmed by `research/source-audit.md:33` and `research/renderings.toml:412`).
- **Concrete Fix:**
  1. Delete `(Los cánones 806 \S~1 y 1247 del Código de 1917 no figuran entre las fuentes citadas aquí.)` from `sections/95-acerca-de-este-libro.tex:64` (keep the audit bound solely in `research/source-audit.md`).
  2. Remove `el pesebre de Greccio (1223)` from `sections/95-acerca-de-este-libro.tex:25` (or add a grounded sentence on Greccio 1223 in `04-oracion-hogar-y-fiesta.tex` §4.1).
  3. Change `Homilías~VIII--IX sobre san Mateo` to `Homilía~IX sobre san Mateo` in `sections/90-recorrido-diario.tex:40` and `Homiliae in Matthaeum 8--9` to `Homiliae in Matthaeum 9` in `sections/99-referencias.tex:55`.

---

## Polish / Non-Blocking Suggestions

### P1. Concrete Typographical & Grammar Errata in Body Prose
- **`sections/06-misas-de-la-aurora-y-del-dia.tex:19`:** Missing accent in `el oráculo más celebre` $\rightarrow$ **`célebre`**.
- **`sections/06-misas-de-la-aurora-y-del-dia.tex:19`:** The parenthetical Spanish gloss of the Day Mass Introit includes `y su nombre será llamado Ángel del gran consejo`, which translates the clause `et vocabitur nomen ejus, magni consilii Angelus` omitted from the quoted Latin incipit right before it. Extend the Latin incipit to include `et vocabitur nomen ejus, magni consilii Angelus` so Latin and gloss match.
- **`sections/07-el-cortejo-de-cristo.tex:13`:** Third-person indirect exposition of St. Stephen's Collect shifts abruptly into direct second-person prayer: `pide al Padre que sepamos... rogar por sus perseguidores a Jesucristo, tu Hijo`. Change `tu Hijo` to `su Hijo` (keeping the Latin `(Dominum nostrum Jesum Christum, Filium tuum)` in parentheses).
- **`sections/02-el-admirable-intercambio.tex:54` (`beda-lc-2-7`):** Translating Bede's Latin *reficeret* as `para refocilarnos a nosotros, como animales santos` uses a false friend / archaic Latinism that carries an incongruous sensual or gloating nuance in modern `es-US` Spanish. Replace `refocilarnos` with `alimentarnos` or `sustentarnos` (matching Gregory's identical phrasing in `05:45`: `para alimentar a todos los fieles`).

### P2. Unexpanded Abbreviations on First Use (`guidance/editorial.md` § *Translate in the sentence and expand abbreviations*)
- **`RG`, `RGMR`, `RGBR`:** `RG` first appears at `03:58` (after `Rúbrica General` at `01:7` and `Rúbricas Generales` at `03:57` without introducing `(RG)`), while **`RGMR`** (`03:59`, 6× total) and **`RGBR`** (`03:60`, 6× total) are **never expanded anywhere in the entire book** (not even in Appendix C or `Referencias`)! Expand each on first use: `Rúbricas Generales (RG)`, `Rúbricas Generales del Misal Romano (RGMR)`, and `Rúbricas Generales del Breviario Romano (RGBR)`.
- **`PL` and `AAS`:** `PL` first appears unexpanded in `03:29` and `03:46` (only expanded in `99:20`); `AAS` first appears unexpanded in `03:50` and `03:54` (only expanded in `95:5`). Expand `Acta Apostolicae Sedis (AAS)` at `03:50` and move `PL 202` out of body witness headers (see P5) or expand `Patrologia Latina (PL)` on first use.
- **`CIC`, `NCCB`, `CSEL`:** Add `(CIC)` when `Codex Iuris Canonici` first appears at `04:41` (before `CIC 1983` at `04:46`); expand `National Conference of Catholic Bishops (NCCB)` at `95:65` and `Corpus Scriptorum Ecclesiasticorum Latinorum (CSEL)` at `99:43`.

### P3. Web-Edition Stanza Collapse in the Five Latin Hymns (`sections/92-oraciones-recibidas.tex:141–287`)
- **Issue:** In `92-oraciones-recibidas.tex`, stanzas of *Jesu Redemptor omnium*, *A solis ortus cardine*, *Salvete flores Martyrum*, *Jesu dulcis memoria*, and *Adeste fideles* are separated with `\\[0.35em]` inside a single `\latin{...}` group. While LaTeX adds vertical space in the PDF, Pandoc converts `\\[0.35em]` to a plain `<br>`, collapsing each 24–32-line hymn into one unbroken italic block in `christmas.md:817–965`.
- **Suggestion:** Close and reopen `\latin{...}` across blank lines (separate paragraphs) between stanzas so stanza breaks render clearly in both print PDF and web Markdown.

### P4. Misleading Bibliographic Citations of English Translations Under Original-Language Titles (`sections/99-referencias.tex:49, 62, 63`)
- **Issue:** `99:49` cites `Francisco de Sales, san. Introduction à la vie dévote ... (edición histórica Rivingtons, Londres, 1876)`, `99:62` cites `Teresa de Jesús, santa. Libro de la Vida ... (ed. Lewis y Zimmerman, Londres, 1904)`, and `99:63` cites `Teresa del Niño Jesús, santa. Histoire d'une âme ... (ed. T. N. Taylor, Londres: Burns and Oates, 1912)`. All three London imprints are **English translations** (properly summarized in prose without `spanishwitness` blocks, as `95:16` states), not French or Spanish editions.
- **Suggestion:** Label them transparently in `99-referencias.tex` (e.g., `trad. inglesa de Rivingtons, Londres, 1876`; `trad. inglesa de D. Lewis y B. Zimmerman, Londres, 1904`; `trad. inglesa de T. N. Taylor, Londres: Burns and Oates, 1912`), so readers are not misled about the language of the consulted imprint.

### P5. En-Dashes (`--`) in Witness Headers and Book-Style Citation Discipline (`guidance/editorial.md` § *Cite like a book*)
- **Hyphens vs. En-Dashes:** All **19** `spanishwitness` headers containing numeric ranges (`05:38, 44`; `06:11, 31`; `07:41`; `08:17, 29, 39`; `09:19, 37`; `11:18, 40`; `12:24`; `92:308, 312, 316, 320, 324, 328`) use single ASCII hyphens (`-`, e.g., `Lc 2, 6-14`, `pp. 200-201`) instead of LaTeX en-dashes (`--`), whereas the body prose uses `--` (and `01:7` uses a literal Unicode en-dash `–` in `72 a–b`). Standardize all numeric ranges to `--`.
- **Body Witness Headers & Inline Print Pages:** Nine `spanishwitness` headers (`02:11`, `03:29`, `03:46`, `07:5`, `07:19`, `07:41`, `07:59`, `11:32`, `11:40`) and several body sentences (`03:7, 19, 24, 40`; `05:48`; `07:17`; `10:19`; `11:30, 38`; `12:20`) carry full edition/volume/page strings (e.g., `en Breviarium Romanum, Pustet 1888, p. 184`, `PL 202, col. 76`, `Clásicos Castellanos, vol. 41, t. III, 1922, pp. 150-151`). Moving edition/imprint/page detail into `Referencias` and keeping body witness headers uniform (`Autor, Obra, lugar [traducción propia del latín/griego]`) will make the reading experience cleaner and align more closely with `guidance/editorial.md` § *Cite like a book*.

### P6. Bracketed Editorial Summary Inside Direct Quotation of Durandus (`sections/07-el-cortejo-de-cristo.tex:6`)
- **Issue:** `durando-vii-42` ends inside the `spanishwitness` block with an editorial summary in brackets (`[el segundo, de voluntad sin obra, en san Juan; el tercero, de obra sin voluntad, en los Santos Inocentes]`), because Durandus VII, 42 only treats St. Stephen there and addresses St. John and the Innocents in subsequent chapters.
- **Suggestion:** End the `spanishwitness` quotation cleanly after `bienaventurado Esteban.` and state the remaining two kinds of martyrdom in the following prose sentence.

### P7. Light Spanish Register & Editorial Polish
- **`01:30–34`:** Line 30 introduces `tres reglas claras:` before a single unbulleted `studyframe` paragraph; either format the three rules as short bullets or phrase line 30 as `conviene tener presente este criterio práctico:`.
- **`01:33`, `92:294`, `99:6, 20`:** `colacionada`/`colacionado` is technically valid in Spanish philology, though `cotejada`/`cotejado` reads more naturally to U.S. Hispanic Catholics.
- **`06:3` & `06:29`:** Replace `dos horizontes crecientes de luz` (`06:3`) with `dos etapas crecientes de luz` and trim the significance assertion `el Evangelio más alto del año litúrgico` (`06:29`) to `el Prólogo de san Juan (Jn 1, 1--14)` (`guidance/editorial.md` § *Say what the texts say, plainly*).
- **`04:59`:** `evita dos extremos igualmente equivocados` lightly echoes the "two opposite distortions" formula discouraged by `guidance/editorial.md`; simplify directly to `distingue con claridad la alegría de la fiesta de la sobriedad propia de cada viernes`.
- **Chapter-closing summary sentences (`02:65`, `07:69`, `08:49`, `09:41`, `10:55`, `12:28`):** Several chapters end with a brief recapitulating sentence (`Así se despide el año viejo...`, `Así entrega el tiempo de Navidad la antorcha...`), especially `09:41` right after Psalm 89 and `12:28` right after Isaiah 60:1–3. Consider trimming 2–3 of these so the Scripture or Father has the last word (`guidance/editorial.md` § *Let the source have the last word*).
- **Appendix A title consistency (`90:38, 77, 81`):** `90:38` writes `In Galatas` and `90:77, 81` write `In Lucam`, whereas Chapters 6–8 use Spanish titles (`Comentario a la Carta a los Gálatas`, `Exposición sobre san Lucas`). Unify to Spanish titles in Appendix A.
- **Minor key typo (`07:59` & `research/renderings.toml:399`):** Key name `brevario-inocentes-vi` misspells `breviario` (internal only; harmless if left unchanged, easy to fix if updated in both files).
- **PDF log minor warnings (`pdf-out/main.log`):** Resolve `Underfull \hbox (badness 10000) in paragraph at lines 2--69` (near `generation-metadata.tex` at `main.tex:68–69`) and `ignored: Infinite glue shrinkage found in box being split [28]` (`longtable` break in `90-recorrido-diario.tex`) when recompiling after repairs.

---

## Verification Summary

### 1. Spanish Voice, Register & Conventions (`es-US`)
- **Audience & pronouns:** Consistently addresses readers with **`ustedes`** throughout all 16 sections (`abren`, `intenten`, `busquen`, `sigan`, `elijan`, `acudan`, `lean`, `consulten`). Zero *vosotros* forms in the handbook's own prose; *vosotros* appears legitimately only in verbatim 1884 Torres Amat quotations — with **one blocking exception** inside the `es-US` own rendering of St. Augustine (`06:38`, `Atienda vuestra caridad y miren lo que digo`, B3).
- **Punctuation & typography:** Proper Spanish angular guillemets `«...»` used throughout with zero stray ASCII/TeX double quotes; Spanish biblical citation style (`Lc 2, 6--14`; comma between chapter and verse, period between non-contiguous verses, semicolon between groups); Vulgate/Hebrew dual psalm numbering explained clearly and applied uniformly (`Sal 97 (98)`, `Sal 89 (90)`, `Sal 109 (110)`, `Sal 71 (72)`, `Sal 44 (45)`, `Sal 118 (119)`). Divine pronouns (`Él`) are consistently capitalized across own prose and own renderings.
- **Latin glosses:** Clean and orthodox throughout; notably *Alma Redemptoris Mater* (`92:112`) is accurately explained as `la Madre del Redentor` (never `redentora`). One archaic false friend (`refocilarnos` for *reficeret* in Bede, `02:54`) and one missing accent (`celebre`, `06:19`) flagged in P1.
- **Voice & Catholic stance:** Warm, reverent, tradition-inhabiting prose free of secular-audience apologetics, hostile-seminar framing, and AI translationese. One internal audit leak (`95:64`, B6) and unexpanded acronyms (`RG`/`RGMR`/`RGBR`/`AAS`/`PL`, P2) identified.

### 2. 1962 Liturgical, Historical, Doctrinal & Canonical Accuracy
- **1962 *Tempus Nativitatis* & 1960 *Codex Rubricarum*:** Verified directly against bound `vatican-typica-1962` passages and `src/sources/calendars/roman-1962/propers.yaml`:
  - Strict 12-day bounds: First Vespers of 24 Dec through None of 5 Jan (RG 72 a–b), cleanly separated from *Tempus Epiphaniae* (5–13 Jan) and from the 1969 postconciliar calendar.
  - All 12 Latin Collects in `92-oraciones-recibidas.tex` verified word for word (including exact 1962 conclusion lengths and St. Sylvester's canonical SHA-256 `61fa6b8e...`) against the 1962 *Missale Romanum* controls.
  - All 1960–1962 rubrical distinctions verified: single II-class Octave (RG 63–70); 1 Jan elevated to I class (*In Octava Nativitatis Domini*); Holy Innocents unconditionally red with *Gloria*, *Te Deum*, *Alleluia* (*Laudate, pueri*), *Ite*, no folded chasubles; Sunday within Octave simplified to 1 Nocturn / 3 Lessons (RGBR 162 a, 220); St. Thomas of Canterbury (29 Dec) and St. Sylvester I (31 Dec) reduced to commemorations in Lauds and Low Mass (omitted on Sunday); Jan 2–5 alternation between Holy Name (II class, Sunday Jan 2–5 or Jan 2 fallback, omitting St. Telesphorus on Sunday Jan 5), Saturday Marian Mass *Vultum tuum* (*Missa II: A Nativitate usque ad Purificationem*, IV class, with Marian Preface *Et te in veneratione* verified in 1962 Missal pp. [44]–[45]), and Mon–Fri ferias (IV class, Jan 1 Mass with *Gloria* and Nativity Preface, no Creed or proper *Communicantes*); *Communicantes* *noctem sacratissimam* at Midnight Mass only; St. Joseph insertion of 13 Nov / 8 Dec 1962 accurately noted; *Benedictus* Lc 1, 70 restored to *sicut locutus est*.
  - St. John Chrysostom Homily V on Titus confirmed to cover both Tit 2:11–15 and Tit 3:4–7 (including the ruined-house analogy at `06:9`).
  - **Defects found:** Vigil of Christmas called `fiesta de primera clase` instead of `vigilia de primera clase` (B4.1); St. Telesphorus Pustet 1888 lessons misdated `5 de enero` instead of `12 de febrero` plus unheld *Liber Pontificalis* cited (B4.2); 100 vs. 101 seasons calendar-count mismatch (B5).
- **Canon Law Separation (Historical / 1962 / 1983 CIC + USCCB):** Clear three-tier separation of Trento/Baltimore 1889, CIC 1917 + 1959 Vigil anticipation decree, and CIC 1983 + *Paenitemini* + USCCB 1966/1983–84/2026 norms; Friday penitential character of 26–31 Dec and 2–5 Jan is accurately explained. **Defect found:** Imprecise description of U.S. Jan 1 exceptions omitting the Diocese of Honolulu (Hawaii) decree (B4.3).
- **No Invented Vocal Prayers:** Verified — zero newly composed vocal prayers and zero Spanish translations masquerading as vocal prayers; all 12 collects, *Alma Redemptoris Mater*, responsories, antiphons, 5 hymns, and 3 canticles are printed in verified Latin with clearly labeled Spanish exposition (`Guía para orarla` / `Sentido...`).

### 3. Rights, Quotations & Primary Witness Spot-Check (14 Witnesses Verified)

| Key | Type / Voice | Underlying File Checked in `src/sources/works/` | Result |
| --- | --- | --- | --- |
| `torres-amat-sal-2-11`, `lc-2-6-14`, `jn-1-1-14`, `sab-18-14-15`, `jn-10-11-15`, `sal-89-1-4-12`, `lc-2-21`, `hch-4-10-12`, `is-60-1-3`, `lc-1-46-55`, `lc-1-68-79`, `lc-2-29-32`, `sal-2-7-12`, `sal-95-1-13`, `sal-97-1-9` (all 15) | `scripture-study-text` (`es`) | `felix-torres-amat/.../verse-text-{21,25,27,49,50,51}/*.tsv` | **Verbatim exact match** (1884 orthography preserved; superscriptions/`Entonces María dijo:` cleanly omitted; standing study-text notices present in `01:33`, `92:306`, `95:15`, `99:19`). |
| `luis-de-leon-jesus` | `published-translation` (`es`) | `luis-de-leon/.../ia-ocr-vol-3-54c92be7/source.txt` (pp. 150–151) | **Faithful** to 1922 Onís text (16th-c. spelling preserved; obvious IA OCR blemishes `semejanga`, `süs`, `otros` cleanly resolved). |
| `pius-xi-quas-primas` | `own-rendering` (`la` $\to$ `es-US`) | `pius-xi/quas-primas/.../text.txt` (PD) | **Faithful**, idiomatic direct rendering from Latin. |
| `gregorio-hom-8-1` | `own-rendering` (`la` $\to$ `es-US`) | `gregory-the-great/.../gregory-whole.txt` (**CC-BY-SA-3.0**) | Faithful direct Latin rendering; **missing CC BY-SA 3.0 Wikisource/Mizardellorsa attribution (B1)**. |
| `agustin-jn-2-16` | `own-rendering` (`la` $\to$ `es-US`) | `augustine/in-iohannis-evangelium-tractatus/.../source.txt` (**CC-BY-SA-4.0**) | Faithful direct Latin rendering; **missing CC BY-SA 4.0 Sophia Scriptura attribution (B1)**; **mixed `vuestra` + `miren` (B3)**. |
| `agustin-jn-124-5` | `own-rendering` (`la` $\to$ `es-US`) | `augustine/in-iohannis-evangelium-tractatus/.../source.txt` (**CC-BY-SA-4.0**) | Faithful direct Latin rendering; **missing CC BY-SA 4.0 Sophia Scriptura attribution (B1)**. |
| `cirilo-lc-2-7` & `cirilo-lc-2-21` | `own-rendering` (`grc` $\to$ `es-US`) | `cyril-of-alexandria/.../source.txt` (CC0-1.0 / PG 72) | **Faithful** direct rendering from Greek; zero English mediation. |
| `crisostomo-tit-5` & `crisostomo-mt-9` | `own-rendering` (`grc` $\to$ `es-US`) | `john-chrysostom/homilies-on-titus/...` (PD PG 62) & `homiliae-in-matthaeum/...` (CC0-1.0 Field) | **Faithful** direct renderings from Greek; zero English mediation. |
| `tomas-st-iii-35-7`, `37-1`, `37-2` | `own-rendering` (`la` $\to$ `es-US`) | `thomas-aquinas/summa-theologiae/.../source.txt` (PD Leonine Latin) | **Faithful** direct renderings from Latin. |
| `crisologo-sermo-148`, `155` | `own-rendering` (`la` $\to$ `es-US`) | `peter-chrysologus/sermones/...` (PD PL 52) | **Faithful** direct renderings from Latin. |
| `leon-sermo-27-4` | `own-rendering` (`la` $\to$ `es-US`) | `jacques-paul-migne/patrologia-latina-volume-54/...` (PD PL 54) | **Faithful** direct rendering from Latin. |
| `durando-vii-42` | `own-rendering` (`la` $\to$ `es-US`) | `william-durandus/.../1612-lyon-tomus-secundus/...` (PD) | **Faithful** direct Latin rendering; bracketed completion at end noted in P6. |
| `leon-sermo-21-1`, `fulgencio-esteban`, `jeronimo-gal-iii-6`, `brevario-inocentes-vi`, `bernardo-cant-15` & Pustet hymns/antiphons | `own-rendering` (`la` $\to$ `es-US`) & verbatim Latin | `breviarium-romanum/editions/1888-pustet-ratisbon-pars-hiemalis/artifacts/*checked*` (PD) | **Faithful** renderings and verbatim Latin hymns/antiphons/responsories matching Pustet 1888 character for character. |

### 4. Mechanical, Web-Edition & Print PDF Inspection
- **`tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/christmas`:** **PASS** (`1 eligible, 0 conditional, 0 ineligible`).
- **`tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/christmas`:** **PASS** across all active checks (`bindings-valid`: 150/150; `citation-format`, `english-leakage`, `house-voice`, `identifiers-resolve`, `quotation-sources`: 53/53, `references-used`: 44/44, `restricted-not-reproduced`: 28/150 none reproduced, `spanish-verb-forms`, `unquoted-not-quoted`).
- **`tools/check-generation-metadata --provider gemini --pdf ... main.pdf`:** **PASS** (`1 canonical record(s)`).
- **Web Markdown (`.scratch/phase2/hb-tlm-chr/web-out/.../christmas.md`, 1,167 lines):** Clean `[TOC]`, valid section anchors (`#sec:*`, `#app:*`), clean pipe tables for Cuadro 1, Cuadro 2, and Appendix C, proper `<!-- end of quotation -->` separators, zero broken TeX macros, zero stray `[...]` labels, zero stray English body text, localized Spanish revision timestamp and CC BY 4.0 rights colophon present. One layout polish item: hymn stanza breaks collapse into continuous `<br>` blocks (P3).
- **Compiled PDF (`.scratch/phase2/hb-tlm-chr/pdf-out/main.pdf`, 46 pages, letter size):** Clean title page, readable typography, zero font errors, zero overfull hboxes, **zero rights-only orphan final page** (p. 44 holds the second half of `Referencias` plus timestamp and colophon cleanly). **Blocking defect:** `Referencias` is missing from `Índice` on p. `i` (B2). Minor log warnings noted in P7 (`Underfull \hbox (badness 10000)` at `main.tex:2--69` and `Infinite glue shrinkage` on `longtable` page 28).


---

## 2026-12-13 Remediation Record

All six blocking findings (**B1–B6**) and all seven polish groups (**P1–P7**) have been resolved without modifying the original cold-review report above and without stamping `inspected` fields in `web-edition.toml`:

- **B1 (CC BY-SA 4.0 & 3.0 attributions):** Added explicit Sophia Scriptura CC BY-SA 4.0 attribution and URL (`https://sophiascriptura.com/fathers/augustine-tractatus-ioannem/`) for St. Augustine's *In Iohannis Evangelium Tractatus* (`agustin-jn-2-16`, `agustin-jn-124-5`) and explicit Latin Wikisource / Mizardellorsa CC BY-SA 3.0 attribution and URL (`https://la.wikisource.org/wiki/Homiliarum_in_Evangelia`) for St. Gregory the Great's *Homiliae in Evangelia* (`gregorio-hom-8-1`) in `sections/99-referencias.tex`, `sections/95-acerca-de-este-libro.tex`, and `research/renderings.toml`.
- **B2 (`Referencias` in print PDF TOC):** Changed `\section*{Referencias}\label{app:referencias}` to `\section{Referencias}\label{app:referencias}` in `sections/99-referencias.tex:1`. Confirmed `D Referencias` (p. 41) renders cleanly in `Índice` on PDF page `i` and remains `## Referencias {#app:referencias}` in web Markdown.
- **B3 (Mixed `vuestra`/`miren` in own rendering):** Replaced `Atienda vuestra caridad y miren lo que digo` with consistent `es-US` *ustedes* `Atienda su caridad y miren lo que digo` in `sections/06-misas-de-la-aurora-y-del-dia.tex` (`agustin-jn-2-16`).
- **B4 (Liturgical, historical, and canonical corrections):**
  1. `sections/05-primeras-visperas-y-misa-de-medianoche.tex:3`: corrected 24 December from `fiesta de primera clase` to `vigilia de primera clase` (RG 30 a; 1962 *Missale Romanum*, p. 15).
  2. `sections/03-como-roma-formo-la-navidad.tex:33`, `sections/12-ferias-de-enero-y-umbral-de-epifania.tex:20`, `sections/99-referencias.tex:21`: corrected Pustet 1888 pp. `22*–23*` St. Telesphorus lessons to the Roman clergy proper appendix under `12 de febrero` (`Die 12. Februarii`) and removed the unheld `\work{Liber Pontificalis}` citation.
  3. `sections/04-oracion-hogar-y-fiesta.tex:46`, `sections/95-acerca-de-este-libro.tex:65`, `sections/99-referencias.tex:12`: replaced imprecise provincial wording with exact U.S. territorial law, explicitly documenting the Diocese of Honolulu (Hawaii) decree of 23 March 1992 (USCCB 2026 *Miscellaneous Notes*, Note 4: only 8 December and 25 December are holy days of obligation in Hawaii, so 1 January is never of obligation there).
- **B5 (100 vs. 101 seasons calendar arithmetic):** Corrected `cien temporadas` to `ciento una temporadas` in `sections/12-ferias-de-enero-y-umbral-de-epifania.tex:10` and standardized all 101-season numerators across `sections/05`, `07`, `08`, `11`, and `12` (`en ... de cada ciento una temporadas` / `setenta y tres de ciento una temporadas`).
- **B6 (Internal audit leak & orphan claims/citations):** Deleted the parenthetical negative-search sentence on CIC 1917 cc. 806 § 1 and 1247 from `sections/95-acerca-de-este-libro.tex:64`; removed the orphan `el pesebre de Greccio (1223)` reference from `sections/95-acerca-de-este-libro.tex:25`; and restricted Chrysostom's Matthew citation in `sections/90-recorrido-diario.tex:40` and `sections/99-referencias.tex:55` to Homily IX (removing unused Homily VIII).
- **P1–P7 (Polish items):** Fixed `célebre` and extended the Day Mass Introit Latin incipit (`et vocabitur nomen ejus, magni consilii Angelus`) in `06:19`; fixed `su Hijo` in `07:13`; replaced `refocilarnos` with `alimentarnos` in Bede (`02:54`); expanded `RG`, `RGMR`, `RGBR`, `AAS`, `PL`, `CIC`, `NCCB`, and `CSEL` on first use; separated stanzas of all five Latin hymns in `92-oraciones-recibidas.tex` across separate `\latin{...}` paragraphs so stanza breaks preserve cleanly in both PDF and web Markdown; labeled the three English imprints (`99:49, 62, 63`) transparently as `trad. inglesa`; standardized all numeric ranges to `--` and moved inline edition/page strings from body witness headers into `Referencias`; moved the bracketed completion of Durandus out of `durando-vii-42` into following prose (`07:6–8`); refined `01:30–34`, `cotejada`/`cotejado`, `06:3, 29`, `04:59`, trimmed recapitulating chapter-ending sentences in `02`, `09`, and `12`, unified Appendix A titles to Spanish, and corrected key typo `brevario-inocentes-vi` → `breviario-inocentes-vi` in `07:59` and `research/renderings.toml`. (Note on minor PDF log diagnostics: `Underfull \hbox (badness 10000)` at `main.tex:2--69` arises from the shared `src/common/preamble.tex:165` `\\` inside `\AIDisplayDocumentRevisionTimestamp` before `\end{deepstudy}`, and `Infinite glue shrinkage` on pp. 27–28 is standard TeX Live 2026 `longtable` multi-page splitting; neither affects output layout and neither lies in modifiable leaf prose.)

### Post-Repair Verification Outcomes (All Passed, Exit 0)
- `tools/tpt document-types refresh --check --leaf src/gemini/liturgy/roman-rite/1962/es-us/seasons/christmas`: PASS (`current`).
- `tools/document-schema --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/christmas check`: PASS (`0 source schema errors`).
- `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/christmas` & `--pdf ... main.pdf`: PASS (`1 canonical record(s), 0 inherited record(s)`).
- `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/christmas`: PASS (`1 eligible, 0 conditional, 0 ineligible`).
- `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/es-us/seasons/christmas`: PASS across all active checks (`bindings-valid`: 150/150; `quotation-sources`: 53/53; `references-used`: 44/44; `restricted-not-reproduced`: 28/150 none reproduced; `citation-format`, `english-leakage`, `house-voice`, `identifiers-resolve`, `spanish-verb-forms`, `unquoted-not-quoted`: 17 reader-facing files clean).
- `tools/web-edition --provider gemini --output .../web-out liturgy/roman-rite/1962/es-us/seasons/christmas`: PASS (exit 0; clean stanza breaks in all five Latin hymns; 0 raw TeX macros).
- 2-pass `pdflatex` (`.../pdf-out/main.pdf`): PASS (**45 pages**, letter size, **0 errors**, **0 overfull `\hbox`es**, **0 font-shape warnings**, `D Referencias` present in `Índice` on p. `i`, and final page 45 holds 13 bibliography entries plus the compact Spanish CC BY 4.0 colophon with no rights-only orphan page).
