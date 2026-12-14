# Composición verificada del Leccionario — I Domingo de Adviento, Año C (`PC-S01-C`)

- **Ruta de la hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-c`
- **Identificador de fórmula:** `PC-S01-C` (*Ordo lectionum Missae* [OLM] n. 3; enlace oficial de la USCCB: `https://bible.usccb.org/es/bible/lecturas/112827.cfm`)
- **Fecha de ocurrencia:** `2027-11-28` (domingo 28 de noviembre de 2027 — Año C, Ciclo ferial II, Año litúrgico 2028)
- **Propietario canónico compartido del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`
  - Toda colación del Misal, localizadores de edición, resúmenes SHA-256, antecedentes en sacramentarios antiguos y rúbricas propias de Antífona de entrada, Oración colecta, Oración sobre las ofrendas, Prefacio, Antífona de la Comunión, Oración después de la Comunión y Bendición final pertenecen exclusivamente a ese archivo compartido y no se duplican aquí.
- **Integridad de textos asignados:** `rights-limited`
- **Fecha de colación:** 2026-12-14

---

## 1. Testigos del Leccionario propios del ciclo C y sus límites

| Función de control | ID registrado en `src/sources/` | Localizador exacto / SHA-256 | Alcance verificado y límites |
| :--- | :--- | :--- | :--- |
| Esquema latino universal del Leccionario (OLM 1981) | `artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e` (referencia catalogada del PDF completo) | PDF p. 59 / p. 5 impresa, n. 3 (*Dominica I Adventus*, Annus C); SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d` | PDF restringido no distribuido en Git. Las citas del Año C constan verificadas a 200 dpi en `src/sources/calendars/postconciliar/propers.yaml` (`advent-1`, Año C, líneas 179–197 y 750–911) y en `postconciliar-seasonal-collation-v1.toml` (línea 1228), incluida la relectura del 2026-10-01 sobre `Ps 24, 4bc-5ab. 8-9. 10. 14` (donde Vg. `4bc` equivale al entero hebreo `25:4`). |
| *Praenotanda* del Leccionario (latín) | `passage.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.{praenotanda-65,praenotanda-66,praenotanda-69,praenotanda-70-71,praenotanda-76,praenotanda-77,praenotanda-80,praenotanda-82-84}` | OLM latino nn. 65–66, 69, 70–71, 76, 77, 80, 82–84 | Inspeccionados directamente y vinculados uno a uno en `research/source-bindings.toml`: independencia de ciclos dominical (3 años) y ferial (2 años), determinación de Años A/B/C con apertura en el I Domingo de Adviento del año civil anterior, omisión pastoral de versículos manteniendo intacto el sentido esencial (n. 77, relevante para el salto de `Lc 21, 29-33`) y criterios para textos difíciles (n. 76). |
| Calendario estadounidense (2028 y 2027) y límite desconectado de la página diaria de la USCCB | `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2028.principal-celebrations-and-cycles`; `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.principal-celebrations-and-cycles`; `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`; `src/sources/inventories/liturgical-terms-es-us-v1.toml` | Calendario USCCB 2028 (`usccb-pdf-2115e024`, SHA-256 `2115e0240517c8d2ba1f0b684ab809921e1fe9cc67fa25ae20a7d98261663116`, pp. 7–8); calendario 2027 (*Títulos litúrgicos*, p. 54 impresa / p. 56 PDF); enlace USCCB `https://bible.usccb.org/es/bible/lecturas/112827.cfm` | El calendario USCCB 2028 confirma localmente el domingo **28 de noviembre de 2027** como I Domingo de Adviento, Año C / Ciclo ferial II, abriendo el Año litúrgico 2028. **Límite desconectado:** la página en línea `bible.usccb.org/es/bible/lecturas/112827.cfm` no está almacenada localmente en modo desconectado; por ello no se infiere redacción alguna ni variante de corte o estribillo del *Leccionario* mexicano. |
| Biblias de dominio público como textos de estudio (español y latín) y colación de escaneo | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-{28-jeremias-65ceb9ac,21-salmos-cf02dd5e,59-1-tesalonicenses-a4cec035,49-lucas-4892c304}`; `...scan-collation-f5fb50f1`; `...scan-corrections-26102476`; `artifact.catholic-church.vulgata-clementina.ebible-latvuc.verse-text-{28-jeremias-b95e824b,21-psalms-d20e21f8,59-1-thessalonians-d9f2bcea,49-luke-28ae5d9a}` | Capítulos completos `Jr 33`, `Sal 24 (25)`, `Sal 84 (85)`, `1 Ts 3–4` y `Lc 21` leídos directamente en Torres Amat (1883–1884) y Vulgata Clementina; colación en `scan-collation-f5fb50f1` y `scan-corrections-26102476` | Todos los versículos asignados existen íntegros en Torres Amat y Vulgata Clementina. `scan-collation-f5fb50f1` verifica contra escaneo del impreso de Barcelona 1883–1884 los pasajes `Sal 24, 1-4` y `Sal 84, 1-14` (sin discrepancias de palabras; cursivas editoriales aplanadas en la transcripción CC0); `Jr 33`, `Sal 24, 5-14`, `1 Ts 3, 12—4, 2` y `Lc 21` no tienen fila en `scan-collation-*` ni corrección en `scan-corrections-*`. Las glosas aclaratorias de Torres Amat (p. ej., «el Mesías» en `Jr 33, 15`, «ó esferas celestes» en `Lc 21, 26`, «fieles discípulos mios» en `Lc 21, 28`) se conservan fielmente al citar la transcripción sin atribuirlas jamás al texto bíblico original. |

---

## 2. Elementos del Leccionario del Año C, límites exactos y equivalencias de numeración

### 2.1 Primera lectura (`first-reading`)
- **Cita del OLM n. 3:** `Jr 33, 14-16`
- **Equivalencia en Vulgata Clementina y Torres Amat:** Numeración idéntica (`Jr 33, 14-16`).
- **Contexto literario y textual verificado:** Forma parte del «Libro de la Consolación» (`Jr 30–33`), pronunciado mientras Jeremías sigue preso en el patio de la cárcel de Sedecías durante el asedio babilónico (`Jr 33, 1-5`). Conviene registrar dos hechos textuales importantes: (1) en el texto hebreo masorético de `Jr 33, 16`, el pronombre sufijo es femenino («el nombre con que la llamarán» —a Jerusalén—), a diferencia del pasaje paralelo `Jr 23, 5-6` donde el mismo nombre («El Señor, nuestra justicia», *YHWH ṣidqēnû*) se pronuncia sobre el Rey davídico, diferencia que la Vulgata traduce uniformemente *eum* y que Cornelio a Lápide destaca desde el hebreo; (2) el bloque `Jr 33, 14-26` falta en el texto griego de la Septuaginta (LXX Jer 40 termina en el v. 13), razón por la cual los comentarios griegos sobre la LXX como el de Teodoreto de Ciro exponen el paralelo `Jr 23, 5-6`, y el comentario latino inconcluso de san Jerónimo se detiene al final del capítulo 32.
- **Formas larga o breve:** Ninguna (cf. OLM *Praenotanda* n. 80).

### 2.2 Salmo responsorial (`responsorial-psalm`)
- **Cita del OLM n. 3 (numeración hebrea/moderna):** `Sal 24 (25), 4-5ab. 8-9. 10. 14`
- **Cita impresa en el OLM n. 3 (numeración de la Vulgata, verificada a 200 dpi el 2026-10-01 en `propers.yaml`):** **`Ps 24, 4bc-5ab. 8-9. 10. 14`**
- **Equivalencia exacta de subversículos:** En la Vulgata y en Torres Amat, `Sal 24, 4a` (*Confundantur omnes iniqua agentes supervacue*) corresponde al hebreo `Sal 25, 3b`. Por eso las dos cláusulas restantes de la Vulgata —`Sal 24, 4bc` (*Vias tuas, Domine, demonstra mihi, et semitas tuas edoce me*)— equivalen al **versículo entero** `Sal 25, 4` en numeración hebrea. En el versículo 5, `5ab` cubre *Dirige me in veritate tua, et doce me, quia tu es Deus salvator meus* (omitiendo `5c`, *et te sustinui tota die*).
- **Estribillo y límite desconectado:** Porque `propers.yaml` no registra el versículo del estribillo y la página en línea de la USCCB (`https://bible.usccb.org/es/bible/lecturas/112827.cfm`) no está almacenada localmente en modo desconectado, no se infiere ni se reconstruye el texto ni la cita exacta del estribillo del *Leccionario* mexicano; el estudio se ciñe rigurosamente a los versículos verificados (`4bc-5ab. 8-9. 10. 14`, además de `1-3` en la Antífona de entrada).
- **Omisiones internas:** Se omiten la imprecación de `4a` (Vg.), `5c`, la súplica penitencial de los `vv. 6-7` y `11`, los `vv. 12-13` y el cierre del salmo (`vv. 15-22`).
- **Advertencia sobre el salterio mexicano y variantes permitidas (`branch-responsorial-psalm`):** Conforme a `liturgical-spanish-us-rights-v1.toml` `[the_leccionario]` (`psalm_caution`), las páginas en español de la USCCB publican los salmos responsoriales del *Leccionario* mexicano por razones de permisos y señalan que una parroquia estadounidense puede emplear otro texto aprobado. Bajo IGMR n. 61 pueden cantarse los salmos comunes de Adviento (`Sal 24 [25]` o `Sal 84 [85]`, catálogo estadounidense n. 174) o colecciones salmódicas aprobadas (excluyendo cantos no salmódicos).

### 2.3 Segunda lectura (`second-reading`)
- **Cita del OLM n. 3:** `1 Ts 3, 12 — 4, 2`
- **Equivalencia Vulgata / griego / Torres Amat:** Numeración idéntica (`1 Ts 3, 12 — 4, 2`).
- **Límites y omisiones:** Enlaza la plegaria apostólica que cierra la primera parte de la carta (`3, 12-13`, inmediatamente después del deseo de volver a verlos en `3, 11`) con el pórtico de la exhortación moral (`4, 1-2`), concluyendo justo antes de las normas concretas sobre la castidad (`4, 3-8`) y la enseñanza sobre los difuntos y la parusía (`4, 13-18`). Sin omisiones internas ni forma breve.

### 2.4 Aclamación antes del Evangelio (`gospel-acclamation`)
- **Íncipit latino identificador:** *Ostende nobis, Domine*
- **Cita del OLM n. 3:** `Sal 84 (85), 8` (*Ostende nobis, Domine, misericordiam tuam, et salutare tuum da nobis*; Torres Amat: «Muéstranos, Señor, tu misericordia, y danos tu salud»).
- **Nota rubrical (IGMR n. 62):** Fuera de Cuaresma la aclamación antes del Evangelio conserva el *Aleluya* con el versículo del Leccionario o del *Graduale*.

### 2.5 Evangelio (`gospel`)
- **Cita del OLM n. 3:** `Lc 21, 25-28. 34-36`
- **Equivalencia Vulgata / griego / Torres Amat:** Numeración idéntica (`Lc 21, 25-28. 34-36`).
- **Límites y omisión verificada (cf. OLM *Praenotanda* n. 77):** Toma la sección escatológica del discurso de Jesús en el Templo (`Lc 21, 5-36`), abriendo inmediatamente después del anuncio sobre el asedio y la caída de Jerusalén hasta que se cumplan «los tiempos de las naciones» (`21, 20-24`). **Omite los vv. `29-33`** —la parábola de la higuera y todos los árboles (`29-31`), la sentencia sobre «esta generación» (`32`) y «el cielo y la tierra pasarán, pero mis palabras no pasarán» (`33`)— y pasa directamente de «levanten la cabeza, porque se acerca su redención» (`v. 28`) a la advertencia sobre no entorpecer el corazón con el vicio, la embriaguez y las preocupaciones de esta vida (`vv. 34-36`). No existe forma breve.

---

## 3. Régimen de derechos y aviso de texto bíblico de estudio

- **Clase de integridad:** `rights-limited` (conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` y `guidance/liturgy/postconciliar-propers.md`).
- **Distinción permanente obligatoria:** Los textos en español del *Misal Romano, tercera edición* (© 2014 USCCB–CEM; © 2017 USCCB) y de los *Leccionarios* I–III de la Conferencia del Episcopado Mexicano (© 1987, 5.ª ed. 2004) están protegidos por derechos de autor y no se reproducen ni se parafrasean estrechamente. Todas las citas bíblicas en español impresas en `propers/retrieved.txt` y en los tres documentos de esta hoja provienen de la traducción de dominio público de **Félix Torres Amat** (Barcelona: Montaner y Simón, 1883–1884, a través de la transcripción Emendatio CC0 rastreada en `src/sources/`), acompañada del aviso permanente donde la Escritura aparece por primera vez y en el apéndice de alcance indicando que es un texto de estudio de dominio público y **no** el texto proclamado en la Misa, señalando al *Leccionario* como texto litúrgico español rector (enlazado en `https://bible.usccb.org/es/bible/lecturas/112827.cfm`).

---

## 4. Límites abiertos de verificación (nivel de hoja)

1. **Página diaria en línea de la USCCB (`112827.cfm`) y ejemplares impresos de los *Leccionarios* mexicanos (I–III):** No están disponibles localmente en modo desconectado ni han sido inspeccionados físicamente; las citas del Leccionario n. 3 descansan en el OLM (1981, verificado a 200 dpi en `propers.yaml` y `postconciliar-seasonal-collation-v1.toml`) y la ocurrencia del 28 de noviembre de 2027 en el calendario USCCB 2028. No se infiere redacción alguna ni variante de corte o estribillo del *Leccionario* mexicano.
2. **Colación de escaneo parcial en Torres Amat:** `scan-collation-f5fb50f1` coteja contra imágenes del impreso de 1883–1884 los pasajes `Sal 24, 1-4` y `Sal 84, 1-14`; `Jr 33, 14-16`, `Sal 24, 5-14`, `1 Ts 3, 12—4, 2` y `Lc 21, 25-36` permanecen sin fila de colación de escaneo en los artefactos actuales, si bien las glosas aclaratorias características de Torres Amat se distinguen del original latino/griego en el comentario.
3. **Estribillos y estrofas en español de los salmos comunes de Adviento (`Sal 24 [25]` y `Sal 84 [85]`):** Catalogados como variantes permitidas por IGMR n. 61; sus redacciones protegidas no obran en este repositorio.
4. **Cláusula de omisión del Aleluya sin canto (IGMR n. 63):** No extraída en `src/sources/`; permanece abierta.
5. **Límites del Misal:** Véase el propietario compartido (`shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`, §4).
