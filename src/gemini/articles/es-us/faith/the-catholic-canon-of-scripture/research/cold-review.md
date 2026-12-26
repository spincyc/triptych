# Revisión ciega — El canon católico de la Sagrada Escritura (es-US)

- **Fecha de revisión:** `2026-12-26`
- **Publicación auditada:** `src/gemini/articles/es-us/faith/the-catholic-canon-of-scripture/` (`publication.toml`, `web-edition.toml`, `generation-metadata.tex`, `format.tex`, `main.tex`, las 13 secciones `sections/01`–`99` y los 4 registros en `research/`)
- **Perfil y alcance independiente:** Auditoría ciega adversarial de fuentes primarias, exactitud bíblica, patrística, conciliar y litúrgica, cumplimiento de derechos/cero mediación inglesa y paridad de vínculos (`guidance/editorial.md`, `guidance/articles.md`), ejecutada sin leer `.scratch/`, `src/gpt/` ni `src/claude/`.
- **Resumen de colación directa en disco (`TRIPTYCH_LIBRARY_CACHE=0`, división estricta LF `\n`):**
  - **41 bloques `spanishwitness` (21 Félix Torres Amat + 20 traducciones propias directas: 17 en latín PD y 3 en griego politónico PD):** los 41 archivos primarios existen en disco bajo `src/sources/works/`, carecen de bytes `CR` y poseen estatus `public-domain` / `project-created` limpio.
  - **21 bloques de Félix Torres Amat (`scripture-study-text`):** 20 coinciden byte por byte con sus TSV en disco (`ta-sab-2-12-20` coincide textualmente pero suprime en silencio los 10 signos tipográficos `»` del impreso), pero **5 bloques** presentan desalineaciones de versículos y líneas entre el `.tex` y `research/renderings.toml` / `research/source-audit.md` —incluyendo `ta-jdt-13-23-15-10`, que cita `Jdt 15, 11` (`L0312`) sin declararlo mientras declara `Jdt 13, 24` (`L0276`) sin citarlo (**B1**).
  - **20 bloques de traducción propia (`own-rendering`, 17 `la` + 3 `grc`):** las 20 traducciones son fieles al latín y al griego en disco, cumplen estrictamente el trato de *ustedes* (cero formas de *vosotros*), carecen de cláusulas inventadas y evitan las erratas `humanp`, `inspíralos` y `fraudum`; sin embargo, **9 de los 11** bloques con rangos intra-línea en `renderings.toml` / `source-bindings.toml` / `source-audit.md` etiquetan índices de caracteres Unicode como `bytes` (**B4**).
- **Veredicto:** **No apto para publicación hasta remediar los 6 hallazgos bloqueantes (`B1`–`B6`).**

---

## Hallazgos bloqueantes

### B1 — Desalineación entre los bloques de Torres Amat impresos en `04` y `05` y los loci/líneas declarados en `renderings.toml`, `source-audit.md` y `source-bindings.toml` (incluye un versículo no declarado en `ta-jdt-13-23-15-10`)

Cinco de los veintiún bloques de Félix Torres Amat presentan discrepancias entre los versículos efectivamente impresos en los `.tex` y los versículos/líneas declarados en `research/renderings.toml` y `research/source-audit.md`. El caso más grave es `ta-jdt-13-23-15-10`, donde el texto citado incluye una línea no declarada (`L0312`) y omite una línea declarada (`L0276`):

| Clave | Archivo y línea | Texto impreso en `.tex` (líneas reales en TSV) | Declarado en `renderings.toml` y `source-audit.md` | Discrepancia exacta |
| --- | --- | --- | --- | --- |
| `ta-jdt-13-23-15-10` | `sections/04` L30 | `Jdt 13, 23` y `15, 10--11` (`L0275`, `L0311--L0312`) | `Jdt 13, 23-24 y 15, 10` (`L0275-L0276 y L0311`) | Omite `L0276` (`13, 24`) e imprime **`L0312` (`15, 11`) sin declararlo**; además `source-bindings.toml` (L66, L327) omite `Jdt.15.11`. |
| `ta-tob-12-8-15` | `sections/04` L14 | `Tob 12, 8--9. 12. 15` (`L0245--L0246`, `L0249`, `L0252`) | `Tob 12, 8-15` (`L0245-L0252`) | Declara rango continuo; faltan especificar los saltos (`L0247--L0248`, `L0250--L0251`). |
| `ta-eclo-24-12-32` | `sections/04` L64 | `Eclo 24, 12--13. 24--26. 32` (`L0716--L0717`, `L0728--L0730`, `L0736`) | `Eclo 24, 12-16 y 24, 23-32` (`L0716-L0720 y L0727-L0736`) | Declara 9 líneas (`L0718--L0720`, `L0727`, `L0731--L0735`) que no figuran en el bloque. |
| `ta-est-13-9-14-3-19` | `sections/04` L141 | `Est 13, 9; 14, 3. 19` (`L0205`, `L0217`, `L0233`) | `Est 13, 9-17 y 14, 3. 12-13. 19` (`L0205-L0213, L0217, L0226-L0227 y L0233`) | Declara 10 líneas (`L0206--L0213`, `L0226--L0227`) que no figuran en el bloque. |
| `ta-eclo-51-31-35` | `sections/05` L39 | `Eclo 51, 31. 34--35` (`L1584`, `L1587--L1588`) | `Eclo 51, 31-35` (`L1584-L1588`) | Declara rango continuo omitiendo el salto de `L1585--L1586` (y usa `[\dots]` en vez de `[\ldots]`). |

**Corrección requerida:** Actualizar `locus` en `research/renderings.toml` (L82, L90, L106, L146, L190), los cuadros correspondientes en `research/source-audit.md` (L33–L37) y los `loci` de Judit en `research/source-bindings.toml` (L66, L327: añadir `Jdt.15.11` o `Jdt.15.10-11`) para que correspondan exactamente a las líneas impresas. En `ta-sab-2-12-20` (`sections/04` L44; `renderings.toml` L95–L99), documentar expresamente la supresión tipográfica de los diez signos `»` de discurso directo continuo presentes en `25-sabiduria.tsv` (`L0029--L0037`).

---

### B2 — Citas literales en línea entre comillas `«...»` traducidas de testigos no vinculados bajo licencia `CC-BY-SA-4.0` (Swete) o mediadas por el inglés (Brenton) en `05` y `06`

El manuscrito declara en `research/scope.md` (L8, L39) y `research/source-audit.md` (L6, L182, L199) cero citas mediadas por el inglés, cero citas de testigos `CC-BY-SA` y —explícitamente sobre `Jdt 8, 14`— que «la divergencia de Judit griego `8, 14` se expone con precisión en prosa analítica sin bloque `spanishwitness`». Sin embargo, el escrutinio exhaustivo de todas las comillas `«...»` en las 13 secciones detectó **siete pasajes** en `05` y `06` que introducen traducciones españolas literales entre comillas `«...»` procedentes de la Septuaginta griega de Swete (`CC-BY-SA-4.0`, ausente de `source-bindings.toml` y `renderings.toml`) o calcadas de la traducción inglesa de Brenton (`ebible-eng-brenton`), sin proceder de Torres Amat ni de la Vulgata:

1. **`sections/06-procedencia-interbiblica-nuevo-testamento.tex`, L72 y tabla L122 (`Judit griego 8, 14`):** imprime entre comillas `«pues no hallarán la profundidad del corazón del hombre ni aprehenderán los pensamientos de su mente; ¿cómo, entonces, escudriñarán a Dios, que hizo todas estas cosas, y conocerán su mente y comprenderán su designio?»` (y en tabla L122: `«profundidad del corazón del hombre»`, `«escudriñar a Dios»`, `«conocer su mente»`). La formulación sigue cláusula por cláusula el texto inglés de Brenton (`19-judith.tsv` 8:14: *«For ye cannot find the depth of the heart of man, neither can ye perceive the things that he thinketh: then how can ye search out God, that hath made all these things, and know his mind, or comprehend his purpose?»*) y remite en nota a Swete (`CC-BY-SA-4.0`, no vinculado).
2. **`sections/06`, L74 (`Prov 22, 8a` LXX):** `«Dios bendice al hombre alegre y generoso»` (ausente de Torres Amat y la Vulgata; traducción sin registro de Swete `CC-BY-SA-4.0` / Brenton `26-proverbs.tsv` 22:8).
3. **`sections/06`, L75 (`Is 40, 13` LXX):** `«¿Quién conoció la mente del Señor, o quién fue su consejero?»` (Torres Amat `Is 40, 13` lee *«¿Quién ayudó al espíritu del Señor? ¿ó quién fué su consejero, ó le comunicó alguna idea?»*; traducción sin registro de Swete `CC-BY-SA-4.0` / Brenton `44-isaiah.tsv` 40:13).
4. **`sections/06`, L85 (`Eclo 5, 13` [gr. `5, 11`]):** `«sé pronto en tu escucha, y con paciencia profiere tu respuesta»` (Torres Amat lee *«Escucha con cachaza ó sosiego lo que te dicen; á fin de que lo entiendas, y puedas dar con prudencia una cabal respuesta.»*; traducción directa sin rotular ni vincular del griego de Swete `CC-BY-SA-4.0`).
5. **`sections/06`, L87 (`Eclo 29, 13` [gr. `29, 10`]):** `«pierde dinero por un hermano y un amigo, y no se oxide bajo una piedra hasta perderse»` (Torres Amat lee *«Pierde ó gasta el dinero por amor de tu hermano y de tu amigo, y no le escondas debajo de una losa para que se pierda, y con él tu alma.»*; coincide cláusula por cláusula con Brenton `31-sirach.tsv` 29:10: *«Lose thy money for thy brother and thy friend, and let it not rust under a stone to be lost»* y Swete `CC-BY-SA-4.0`).
6. **`sections/05-cristo-y-el-deuterocanon.tex`, L80 y L82 (Prólogo de Eclesiástico):** cita entre comillas `«los demás que los siguieron»`, `«los demás libros paternos»` y `«el resto de los libros»`, atribuyéndolas en nota a Swete (`CC-BY-SA-4.0`), lo cual además diverge de la traducción propia del latín registrada por el propio estudio en `sections/03` L20 y L23 (`vulgata-eclo-prologo`: `«otros que los siguieron»`, `«los demás libros que nos fueron transmitidos por nuestros padres»`, `«el resto de los demás libros»`).

**Corrección requerida:** Convertir los cinco pasajes de `06` (L72, L74, L75, L85, L87 y tabla L122) a **prosa indirecta analítica limpia** sin comillas `«...»`, conservando en cursiva únicamente los vocablos griegos concretos pertinentes al análisis léxico (con breve sentido en línea) y las citas literales verificadas de Torres Amat cuando correspondan; y armonizar `05` L80 y L82 con las fórmulas exactas de `vulgata-eclo-prologo` en `03` (o exponer las tres fórmulas en prosa indirecta).

---

### B3 — Cita falsa de Félix Torres Amat para `Mc 10, 19` en `source-audit.md` y `source-bindings.toml`

Mientras el cuerpo (`sections/05-cristo-y-el-deuterocanon.tex`, L9) cita correctamente `48-marcos.tsv` (`L0392`) —«No hacer mal á nadie»— y explica con rigor que el griego lee *mē aposterēsēs* y la Vulgata *ne fraudem feceris*, los dos archivos de auditoría contradicen el archivo real en disco:

- `research/source-audit.md`, L50 (tabla §2A): `Mc 10, 19 («no hagas fraude»)`
- `research/source-audit.md`, L184 (§5.4): `se controla el versículo mediante Torres Amat («no hagas fraude»)`
- `research/source-bindings.toml`, L198: `para Mc 10, 19 («no hagas fraude», evitando la errata latVUC «fraudum»)`

La colación directa en disco de `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/verse-text-48-marcos-2985cc80/48-marcos.tsv` (`L0392`) comprueba que Torres Amat no dice «no hagas fraude», sino literalmente: *«Ya sabes los mandamientos que conducen á la vida: No cometer adulterio: No matar: No hurtar: No decir falso testimonio: **No hacer mal á nadie**: Honrar padre y madre.»*

**Corrección requerida:** Corregir `research/source-audit.md` (L50, L184) y `research/source-bindings.toml` (L198) sustituyendo «no hagas fraude» por «No hacer mal á nadie» (`L0392`), con remisión a *mē aposterēsēs* (Robinson–Pierpont 2018) y *ne fraudem feceris* (Vulgata Clementina normalizada frente a la errata `fraudum` de `48-mark.tsv`).

---

### B4 — Desplazamientos `bytes X-Y` incorrectos en 9 de los 11 `own-rendering` con rangos intra-línea y recuentos de líneas LF inflados en `+1` en 26 artefactos

En `research/renderings.toml`, `research/source-bindings.toml` y `research/source-audit.md`, los rangos intra-línea declarados como `bytes` corresponden en realidad a **índices de caracteres Unicode (`str`)** en Python, no a desplazamientos en bytes UTF-8. Al rebanar el archivo binario por los `bytes` declarados, 9 de los 11 pasajes caen fuera de lugar o rompen caracteres multibyte UTF-8 (en los tres testigos griegos de san Juan Crisóstomo aterrizan en pasajes completamente ajenos):

| Clave (`own-rendering`) | Línea | Declarado como `bytes` (= índices `str`) | Rango real en **bytes UTF-8** | Efecto al leer como bytes |
| --- | --- | --- | --- | --- |
| `crisostomo-tito-hom3` | `L0003` | `498-1084` | `970-2116` | Cae en el preámbulo anterior (`Πολλὰ ἐνταῦθά...`) y se trunca al inicio de la cita. |
| `crisostomo-hebreos-hom7` | `L0008` | `15708-15857` | `30627-30914` | Cae en otro pasaje de la homilía con corrupción UTF-8 en ambos extremos. |
| `crisostomo-filipenses-hom3` | `L0004` | `2458-2717` | `4773-5269` | Cae en otro pasaje de la homilía (`ὁ πρὸς ἐμὲ ζῆλος...`). |
| `jeronimo-daniel-prologo` | `L0002` | `2701-4167` | `2736-4260` | Empieza 35 bytes antes y corta en `post adventum Chris`. |
| `benedicto-xv-spiritus-paraclitus-1920` | `L0029` | `4025-4559` | `4051-4591` | Desplazado 26–32 bytes por comillas tipográficas UTF-8 previas. |
| `agustin-ciudad-de-dios-18-44` | `L0001` | `1949-2540` | `1955-2546` | Empieza en `s.’ Propter...` y corta en `adque diuin`. |
| `jeronimo-quaestiones-hebraicae-praef` | `L0001` | `2603-3145` | `2607-3149` | Empieza en `ur. Sed et...` y corta en `conson`. |
| `leon-xiii-providentissimus-1893` | `L0015` | `2544-3480` | `2544-3484` | Corta 4 bytes antes por las comillas `« »` dentro del tramo. |
| `vaticano1-dei-filius-cap2-canon` | `L0039` | `1182-2082` | `1183-2083` | Desplazado 1 byte por un espacio duro UTF-8 (`\u00a0`) anterior. |

*(Solo `tomas-st-ii-ii-5-3-iglesia` [`279-1098`] y `agustin-ciudad-de-dios-18-36` [`410-1135`] son ASCII puros y coinciden en bytes y caracteres.)*

Además, en `research/source-audit.md` (§3A–§3C) y `research/source-bindings.toml` (§5–§7), **26 de los 27 artefactos no bíblicos** con LF final reportan el recuento `len(raw.split('\n'))`, inflado en `+1` respecto al número real de líneas (p. ej., `chapter-18-44-b80efec4` tiene 1 línea real y se reportan `2`; `dei-filius` tiene 121 líneas reales y se reportan `122`; `sth3001` tiene 702 y se reportan `703`; `maccabees-sections` tiene 7 y se reportan `8`; `pl38` tiene 104,444 y se reportan `104,445`).

**Corrección requerida:** Corregir los 9 rangos a sus desplazamientos reales en bytes UTF-8 (o rotularlos explícitamente como `chars` en los tres archivos de `research/`) y normalizar los recuentos de líneas LF reales en `source-audit.md` y `source-bindings.toml`.

---

### B5 — Inexactitud doctrinal y entrecomillado indebido en la paráfrasis de *Dei Verbum* 21 (`sections/09` L53 y L70)

En `sections/09-definiciones-conciliares-y-autoridad-magisterial.tex`:
- **L53:** `el Concilio recuerda que la Iglesia ha venerado siempre las Sagradas Escrituras al igual que el mismo Cuerpo eucarístico del Señor, nutriendo sin cesar a sus hijos de las «dos mesas»: la mesa de la Palabra de Dios y la mesa del Cuerpo de Cristo.`
- **L70 (tabla):** `y evoca las «dos mesas» de la Palabra y la Eucaristía.`

Esto incurre en un defecto doble:
1. **Inexactitud textual y teológica:** *Dei Verbum* n. 21 subraya deliberadamente la unidad de la Palabra y la Eucaristía hablando de **una sola mesa** (*ex una mensa tam verbi Dei quam Corporis Christi*), no de «dos mesas». Atribuirle entre comillas la fórmula «dos mesas» invierte la expresión conciliar.
2. **Entrecomillado de fuente restringida:** `scope.md`, `source-audit.md` y `sections/95` (L28) establecen que *Dei Verbum* se expone estrictamente en paráfrasis doctrinal independiente, sin cita literal entre comillas `«...»`.

**Corrección requerida:** Eliminar las comillas en `09` L53 y L70 y reformular la paráfrasis con fidelidad a *Dei Verbum* n. 21: la Iglesia alimenta incesantemente a sus hijos en la única mesa de la Palabra de Dios y del Cuerpo de Cristo (armonizando asimismo `10` L48 si se desea coherencia de imagen).

---

### B6 — Contradicción sobre Swete (`CC-BY-SA-4.0`), libros de Torres Amat citados sin vínculo, loci fantasma y falsa remisión a `Referencias`

Existen cuatro rupturas verificables de paridad entre el texto, `95`, `99`, `scope.md`, `source-audit.md` y `source-bindings.toml`:

1. **Contradicción directa sobre Swete (`CC-BY-SA-4.0`):** `research/scope.md` (L8, L39) afirma «cero artefactos bajo licencia `CC BY-SA`» y `source-bindings.toml` omite por completo a Swete; en contraste, `sections/95-alcance-metodo-y-precisiones.tex` (L25, L35) afirma que cada pasaje se cotejó con la Septuaginta de Swete y que «las ediciones griegas consultadas bajo licencias abiertas mantienen sus atribuciones correspondientes», `sections/99-referencias.tex` (L8) atribuye expresamente la edición digital griega de Swete bajo `CC BY-SA 4.0`, y más de veinte notas en `01`, `03`, `04`, `05`, `06`, `07`, `08`, `10` y `90` citan Swete (sin que exista siquiera un vínculo catalográfico a las ediciones impresas en dominio público de Cambridge 1896–1905 ya presentes en `src/sources/works/swete/old-testament-in-greek/editions/`).
2. **Tres libros de Torres Amat citados literalmente en línea pero ausentes de `source-bindings.toml`:**
   - `1 Timoteo` (`1 Tim 3, 15` citado literalmente en `01` L10 y `02` L23);
   - `2 Tesalonicenses` (`2 Tes 2, 14` citado literalmente en `02` L23);
   - `Jueces` (`Jue 5, 24` citado literalmente en `05` L66).
   *(Además, en libros ya vinculados faltan en `loci` pasajes citados textualmente en el cuerpo, como `Tob 1, 20`, `Tob 8, 9`, `Jdt 1, 5`, `Jdt 15, 11`, `Sab 11, 18. 24`, `Eclo 3, 33`, `Eclo 50, 29`, `Sal 38, 7`, `Prov 10, 25`, `Lc 24, 46`, `Rom 4, 17`, `Heb 11, 3`, `2 Tim 4, 19`, `1 Cor 3, 19` / `Job 5, 13` y `Heb 12, 26` / `Ag 2, 6`.)*
3. **Loci fantasma en `source-bindings.toml` y entradas huérfanas en `99-referencias.tex`:**
   - `source-bindings.toml` L904–L905 vincula `work.cyprian.de-mortalitate` con `loci = ["9", "10"]`, mientras el cuerpo (`07` L27) cita **`De mortalitate~23`** (y nunca `9` ni `10`).
   - `source-bindings.toml` declara loci nunca citados en el cuerpo: `ST II-II.1.9.reply-1` y `II-II.1.10.corpus` (L788), `Hom. XXVII` de san Juan Crisóstomo sobre Hebreos (L764, L768), `Jdt.8.24-25` (L66, L327), `Sal.98.3` (L154, L415), `Tob.1.3` (L58, L319), `Sab.8.1` (L82, L343) y `Dn.2.47` (L106, L367).
   - `sections/99-referencias.tex` L61 lista `ST I, q. 68, a. 2` y L58 lista comentarios de Cornelio a Lápide sobre `Hechos de los Apóstoles y Tito`, ninguno de los cuales se cita en `01`–`10`.
4. **Falsa remisión a `Referencias` en `08` L33 y obras citadas en notas ausentes de `99-referencias.tex`:**
   - `sections/08` L33 (nota 10) remite expresamente a *«los libros litúrgicos romanos históricos enumerados en las Referencias: ... y las versiones inglesas del Misal y del Breviario de Cummiskey (1843), Bute (1879 y 1908) y Lasance (1945)»*, pero **ninguno de los tres figura en `99-referencias.tex`** (pese a 15 notas a Lasance, 4 a Cummiskey y 3 a Bute en `08`).
   - Tampoco figuran en `99-referencias.tex` otras obras citadas en notas del cuerpo: *New American Bible, Revised Edition* (`04` L34, L50, L84), *Dogmatic Canons and Decrees* (Devin-Adair, 1912; `09` L31, L33), *The Dublin Review* (1881; `09` L33), Archibald Robertson (1892; `03` L65), Liturgia Vesperal de la Arquidiócesis Ortodoxa Griega (`08` L71), Teodoreto de Ciro (`06` L33), san Metodio de Olimpo (`07` L37), Concilio de Laodicea (`07` L49) y *Commentarii in Isaiam* de san Jerónimo (`07` L89).

**Corrección requerida:** Resolver la política de Swete de forma unívoca en `scope.md`, `source-audit.md`, `source-bindings.toml`, `95` y `99` (vincular a nivel catalográfico las ediciones impresas PD de Cambridge 1896–1905 si solo se consultan como referencia bibliográfica sin depender del derivado `CC-BY-SA-4.0`, o documentar coherentemente la consulta sin contradicción en `scope.md`); añadir los 3 libros bíblicos faltantes y los loci realmente citados en `source-bindings.toml`; corregir `work.cyprian.de-mortalitate` a `loci = ["23"]` y podar los loci fantasma en `source-bindings.toml` y `99-referencias.tex`; y sincronizar por completo las notas al final con `99-referencias.tex` (eliminando la afirmación falsa de `08` L33).

---

## Hallazgos recomendables

### A1 — Forma imperativa de *vosotros* en una glosa española propia (`sections/04` L153)
En `sections/04-los-siete-libros-y-escrituras-mas-extensas.tex`, L153, el texto traduce en prosa propia el incipit latino `\latin{Benedicite}` como `«Bendecid al Señor»`, mezclando el imperativo peninsular *vosotros* con el trato consistente de *ustedes* usado en el resto de la obra (`01` L13: `«Bendigan al Señor»`; `08` L38: `«Bendigan al Señor todas las obras del Señor»`). **Sugerencia:** cambiar a `«Bendigan al Señor»`.

### A2 — `\endnote{...}` incrustados dentro de los diez bloques `spanishwitness` de `08`, `09` y `10`
En `02`–`07`, las 31 citas en bloque dejan el cuerpo de `spanishwitness` limpio de notas al final; en cambio, los 10 bloques de `08`, `09` y `10` (`ambrosio-de-officiis-macabeos`, `agustin-sermon-300-macabeos`, `hadriano-prefacio-macabeos`, `misal-1922-sabado-santo-baruc`, `tomas-st-iii-40-1-baruc`, `cartago-397-canon-47`, `florencia-cantate-domino-1442`, `leon-xiii-providentissimus-1893`, `benedicto-xv-spiritus-paraclitus-1920`, `vaticano1-dei-filius-can-3-3`) incrustan `\endnote{...}` dentro del entorno `spanishwitness`. **Sugerencia:** trasladar las 10 llamadas de nota inmediatamente fuera de `\end{spanishwitness}` o a la oración introductoria para uniformar el formato y mantener intacto el texto del testigo.

### A3 — Variantes de nombres propios, ortografía y título hagiográfico en registros de investigación
- **`Geniza de El Cairo` vs. `guenizá de El Cairo`:** `01` L36, `03` L17, `04` L58/L60 y `99` L82 usan `Geniza de El Cairo`, mientras `10` L32 usa `la guenizá de El Cairo`. Unificar en `Geniza de El Cairo`.
- **`Jesús, hijo de Sirac` vs. `Jesús ben Sira` / `Ben Sirac` / `Ben Sira`:** `04` L54 y `07` L19/L79/L93 usan `Jesús, hijo de Sirac` (`04` L56 `Ben Sirac`), mientras `01` L36 y `03` L17 usan `Jesús ben Sira` y `03`/`05`/`06` usan `Ben Sira`. Unificar en `Jesús, hijo de Sirac` en las menciones plenas y una sola forma abreviada coherente.
- **`Ptolomeo` vs. `Tolomeo`:** 18 apariciones de `Ptolomeo` en `03`, `04` y `90` frente a 3 de `Tolomeo` en `07` L98 (`agustin-ciudad-de-dios-18-36`). Unificar en `Ptolomeo`.
- **`Aquila` vs. `Áquila`:** `Aquila` en `03` L80 y L82 frente a `Áquila` en `07` L15. Unificar.
- **`san Exsuperio` vs. `san Exuperio`:** `san Exsuperio` en `09` L17 y L60 frente a `san Exuperio` en `99` L69. Unificar.
- **`san Melitón de Sardes` en registros de investigación:** perfecto en todas las secciones `.tex`, pero aparece sin el título `san` en `research/scope.md` (L22), `research/source-audit.md` (L172) y `research/source-bindings.toml` (L894). Añadir `san` en esos tres registros.

### A4 — Detalles menores de fidelidad tipográfica en citas en línea de Torres Amat y uso de `[\dots]`
- Unificar `[\dots]` en `[\ldots]` en `05` L39 (`ta-eclo-51-31-35`), `05` L66 y `06` L54, L83.
- En `06` L76 (`Eclo 35, 15--16`), cerrar la cita sin punto interior (`«...en perjuicio del pobre»`) porque el versículo continúa en Torres Amat (`; y escucha las plegarias del injuriado.`).
- En `06` L124 (tabla), conservar la grafía literal de Torres Amat (`«sacrifican á los demonios, y no á Dios»`, como en `06` L73) o retirar las comillas si se moderniza.
- En `06` L93, evitar entrecomillar `«la caridad cubre muchedumbre de pecados»` como si fuera literal de Torres Amat (que lee `cubre ó disimula` en `1 Pe 4, 8` y `cubre todas las faltas` en `Prov 10, 12`); y en `05` L68 nota 11, ajustar `«bendita tú entre las mujeres»` a Torres Amat `Lc 1, 28` (`«bendita tú eres entre todas las mujeres»`) o exponer la variante sin comillas.

### A5 — Dependencia de ediciones inglesas en notas de `04`, `08` y `09` existiendo testigos latinos originales
En `08` (notas de L33–L42) y `09` (notas de L31–L33) abundan remisiones a ediciones inglesas (Lasance 1945, Cummiskey 1843, Bute 1879/1908, Devin-Adair 1912, *Dublin Review* 1881) y en `04` a las introducciones de la *NABRE*, cuando la publicación ya inspeccionó los testigos latinos en dominio público (*Missale Romanum* 1570/1862/1889/1922, *Breviarium Romanum* 1888, *Bullarium Romanum*, *Dei Filius*, *Providentissimus Deus*). Conforme a `guidance/editorial.md`, conviene priorizar los testigos latinos originales para el lector hispanohablante y restringir las remisiones inglesas a datos que dependan únicamente de ellas (como el ciclo otoñal de la *Pars Aestiva* de Bute o las rúbricas posteriores a 1915).

### A6 — Precisiones menores en `cartago-397-canon-47`, `agustin-sermon-300-macabeos` y estado de revisión
- En `cartago-397-canon-47` (`09` L11; Mansi t. 3, `L085342--L085375`), explicitar en nota o en `renderings.toml` que las cuatro inserciones entre corchetes suplen líneas perdidas por el OCR de 1759 y que la cláusula `De confirmando isto canone transmarina ecclesia consulatur` figura en Mansi (`L085370--L085371`) encabezada por la nota textual *Quidam vetustus codex sic habet:*, omitida mediante `[\ldots]`.
- En `agustin-sermon-300-macabeos` (`08` L17–L20; `renderings.toml` L311), ajustar el inicio al texto agustiniano real (`L096659`, excluyendo el título editorial maurino `CAPUT PRIMUM...` de `L096658`) y alinear las columnas de PL 38 entre `08` (`cols. 1376--1379`) y `renderings.toml` (`cols. 1376-1380`) como `cols. 1376--1377 y 1379--1380`.
- Tras remediar `B1`–`B6`, consignar el cierre de la revisión ciega en `research/scope.md` en armonía con `web-edition.toml` (`reviewed = "2026-12-26"`) y la declaración de `95-alcance-metodo-y-precisiones.tex` (sin revisión clerical ni académica externa por pares).

---

## Verificaciones aprobadas

- **Fidelidad traductora de las 20 citas `own-rendering` (17 latinas + 3 griegas de san Juan Crisóstomo):** Todas traducen con rigor, fidelidad doctrinal y naturalidad en `es-US` (*ustedes* estricto, cero formas de *vosotros*) los textos primarios inspeccionados en disco; cero cláusulas inventadas, cero erratas de OCR heredadas (`humanp`, `inspíralos` y `621-622` limpiamente evitados).
- **Contraste cuantitativo de Ester (`01` L57; `04` L124–L126; `source-audit.md` §5.1):** Comprobado directamente en `19-esther.tsv` y `19-ester.tsv`: exactamente **0** menciones divinas en `Est 1, 1--10, 3` en la Vulgata (con la glosa del traductor «á Dios» en Torres Amat `Est 9, 31` `L0164` cabalmente documentada) frente a **41** menciones divinas explícitas en **31** versículos en `Est 10, 4--16, 24` tanto en la Vulgata como en Torres Amat (43 ocurrencias brutas en 32 versículos menos los dos vocativos humanos `domine`/`señor` dirigidos al rey Asuero en `15, 16--17`).
- **Control bíblico de loci críticos:**
  - `Mc 10, 19` en el cuerpo (`05` L9): cita exactamente `48-marcos.tsv` `L0392` («No hacer mal á nadie») y distingue con precisión *mē aposterēsēs* (Robinson–Pierpont 2018 `MAR.csv`) y *ne fraudem feceris*, sin reproducir jamás `fraudum` en ningún `.tex`.
  - `Sal 39 (40), 7` (`06` L7): distingue correctamente el griego *sōma de katērtisō moi* (`Heb 10, 5`) del Salterio galicano (*aures autem perfecisti mihi*) y Torres Amat («pero me has dado oidos perfectos»).
  - `Eclo 34, 27` (`06` L87 y L126): numeración cuádruple exacta (`Vulgata/Swete 34, 27; Rahlfs 34, 22; Brenton 31, 22`).
  - `2 Mac 12, 43` (`04` L120; `10` L15): distingue con exactitud «doce mil dracmas» (Vulgata/Torres Amat) frente a «dos mil» (griego) y la división de `12, 46`.
  - `Eclo Prólogo` (`03` L19): traducido directamente del latín PD de la Vulgata Clementina (`26-ecclesiasticus.tsv`, `L0002`), dejando constancia de su omisión en Torres Amat.
- **Separación conciliar Trento (1546) vs. Vaticano I (1870) (`02` L51; `09` L33, L37):** Separa con precisión la cláusula tridentina (*integros cum omnibus suis partibus*, tal como se acostumbran leer en la Iglesia católica y se contienen en la antigua Vulgata) de la reformulación de *Dei Filius* cap. II (*integri cum omnibus suis partibus, prout in eiusdem Concilii Decreto recensentur, et in veteri vulgata latina editione habentur*).
- **Exactitud litúrgica (`08`):** Cero recuentos no verificados (`235`/`116`/`443`/`444`/`300 de 350`); `1 Macabeos` adscrito rigurosamente a los Maitines de octubre del Breviario histórico y nunca a la Misa tridentina; rúbricas anteriores a *Divino afflatu* (1911) y al Misal histórico narradas consistentemente en tiempo pasado; todos los testigos latinos litúrgicos (`Hadrianum`, `Gelasianum`, `Breviarium 1888`, `Missale 1570/1862/1889/1922`, `Martyrologium 1902`) verificados en sus líneas declaradas en disco.
- **Cómputos de citas del Nuevo Testamento (`05` L5) e inventario de 73 libros (`90`):** Exactos los 13 libros protocanónicos con cita formularia explícita en labios de Cristo / 26 no citados, los 10 libros sin cita formularia en todo el Nuevo Testamento más los 5 sin cita formularia autónoma exclusiva, y la preservación expresa de `Job` (`1 Cor 3, 19` $\to$ `Job 5, 13`) y `Ageo` (`Heb 12, 26` $\to$ `Ag 2, 6`); suma verificada en `90` de **46 + 27 = 73 libros** y **1,074 + 260 = 1,334 capítulos** (con `3 y 4 Esdras` siempre desambiguados frente a 1–2 Esdras protestantes y `Sarbeth Sabanaiel` / `Sarbeth Sarbanaiel` precisado).
- **Voz católica, estilo y composición (`guidance/editorial.md`):** Voz auténtica desde dentro de la fe católica, cero jerga de IA en español, cero rótulos polémicos (`Novus Ordo`/`Traditional Latin Mass`), cero fugas de vocabulario interno de auditoría en las secciones `.tex`, cero menciones de *san* Clemente de Alejandría, todos los `\item` de `99-referencias.tex` en columna 0, cero `\noindent{...}` ni `\addlinespace` finales en tablas, y `generation-metadata.tex` conforme.

---

## Registro de disposición

- **Fecha de disposición:** `2026-12-26`
- **Alcance:** Cierre íntegro de los **6 hallazgos bloqueantes** (`B1`–`B6`) y **6 hallazgos recomendables** (`A1`–`A6`) de la revisión ciega de fuentes primarias y exactitud (líneas 1–166 de este documento), junto con los **11 hallazgos bloqueantes** (`E-B1`–`E-B11`) y **7 hallazgos recomendables** (`E-A1`–`E-A7`) de la segunda revisión ciega independiente de edición, `es-US` y composición.
- **Estado final de registros:** **121** vínculos verificados en `research/source-bindings.toml` (**41** Torres Amat [4 índices/controles + 37 libros], **39** Vulgata Clementina [2 índices/controles + 37 libros], **8** Robinson–Pierpont 2018, **27** testimonios patrísticos/conciliares/papales/escolásticos/litúrgicos en dominio público y **6** referencias catalográficas), **41** bloques `spanishwitness` (`21` Torres Amat + `20` `own-rendering`: `17` latín + `3` griego politónico) y **61/61** `references-used` aprobados. La compilación PDF, la edición web y la verificación visual consolidadas quedan diferidas a la pasada final de cierre del repositorio.

### 1. Revisión ciega de fuentes primarias y exactitud (`B1`–`B6`, `A1`–`A6`)

| ID | Severidad | Estado | Archivos modificados | Disposición aplicada |
| --- | --- | --- | --- | --- |
| `B1` | Bloqueante | Resuelto | `sections/04`, `sections/05`, `research/renderings.toml`, `research/source-bindings.toml`, `research/source-audit.md`, `research/scope.md` | Se alineó `ta-jdt-13-23-15-10` a `Jdt 13, 23 y 15, 10-11` (`L0275 y L0311-L0312`, retirando `Jdt 13, 24` / `L0276`); se precisaron los cuatro rangos selectivos de Torres Amat (`ta-tob-12-8-15`: `L0245-L0246, L0249, L0252`; `ta-eclo-24-12-32`: `L0716-L0717, L0728-L0730, L0736`; `ta-est-13-9-14-3-19`: `L0205, L0217, L0233`; `ta-eclo-51-31-35`: TA `L1584, L1587-L1588`, VC `L1586, L1589-L1590`); y se documentó en `ta-sab-2-12-20` la omisión de los 10 signos tipográficos decimonónicos `»` de `25-sabiduria.tsv` vv. 12–20 (`L0029-L0037`) preservando literalmente palabra, grafía y puntuación. |
| `B2` | Bloqueante | Resuelto | `sections/05`, `sections/06` | Los cinco pasajes en línea de `06` procedentes de Swete/Brenton (`Jdt 8, 14` y tabla, `Prov 22, 8a`, `Is 40, 13`, `Eclo 5, 13` y `Eclo 29, 13`) pasaron a prosa analítica indirecta sin comillas `«...»`, conservando en cursiva solo los términos griegos pertinentes; las tres menciones del Prólogo de Eclesiástico en `05` se armonizaron con `vulgata-eclo-prologo` (`03`). |
| `B3` | Bloqueante | Resuelto | `research/source-audit.md`, `research/source-bindings.toml` | Se sustituyó la lectura errónea de Torres Amat para `Mc 10, 19` por el texto literal de `48-marcos.tsv` (`L0392`: `«No hacer mal á nadie»`), con remisión al griego *me apostereses* (Robinson–Pierpont 2018) y al latín clementino *ne fraudem feceris* (evitando la errata `fraudum` de `latVUC`). |
| `B4` | Bloqueante | Resuelto | `research/renderings.toml`, `research/source-bindings.toml`, `research/source-audit.md` | Se sustituyeron todos los rótulos `bytes X-Y` por índices exactos de caracteres Unicode de Python (`chars X-Y`) en los 11 bloques `own-rendering` con rangos intra-línea más *Providentissimus Deus* `L0021` (`chars 10192-11326`) y *Spiritus Paraclitus* `L0027` (`chars 489-997`); se corrigieron los 26 recuentos no bíblicos inflados a líneas puras LF exactas (`wc -l`), manteniendo `20,619` en `Hadrianum` (sin LF final). |
| `B5` | Bloqueante | Resuelto | `sections/09`, `sections/10` | Se eliminaron las comillas indebidas sobre *Dei Verbum* n. 21 en `09` (cuerpo y tabla) y se corrigió la paráfrasis doctrinal para reflejar con fidelidad la imagen conciliar de la **única mesa** de la Palabra de Dios y del Cuerpo de Cristo, armonizándola con `10`. |
| `B6` | Bloqueante | Resuelto | `sections/01`–`10`, `sections/90`, `sections/95`, `sections/99`, `research/scope.md`, `research/source-bindings.toml`, `research/source-audit.md` | Se armonizó de modo unívoco la política sobre Swete (cero artefactos `CC-BY-SA` vinculados ni reproducidos literalmente; edición de Cambridge 1887–1905 citada solo para numeración griega y referencia léxica); se añadieron los 5 pares bíblicos faltantes de Torres Amat y Vulgata Clementina (`07-jueces`/`07-judges`, `20-job`/`20-job`, `42-ageo`/`42-aggeus`, `60-2-tesalonicenses`/`60-2-thessalonians`, `61-1-timoteo`/`61-1-timothy`, elevando el total a **121** vínculos); se corrigió `work.cyprian.de-mortalitate` al capítulo `23`; se podaron los 7 loci fantasma (`ST II-II.1.9-10`, Crisóstomo `Hom. XXVII`, `Jdt 8, 24-25`, `Sal 98, 3`, `Tob 1, 3`, `Sab 8, 1`, `Dn 2, 47`); y se corrigió la falsa remisión de `08` sincronizando por completo notas y `99-referencias.tex`. |
| `A1` | Recomendable | Resuelto | `sections/04` | Se reemplazó la glosa imperativa `«Bendecid al Señor»` por `«Bendigan al Señor»`, unificando el trato de *ustedes* en toda la obra (véase `E-B1`). |
| `A2` | Recomendable | Resuelto | `sections/08`, `sections/09`, `sections/10` | Se trasladaron fuera de `\end{spanishwitness}` las 10 llamadas `\endnote{}` de `08`, `09` y `10` para uniformar los 41 bloques (véase `E-A1`). |
| `A3` | Recomendable | Resuelto | `sections/01`–`10`, `sections/90`, `sections/99`, `research/scope.md`, `research/source-audit.md`, `research/source-bindings.toml` | Se unificaron `Geniza de El Cairo`, `Jesús, hijo de Sirac`, `Ptolomeo`, `Aquila`, `san Exsuperio`, `Cornelio a Lápide` y el título hagiográfico `san Melitón` en cuerpo y registros de investigación (véase `E-B9`). |
| `A4` | Recomendable | Resuelto | `sections/05`, `sections/06` | Se unificaron los 16 `\dots` en `\ldots`, se corrigieron las 5 secuencias `.»` en `».` y se ajustó la fidelidad tipográfica de las citas en línea de Torres Amat (`Eclo 35, 15-16`, `Bar 4, 7`, `1 Pe 4, 8` / `Prov 10, 12`, `Lc 1, 28`; véanse `E-B4` y `E-B5`). |
| `A5` | Recomendable | Resuelto | `sections/04`, `sections/08`, `sections/09`, `sections/95`, `sections/99` | Se priorizaron los testigos latinos en dominio público y se depuraron de `08` y `95` las traducciones litúrgicas inglesas secundarias donde gobiernan los libros latinos originales (véase `E-B6`). |
| `A6` | Recomendable | Resuelto | `sections/08`, `sections/09`, `research/renderings.toml`, `research/source-bindings.toml`, `research/source-audit.md`, `research/scope.md` | Se documentaron las cuatro restauraciones entre corchetes del OCR de Mansi 1759 y la omisión mediante `[\ldots]` de la rúbrica *Quidam vetustus codex sic habet:* (`L085370`) en `cartago-397-canon-47`; se ajustó el inicio de `agustin-sermon-300-macabeos` a `L096659` (excluyendo el título maurino `L096658`) con PL 38 cols. `1376-1377, 1379-1380`; y se actualizó el estado de revisión y cierre en `research/scope.md` (`2026-12-26`). |

### 2. Revisión ciega independiente de edición, `es-US` y composición (`E-B1`–`E-B11`, `E-A1`–`E-A7`)

| ID | Severidad | Estado | Archivos modificados | Disposición aplicada |
| --- | --- | --- | --- | --- |
| `E-B1` | Bloqueante | Resuelto | `sections/04` | Se corrigió `«Bendecid al Señor»` a `«Bendigan al Señor»`, eliminando el único desliz hacia la segunda persona plural peninsular y garantizando el trato homogéneo de *ustedes* (`es-US`). |
| `E-B2` | Bloqueante | Resuelto | `sections/08`, `sections/99` | Se sustituyó `\latin{Cappella Greca}` por `\textit{Cappella Greca}` en `08` y se restituyeron en redonda las siglas editoriales `PG`, `PL`, `CSEL` y `GCS` en `08` y `99`. |
| `E-B3` | Bloqueante | Resuelto | `sections/08`, `sections/09`, `sections/10` | Se extrajeron fuera de `\work{}` los tres numerales de libro/sección incrustados dentro de títulos de obra. |
| `E-B4` | Bloqueante | Resuelto | `sections/05`, `sections/06` | Se sustituyeron las 16 ocurrencias de `\dots` por `\ldots` en consonancia con el resto del manuscrito. |
| `E-B5` | Bloqueante | Resuelto | `sections/05`, `sections/06` | Se corrigieron las 5 puntuaciones anglosajonas `.»` a la norma hispana `».`. |
| `E-B6` | Bloqueante | Resuelto | `sections/08`, `sections/95`, `sections/99` | Se suprimieron los 26 sellos internos de auditoría `(expuesto/a/os/as en prosa analítica)` en `99`; se limpiaron `95` y `08` de fraseología interna de control/flujo y de traducciones litúrgicas secundarias en inglés. |
| `E-B7` | Bloqueante | Resuelto | `sections/01`, `sections/03`, `sections/04` | Se normalizó `[LXX 33, 20--23]` a `[gr.~33, 20--23]` en `04` y se añadieron glosas de primera aparición para `unciales`, `Geniza de El Cairo` y `protocanónicos` en `01`, `03` y `04`. |
| `E-B8` | Bloqueante | Resuelto | `sections/05`, `sections/06`, `sections/07` | Se eliminaron todos los macrones `\={e}` y `\={o}` (~140 ocurrencias en `05` y `06`) unificando las transliteraciones griegas a ASCII llano, y se normalizó `St\"ahlin` a `Stählin` en `07`. |
| `E-B9` | Bloqueante | Resuelto | `sections/01`–`10`, `sections/90`, `sections/95`, `sections/99`, `research/scope.md`, `research/source-audit.md`, `research/source-bindings.toml` | Se unificaron las nueve colisiones de nombres propios y títulos: `Geniza de El Cairo`, `Jesús, hijo de Sirac`, `Ptolomeo`, `Douay-Rheims`, `Tobías`, `Abraham`, `Aquila`, `Janucá`, minúsculas en `Bel y el dragón` y `cántico de los tres jóvenes`, `san Exsuperio`, `san Melitón` y `Cornelio a Lápide`. |
| `E-B10` | Bloqueante | Resuelto | `sections/04`–`10`, `sections/99` | Se uniformó la doble numeración deuterocanónica en formato `[gr.~...]` en `04`–`10` y `99`, y se corrigió la referencia invertida en `10` (L13) a `2~Mac~12, 43--46 [gr.~12, 43--45]`. |
| `E-B11` | Bloqueante | Resuelto | `sections/01`–`10`, `sections/99` | Se completó la paridad íntegra entre las notas al final y `99-referencias.tex`: se suprimieron las 3 entradas huérfanas y se incorporaron todas las obras citadas en notas, logrando `61/61` en `references-used` (PASS). |
| `E-A1` | Recomendable | Resuelto | `sections/08`, `sections/09`, `sections/10` | Se movieron las 10 llamadas `\endnote{}` fuera de los bloques `spanishwitness` (convergente con `A2`). |
| `E-A2` | Recomendable | Resuelto | `sections/01`–`10`, `sections/90`, `sections/95`, `sections/99` | Se aplicaron correcciones de microestilo, puntuación y mayúsculas/minúsculas conforme a la normativa de la RAE. |
| `E-A3` | Recomendable | Resuelto | `sections/01`–`10` | Se dividieron oraciones excesivamente largas para mejorar la claridad y el ritmo de lectura en voz alta. |
| `E-A4` | Recomendable | Resuelto | `sections/02`, `sections/04`, `sections/09`, `sections/10` | Se redujeron repeticiones entre pares de secciones (`02`/`09` y `04`/`10`) preservando la progresión pedagógica. |
| `E-A5` | Recomendable | Resuelto | `sections/03`, `sections/07`, `sections/08`, `sections/09` | Se añadieron glosas concisas en primera aparición para `Peshitta`, códice Piteano, `Pars Hiemalis`, `Ordo Missae` y `Argumentum`. |
| `E-A6` | Recomendable | Resuelto | `sections/01`–`10`, `sections/99` | Se armonizaron las atribuciones de artículos de *The Catholic Encyclopedia* entre notas al final y referencias. |
| `E-A7` | Recomendable | Resuelto | `sections/01`–`10` | Se afinó la precisión y concisión de la prosa analítica en los pasajes de mayor densidad textual e histórica. |
