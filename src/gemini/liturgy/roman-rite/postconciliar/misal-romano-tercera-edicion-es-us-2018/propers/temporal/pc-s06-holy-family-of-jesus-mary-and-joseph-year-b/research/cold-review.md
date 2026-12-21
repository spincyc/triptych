# Revisión independiente en frío (*Cold Review*) — La Sagrada Familia de Jesús, María y José (Año B, `PC-S06-B`)

- **Hoja auditada:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`
- **Ocurrencia fechada:** Domingo 27 de diciembre de 2026 (Año litúrgico 2027, Ciclo dominical B, Ciclo ferial I; Leccionario estadounidense n. 17)
- **Fecha de auditoría:** 2026-12-20
- **Alcance de verificación directa en disco:** Lectura completa de las tres ediciones (`main.tex` y `sections/10–95`, `synthesis.tex` y `sections/synthesis/10–90`, `homily.tex` y `sections/homily/10–90`), `instance/manifest.md`, `propers/verified.md`, propietario compartido (`../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`), `research/{context,scope,interpretations,production-review}.md`, `research/{source-bindings,source-dispositions,renderings,chronology-inputs,chronology}.toml`, `web-edition.toml`, `proper-components.toml`, `publication.toml` y cotejo directo contra `src/sources/` (los 13 bloques de Torres Amat contra los TSV, las 5 traducciones españolas publicadas, las 30 traducciones propias contra sus originales latinos y griegos, Swete LXX, Robinson–Pierpont `LUK.csv`, `Missale Romanum` 2002, `edition.toml`/`artifact.toml` de licencias y URLs, y salida viva de `tools/tpt calendar-days`).

---

## Veredicto y recuento de hallazgos

**Veredicto:** **NO APTO PARA PUBLICACIÓN SIN REVISIÓN (*Hold — Revision Required*).**

El estudio presenta una arquitectura litúrgica sólida, un tratamiento notablemente riguroso de los derechos de autor del *Misal Romano* (2018) y del *Leccionario* mexicano, una verificación exacta de los 13 bloques de Torres Amat y traducciones directas de gran calidad en la mayoría de los testigos griegos y latinos (sin mediación inglesa). Sin embargo, la auditoría en frío sobre disco detectó **9 defectos bloqueantes**, **10 defectos importantes** y **7 observaciones menores de pulido** que impiden el cierre editorial tal como está el texto hoy:

| Severidad | Cantidad | Resumen rápido |
| :--- | :---: | :--- |
| **Bloqueante (`B1`–`B9`)** | **9** | OCR DjVuTXT sin colación citado en 3 bloques de san Beda (con línea reconstruida en silencio y variantes divergentes bajo una misma clave); fecha bíblica redactada fuera de `chronology.toml`; bloque refundido y locus erróneo/no vinculado en `ST` III, q. 37 (`a. 4, ad 2`) más afirmación inexacta sobre Beda; formas de *vosotros* (`Buscad`, `buscad`, `fuisteis`) en prosa y en `own-rendering` + citas bíblicas no-Torres-Amat sin etiqueta en `«...»`; obras y loci sin usar en `Referencias` (`synthesis/90-aparato.tex`, `homily/90-nota.tex`, `95-referencias.tex`); URLs 404 de Sophia Scriptura y URLs faltantes en CC BY / CC BY-SA; páginas PDF del artefacto secundario del *Missale Romanum* 2002 presentadas como páginas impresas (`p. 371` fuera del pasaje vinculado); error de numeración Swete LXX y omisión de `Bar 3, 10` en Crisóstomo *Serm. in Gen. 8.2*; bloques `own-rendering` empalmados con `original_source_id` incompleto, omisión sin corchetes en `chrys-col-8`, `cujusdam`→`algunos` y reutilización de claves con textos divergentes. |
| **Importante (`I1`–`I10`)** | **10** | Jerga de auditoría/repositorio en prosa de lectura; falta de doble numeración sálmica en citas patrísticas; siglas `CC BY-SA` sin expandir en su primera aparición (`main` y `synthesis`); clichés prohibidos y disculpa ante «audiencia moderna»; íncipit de la colecta de 1962 en prosa posconciliar; listas de inventario vital y cierre optativo cercano a bendición redactada en la homilía; alteración silenciosa en bloque literal de Díaz de Beyral (`aug-cd-16-32`); falta de `pc-s06-b-sanctoral-collision` en la tabla de `propers/verified.md` y duplicación del propietario compartido; fechas `verified_on = "2026-12-20"` sobreescritas en `source-bindings.toml` (incluido registro en propuesta de IGMR 89); afirmaciones inexactas en `research/production-review.md`. |
| **Menor / Pulido (`P1`–`P7`)** | **7** | Transliteración `teratopoia`→`teratopoiia`; matices menores en 4 traducciones propias; identificador `byztxt` en `95-referencias.tex`; cita bare `ST` III, q. 37, `a. 1` sin contenido; ortografía `Lapide`/`Lápide`; acento modernizado `Después` en cita de Torres Amat; aparato de ediciones en la apertura de `synthesis/40-comentario.tex`. |

---

## Elementos verificados satisfactoriamente (*Verified Pass*)

1. **Derechos de autor y textos litúrgicos retenidos:** Cero reproducción, reconstrucción o paráfrasis cercana de las fórmulas protegidas del *Misal Romano* (2018), ICEL, *Leccionario* mexicano o CCD para Colecta (*Deus, qui praeclara nobis*), Sobre las ofrendas (*Hostiam tibi placationis offerimus*), Después de la Comunión (*Quos caelestibus reficis sacramentis*), Prefacios de Navidad I–III, *Communicantes* de la Octava, Antífona de entrada (*Venerunt pastores festinantes*), Antífona de la Comunión (*Deus noster in terris visus est*), Bendición solemne n. 2 ni del Credo (cero citas del Credo de 2018).
2. **Calendario, rango, terminología USCCB y ramas:** Rango exacto **Fiesta del Señor, Tabla Parte II, n. 5** (NUALC nn. 35a y 59–60, prevaleciendo sobre san Juan, n. 7); terminología oficial estadounidense **`Instrucción General del Misal Romano (IGMR)`** sin un solo uso de *Ordenación*, *poscomunión*, *secreta*, *introito* ni *epístola* en prosa propia; números exactos de OLM (*Praenotanda* n. 80) e IGMR (53, 54, 64, 68, 77, 89, 90, 365d; color blanco IGMR 346 no afirmado sin fuente); JSON literal sin editar de `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-27 --format json` verificado byte a byte en `instance/manifest.md` y `research/context.md`; salvedad mexicana sobre el salmo y límite offline de `https://bible.usccb.org/es/bible/lecturas/122726.cfm` declarados honestamente; sincronización 1 a 1 de los 14 identificadores `pc-s06-b-*` entre `sections/80-resolucion-liturgica.tex` e `instance/manifest.md`; cobertura ordenada de los **18 elementos** (serie común + serie facultativa Año B + breve `Col 3, 12-17` + breve `Lc 2, 22. 39-40`).
3. **Torres Amat (13 bloques):** Coincidencia exacta carácter por carácter contra los TSV en `src/sources/works/felix-torres-amat/...` (salvo 4 marcadores editoriales explícitos `[hasta aquí la perícopa de la OLM]`, `...`, `[...]`); confirmación en `scan-collation.tsv` de que ninguno de los siete libros cuenta con cotejo sobre escaneo impreso; todas las adiciones explicativas señaladas frente a la Vulgata Clementina son reales.
4. **Cero mediación inglesa y controles patrísticos exactos:** Las 4 traducciones españolas publicadas restantes (`aug-cd-16-23`, `aug-cd-18-33`, `hil-ps-127-temor`, `hil-ps-127-mesa`) coinciden exactamente con los registros en `src/sources/`; ningún Padre o Doctor fue traducido a través del inglés; verificados directamente en disco san Ambrosio (`septem duodecades et duae quadragesimae`), san Hilario (`panis scilicet uiui`), san Juan Crisóstomo *Serm. in Gen. 8.2* (PG 54 [1859], no cita `Bar 3, 38`), *Hom. in Col.* 8–10, *Hom. in Heb.* 1 y 25, *Hom. in Gen.* 36, *Exp. in Ps.* 127, Próspero *Exp. Ps.* 127, Cornelio a Lapide *In Eclo.* 3 y *In Bar.* 3, 38, y Ambrosiáster *In Col.* 3, 21.
5. **Estructura de `synthesis` y `homily`:** `\section*{Referencias}` sin numerar en las tres ediciones; `synthesis` (11 pp., inventario+panorama+4 sentidos en p. 1, cronología de 23 filas en pp. 2–3 sin afirmar falsamente «p. 2», `30-temas.tex` en pp. 4–5 con todos los párrafos ≤ 80 palabras y ≤ 2 párrafos seguidos siguiendo el movimiento de la Misa, `40-comentario.tex` en p. 6+ genuinamente intercalado en torno a cuatro cuestiones compartidas); `homily/10-homilia.tex` con exactamente **1 614 palabras habladas** (concordantes con `90-nota.tex`), 4 Padres nombrados en voz alta (Beda, Ambrosio, Hilario, Crisóstomo), cero imperativos de atril (*Escuchen*, *Miren*, *Fíjense*, *Piensen*), cero preguntas-respuesta artificiales, cero suposición de Comunión en la mano, cero citas bíblicas modernas entre `«...»`, y cero uso interpretativo de *lectura*.

---

## Hallazgos bloqueantes (`B1`–`B9`)

### `B1` — Citas en bloque de san Beda tomadas de OCR DjVuTXT sin colación, con reconstrucción silenciosa de una línea omitida por el OCR, lectura de aparato errónea y textos divergentes bajo una misma clave

- **Archivos y líneas:**
  - `sections/30-comentario-detallado.tex:231-233` (`bede-hom-1-15-hum`), `:237-239` (`bede-hom-1-15-altar`), `:269-271` (`bede-hom-1-15-gladius`)
  - `sections/synthesis/40-comentario.tex:55-57` (`bede-hom-1-15-gladius`)
  - `research/renderings.toml` (entradas `bede-hom-1-15-hum`, `bede-hom-1-15-altar`, `bede-hom-1-15-gladius`)
  - `research/source-bindings.toml` (vínculo `artifact.bede.homiliae-evangelii.1862-migne-pl-94.ia-djvu-ocr-518df376`)
- **Evidencia directa en disco:**
  1. El artefacto vinculado `src/sources/works/bede/homiliae-evangelii/editions/1862-migne-pl-94/artifacts/ia-djvu-ocr-518df376/artifact.toml` tiene `artifact_type = "ocr-text"` y prohíbe expresamente apoyarse en citas sin colación sobre imagen de página: *«Uncorrected optical recognition: a locating and searching layer, not a text of record. Column figures and running heads are damaged in places, and a reading quoted from it is collated against a page image before it is relied on; no page image of this volume is registered.»*
  2. En `patrologiaecursu0094mign_djvu.txt` (líneas 5312–5315), el archivo OCR **omite una línea impresa completa** (`stitutis, juxta illud sapientis: Quanto magnus`), y sin embargo `bede-hom-1-15-hum` (`30-comentario-detallado.tex:232`) traduce en silencio esas palabras inexistentes en el testigo: *«para darnos ejemplo de humildad, según aquello del varón sabio: «Cuanto más grande eres, humíllate en todo»»*.
  3. En las líneas 5402–5474 de `patrologiaecursu0094mign_djvu.txt`, el OCR rompe la col. 82 desplazando `fixum morientemque videre, quem licet resurrectu-` 67 líneas arriba (L5405) y corrompe `affectum` como `a(feetua. [4/., effectum]` (el texto principal de Migne lee `affectum`, siendo `effectum` la variante de aparato `[Al., effectum]`, y sin embargo `bede-hom-1-15-gladius` traduce `efecto`). Ninguna de las secciones de alcance (`90-alcance.tex`, `95-referencias.tex`, `synthesis/90-aparato.tex`) declara que Beda proviene de OCR sin colación.
  4. La misma clave `bede-hom-1-15-gladius` imprime **dos textos españoles distintos** en `sections/30-comentario-detallado.tex:270` (que añade `[llorando sus pecados, lo cual es ofrecer la primera ave por el pecado]` y `, lo cual es hacer holocausto de la segunda ave`) frente a `sections/synthesis/40-comentario.tex:56` (que omite ambas cláusulas).
- **Corrección concreta:** O bien adquirir y registrar imágenes de página de PL 94 cols. 79–83 (o cambiar a una edición verificada registrada) y colacionar cada palabra antes de citar en bloque, o bien retirar los tres bloques `spanishwitness` de san Beda y resumir su enseñanza en prosa fiel con declaración expresa del límite de OCR en `90-alcance.tex` y `research/scope.md`. Nunca compartir una misma clave de `renderings.toml` entre textos divergentes.

### `B2` — Fecha de composición bíblica y procedencia de traducción redactadas fuera de `chronology.toml`

- **Archivo y línea:** `sections/30-comentario-detallado.tex:30`
- **Cita literal:**
  > `El libro del Eclesiástico (Sirácida), compuesto en hebreo por Jesús ben Sirá en Jerusalén hacia comienzos del siglo~II a.~C. y traducido al griego por su nieto en Alejandría, presenta una numeración desplazada...`
- **Evidencia directa:** En `research/chronology.toml`, el libro del Eclesiástico figura fechado en `190 B.C. to 170 B.C.` (preferida) / `about 280 B.C.` (alternativa), sin ninguna mención a «hacia comienzos del siglo II a. C.» ni a Jerusalén/Alejandría. Redactar fechas o lugares bíblicos fuera de `chronology.toml` incumple directamente `guidance/liturgy/propers-three-documents.md` y `guidance/scripture-chronology.md`.
- **Corrección concreta:** Suprimir la cláusula datada y geográfica («compuesto en hebreo por Jesús ben Sirá en Jerusalén hacia comienzos del siglo II a. C. y traducido al griego por su nieto en Alejandría») en `sections/30-comentario-detallado.tex:30`, dejando la orientación cronológica al cuadro generado.

### `B3` — Bloque `own-rendering` refundido/alterado, locus inexacto (`a. 4` en vez de `a. 4, ad 2`), vínculo omitido y afirmación falsa de que `ST` III, q. 37 nombra a san Beda

- **Archivos y líneas:**
  - `sections/30-comentario-detallado.tex:241-244` (`aquinas-st-3-37-3`)
  - `sections/90-alcance.tex:13`
  - `sections/synthesis/40-comentario.tex:15`
  - `research/renderings.toml` (`aquinas-st-3-37-3`) y `research/source-bindings.toml`
- **Evidencia directa en disco (`src/sources/works/thomas-aquinas/summa-theologiae/editions/2026-12-09-latin-corpusthomisticum-tertia-27-39/artifacts/sth4027-text-9c530903/sth4027.txt`):**
  1. En `aquinas-st-3-37-3` (`30-comentario-detallado.tex:244`), la oración *«Sin embargo, la tórtola, ave solitaria, significa la contemplación y las lágrimas de la oración privada; la paloma, ave gregaria, significa la vida activa y las oraciones públicas de la Iglesia»* refunde sin `[...]` dos pasajes de `III, q. 37, a. 3, ad 4` separados por seis frases e introduce el adjetivo **`privada`** ausente del latín de santo Tomás (`orationum lacrimas` — importado desde Beda).
  2. La última oración del bloque (*«Con especial precisión parece haber hablado Moisés para exceptuar de la impureza a la Madre de Dios...»*) pertenece a **`ST` III, q. 37, a. 4, ad 2** (`[III.37.4.reply-2]`), no al cuerpo del `a. 4`. Ni la leyenda del bloque, ni `renderings.toml`, ni `source-bindings.toml` registran `a. 4, ad 2`.
  3. `sections/90-alcance.tex:13` afirma que *«la cita de la Homilía XV de san Beda sobre las aves de los pobres figura en ST III, q. 37, a. 3, ad 4»* (y `30-comentario-detallado.tex:241` / `synthesis/40-comentario.tex:15` hablan de «reproduce las razones de la Homilía XV de san Beda» / «reproduce a Beda»). En `sth4027.txt`, la palabra `Beda` aparece **0 veces** en toda la q. 37: santo Tomás recoge razones tradicionales paralelas sin nombrar a Beda.
- **Corrección concreta:** Traducir fielmente `ST` III, q. 37, a. 3, ad 4 con `[...]` exactos y sin añadir `privada`; declarar explícitamente `a. 4, ad 2` en el rótulo, en `renderings.toml` y en `source-bindings.toml` (preferiblemente separando ambos artículos en sendos bloques o marcando el corte con claridad); precisar en `30-comentario-detallado.tex:241`, `90-alcance.tex:13` y `synthesis/40-comentario.tex:15` que santo Tomás recoge esas mismas razones tradicionales sin nombrar a san Beda.

### `B4` — Formas prohibidas de *vosotros* (`Buscad`, `buscad`, `fuisteis`) en prosa propia y en una traducción propia (`own-rendering`), más citas bíblicas en `«...»` ajenas a Torres Amat sin etiqueta

- **Archivos y líneas:**
  1. `sections/60-interpretacion-hogar-y-altar.tex:18`: *«en la aclamación común (Col 3, 15a. 16a): «fuisteis llamados a la paz de Cristo en un solo cuerpo»»* — emplea **`fuisteis`** (*vosotros*) en prosa propia y **no** reproduce literalmente a Torres Amat (*«paz divina á la cual fuisteis asimismo llamados para formar todos un solo cuerpo»*).
  2. `sections/30-comentario-detallado.tex:126` (`own-rendering` `aug-enarr-104`): *«Sin duda esto significa «buscad siempre su rostro»»* — emplea **`buscad`** (*vosotros*) dentro de una traducción propia, contradiciendo la regla `es-US` y lo declarado en `90-alcance.tex:13` y `production-review.md:28`.
  3. `sections/30-comentario-detallado.tex:123` (prosa): *«En el v. 4 («Buscad siempre su rostro»)...»* y `sections/50-interpretacion-hijos-de-la-promesa.tex:22` (prosa): *«Y ante el mandato «Buscad siempre su rostro» (v. 4)...»* — emplean **`Buscad`** (*vosotros*) en prosa propia; además, tampoco son citas de Torres Amat (que lee *«buscad incesantemente su rostro»*).
  4. `sections/50-interpretacion-hijos-de-la-promesa.tex:24`: *«canta el Nunc dimittis: «mis ojos han visto a tu Salvador, luz para revelación de las naciones y gloria de tu pueblo Israel»»* — redacción española moderna entre `«...»` que **no** corresponde a Torres Amat (*«al Salvador que nos has dado... Sea luz brillante que ilumine á los Gentiles, y la gloria de tu pueblo de Israél»*) ni está identificada como traducción propia de un lema latino/griego.
  5. Otras citas bíblicas en `«...»` no coincidentes con Torres Amat y sin etiqueta de traducción de lema: `30-comentario-detallado.tex:121` (*«cantadle y tañed para él»*), `:129` (*«en toda la tierra están sus juicios»*), `:135` (*«entrañas de misericordia»*, frente a TA *compasion*), `:181` (*«por lo cual lo recobró también en figura»*), `:223` (*«todo varón que abre el seno materno»*) y `60-interpretacion-hogar-y-altar.tex:8` (*«todos los que temen al Señor»*, frente a TA *todos aquellos que temen al Señor*).
- **Corrección concreta:** Cambiar `buscad`/`Buscad` a `busquen`/`Busquen` en `aug-enarr-104` y en la prosa (o verter el mandato en estilo indirecto sin comillas); sustituir `«fuisteis llamados...»` (`60-interpretacion:18`) y `«mis ojos han visto a tu Salvador...»` (`50-interpretacion:24`) por paráfrasis en estilo indirecto (sin `«...»`) o por cita literal etiquetada de Torres Amat; etiquetar explícitamente cualquier glosa traducida de un lema latino/griego para que no se confunda con una Biblia española moderna.

### `B5` — Obras y loci no utilizados incluidos en `\section*{Referencias}` de `synthesis`, `homily` y `main` (incumplimiento de `references-used`)

- **Archivos y líneas:**
  - `sections/synthesis/90-aparato.tex:19-21`
  - `sections/homily/90-nota.tex:17`
  - `sections/95-referencias.tex:12, 14`
- **Evidencia directa (`guidance/liturgy/propers-three-documents.md:828-837` exige que cada obra y cada locus listado en *Referencias* de los estudios amplio y conciso sea efectivamente citado en esa edición, y que `homily/90-nota.tex` sea sobria y cite únicamente las fuentes usadas):**
  1. **En `sections/synthesis/90-aparato.tex`** (copiada casi íntegra de `95-referencias.tex` sin depurar):
     - **Dos obras enteras con 0 apariciones en `synthesis`:** `San Rabano Mauro, In Genesim II.17 y III.1 (PL 107)` y `C. L. Feltoe (ed.), Sacramentarium Leonianum [Veronense] (1896, pp. 162–163)`.
     - **Once o más loci / tomos / documentos nunca citados en `synthesis`:** `Homiliae in Genesim 45` (solo se cita `36`), `Homiliae in Hebraeos 23` (solo `1` y `25`), `De Abraham I.18–20, 62` (solo `I.21` y `II.48`), `La Ciudad de Dios XVI.31` (solo `XVI.23, 32` y `XVIII.33`), `Summa Theologiae III, q. 37, a. 1` (solo `aa. 3–4`), `Super Colossenses cap. 3, lect. 3` (solo `lect. 4`), `Próspero de Aquitania, Expositio Psalmorum 104` (solo `127`), `Swete vol. 1 (Génesis)` (la LXX solo se invoca en `Eclo 3` y `Bar 3`), `Liturgical Calendar 2019, 2023, 2024, 2026` (ninguno citado en `synthesis`), `Notitiae 503–504` (0 menciones) y `Missale Romanum Ordo Missae pp. 303–371` (0 menciones).
  2. **En `sections/homily/90-nota.tex:17`:** Lista `Henry Barclay Swete (ed.), The Old Testament in Greek according to the Septuagint (LXX), vols. 1, 2 y 3` (`First1KGreek`), `el texto griego bizantino de Robinson–Pierpont, 2018` y nueve artículos rubricales (`IGMR, nn. 48, 51, 53–54, 68, 77, 87 y 89–90`) — ninguno de los cuales se utiliza en el texto predicado de `10-homilia.tex`.
  3. **En `sections/95-referencias.tex:12`:** Lista `Notitiae 503–504 (2008)` (0 menciones en `sections/10–90`) y `Liturgical Calendar ... 2019, 2023, 2024, 2026` (en el cuerpo de `main` solo se cita `2027`).
- **Corrección concreta:** Podar `synthesis/90-aparato.tex`, `homily/90-nota.tex` y `95-referencias.tex` para que cada lista bibliográfica nombre **exclusivamente** las obras, tomos y loci efectivamente utilizados en su respectiva edición autónoma.

### `B6` — URLs rotas (404) de Sophia Scriptura y omisión de URLs obligatorias en fuentes bajo licencia `CC BY 4.0` y `CC BY-SA 4.0`

- **Archivos y líneas:** `sections/95-referencias.tex:13-14`, `sections/synthesis/90-aparato.tex:21`, `sections/homily/90-nota.tex:18`
- **Evidencia directa en los `edition.toml` / `artifact.toml` de `src/sources/works/`:**
  1. **URL errónea para san Cirilo de Alejandría (`95-referencias.tex:13` y `synthesis/90-aparato.tex:21`):** Imprime `https://sophiascriptura.com/fathers/cyril-alexandria-lucam/read/`, mientras el artefacto registrado en disco usa `https://sophiascriptura.com/fathers/cyril-alexandria-commentarius-lucam/read/`.
  2. **URL errónea para san Juan Crisóstomo sobre los Salmos (`95-referencias.tex:13`):** Imprime `https://sophiascriptura.com/fathers/chrysostom-expositio-psalmos/read/`, mientras el artefacto registrado en disco usa `https://sophiascriptura.com/fathers/chrysostom-expositiones-psalmos/read/`.
  3. **URL de fuente omitida en `CC BY 4.0` (Marietti 1929, *Super Colossenses*):** Tanto `95-referencias.tex:14` como `synthesis/90-aparato.tex:21` omiten la URL de atribución `https://colossiansinstitute.com/2026/09/06/thomas-aquinas/` registrada en `edition.toml`.
  4. **URL genérica de portada en vez de la obra en `CC BY-SA 4.0` (Sabbatismus, san Hilario):** Las tres listas (`95-referencias.tex:13`, `synthesis/90-aparato.tex:21`, `homily/90-nota.tex:18`) enlazan solo a `https://sabbatismus.com/` en lugar de la página exacta de la obra registrada en `artifact.toml` (`https://www.sabbatismus.com/san-hilario-de-poitiers/tractatus-super-psalmos/`).
  5. **URLs omitidas en obras `CC BY-SA 4.0` de Sophia Scriptura:** `synthesis/90-aparato.tex:21` suprime los enlaces de fuente de Hilario CSEL 22, Próspero PL 51, Ambrosiáster PL 17, Crisóstomo *Hom. in Gen.* y Crisóstomo *Exp. in Ps.*; `homily/90-nota.tex:18` suprime el enlace de Hilario CSEL 22 en Sophia Scriptura.
- **Corrección concreta:** Corregir las dos URLs rotas de Sophia Scriptura, incorporar `https://colossiansinstitute.com/2026/09/06/thomas-aquinas/` (CC BY 4.0), enlazar a `https://www.sabbatismus.com/san-hilario-de-poitiers/tractatus-super-psalmos/` (CC BY-SA 4.0) y restaurar las URLs exactas de obra en cada entrada con licencia Creative Commons de las tres ediciones.

### `B7` — Paginación PDF de un artefacto secundario del *Missale Romanum* (2002) citada como si fueran páginas impresas del Misal, más `p. 371` fuera del rango vinculado

- **Archivos y líneas:** `sections/20-textos-senalados.tex:190, 206`, `sections/80-resolucion-liturgica.tex:34`, `sections/95-referencias.tex:12`, `sections/synthesis/90-aparato.tex:20`, `research/source-bindings.toml`
- **Cita literal:**
  - `20-textos-senalados.tex:190`: `(\work{Missale Romanum}, \work{Ordo Missae}, pp.~311--346)`
  - `20-textos-senalados.tex:206`: `(\latin{In Nativitate Domini}, \work{Ordo Missae}, p.~371)`
  - `95-referencias.tex:12` y `synthesis/90-aparato.tex:20`: `\work{Missale Romanum, editio typica tertia} (2002, \work{Ordo Missae}, pp.~303--371...)`
- **Evidencia directa en disco:**
  1. `src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-tertia-2002/artifacts/secondary-digital-pdf-0b458944/artifact.toml` advierte expresamente: *«Artifact pagination and the edition's printed pagination diverge; every registered passage therefore records physical PDF pages separately from any printed locus.»* Citar `pp. 303–371`, `pp. 311–346`, `pp. 311–366` y `p. 371` sin calificarlas confunde al lector presentándolas como páginas impresas de la *editio typica tertia*.
  2. Además, `passage.catholic-church.missale-romanum.vatican-typica-tertia-2002.ordo-missae-ritus-communionis-et-conclusionis` cubre únicamente **`artifact PDF pp. 366–370`** (`Ordo Missae, nn. 124–146`) y **no** incluye la Bendición solemne n. 2 ni la `p. 371` (heredada del propietario compartido sin pasaje vinculado que cubra la p. 371).
- **Corrección concreta:** Citar el *Missale Romanum* (2002) en la prosa y referencias por sus divisiones litúrgicas (`Ordo Missae, Praefationes`; `Prex eucharistica I–IV`; `Benedictio sollemnis n. 2: In Nativitate Domini`), eliminando números de página del PDF secundario en la prosa del lector, y corregir `source-bindings.toml` para no atribuir la Bendición solemne n. 2 al pasaje `pp. 366–370`.

### `B8` — Error de numeración de la Septuaginta de Swete y omisión de `Bar 3, 10` al describir las citas de Baruc en san Juan Crisóstomo (*Sermones in Genesim 8.2*)

- **Archivos y líneas:** `sections/30-comentario-detallado.tex:304`, `sections/90-alcance.tex:13`, `sections/synthesis/40-comentario.tex:63`, `research/production-review.md:27`
- **Cita literal (`30-comentario-detallado.tex:304`):**
  > `cita bajo el nombre de Jeremías los versículos precedentes de Baruc según la Septuaginta (\emph{Bar~3, 12. 22-23. 29. 35-36} [Vg.~\emph{36-37}], sobre la Ley mosaica como fuente de sabiduría entregada a Jacob e Israel, \emph{sin citar nunca} \emph{Bar~3, 38})`
- **Evidencia directa en disco:**
  1. En el testigo griego vinculado de `Sermones in Genesim 8.2` (`src/sources/works/john-chrysostom/sermones-in-genesim-octo/editions/2026-migne-reading-room-pg54-greek/passages/8.2.toml`), Crisóstomo abre su cita de Baruc con **`Τί ὅτι ἐν τῇ γῇ τῶν ἐχθρῶν εἶ;`** = **`Bar 3, 10`**, versículo omitido en la enumeración.
  2. En el testigo vinculado de la Septuaginta de Swete (`src/sources/works/swete/old-testament-in-greek/editions/first1kgreek-tei-ed91552c/artifacts/verse-text-tlg0527.tlg050.1st1k-grc1-cf451463/tlg0527.tlg050.1st1K-grc1.tsv`), `Bar 3, 35` trata de las estrellas (`ἐκάλεσεν αὐτούς, καὶ εἶπον Πάρεσμεν...`), mientras que `οὗτος ὁ θεὸς ἡμῶν...` y `ἐξεῦρεν πᾶσαν ὁδὸν ἐπιστήμης...` llevan los números **`3, 36–37`** (igual que en la Vulgata, como el propio estudio acaba de explicar doce líneas antes en `30-comentario-detallado.tex:292`; la numeración `3, 35–36` corresponde a Rahlfs, no a Swete).
- **Corrección concreta:** Corregir la referencia en los cuatro lugares a `Bar 3, 10. 12. 22-23. 29. 36-37` (Vulgata y Septuaginta de Swete; `3, 10. 12. 22-23. 29. 35-36` en Rahlfs), conservando la puntualización acertada de que Crisóstomo no cita `Bar 3, 38` (Rahlfs `3, 37`).

### `B9` — Bloques `own-rendering` empalmados con `original_source_id` incompleto, omisión interna sin `[...]` en `chrys-col-8`, error de número (`cujusdam`→`algunos`) y claves compartidas con textos distintos

- **Archivos y líneas:** `research/renderings.toml`, `sections/30-comentario-detallado.tex:49, 107, 139, 165, 185, 219`, `sections/synthesis/40-comentario.tex:19, 31`
- **Evidencia directa en disco:**
  1. **`cyr-lc-2-24` (`30-comentario-detallado.tex:219`):** La primera mitad proviene de `luke-02-10-24.toml` y la segunda de `luke-02-28-35.toml`, pero `renderings.toml` vincula solo `luke-02-28-35`.
  2. **`chrys-ps-127` (`30-comentario-detallado.tex:107`):** Traduce pasajes de `127-1.toml` y `127-4.toml`, pero `renderings.toml` vincula solo `127-1`.
  3. **`lapide-eclo-3` (`30-comentario-detallado.tex:49`):** Traduce `chapter-3-verse-14.toml` y `chapter-3-verse-17.toml`, pero `renderings.toml` vincula solo `chapter-3-verse-14`.
  4. **`chrys-col-8` (`30-comentario-detallado.tex:139`):** Entre `Si luchan dos pensamientos` (`Ἐὰν μάχωνται λογισμοὶ δύο,`) y `---por ejemplo, alguien fue injuriado injustamente...` (`οἷον, ἔστω τις ὑβρισθεὶς ἀδίκως·`), se suprime sin `[...]` toda la cláusula central `μὴ στήσῃς τὸν θυμὸν, μὴ στήσῃς τὴν ἐπήρειαν κατέχουσαν τὸ βραβεῖον, ἀλλὰ τὴν εἰρήνην·` («no pongas la ira ni el ultraje sosteniendo el premio, sino la paz»).
  5. **`aquinas-col-3-4` (`30-comentario-detallado.tex:165`):** Traduce el singular `Unde ratio est cujusdam` (alusión a Maimónides) por el plural `Por eso dicen algunos`, y omite texto intermedio entre `Patres, nolite` y `ut non pusillo animo fiant` sin `[...]`.
  6. **Claves de `renderings.toml` reutilizadas con textos recortados en `synthesis`:** `aquinas-col-3-4` (`synthesis/40-comentario.tex:19`) suprime la oración final de `30-comentario-detallado.tex:165`, y `chrys-heb-25` (`synthesis/40-comentario.tex:31`) suprime la segunda oración de `30-comentario-detallado.tex:185`, manteniendo exactamente la misma clave (además de `bede-hom-1-15-gladius` señalado en `B1`).
- **Corrección concreta:** Dividir los bloques multi-pasaje o registrar cada ID de pasaje en `renderings.toml`; restituir la cláusula omitida o insertar `[...]` en `chrys-col-8`; corregir `Por eso dicen algunos` por `De ahí la explicación de cierto autor` en `aquinas-col-3-4`; asignar claves propias en `renderings.toml` cuando `synthesis` imprima una selección recortada.

---

## Hallazgos importantes (`I1`–`I10`)

### `I1` — Jerga de auditoría, flujo de trabajo y repositorio filtrada en la prosa de lectura (contra `guidance/editorial.md:633–638`)

- **Archivos y líneas:**
  - *«pista»* / *«pistas bíblicas pendientes de cotejo en el Misal»* / *«pendiente de comprobación directa sobre las páginas impresas del Misal»*: `20-textos-senalados.tex:12, 18, 194`; `30-comentario-detallado.tex:14, 292`; `40-interpretacion-legislador-bajo-la-ley.tex:28` (2×); `50-interpretacion-hijos-de-la-promesa.tex:28`; `60-interpretacion-hogar-y-altar.tex:34`; `90-alcance.tex:11`; `synthesis/10-inventario.tex:8, 23`; `synthesis/30-temas.tex:11, 37`; `synthesis/40-comentario.tex:63`; `synthesis/90-aparato.tex:12`.
  - *«Autores portadores»* / *«autor portador»* / *«testigo(s) complementario(s)»*: `70-comparacion.tex:31` (encabezado de tabla), `90-alcance.tex:13-14` (4×), `synthesis/90-aparato.tex:12, 21` (3×).
  - *«sin comprobación sobre escaneos»* / *«Emendatio sin escaneo»*: `20-textos-senalados.tex:13`, `90-alcance.tex:12`, `95-referencias.tex:11`, `synthesis/10-inventario.tex:5`, `synthesis/90-aparato.tex:12, 19`, `homily/90-nota.tex:17`.
  - *«criterios editoriales»* (`20-textos-senalados.tex:8`), *«cohesión editorial»* (`40-interpretacion:28`), *«elaboración editorial»* (`60-interpretacion:10`), *«en las secciones anteriores»* (`70-comparacion.tex:8`), *«citas en bloque»* (`90-alcance.tex:12`, `synthesis/40-comentario.tex:5`).
  - Repetición mecánica de *«los dieciocho elementos»* y recitaciones defensivas (*«no se reproduce ni se reconstruye aquí»*) en el cuerpo de lectura.
- **Corrección concreta:** Concentrar una única aclaración serena en el apéndice terminal (`90-alcance.tex` y `synthesis/90-aparato.tex`) en español bibliográfico natural (*«referencia bíblica no verificada directamente en el Misal impreso»*, *«transcripción digital no cotejada sobre el impreso»*, *«autores principales»* / *«comentaristas de apoyo»*) y depurar la jerga interna del cuerpo de lectura y de los encabezados de tabla.

### `I2` — Omisión de la doble numeración de los Salmos (`127 [128]` y `104 [105]`) en citas y rótulos patrísticos

- **Archivos y líneas:**
  - `sections/30-comentario-detallado.tex:95, 101` (`Tratados sobre los Salmos 127`), `:107` (`Expositio in Psalmos 127`), `:113` (`Expositio Psalmorum 127`), `:125` (`Enarratio in Psalmum CIV`), `:129` (`Expositio Psalmorum 104`).
  - `sections/60-interpretacion-hogar-y-altar.tex:14, 16` (`Tratados sobre los Salmos 127`, `Expositio in Psalmos 127`, `Expositio Psalmorum 127`).
  - `sections/95-referencias.tex:13` (`Tractatus super Psalmos 127`, `Expositio in Psalmos 127`).
  - `sections/synthesis/30-temas.tex:15`, `synthesis/40-comentario.tex:35, 47, 49`, `synthesis/90-aparato.tex:12, 21`.
- **Corrección concreta:** Añadir la equivalencia hebrea entre corchetes o paréntesis (`127 [128]`, `CIV [105]`, `104 [105]`) en toda cita patrística sobre los Salmos y en cada rótulo de bloque.

### `I3` — Siglas `CC BY-SA` sin expandir en su primera aparición en dos ediciones autónomas (`main` y `synthesis`)

- **Archivos y líneas:**
  - En `main.tex`: `CC BY-SA 4.0` aparece por primera vez sin expandir en `sections/30-comentario-detallado.tex:95` (y `:101`), y se expande recién en `sections/90-alcance.tex:13`.
  - En `synthesis.tex`: `CC BY-SA 4.0` aparece por primera vez sin expandir en `sections/synthesis/40-comentario.tex:49`, y se expande recién en `sections/synthesis/90-aparato.tex:19`.
- **Corrección concreta:** Retirar los códigos de licencia de los rótulos de cita en el cuerpo (dejando el dato de licencia completamente expandido en `\section*{Referencias}`, conforme a `guidance/editorial.md:493-498`), o bien expandir `Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)` en su primera mención dentro de cada edición.

### `I4` — Clichés prohibidos, fórmulas defensivas y encuadre apologético para «audiencia moderna»

- **Archivos y líneas:**
  - `sections/30-comentario-detallado.tex:175`: *«se evita que una audiencia moderna malinterprete sin explicación el v. 18»* (encuadre apologético secularizado).
  - `sections/10-apertura.tex:10`: *«Lejos de presentar el hogar de Nazaret como un cuadro devocional separado...»* (negación defensiva *Lejos de...*).
  - `sections/40-interpretacion-legislador-bajo-la-ley.tex:8`: *«Lejos de ser un mero formalismo ritual...»* (fórmula defensiva prohibida en `guidance/editorial.md`).
  - `sections/70-comparacion.tex:37`: *«evitan dos reducciones opuestas»* (esquema binario prohibido en `guidance/editorial.md`).
  - `sections/synthesis/30-temas.tex:7`: *«en un movimiento unitario»*; `:18`: *«la serie común ancla la fiesta en las virtudes domésticas»* (`ancla` prohibido en `review-es.md`).
  - `sections/synthesis/40-comentario.tex:5`: *«se entrelazan y contrastan»* (`entrelazar` prohibido).
  - `sections/40-interpretacion-legislador-bajo-la-ley.tex:24`: *«engranaje»* (metáfora mecánica artificial).
- **Corrección concreta:** Reescribir estas siete cláusulas en español teológico directo y sobrio, sin negaciones nerviosas, sin referencias a «audiencia moderna» y sin metáforas de taller.

### `I5` — Filtración del íncipit de la colecta de 1962 y comparaciones con la Misa anterior a 1970 en prosa posconciliar

- **Archivos y líneas:** `sections/30-comentario-detallado.tex:24` (*«evitando además confundirla con la antigua colecta anterior a 1970 (Domine Iesu Christe, qui Mariae et Ioseph subditus)»*), `sections/20-textos-senalados.tex:11` y `sections/90-alcance.tex:11`.
- **Evidencia:** `guidance/liturgy/propers-three-documents.md:53-75` exige separación editorial estricta entre la vía de 1962 y la posconciliar. La cautela para no importar la colecta de 1962 pertenece al registro interno del propietario compartido, no al comentario posconciliar dirigido al lector.
- **Corrección concreta:** Eliminar el íncipit de 1962 (*Domine Iesu Christe...*) y las menciones a «la Misa anterior a 1970» en `30-comentario-detallado.tex:24`, `20-textos-senalados.tex:11` y `90-alcance.tex:11`.

### `I6` — Oficio homilético (`sections/homily/10-homilia.tex`): dos listas de inventario vital, trato de *ustedes* escaso y cierre optativo cercano a una bendición redactada

- **Archivo y líneas:** `sections/homily/10-homilia.tex:9, 21, 29`
- **Citas literales:**
  1. L9: *«Quizá alguno de ustedes ha llegado esta mañana con gratitud por una mesa llena y una casa en paz, mientras otro trae una inquietud silenciosa por un padre anciano, una herida familiar o la soledad de una casa callada.»*
  2. L21: *«Qué consuelo tan hondo encierra esa verdad para ustedes cuando atraviesan enfermedades largas, separaciones dolorosas, inquietudes por un hijo alejado de la fe o duelos que dejan un lugar vacío en la mesa.»*
  3. L29: *«Que el Señor, que eligió crecer bajo el cuidado de María y de José, bendiga hoy cada uno de sus hogares. Que nos conceda la humildad de obedecer a Dios con corazón confiado como Abrahán y Simeón, la valentía de permanecer fieles cuando la cruz visita nuestra casa, y la alegría de sentar cada día a Cristo en el centro de nuestra mesa...»*
- **Diagnóstico:** La homilía está muy bien hilvanada con las lecturas y los Padres (y acierta en evitar imperativos de atril, preguntas retóricas en serie y citas modernas entre `«...»`), pero incurre dos veces en la enumeración de «inventario vital» de situaciones domésticas (L9 y L21), restringe casi todo el trato de *ustedes* (solo 5 marcas en 1 614 palabras) a esas enumeraciones, y cierra con una fórmula optativa de bendición (*«Que el Señor... bendiga... Que nos conceda...»*) que roza la prohibición de componer oraciones vocales al final de la homilía (`guidance/liturgy/propers-three-documents.md:632`: *«Conclude as preaching; any actual recited prayer must be an exact received human witness under the universal prayer rule»*).
- **Corrección concreta:** Sustituir las dos listas de L9 y L21 por una escena concreta nacida del texto (por ejemplo, cuidar a un padre anciano o sentarse ante un lugar vacío en la mesa); repartir con más naturalidad el trato cercano de *ustedes* a lo largo de la predicación; rehacer el párrafo final en modo declarativo de predicación en lugar de fórmula de bendición redactada.

### `I7` — Alteración silenciosa e inserción sin corchetes dentro de una cita literal de traducción española publicada (`aug-cd-16-32`)

- **Archivo y línea:** `sections/30-comentario-detallado.tex:191-193`
- **Evidencia en disco (`src/sources/works/augustine/de-civitate-dei/editions/2026-12-16-diaz-de-beyral-spanish-wikisource/passages/16.32.toml`):** El pasaje registrado lee `no, perdonó a su propio Hijo, sino que lo entregó por todos nosotros.` sin cita bíblica parentética. El bloque imprime `no perdonó` (suprimiendo en silencio la coma errónea de Wikisource) e inserta `(\emph{Rm~8, 32})` sin corchetes editoriales como si perteneciera a Díaz de Beyral (1893).
- **Corrección concreta:** Encerrar la referencia añadida entre corchetes (`[\emph{Rm~8, 32}]`) y anotar cualquier normalización tipográfica en `research/renderings.toml` (o conservar exactamente el testigo).

### `I8` — `propers/verified.md` omite el ID `pc-s06-b-sanctoral-collision` en su tabla de ramas y duplica el resumen de colación del propietario compartido

- **Archivos y líneas:** `propers/verified.md:5, 19-40` e `instance/manifest.md:11`
- **Evidencia:** Mientras `instance/manifest.md` y `sections/80-resolucion-liturgica.tex` sincronizan los **14** identificadores `pc-s06-b-*`, la tabla de `propers/verified.md` lista solo 13 y omite `pc-s06-b-sanctoral-collision` (mencionando la omisión de san Juan solo en la cabecera). Asimismo, tanto `propers/verified.md:5` como `instance/manifest.md:11` recapitulan por extenso los íncipits, `propers.yaml`, `postconciliar-seasonal-collation-v1.toml` y los límites de IGMR del propietario compartido inmediatamente antes de afirmar «sin duplicar sus datos de colación».
- **Corrección concreta:** Incorporar `pc-s06-b-sanctoral-collision` a `propers/verified.md` y reducir la remisión al propietario compartido en `propers/verified.md:5` e `instance/manifest.md:11` a un puntero limpio sin repetir el detalle de colación del Misal.

### `I9` — Fechas `verified_on = "2026-12-20"` sobreescritas en `research/source-bindings.toml` (incluido un registro en propuesta de IGMR 89) e inconsistencia con pasajes patrísticos ya verificados

- **Archivo:** `research/source-bindings.toml` (32 vínculos con `verified_on = "2026-12-20"`)
- **Evidencia directa en disco:** Los registros fuente en `src/sources/` portan sus fechas reales de verificación (`2026-07-23`, `2026-07-25`, `2026-08-21`, `2026-11-12`, `2026-12-09`, etc.). En particular, `passage.catholic-church.institutio-generalis-missalis-romani.latin-missale-romanum-typica-tertia-2002.modern-short-conclusions-20261112-89` declara en su nota: *«Metadata-only source inspection by one AI agent on 2026-11-12; staged proposal, not independently reviewed or activated...»*, y sin embargo el vínculo lo re-fecha como `verified_on = "2026-12-20"`. A la inversa, los pasajes patrísticos ya marcados `verified` en `src/sources/` aparecen solo como `inspected` sin `verified_on`.
- **Corrección concreta:** Mantener coherencia exacta con las fechas y estados reales de `src/sources/` sin sobreescribir `verified_on` ni elevar implícitamente el registro en propuesta de IGMR 89.

### `I10` — Afirmaciones sobredimensionadas o contradichas en `research/production-review.md`

- **Archivo y líneas:** `research/production-review.md:27-28, 43`
- **Evidencia:** El cierre de producción declara «cero *vosotros* en prosa propia», «expansión de cada sigla en su primera aparición en cada edición autónoma», «cita a san Beda *Hom. I, 15* en `a. 3, ad 4`» y «*Bar 3, 12. 22-23. 29. 35-36* [Vg. 36–37]» — cuatro aseveraciones contradichas por los propios archivos auditados (`B3`, `B4`, `B8`, `I3`).
- **Corrección concreta:** Actualizar `research/production-review.md` tras subsanar los defectos bloqueantes e importantes y re-verificar todas las métricas y comprobaciones.

---

## Hallazgos menores / Pulido (`P1`–`P7`)

- **`P1` — Transliteración griega `teratopoia`:** `sections/30-comentario-detallado.tex:279`, `sections/40-interpretacion-legislador-bajo-la-ley.tex:18`, `sections/synthesis/30-temas.tex:27`, `sections/synthesis/40-comentario.tex:15` — el griego de san Cirilo `τερατοποιίας` (nom. `τερατοποιία`) se translitera `teratopoiia` (o en genitivo `teratopoiias`), no `teratopoia`.
- **`P2` — Matices menores de fidelidad en traducciones propias:**
  - `chrys-col-9` (`30-comentario-detallado.tex:145`): añade `Apóstol` sin corchetes donde el griego dice `τοῦ μακαρίου τούτου` (`este bienaventurado [Apóstol]`) y pluraliza el singular `ὅρα` en `Miren`.
  - `chrys-col-10` (`30-comentario-detallado.tex:159`): atenúa `ὑποτάσσεσθαι` («sumisión» / «sujeción») en `docilidad` (lo mismo con `subjecti`→`dóciles` en Ambrosiáster, `30-comentario-detallado.tex:171`); en `chrys-col-8` (`:139`), `μεγάλα ᾖ τὰ ὀστᾶ` («grandes») se vierte `fuertes`.
  - `lapide-bar-3-38` (`30-comentario-detallado.tex:300`): trunca la cita de `Jn 1, 14` antes de `: et vidimus gloriam ejus...` sin `[...]`, y pluraliza el singular `Vide` en `Vean`.
- **`P3` — Identificador interno de repositorio en referencias:** `sections/95-referencias.tex:11` imprime `(edición digital byztxt, 2018...)`; sustituir el identificador de repositorio `byztxt` por una descripción bibliográfica natural para el lector.
- **`P4` — Cita sin desarrollo de `ST` III, q. 37, a. 1:** `sections/30-comentario-detallado.tex:241` menciona `aa. 1, 3 y 4` y `sections/95-referencias.tex:14` lista `aa. 1, 3–4`, pero el comentario no desarrolla ni cita ningún contenido del `a. 1` (sobre la circuncisión). Eliminar `a. 1` o explicar brevemente su aportación.
- **`P5` — Inconsistencia ortográfica `Lapide` / `Lápide`:** Todos los archivos `.tex` escriben `Cornelio a Lapide`, mientras `propers/verified.md:59` escribe `Cornelio a Lápide`. Unificar en `Cornelio a Lapide`.
- **`P6` — Acento modernizado en cita literal de Torres Amat:** `sections/30-comentario-detallado.tex:292` cita `«Después de tales cosas...»` (con tilde), frente al testigo impreso y al bloque en `20-textos-senalados.tex:196` (`Despues`).
- **`P7` — Apertura con aparato de ediciones en el comentario conciso:** `sections/synthesis/40-comentario.tex:5` dedica la segunda oración entera a enumerar siglas de colecciones (`PL, PG, CSEL, Corpus Thomisticum, Marietti 1929, Díaz de Beyral (1893) y Sabbatismus (2026)`) y declarar «sin mediación del inglés»; mover ese aparato a `sections/synthesis/90-aparato.tex` para que el comentario arranque directamente en las cuestiones bíblicas y teológicas.
