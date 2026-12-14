# Cold Review — III Domingo de Adviento, Año B (`PC-S03-B`, `es-US`)

- **Review date:** `2026-12-13`
- **Reviewer role:** Independent blind-reader cold reviewer (zero authoring history on this leaf)
- **Target leaf:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s03-third-sunday-of-advent-year-b/`
  - Expansive Study (`main.tex` / `main.pdf`, 29 pp.)
  - Concise Study (`synthesis.tex` / `synthesis.pdf`, 10 pp.)
  - Parish Homily (`homily.tex` / `homily.pdf`, 4 pp.)
- **Shared formulary owner audited:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md`
- **Verdict:** **`REPAIR REQUIRED`**

---

## Executive Verdict

The leaf shows real theological depth, authentic Catholic insider voice, accurate direct Latin/Greek translations on most patristic witnesses, verbatim Torres Amat scripture blocks, exact spoken-word count for the homily (1,640 words), and clean pagination ranges with zero rights-only orphan final pages across all three compiled PDFs.

However, independent primary-source collation, rights inspection, Spanish register review, web-edition conversion, and PDF inspection surfaced **ten blocking defects** that require repair before release:

1. A major patristic locus misattribution (`augustine-tract-2` is cited throughout all three editions as *Tractatus II, 6–7*, but the primary Latin witness proves both halves of the block quotation come from ***Tractatus XIV, 1–2***).
2. Missing mandatory Creative Commons (`CC BY-SA 4.0`, `CC BY-SA 3.0`, `CC BY 4.0`) attributions for six quoted/used licensed digital artifacts (Sophia Scriptura, Latin Wikisource, SBLGNT).
3. Fail-closed violations against the shared formulary owner `verified.md`: paraphrasing uninspected, rights-withheld prayers (Advent Preface I's theme of the two advents and unverified Dec. 17 date rubric; *Deus, qui conspicis* body paraphrase) and asserting an unverified responsorial refrain (`Is 61, 10b`).
4. Quotation-fidelity and *vosotros* defects inside `own-rendering` block quotations (`vuestra` mixed with *ustedes* in `chrysostom-flp-14`; `vuestra` in `durandus-rat-6-5`; an editorial gloss *«porque se acerca el día del juicio»* substituted for Aquinas's actual Isaiah citation inside `aquinas-flp-4-1`).
5. Systematic `lectura` collisions between interpretive lanes (*«Primera lectura interpretativa»*, *«Segunda lectura interpretativa»*, *«la primera lectura»*, *«segunda lectura»*) and the Mass's own readings.
6. Universal misplacement of `\runninghead` *after* `\section`/`\properlane`/`\section*` across all 15 section files (producing wrong/stale running heads in `main.pdf` p. 2 and `synthesis.pdf` pp. 3, 5), plus omitted TOC sections (`\section*` on Liturgical Resolution and Scope appendices) and missing fresh-page start on Liturgical Resolution.
7. Two web-edition rendering defects: raw `---` leaked in `pdfsubject` for both `synthesis` and `homily` web editions, and broken `1. / 1. / 1. / 1.` list numbering in `30-comentario-detallado.tex` caused by Pandoc dropping `enumitem`'s `[resume]`.
8. Branch ID mismatch between `sections/80-resolucion-liturgica.tex` (`B01-st-lucy` … `B12-concluding-rite`) and `instance/manifest.md` (`pc-s03-b-*`).
9. Unexpanded abbreviations on first use in every independent edition (`IGMR`, `OLM`, `NUALC`, `PE`, `USCCB`, `CEM`, `CEPL`, `PG`, `PL`, `CSEL`, `SBLGNT`, `AAS`) alongside internal pipeline/repository/extraction jargon (`no extraído`, `fuera de extracción local`, `pista bíblica`, `biblioteca local del proyecto`, `no portadores`, `research/renderings.toml`, `verified.md`).
10. A compilation-fallacy claim in `synthesis/40-comentario.tex` (*«la tradición patrística y doctoral lee la Misa entera como un solo movimiento espiritual»*) and a bibliographic pagination error citing *Notitiae* 44 (2008) as `p. 616` instead of `pp. 371–372` (where `p. 616` is the *Missale Romanum* page).

---

## Blocking Findings

### B1. Misattributed Patristic Locus (`augustine-tract-2` is *Tractatus XIV, 1–2*, not *Tractatus II, 6–7*)

- **Files & lines:**
  - `research/renderings.toml:127–134`
  - `research/source-bindings.toml:194–200` (`loci = ["2.6", "2.7", "4.7", "4.9"]`)
  - `sections/30-comentario-detallado.tex:124–128`
  - `sections/50-lectura-testigo-humilde.tex:4, 6, 18`
  - `sections/95-referencias.tex:8`
  - `sections/synthesis/30-temas.tex:19`
  - `sections/synthesis/40-comentario.tex:55–59`
  - `sections/synthesis/90-aparato.tex:12`
  - `sections/homily/90-nota.tex:16`
- **Issue:** Primary verification against `src/sources/works/augustine/in-iohannis-evangelium-tractatus/editions/2026-sophia-scriptura-pl35-latin/artifacts/complete-latin-json-d40a0446/source.json` proves that **both halves** of `augustine-tract-2` (*«Puede ciertamente llamarse luz, y bien se llama también él luz, pero iluminada, no iluminadora. Una cosa es la luz que ilumina y otra la luz que es iluminada [...] Quien quiere alegrarse de sí mismo estará triste... ¿Quieren tener alegría eterna? Adhiéranse a aquel que es eterno. Tal se declaró Juan...»*) translate Latin from **`augustine-tractatus-ioannem/14.1`** and **`14.2`** (*Tractatus XIV, 1–2*, preaching on Jn 3, 29–36: *«Potest quidem dici lumen, et bene dicitur et ipse lumen; sed illuminatum, non illuminans... Qui enim vult gaudere de se, tristis erit... Vis habere gaudium sempiternum? Inhaere illi qui sempiternus est...»*). By contrast, *Tractatus II, 6–7* (`2.6–2.7`) treats *Erat lux vera* with mountain/eye imagery and contains neither the quoted sentences nor the joy-of-the-friend-of-the-Bridegroom teaching.
- **Concrete fix:** Correct the citation everywhere across research records and all three editions to **`In Ioannis Evangelium Tractatus XIV, 1–2`** (noting briefly where introduced that Augustine expounds Jn 1, 8 there alongside Jn 3, 29), and add `"14.1"`, `"14.2"` to `research/source-bindings.toml` line 195.

### B2. Missing Mandatory CC BY-SA / CC BY Attributions for Quoted and Used Artifacts

- **Files & lines:** `sections/95-referencias.tex:5, 8`, `sections/90-alcance.tex:12`, `sections/synthesis/90-aparato.tex:6, 11–12`, `sections/homily/90-nota.tex:16`.
- **Issue:** Six directly bound and quoted/used digital witness artifacts require Creative Commons attribution under their `artifact.toml` / `passage.toml` records in `src/sources/works/`, yet none carry any attribution or license notice in reader-facing References or Scope sections:
  1. Ambrose, *Expositio Evangelii secundum Lucam* (CSEL 32/4, Sophia Scriptura digitized Latin, **`CC BY-SA 4.0`**, `https://sophiascriptura.com/fathers/ambrose-expositio-lucam/`).
  2. Augustine, *In Iohannis Evangelium Tractatus* (PL 35, Sophia Scriptura digitized Latin, **`CC BY-SA 4.0`**, `https://sophiascriptura.com/fathers/augustine-tractatus-ioannem/`).
  3. Jerome, *Commentarii in Isaiam* Lib. XVII (PL 24, Sophia Scriptura digitized Latin, **`CC BY-SA 4.0`**, `https://sophiascriptura.com/fathers/jerome-commentarii-isaiam/`).
  4. Jerome, *Commentarii in Isaiam* Lib. X (Corpus Corporum & Latin Wikisource contributors, rev. 229795, **`CC BY-SA 4.0`**).
  5. Gregory the Great, *Homiliae in Evangelia* VII, 1–4 (`Gregorius Magnus and Latin Wikisource contributors, including Mizardellorsa, Homiliarum in Evangelia`, **`CC BY-SA 3.0`**).
  6. *SBL Greek New Testament* (SBLGNT v1.2, © 2010 Society of Biblical Literature and Logos Bible Software, **`CC BY 4.0`**).
- **Concrete fix:** Add the required publisher/contributor attribution and license (`CC BY-SA 4.0`, `CC BY-SA 3.0`, or `CC BY 4.0`) to each affected bibliographic entry in `sections/95-referencias.tex`, `sections/synthesis/90-aparato.tex`, and `sections/homily/90-nota.tex` wherever those witnesses are cited.

### B3. Fail-Closed Violations Against the Shared Formulary Owner (`propers/verified.md`)

- **Files & lines:**
  - `sections/40-lectura-palabra-ungida.tex:16`
  - `sections/30-comentario-detallado.tex:30, 182`
  - `sections/10-apertura.tex:16`, `sections/20-textos-senalados.tex:32, 34`, `sections/30-comentario-detallado.tex:72, 74`, `sections/80-resolucion-liturgica.tex:23`, `sections/synthesis/10-inventario.tex:11`, `sections/synthesis/40-comentario.tex:43`
- **Issue:** The shared formulary owner (`shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md`) explicitly locks four rights-withheld prayers (*Deus, qui conspicis*, Advent Preface I, *Tuam, Domine, clementiam*, Solemn Blessing) to verified structural/GIRM roles and public-domain antecedents only. Three leaks break that fail-closed boundary:
  1. **Advent Preface I (`40-lectura-palabra-ungida.tex:16`, `30-comentario-detallado.tex:182`):** The owner (`verified.md:41`) states that *neither the exact title, nor the Dec. 16/17 date rubric, nor the text of Preface I* is extracted offline. Yet `40-lectura-palabra-ungida.tex:16` paraphrases its uninspected content (*«el Prefacio I de Adviento encuadra esa acción en la economía de las dos venidas»*), and `30-comentario-detallado.tex:182` states the unverified date rubric as an unqualified fact (*«Al celebrarse el III Domingo de Adviento antes del 17 de diciembre...»*, contradicting `20-textos-senalados.tex:79` and `90-alcance.tex:18`).
  2. **Collect *Deus, qui conspicis* (`30-comentario-detallado.tex:30`):** The owner (`verified.md:36`) forbids reconstructing its petition beyond the incipit *Deus, qui conspicis*. Writing *«bajo la mirada de Dios que contempla a su pueblo en espera»* paraphrases the uninspected body (*populum tuum... exspectare*).
  3. **Responsorial refrain `Is 61, 10b` (6 TeX locations listed above):** Neither `src/sources/calendars/postconciliar/propers.yaml` (`advent-3`, Year B) nor `propers/verified.md` verifies `Is 61, 10b` as the responsorial refrain (`propers/verified.md:43` explicitly marks *«la antífona exacta del cántico responsorial»* as an open offline limit), yet all six TeX locations assert *«respuesta de Is 61, 10b»* (*«la alegría del alma en Dios»*) as established fact.
- **Concrete fix:**
  - In `40-lectura-palabra-ungida.tex:16`, replace *«encuadra esa acción en la economía de las dos venidas»* with its verified structural role (*«abre la acción de gracias estacional de la Plegaria Eucarística»*).
  - In `30-comentario-detallado.tex:182`, remove the unqualified *«antes del 17 de diciembre»* date-rubric claim and align with `20-textos-senalados.tex:79` (the *Ordo Missae* attests two Advent prefaces; the exact date rubric and text are not verified offline).
  - In `30-comentario-detallado.tex:30`, remove *«a su pueblo en espera»* so only the incipit *Deus, qui conspicis* and GIRM n. 54 structural role remain (*«abre el umbral de la Liturgia de la Palabra invocando a Dios que contempla a la asamblea»*).
  - Either verify `Is 61, 10b` directly from the OLM 1981 artifact and record it in `propers/verified.md` and `source-bindings.toml`, or remove the unverified `respuesta de Is 61, 10b` claims from all six TeX locations.

### B4. *Vosotros* Contamination and Paraphrase Substitution Inside `own-rendering` Block Quotations

- **Files & lines:**
  - `sections/30-comentario-detallado.tex:11, 17, 23`
  - `sections/synthesis/40-comentario.tex:14, 22`
- **Issue:** Because `check-content-preflight --check spanish-verb-forms` skips `\begin{spanishwitness}` blocks, three defects inside `own-rendering` quotations escaped automated screening:
  1. `chrysostom-flp-14` (`30-comentario-detallado.tex:11`, `synthesis/40-comentario.tex:14`): prints Peninsular *vosotros* **`«Que vuestra equidad comprensiva sea conocida de todos los hombres»`** immediately before U.S. Hispanic *ustedes* **`«no se angustien por nada». ¿Por qué razón, dime, se abaten? ... ¿Porque los ven vivir entre lujos?`** inside the same newly translated block.
  2. `durandus-rat-6-5` (`30-comentario-detallado.tex:23`): prints **`«Sea conocida vuestra modestia»`** in an `own-rendering` from Latin (not a verbatim published Spanish witness).
  3. `aquinas-flp-4-1` (`30-comentario-detallado.tex:17`, `synthesis/40-comentario.tex:22`): renders Aquinas's fifth mode as **`y para recompensar, porque se acerca el día del juicio.`** The verified Latin (`philippians-4-4-7.txt`, Dessain vol. 2, p. 398) actually reads `Item ad remunerandum. (Is. 14.) Prope est, ut veniat tempus ejus, et dies ejus non elongabuntur, etc.` — Aquinas never writes *«quia appropinquat dies iudicii»*; an editorial gloss replaced his Isaiah citation inside a direct quotation block.
- **Concrete fix:**
  - In `chrysostom-flp-14` (both `main` and `synthesis`), change `vuestra equidad comprensiva` to **`su equidad comprensiva`**.
  - In `durandus-rat-6-5`, change `vuestra modestia` to **`su modestia`**.
  - In `aquinas-flp-4-1` (both `main` and `synthesis`), replace `porque se acerca el día del juicio` with Aquinas's actual cited scriptural clause (`y para recompensar [Is 14, 1: «Cerca está de venir su tiempo»]`) or close the quotation cleanly at `y para recompensar.`

### B5. Systematic `lectura` Collisions Between Interpretive Lanes and Mass Readings

- **Files & lines:**
  - `sections/40-lectura-palabra-ungida.tex:1, 4, 6`
  - `sections/50-lectura-testigo-humilde.tex:1, 6`
  - `sections/60-lectura-gozo-vigilante.tex:1`
  - `sections/70-comparacion.tex:1, 4, 10, 27`
  - `sections/30-comentario-detallado.tex:108`, `sections/synthesis/40-comentario.tex:39, 79` (secondary instances)
- **Issue:** Directly violates `guidance/editorial.md` (*«"reading" for one of a study's interpretations, which collides with the Mass's own readings. Write "this interpretation"»*). The three lane headings are titled *«Primera lectura interpretativa»*, *«Segunda lectura interpretativa»*, and *«Tercera lectura interpretativa»* — and `70-comparacion.tex:10, 27` drops the adjective altogether to write **`la primera lectura`**, **`segunda lectura`**, and **`tercera lectura`**, directly colliding with the Mass's *Primera lectura* (Is 61) and *Segunda lectura* (1 Ts 5).
- **Concrete fix:** Rename all lane headings and prose references from *lectura interpretativa* / *lectura* to **`interpretación`** (e.g., `Primera interpretación: La Palabra ungida y el Espíritu que habita en nosotros`, `Segunda interpretación: La esclava humilde y el testigo transparente`, `Tercera interpretación: El gozo vigilante entre los dos advenimientos`, `Comparación de las tres interpretaciones`, `Esta interpretación descansa`, `requiere la primera interpretación`, `necesita las otras dos interpretaciones`). Also tighten *«Ambas lecturas» / «dos lecturas»* in `30-comentario-detallado.tex:108` and `synthesis/40-comentario.tex:39, 79` to *«Ambas explicaciones» / «dos explicaciones»*.

### B6. Broken PDF Running Heads, Missing TOC Sections, and Missing Fresh Page on Liturgical Resolution

- **Files & lines:**
  - All 15 authored section files place `\runninghead{...}` *after* `\section`/`\properlane`/`\section*` (`10-apertura.tex:2`, `20-textos-senalados.tex:2`, `30-comentario-detallado.tex:2`, `40-lectura-palabra-ungida.tex:2`, `50-lectura-testigo-humilde.tex:2`, `60-lectura-gozo-vigilante.tex:2`, `70-comparacion.tex:2`, `80-resolucion-liturgica.tex:2`, `90-alcance.tex:2`, `95-referencias.tex:2`, `synthesis/10-inventario.tex:3`, `synthesis/30-temas.tex:3`, `synthesis/40-comentario.tex:3`, `synthesis/90-aparato.tex:2`, `homily/90-nota.tex:2`).
  - `sections/80-resolucion-liturgica.tex:1` (`\section*`, missing `\clearpage`) and `sections/90-alcance.tex:1` (`\section*`).
- **Observed PDF defects (`pdftotext -layout` & `main.toc`):**
  1. **`synthesis.pdf` p. 5:** Opens at the top with *Comentario integrado del propio*, yet its running head wrongly displays **`Temas rectores`** because `\runninghead{Temas rectores}` in `30-temas.tex:3` ran *after* `\section`, leaving `\tptshortheadtext` unconsumed until `40-comentario.tex`'s `\section` ran on p. 5.
  2. **`synthesis.pdf` p. 3:** Running head prints the full unshortened heading **`Temas rectores del III Domingo de Adviento, Año B`** instead of `Temas rectores`.
  3. **`main.pdf` p. 2:** Running head prints the full unshortened heading **`Una alegría mandada en medio de la espera`** instead of `Apertura`.
  4. **`main.pdf` p. 1 (`main.toc`):** Omits **Resolución litúrgica y variantes de la celebración**, **Alcance, derechos y límites de verificación**, and **Referencias** from the Table of Contents because they use `\section*`.
  5. **`main.pdf` pp. 26–28:** *Resolución litúrgica* starts mid-page under *Fecha y lugar* (`Second Reading: 1 Thess. 5:16–24`), violating `postconciliar-propers.md` § Reader-facing order #12 (`fresh-page Appendix: Liturgical Resolution`); p. 27 opens with 9 rows of *Resolución litúrgica*'s branch table under the running head `Alcance y límites`, and p. 28 spans ~75% *Alcance y límites* under the running head `Referencias`.
- **Concrete fix:**
  - Move `\runninghead{...}` **before** `\section`/`\properlane`/`\section*` in every single section file (matching `generated/scriptural-date-location.tex:6–7`).
  - Prepend `\clearpage` to `sections/80-resolucion-liturgica.tex`, and change `80-resolucion-liturgica.tex:1` and `90-alcance.tex:1` from `\section*` to `\section{Apéndice: Resolución litúrgica y variantes de la celebración}` and `\section{Apéndice: Alcance, derechos y límites de verificación}` (keeping `\section*{Referencias}` in `95-referencias.tex` for `references-used`, with `\addcontentsline{toc}{section}{Referencias}` immediately after it so *Referencias* appears in the TOC). Recompile and inspect all three PDFs.

### B7. Web-Edition Conversion Defects: Raw `---` in `pdfsubject` & Collapsed `1./1./1./1.` List Numbering

- **Files & lines:**
  - `publication.toml:37, 55` (regenerated into `synthesis.tex:9`, `homily.tex:10`)
  - `sections/30-comentario-detallado.tex:134–166`
- **Observed web-edition defects:**
  1. In both `pc-s03-...-synthesis.md:3` and `pc-s03-...-homily.md:3`, `pdfsubject` leaks raw TeX ASCII **`---`**:
     - `*Rito romano posconciliar (español EE. UU., 2018), III Domingo de Adviento, Año B --- Estudio conciso*`
     - `*Rito romano posconciliar (español EE. UU., 2018), III Domingo de Adviento, Año B --- Homilía*`
  2. In `pc-s03-...-year-b.md` (lines 280, 292, 298, 304), all four numbered questions of the Gospel commentary render as **`1.`**, **`1.`**, **`1.`**, **`1.`** because Pandoc discards `enumitem`'s `[resume]` option across separate `\begin{enumerate}` environments.
- **Concrete fix:**
  - Replace `---` with Unicode `—` (or `:`) in `publication.toml:37, 55` and refresh entrypoints via `tools/tpt document-types refresh`.
  - In `sections/30-comentario-detallado.tex:134–166`, place all four items and their intervening `spanishwitness` quotations inside a **single** `\begin{enumerate}[leftmargin=*,itemsep=.35em] ... \end{enumerate}` (or convert them to `\subsubsection*{1. ...}` through `\subsubsection*{4. ...}`). Reconvert all three web editions and verify.

### B8. Branch ID Mismatch Between Liturgical Resolution Appendix and `instance/manifest.md`

- **Files & lines:** `sections/80-resolucion-liturgica.tex:18–29` vs. `instance/manifest.md:45–56`.
- **Issue:** `guidance/liturgy/postconciliar-propers.md` (line 462) requires one stable semantic branch ID used **unchanged** in the appendix, manifest, and leaf audit. Currently `sections/80-resolucion-liturgica.tex` uses twelve newly invented IDs (`B01-st-lucy` through `B12-concluding-rite`, with different branch membership: adding `B02-vestment-color` and `B07-gospel-acclamation` while omitting `pc-s03-b-lectionary-readings` and `pc-s03-b-sequence`) that do not match `instance/manifest.md`'s `pc-s03-b-*` IDs.
- **Concrete fix:** Synchronize `sections/80-resolucion-liturgica.tex` with `instance/manifest.md` (and `propers/verified.md`) so the exact same semantic branch IDs (`pc-s03-b-*`) and branch set appear across all three files.

### B9. Unexpanded Abbreviations on First Use & Internal Pipeline/Repository Jargon Leaks

- **Files & lines:**
  - **Unexpanded abbreviations** (`guidance/editorial.md:488`):
    - *Expansive Study:* `IGMR` (`10-apertura.tex:14`, expanded only at `95-referencias.tex:6`), `USCCB--CEM` and `CEM CEPL` (`20-textos-senalados.tex:4`), `OLM` (`20-textos-senalados.tex:32`, never tagged `(OLM)` at line 25), `SBLGNT` (`30-comentario-detallado.tex:36`), `PG` (`30-comentario-detallado.tex:44`), `NUALC` (`80-resolucion-liturgica.tex:8`), `PL`, `CSEL`, `AAS` (`95-referencias.tex:8, 10`).
    - *Concise Study:* `USCCB` (`10-inventario.tex:5`), `IGMR` (`10-inventario.tex:9`), **`PE I--III; excluye PE IV`** (`10-inventario.tex:16` — never expanded anywhere in `synthesis`), `OLM` (`30-temas.tex:9`), `NUALC`, `CEM`, `CEPL` (`90-aparato.tex:6`), `SBLGNT` (`90-aparato.tex:11`) — none expanded anywhere in the concise edition.
    - *Homily:* `NUALC` and `USCCB` (`homily/90-nota.tex:4`) — never expanded in the homily edition.
  - **Internal pipeline/audit/repository vocabulary leaks** (`guidance/editorial.md:403–411`):
    - `10-apertura.tex:14, 21, 23, 24` and `synthesis/10-inventario.tex:9, 16, 18, 19`: `texto moderno retenido sin reconstrucción`, `cuerpo no extraído`, `cuerpo posconciliar retenido`, `texto no extraído`, `no extraída`.
    - `20-textos-senalados.tex:9, 79, 82, 98`, `30-comentario-detallado.tex:182, 202`, `80-resolucion-liturgica.tex:24`: `Pista bíblica`, `están extraídos en las fuentes locales`, `sin extraer localmente`, `fuera de extracción local`, `no está extraída localmente`.
    - `90-alcance.tex:12, 14, 18`, `95-referencias.tex:9`, `synthesis/90-aparato.tex:6`: `biblioteca local del proyecto`, `documentados en research/renderings.toml`, `de la biblioteca`, `testigos secundarios no portadores`, `fuera de verificación sin conexión`, `normas generales no extraídas`, `shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md`.
    - `20-textos-senalados.tex:6`, `90-alcance.tex:8`: English/Latin loanword `verbatim` (use Spanish `al pie de la letra` / `literalmente`).
- **Concrete fix:** Expand every unfamiliar abbreviation on first use inside **each** of the three independent editions (`Instrucción General del Misal Romano (IGMR)`, `Ordo Lectionum Missae (OLM)`, `Normas Universales sobre el Año Litúrgico y el Calendario (NUALC)`, `Plegarias Eucarísticas`, `Conferencia de Obispos Católicos de los Estados Unidos (USCCB)`, `Conferencia del Episcopado Mexicano (CEM)`, `Comisión Episcopal de Pastoral Litúrgica (CEPL)`, `Patrologia Graeca (PG)`, `Patrologia Latina (PL)`, `Corpus Scriptorum Ecclesiasticorum Latinorum (CSEL)`, `SBL Greek New Testament (SBLGNT)`, `Acta Apostolicae Sedis (AAS)`). Rewrite every pipeline/extraction leak into clean book prose (*«Referencia bíblica»*, *«texto protegido por derechos de autor no reproducido»*, *«no consultado directamente para esta edición»*, *«testigos litúrgicos medievales citados como apoyo secundario»*, *«registradas en el archivo de fuentes de esta edición»* without raw `.toml`/`.md` paths or *«biblioteca local del proyecto»*).

### B10. Compilation Fallacy in Concise Commentary & *Notitiae* 2008 Page Misattribution

- **Files & lines:**
  - `sections/synthesis/40-comentario.tex:5`
  - `sections/10-apertura.tex:24`, `sections/20-textos-senalados.tex:96, 98`, `sections/30-comentario-detallado.tex:202`, `sections/80-resolucion-liturgica.tex:29`, `sections/95-referencias.tex:6`
- **Issue:**
  1. `sections/synthesis/40-comentario.tex:5` claims *«Seguir esas preguntas permite ver cómo la tradición patrística y doctoral lee la Misa entera como un solo movimiento espiritual.»* This directly violates `guidance/liturgy/propers-three-documents.md` (*The formulary is a compilation*: patristic and scholastic exegesis comments on individual biblical texts, not on the 1969/2018 Year B Mass as a whole) and `guidance/editorial.md:357` (never assert that every text forms one movement).
  2. Five files cite *Notitiae* 44 (2008), nn. 503–504 as **`p. 616`** (`\work{Notitiae} 44 [2008], nn.~503--504, p.~616` / `\work{Variationes} 2008, p.~616`). Per verified passage `passage.holy-see.variationes-et-additiones-missalis-romani-2008.latin-notitiae-503-504.ordo-missae`, *Notitiae* 44 (2008), nn. 503–504 spans printed journal **pp. 368–387** (*Ordo Missae* variations on **pp. 371–372**); **`p. 616`** is the page of the *Missale Romanum* (`reimpressio emendata`, 2008) being amended.
- **Concrete fix:**
  - Rewrite `sections/synthesis/40-comentario.tex:5` to: *«Seguir esas preguntas permite comparar cómo responden los Padres y Doctores a los textos que hoy coinciden en la celebración.»*
  - Correct every *Notitiae* citation to *«Notitiae 44 (2008), nn. 503–504, pp. 371–372 (ad Missale Romanum, p. 616)»* (or in compact table cells, *«Variationes 2008, ad p. 616 del Missale Romanum»*).

---

## Polish / Non-Blocking Suggestions

### P1. Homily (`sections/homily/10-homilia.tex`): Trim Relatable-Lifestyle Catalogues and Essayistic Touches
- **Strengths:** Spoken cadence is warm, dignified, orthodox, and naturally `es-US` (*ustedes* throughout); word count is verified at **1,640 words** (~11.5–12 min); zero clerical persona, zero vocal-prayer inventions, zero meta/lectern directions, zero copyrighted *Misal*/*Leccionario* reproduction.
- **Refinements:**
  - **Lines 1, 19, 29:** Three multi-item "relatable listener-life inventories" edge against `propers-three-documents.md:597` (*«no... relatable inventory of the listeners' lives»*):
    - Line 1: *«cansancio, cuentas apretadas, una enfermedad que no cede, un conflicto familiar o una silla vacía que este año duele más que el pasado»* → narrow to one grounded image (e.g., *«aunque por dentro uno venga cargando cansancio o un duelo que este año pesa más»*).
    - Line 19: *«quedar siempre por encima, ganar cada discusión en casa, presumir lo que hacemos por la parroquia o exigir que todo gire en torno a nuestro propio esfuerzo»* → tighten to one concrete contrast anchored in Augustine's lamp-and-wind image.
    - Line 29: *«mientras uno maneja al trabajo, prepara la cena, cuida a un padre enfermo o enfrenta una noticia difícil»* → tighten to *«en medio del trabajo diario o ante una noticia que inquieta»*.
  - **Line 23:** *«Qué diagnóstico tan exacto para nuestro Adviento»* → `diagnóstico` sounds clinical; prefer *«Qué verdad tan directa para nuestro Adviento»*.
  - **Line 25:** *«un plan de vida brevísimo y concreto, pensado para familias y trabajadores de carne y hueso»* → *«plan de vida»* feels retreat-handbook-like; prefer *«tres consejos concretos para la semana»*.
  - **Line 1:** Paraphrase *«alégrense siempre en el Señor; se lo repito, alégrense»* indirectly (*«insiste dos veces en que vivamos siempre alegres en el Señor»*) so it does not even echo the copyrighted Spanish *Misal* entrance antiphon cadence.

### P2. Telegraphic Mass-Part Names in `sections/synthesis/10-inventario.tex`
- **Locations:** Lines 13, 15, 18 (`Aclamación (Evangelio)`, `Oración sobre ofrendas`, `Oración después Comunión`).
- **Suggestion:** Restore the grammatical articles and exact `liturgical-terms-es-us-v1.toml` forms (`Aclamación antes del Evangelio`, `Oración sobre las ofrendas`, `Oración después de la Comunión`), confirming page 1 still fits cleanly.

### P3. Spanish Euphony, False-Friend/AI-Jargon Trim, Defensive Caveats, and Split Quotation
- **Spanish euphony (`y` before `I-`):** `sections/60-lectura-gozo-vigilante.tex:17` (*«Is 35, 4 y Is 61, 1-2a. 10-11»*) and `sections/70-comparacion.tex:8` (*«(modestia) y Is 61, 1»*) should use **`e`** before `Is` (*«e Is 61...»*).
- **Subtle calques / AI metaphors:**
  - `30-comentario-detallado.tex:74`: *«realiza aquí una elección singular»* → *«hace aquí una elección singular»*.
  - `40-lectura-palabra-ungida.tex:16`, `60-lectura-gozo-vigilante.tex:14`: *«realice en nosotros»* → *«obre en nosotros»* (matching Latin `operetur`).
  - `30-comentario-detallado.tex:30, 202`, `60-lectura-gozo-vigilante.tex:10`: replace *«arquitectura de la celebración / temporal / litúrgica»* (`editorial.md:400`) with *«orden de la celebración»*, *«tensión temporal»*, *«sentido litúrgico»*.
  - `10-apertura.tex:6`: *«desde tres frentes inseparables»* → *«desde tres ángulos inseparables»*.
  - `synthesis/30-temas.tex:5`: *«paradoja litúrgica deliberada»* → *«contraste propio de este domingo»*.
- **Defensive Origen guardrail prose in body:** In `30-comentario-detallado.tex:157, 172` and `synthesis/40-comentario.tex:61`, keep the censure disclosure terse in the body (*«Orígenes —autor censurado, citado aquí únicamente por esta observación textual—»*) and leave the detailed list of excluded Origenist glosses in `90-alcance.tex` (where it belongs under `editorial.md:148, 270`).
- **Split `bonaventure-jn-1-23-59`:** `30-comentario-detallado.tex:160–162` joins *In Ioannem* I, 23 (Jn 1, 8, already summarized at line 130) and I, 59 (Jn 1, 26) into a single `spanishwitness` block across 36 intervening sections. Keep only I, 59 at line 160 (or place I, 23 beside line 130).
- **Research-file slip:** `research/scope.md:22` names the postconciliar Prayer after Communion by the Hadrianum incipit *Imploramus, Domine, clementiam tuam* instead of *Tuam, Domine, clementiam* (the TeX files and `propers/verified.md` already use the right incipit).

---

## Verification Summary

### 1. Native U.S. Hispanic Catholic Spanish (`es-US`) Across All 3 Editions
- **Tone & voice:** Predominantly fluent, dignified, orthodox Catholic Spanish written natively (not translated from English), addressing readers in *ustedes* across body prose and homily.
- **Issues found:** *Vosotros* (`vuestra`) leaked inside two `own-rendering` block quotations (`chrysostom-flp-14` and `durandus-rat-6-5`, B4); systematic `lectura` collisions with Mass readings (B5); unexpanded abbreviations and internal pipeline/audit jargon across all three editions (B9); minor euphony (`y Is`) and telegraphic Spanish in `synthesis/10-inventario.tex` (P2, P3); three relatable-lifestyle inventories in `10-homilia.tex` (P1).
- **Punctuation & citations:** Guillemets `«...»` properly used, Spanish liturgical citation format (`Is 61, 1-2a. 10-11`) and dual psalm numbering (`Sal 44 (45), 8`, `Sal 24 (25)`, `Sal 84 (85)`) verified across all files (`citation-format` passed).

### 2. Postconciliar Liturgical, Doctrinal & Historical Accuracy
- **Calendar & rubrics:** 2018 U.S. Spanish *Misal Romano*, Mexican *Leccionario* (n. 8, Year B), Sunday 13 December 2026 (Liturgical Year 2027, Weekday Cycle I), violet or rose, *Gloria* omitted, St. Lucy omitted without transfer or commemoration, Mexican *Leccionario* responsorial psalm caveat, and Origen censure boundary (strictly structural/textual notes via Aquinas) all accurately handled.
- **Rights & fail-closed checks:** Zero reproduction or close reconstruction of copyrighted Spanish *Misal Romano* (© 2014 USCCB–CEM / © 2017 USCCB) or Mexican *Leccionario* (© 1987 CEM CEPL). Standing Torres Amat notices and official USCCB Spanish readings link (`https://bible.usccb.org/es/bible/lecturas/121326.cfm`) present in all three editions. Three fail-closed leaks against the shared owner `verified.md` (Advent Preface I theme + Dec. 17 rubric, *Deus, qui conspicis* body paraphrase, and unverified `Is 61, 10b` refrain) must be repaired (B3), along with branch-ID synchronization (B8), the compilation-fallacy sentence in `synthesis/40-comentario.tex` (B10), and the *Notitiae* p. 616 citation slip (B10).

### 3. Primary-Source Spot Checks of `spanishwitness` Quotations (14 Verified)
- **Torres Amat (`scripture-study-text`, 8 checked):** `ta-flp-4-4-5`, `ta-is-61-1-2a-10-11`, `ta-lc-1-46-54`, `ta-1ts-5-16-24`, `ta-is-61-1`, `ta-jn-1-6-8-19-28`, `ta-is-35-4`, `ta-sal-44-8`, and `ta-lc-4-18-21` — **all match the tracked 1883–1884 Barcelona TSV artifacts verbatim** (preserving 1884 orthography).
- **Direct Latin/Greek `own-rendering` witnesses (12 checked):**
  - **Accurate verbatim translations from original language:** `ambrose-luc-2-26-27`, `ambrose-luc-4-45`, `augustine-tract-4-7`, `augustine-sermo-293-3`, `gregory-hom-7-1-2`, `gregory-hom-7-3-4`, `cyril-luc-4-18-19`, `cyril-luc-1-54`, `cyril-jn-1-8`, `chrysostom-1ts-11`, `jerome-is-35-4`, `jerome-is-61-1-10`, `bede-luc-1-47`, `bede-luc-4-19`, `bonaventure-jn-1-23-59`. Zero English-mediated block quotations found.
  - **Defects found:** `augustine-tract-2` misattributed to *Tractatus II, 6–7* instead of *Tractatus XIV, 1–2* (B1); `chrysostom-flp-14` and `durandus-rat-6-5` contain `vuestra` (B4); `aquinas-flp-4-1` inserts an editorial gloss inside the direct quotation (B4); six CC-licensed witnesses omit required `CC BY-SA 4.0` / `CC BY-SA 3.0` / `CC BY 4.0` attributions (B2).

### 4. Mechanical, Web-Edition & Compiled PDF Inspection
- **`tools/check-web-edition`:** Passed (`1 eligible, 0 conditional, 0 ineligible`; `web-edition.toml` has no invalid empty `inspected = ""`).
- **`tools/check-proper-components`:** `--phase content` passed; `--phase artifacts` passed for `research`, `synthesis` (all `interpretive-pagination-v1` zlabels verified: `inventory`+`overview` p. 1, `chronology` p. 2, `themes` pp. 3–4, `commentary` p. 5), and `homily`.
- **`tools/check-content-preflight`:** `spanish-verb-forms`, `english-leakage`, `citation-format`, `quotation-sources`, `house-voice`, `structural-meta-labels`, `references-used`, `restricted-not-reproduced`, `unquoted-not-quoted`, `bindings-valid`, `chronology-annotations-current`, `chronology-claims-supported`, `chronology-record-current`, `relation-coverage` all passed mechanically (confirming why human cold review caught B1–B10).
- **Web editions converted to scratch (`main`, `synthesis`, `homily`):** All 17 expected anchors present and unique in `main` with zero raw TeX macros or raw `[label]` leaks; **two blocking web defects found**: raw `---` in `pdfsubject` of `synthesis` and `homily`, and `1./1./1./1.` numbering collapse in `main` (B7).
- **Compiled PDFs (`main.pdf` 29 pp., `synthesis.pdf` 10 pp., `homily.pdf` 4 pp.):**
  - Page counts conform (`main.pdf` within 20–50 pp., `synthesis.pdf` within 10–12 pp., `homily.pdf` crisp 3 pp. spoken + 1 p. note/references).
  - **Zero rights-only orphan final pages** across all 3 PDFs (all final pages carry substantial references/notes before the revision stamp and rights colophon).
  - Zero overfull/underfull hbox or missing-character warnings in TeX logs.
  - **Blocking PDF defects:** Running-head mismatches/overlong headers (`main.pdf` p. 2, `synthesis.pdf` pp. 3, 5) caused by `\runninghead` placed after `\section`/`\properlane`; missing TOC entries for *Resolución litúrgica*, *Alcance*, and *Referencias*; missing fresh page for *Resolución litúrgica* (B6).


---

## 2026-12-13 Remediation Record

All ten blocking findings (**B1–B10**) and all three polish items (**P1–P3**) reported above have been resolved and re-verified across the expansive study (`main.tex`), concise study (`synthesis.tex`), homily (`homily.tex`), and research records (preserving the reviewer's original report untouched above):

- **B1 (Augustine locus):** Re-verified primary Latin witness in `src/sources/works/augustine-of-hippo/in-ioannis-evangelium-tractatus/` (*Tractatus XIV, 1–2*, on Jn 3, 29–36 retaking Jn 1, 8). Renamed `augustine-tract-2` to `augustine-tract-14-1-2` and corrected every locus, binding, disposition, and citation across `research/renderings.toml`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/scope.md`, `sections/30-comentario-detallado.tex`, `sections/50-lectura-testigo-humilde.tex`, `sections/95-referencias.tex`, `sections/synthesis/{30-temas,40-comentario,90-aparato}.tex`, and `sections/homily/90-nota.tex`.
- **B2 (CC BY-SA / CC BY attributions):** Added full Creative Commons attributions and license URLs from tracked `src/sources/works/` metadata for all six licensed digital witnesses (Ambrose CSEL 32/4 Sophia Scriptura `CC BY-SA 4.0`, Augustine PL 35 Sophia Scriptura `CC BY-SA 4.0`, Jerome Lib. XVII PL 24 Sophia Scriptura `CC BY-SA 4.0`, Jerome Lib. X Corpus Corporum & Latin Wikisource rev. 229795 `CC BY-SA 4.0`, Gregory *Hom. VII* Latin Wikisource incl. Mizardellorsa `CC BY-SA 3.0`, and SBLGNT v1.2 `CC BY 4.0`) across `sections/95-referencias.tex`, `sections/synthesis/90-aparato.tex`, `sections/homily/90-nota.tex` (Ambrose, Augustine, Gregory), and `research/renderings.toml`.
- **B3 (Fail-closed boundaries against shared owner `verified.md`):** Removed the unverified Advent Preface I body paraphrase (`40-lectura-palabra-ungida.tex`) and unverified Dec. 17 date rubric (`30-comentario-detallado.tex`); removed the *Deus, qui conspicis* body paraphrase (`30-comentario-detallado.tex`); removed all uncollated assertions of `Is 61, 10b` as verified responsorial refrain across all six TeX files (`10`, `20`, `30`, `80`, `synthesis/10`, `synthesis/40`) and `research/{context,scope,interpretations}.md`.
- **B4 (Quotation fidelity & *vosotros* in `own-rendering`):** Changed `vuestra equidad comprensiva` → `su equidad comprensiva` (`chrysostom-flp-14`, in `30` and `synthesis/40`) and `vuestra modestia` → `su modestia` (`durandus-rat-6-5`, in `30`); replaced the editorial gloss in `aquinas-flp-4-1` (`30` and `synthesis/40`) with an exact rendering of Dessain Vol. 2, p. 398 (`y para recompensar (Is 14, 1: «Cerca está de venir su tiempo, y sus días no se alargarán»).`, adding `Is 14, 1` to Scripture references).
- **B5 (`lectura` collision):** Renamed interpretive lanes and cross-references from `Primera/Segunda/Tercera lectura interpretativa` / `la primera/segunda/tercera lectura` to `Primera/Segunda/Tercera interpretación` (`esta interpretación`, `enfoque`, `Ambas explicaciones`) across `30`, `40`, `50`, `60`, `70`, and `synthesis/`.
- **B6 (Running heads, TOC, and `\clearpage`):** Placed `\runninghead{...}` strictly before `\section`/`\properlane`/`\section*` across all 15 section files (with `\newpage` before `\runninghead` in `50-lectura-testigo-humilde.tex` so `nobottomtitles*` never splits a running head from its lane heading across pages 18–19); added `\clearpage` before `80-resolucion-liturgica.tex`; promoted `80-resolucion-liturgica.tex` and `90-alcance.tex` to `\section` and added `\addcontentsline{toc}{section}{Referencias}` in `95-referencias.tex` so `main.pdf`'s TOC lists every section and appendix.
- **B7 (Web-edition defects):** Replaced ASCII `---` with Unicode `—` in `publication.toml` (`pdfsubject` of `synthesis` and `homily`, refreshed into `synthesis.tex` and `homily.tex` via `tools/tpt document-types refresh`); replaced the `[resume]` split `enumerate` in `30-comentario-detallado.tex` with `\subsubsection*{1. ...}`–`\subsubsection*{4. ...}` headings (rendering cleanly as `#### 1.`–`#### 4.` in converted Markdown).
- **B8 (Branch IDs):** Aligned `sections/80-resolucion-liturgica.tex` branch table IDs and membership with all 12 `pc-s03-b-*` semantic IDs in `instance/manifest.md`.
- **B9 (Abbreviations & pipeline jargon):** Expanded `IGMR`, `OLM`, `NUALC`, `Plegarias Eucarísticas`, `USCCB`, `CEM`, `CEPL`, `PG`, `PL`, `CSEL`, `SBLGNT`, and `AAS` on first use within each independent edition; scrubbed all internal pipeline/audit/file-path terms from reader-facing TeX.
- **B10 (Compilation fallacy & *Notitiae* citation):** Rewrote `sections/synthesis/40-comentario.tex` so patristic witnesses are never portrayed as commenting on a single authored formulary; corrected all *Notitiae* references to `*Notitiae* 44 (2008), nn. 503–504, pp. 371–372 (sobre *Missale Romanum*, p. 616)` across TeX, `instance/manifest.md`, `propers/verified.md`, shared formulary `verified.md`, `research/context.md`, and `research/source-bindings.toml`.
- **P1–P3 (Polish):** Tightened `homily/10-homilia.tex` (trimmed three lifestyle inventories, replaced `diagnóstico` and `plan de vida`, paraphrased `Flp 4, 4` indirectly; updated exact spoken word count to 1,603 words in `homily/90-nota.tex`); restored full Mass-part names in `synthesis/10-inventario.tex`; fixed `y Is` → `e Is` (`60`, `70`), replaced calques/metaphors (`realiza`, `arquitectura`, `frentes`, `paradoja litúrgica`), kept body Origen censure disclosures terse while retaining the exclusion list in `90-alcance.tex`, split `bonaventure-jn-1-23-59` into `bonaventure-jn-1-23` (at Jn 1, 8) and `bonaventure-jn-1-59` (at Jn 1, 26), and fixed the `Imploramus` incipit slip in `research/scope.md`.

### Post-Remediation Verification Results
- `tools/tpt proper-chronology record --write` & `annotations --presentation orientation-v4 --write`: exit `0` (synced updated `manifest.md` and `verified.md` digests).
- `tools/tpt document-types refresh --leaf src/gemini/.../pc-s03-third-sunday-of-advent-year-b`: exit `0`.
- `python3 scripts/_proper_study.py check --provider gemini --document ... --phase content --mode source --require-source-dispositions`: exit `0`.
- `tools/check-content-preflight --provider gemini --document ... --edition research`: exit `0` (all 18 checks passed: 109 bindings, 29 renderings, 0 English leakage, 0 `vosotros`, 0 restricted reproductions).
- `tools/check-content-preflight --provider gemini --document ... --edition synthesis`: exit `0` (all 18 checks passed: 7 block quotations, 18 references-used loci).
- `tools/check-content-preflight --provider gemini --document ... --edition homily`: exit `0` (all 18 checks passed).
- `tools/web-edition --provider gemini --output ...` & companion `synthesis`/`homily` Markdown conversions: exit `0`, zero ` --- ` in frontmatter/subtitles, clean `#### 1.`–`#### 4.` headings in `main.md`.
- `tools/check-web-edition --provider gemini --document ...`: exit `0` (`1 eligible, 0 conditional, 0 ineligible`; `inspected` intentionally unstamped).
- 2-pass `pdflatex` + `pdftotext -layout` audit: `main.pdf` **31 pp.** (complete TOC including both appendices & *Referencias*, fresh page p. 28 for *Resolución litúrgica*, 100% accurate running heads on pp. 1–31, 0 orphan final page), `synthesis.pdf` **10 pp.** (within 10–12 pp., 100% accurate running heads, 0 orphan final page), `homily.pdf` **4 pp.** (1,603 spoken words, 100% accurate running heads, 0 orphan final page).
- `tools/check-proper-components --provider gemini --document ... --phase artifacts --edition {research,synthesis,homily}`: exit `0` on all three editions (`Proper component manifests valid: 1.`).
