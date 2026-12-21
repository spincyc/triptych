# Revisión fría y remediación: Ley natural y positiva, divina y humana

- **Publicación:** `src/gemini/articles/es-us/canon-law/natural-positive-divine-human-law/`
- **Fecha de revisión y remediación:** `2026-12-14` (UTC `2026-12-15`)
- **Alcance de la revisión:** Lectura fría independiente (*blind-reader cold review*) sobre el texto en español estadounidense (`es-US`), citas en bloque (`spanishwitness`), fidelidad textual frente a las fuentes en griego, latín y español en disco, precisión canónica (CIC 1983 / CCEO 1990), vinculación de fuentes (`research/source-bindings.toml`), registro de traducciones (`research/renderings.toml`), maquetación PDF y edición web (`web-edition.toml`).
- **Resultado inicial:** 7 hallazgos bloqueantes (`B1`–`B7`) y 6 puntos de pulido (`P1`–`P6`).
- **Estado final:** Los 7 hallazgos bloqueantes y los 6 puntos de pulido han quedado resueltos sobre disco, con reconstrucción limpia del PDF (27 páginas, 0 advertencias, 0 desbordamientos de caja) y de la edición web (18 893 palabras visibles, 47/47 enlaces internos resueltos, SHA-256 `848e4d7c2bcf3361f48838450e3761fef3b781a7136c43dea6676eea7a6f13af`), y verificación en código de salida `0` en las seis compuertas obligatorias.

## Hallazgos bloqueantes (`B1`–`B7`)

### `B1` — Lugar de la definición de *res publica* / *populus* de Escipión en Cicerón
- **Hallazgo:** El texto situaba la definición de Escipión (`iuris consensu et utilitatis communione`) en Cicerón, *De re publica* `II, 42`, cuando su enunciado clásico corresponde a *De re publica* `I, 25 (39)` (comprobado en el aparato crítico de Hoffmann en `CSEL40_1.xml` sobre san Agustín, *De civitate Dei* II, 21: `I, 25, 39`; retomado en *De re publica* II, 42 [69] y *De civitate Dei* XIX, 21).
- **Disposición (resuelto):** Corregido a `I, 25 [39]; cf. II, 42 [69]` (añadiendo *La ciudad de Dios* `II, 21` junto a `XIX, 21`) en:
  - `sections/02-naturaleza-convencion-y-ley-en-el-corazon.tex`
  - `sections/90-alcance-metodo-y-vigencia.tex`
  - `sections/99-referencias.tex` (entradas de Cicerón y san Agustín *De civitate Dei*)
  - `research/scope.md`
  - `research/source-audit.md`
  - `research/source-bindings.toml` (añadido locus `"2.21"` al vínculo ya inspeccionado `artifact.augustine.de-civitate-dei.hoffmann-csel40-1899-1900.csel40-1-tei`).

### `B2` — Numeración latina de san Agustín, *De spiritu et littera* (*PL* 44)
- **Hallazgo:** En la *Patrologia Latina* (vol. 44), *De spiritu et littera* consta de 36 capítulos; `43–47` son numerales de sección dentro de los capítulos 26–27 (`caps. 43–47` reflejaba la capitulación de la serie inglesa NPNF).
- **Disposición (resuelto):** Sustituido `caps.~43--47` por `caps.~26--27, nn.~43--47` en:
  - `sections/02-naturaleza-convencion-y-ley-en-el-corazon.tex`
  - `sections/99-referencias.tex`
  - `research/scope.md`
  - `research/source-audit.md`

### `B3` — Cláusulas omitidas en la traducción propia de santo Tomás, *ST* II–II, q. 60, a. 5, ad 1
- **Hallazgo:** La cita `tomas-st-ii-ii-60-5` omitía sin marca dos incisos del latín en `sth3057-text-539ca9dd/source.txt` (`sicut supra habitum est` y `ut supra dictum est`).
- **Disposición (resuelto):** Restauradas ambas cláusulas en `sections/03-la-sintesis-tomista.tex` (`...obrar de un modo o de otro, como ya se ha establecido. De ahí que tales escritos no se llamen leyes, sino más bien corrupciones de la ley, como arriba se dijo.`).

### `B4` — Tres truncamientos finales sin marcar o incompletos en citas `spanishwitness`
1. **`ta-rom-13-1-2-5` (`sections/02-naturaleza-convencion-y-ley-en-el-corazon.tex`, `research/renderings.toml`):**
   - **Hallazgo:** El bloque citaba `Romanos 13, 1-2. 5`, pero omitía el segundo miembro de v. 2 (`De consiguiente los que tal hacen...`) antes de `[\dots]`.
   - **Disposición (resuelto):** Restaurado verbatim el v. 2b desde `52-romanos.tsv` (`De consiguiente los que tal hacen, ellos mismos se acarrean la condenacion:`) antes de `[\dots]`, y precisada la nota en `research/renderings.toml` (`omisión de los vv. 3-4 marcada con [\dots]`).
2. **`vaticano-i-pastor-aeternus-3` (`sections/04-dos-potestades-conciencia-y-magisterio.tex`):**
   - **Hallazgo:** Se interrumpía la oración latina antes de la cláusula consecutiva final (`ita ut custodita cum Romano Pontifice...`) sin marca de elipsis.
   - **Disposición (resuelto):** Traducida íntegra y directamente del latín (`latin-text-481e2f8775e2/text.txt`) la cláusula consecutiva final (`; de modo que, custodiada con el Romano Pontífice la unidad tanto de comunión como de profesión de una misma fe, la Iglesia de Cristo sea un solo rebaño bajo un solo pastor supremo.`).
3. **`leon-xiii-sapientiae-christianae-resistir` (`sections/04-dos-potestades-conciencia-y-magisterio.tex`):**
   - **Hallazgo:** Se omitía sin marca la cláusula final de la oración (`idque cum ipsius reipublicae iniuria coniunctum, quia peccatur in rempublicam quidquid in religione delinquitur`).
   - **Disposición (resuelto):** Traducida íntegra y directamente del latín (`latin-text-ac91cd16b285/text.txt`) la cláusula final (`; y ello va unido al agravio de la propia república, pues cuanto se peca contra la religión ofende también a la república.`).

### `B5` — Alcance exacto de vínculos en `research/source-bindings.toml` (*ST* I–II y Aristóteles *Retórica*)
1. **Santo Tomás (*ST* I–II):**
   - **Hallazgo:** `edition.thomas-aquinas.summa-theologiae.latin-corpusthomisticum-web-2026-07-25` incluía 9 lugares de la *Prima Secundae* situados fuera de los registros de `qq. 90–97` (`I-II.19.4.sed-contra`, `I-II.99.2–4.corpus`, `I-II.100.8.corpus`, `I-II.106.1.corpus`, `I-II.108.1–2,4.corpus`).
   - **Disposición (resuelto):** Mantenidos exclusivamente los 25 lugares de `I-II, qq. 90–97` en `edition.thomas-aquinas.summa-theologiae.latin-corpusthomisticum-web-2026-07-25`, y reubicados los 9 lugares restantes en un vínculo propio sobre `work.thomas-aquinas.summa-theologiae` (`role = "bibliographic"`, `states = ["cataloged"]`); actualizada la descripción correspondiente en `research/source-audit.md`.
2. **Aristóteles (*Retórica* I, 13):**
   - **Hallazgo:** `edition.aristotle.rhetorica.greek-ross-1959-perseus-web-2026-07-25` declara únicamente el pasaje `1.10.17`, no `1.13`.
   - **Disposición (resuelto):** Reubicado el locus `"1.13"` en `work.aristotle.rhetorica` (`role = "bibliographic"`, `states = ["cataloged"]`) en `research/source-bindings.toml`, y limpiada la referencia en `sections/99-referencias.tex` (`(Oxford, 1959)` sin mencionar catálogo de Perseus para esa obra).

### `B6` — Primera expansión de la sigla *ST* en el cuerpo del texto
- **Hallazgo:** La sigla `\emph{ST}` se definía por primera vez dentro de la nota final 2 (`sections/02:3`), de modo que su primera aparición en el cuerpo (`sections/02:5`) llegaba ya abreviada.
- **Disposición (resuelto):** Expandida `\emph{Suma de Teología} (\emph{Summa theologiae}, en adelante \emph{ST}, I--II, q.~91, a.~3)` en su primera mención en el cuerpo (`sections/02:5`) y simplificada la nota final 2 (`sections/02:3`) a `la \emph{Suma de Teología} (\emph{ST})`.

### `B7` — Actualización del recibo de verificación en `web-edition.toml`
- **Hallazgo:** Toda modificación de prosa exige regenerar la edición web y refrescar el recibo de inspección en `web-edition.toml`.
- **Disposición (resuelto):** Reconstruido el archivo Markdown web sobre las fuentes definitivas, ejecutada la auditoría HTML/Markdown completa (47/47 enlaces internos resueltos, 0 macros TeX crudas, 0 encabezados `<th>` vacíos, 2 tablas, 14 citas de bloque, 18 893 palabras visibles) y actualizado `web-edition.toml` con el SHA-256 final `848e4d7c2bcf3361f48838450e3761fef3b781a7136c43dea6676eea7a6f13af`.

## Puntos de pulido (`P1`–`P6`)

- **`P1` (`sections/06-obligaciones-concurrentes-y-casos-dificiles.tex`):** Sustituido el verbo `entrelaza` por `conjuga` en la apertura del caso 1 sobre el matrimonio.
- **`P2` (`sections/85-apendice-canones.tex`):** Precisada la excepción de voto en el *casus perplexus* (CIC c. 1080; CCEO c. 797): `salvo orden sagrado y voto público perpetuo de castidad en instituto religioso reservado (de derecho pontificio o patriarcal), y en casos ocultos para ministros subordinados`.
- **`P3` (`research/renderings.toml`):** Ajustado `original_locus` de `crisostomo-rom-23` de `líneas 118-122` a `línea 118` (comprobado en disco en `complete-normalized-71d37424/source.txt`), y precisada la nota de `leon-xiii-immortale-dei-potestades` a `omisión de los dos apartados intermedios dentro del n. 6 marcada con [\dots]`.
- **`P4` (`sections/05` y `sections/06`):** Añadidas las tres precisiones canónicas: `salvo aprobación especial del legislador` (CIC c. 26), `salvo el celibato clerical (cc.~87, \S~2; 291)` (CIC c. 87 § 2) y `salvo que coincidan con una solemnidad` (CIC c. 1251).
- **`P5` (`sections/90`, `sections/99`, `research/scope.md`, `research/source-audit.md`, `research/source-bindings.toml`):** Comprobado el registro local `edition.papal.francesco.20230416-motu-proprio-iam-pridem.2026-10-26-vatican-la` (índice de descubrimiento de la Santa Sede, entrega HTML restringida sin texto completo en disco). Se incluye `\emph{Iam pridem} (16~de abril de 2023)` en el inventario de reformas y en `Referencias` y se vincula a nivel `cataloged` sin afirmar números de cánones individuales no verificables en disco.
- **`P6` (`sections/99-referencias.tex`):** Eliminada la URL de descarga XML cruda (`/hopper/dltext`) en Aristóteles *Ética a Nicómaco* conservando íntegros los créditos y la URL de licencia CC BY-SA 3.0 Estados Unidos; afinados los volúmenes y fechas de la edición leonina para *Prima Secundae* y *Secunda Secundae* (`vols.~6--10, Roma: Typographia Polyglotta, 1891--1899`).

## Verificación final tras remediación

- **Total de archivos en la hoja:** 19 archivos (18 originales + `research/cold-review.md`).
- **Vínculos de fuentes (`research/source-bindings.toml`):** 69 vínculos (27 artefactos locales en tope `inspected` sin `verified_on`, 42 registros bibliográficos/normativos en `cataloged`).
- **Traducciones y citas registradas (`research/renderings.toml`):** 13 entradas correspondientes a los 13 bloques `spanishwitness`.
- **PDF compilado:** 27 páginas físicas (tamaño carta), 0 advertencias de LaTeX, 0 desbordamientos de caja (`Overfull`), colofón en la página 27 sin página sobrante.
- **Edición web:** 18 893 palabras visibles en HTML, 47/47 enlaces de fragmento resueltos, 0 macros TeX, 0 `<th>` vacíos, Markdown SHA-256 `848e4d7c2bcf3361f48838450e3761fef3b781a7136c43dea6676eea7a6f13af`.
- **Compuertas obligatorias (todas con salida `0` sobre el árbol congelado):**
  1. `./tools/document-types refresh --leaf gemini/articles/es-us/canon-law/natural-positive-divine-human-law`
  2. `./tools/document-schema check --leaf gemini/articles/es-us/canon-law/natural-positive-divine-human-law` y `--phase content`
  3. `./tools/check-generation-metadata --provider gemini --document articles/es-us/canon-law/natural-positive-divine-human-law`
  4. `./tools/check-content-preflight --provider gemini --document articles/es-us/canon-law/natural-positive-divine-human-law`
  5. `./tools/print-document build --document publication:gemini/articles/es-us/canon-law/natural-positive-divine-human-law --out ...`
  6. `./tools/check-web-edition --provider gemini --document articles/es-us/canon-law/natural-positive-divine-human-law`
