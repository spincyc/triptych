# Composición verificada del Leccionario — I Domingo de Adviento, Año A (`PC-S01-A`)

- **Ruta de la hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-a`
- **Identificador de fórmula:** `PC-S01-A` (*Ordo lectionum Missae* [OLM] n. 1; enlace de la USCCB para la fecha: `https://bible.usccb.org/es/bible/lecturas/113025.cfm`, no almacenado localmente sin conexión)
- **Fecha de ocurrencia:** `2025-11-30` (domingo 30 de noviembre de 2025 — Año A, Ciclo ferial II, Año litúrgico 2026; fiesta de san Andrés, apóstol omitida por precedencia dominical de Adviento, NUALC nn. 59–60 e IGMR n. 355)
- **Propietario canónico compartido del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`
  - Toda colación del Misal, localizadores de edición, resúmenes SHA-256, antecedentes en sacramentarios antiguos y rúbricas propias de Antífona de entrada, Oración colecta, Oración sobre las ofrendas, Prefacio, Antífona de la Comunión, Oración después de la Comunión y Bendición final pertenecen exclusivamente a ese archivo compartido y no se duplican aquí.
- **Integridad de textos asignados:** `rights-limited`
- **Fecha de colación:** 2026-12-14

---

## 1. Testigos del Leccionario propios del ciclo A y sus límites

| Función de control | ID registrado en `src/sources/` | Localizador exacto / SHA-256 | Alcance verificado y límites |
| :--- | :--- | :--- | :--- |
| Esquema latino universal del Leccionario (OLM 1981) | `artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e` (referencia catalogada del PDF completo) | PDF p. 59 / p. 5 impresa, n. 1 (*Dominica I Adventus*, Annus A); SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d` | PDF restringido no distribuido en Git. Las citas del Año A constan leídas a 200 dpi en `src/sources/calendars/postconciliar/propers.yaml` (`advent-1`, Año A): `Is 2, 1-5`, `Sal 121 (122), 1-2. 4-5. 6-7. 8-9`, `Rm 13, 11-14a`, `Sal 84 (85), 8` y `Mt 24, 37-44`. |
| *Praenotanda* del Leccionario (latín) | `passage.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.{praenotanda-65,praenotanda-66,praenotanda-69,praenotanda-70-71,praenotanda-76,praenotanda-77,praenotanda-80,praenotanda-82-84}` | OLM latino nn. 65–66, 69, 70–71, 76, 77, 80 (`inspected`), 82–84 | Inspeccionados directamente y vinculados uno a uno en `research/source-bindings.toml`: independencia de ciclos dominical (3 años) y ferial (2 años), determinación de Años A/B/C con apertura en el I Domingo de Adviento del año civil anterior, criterios de recorte pastoral (n. 77) y textos difíciles (n. 76). |
| Calendario estadounidense (2026 y apéndice español 2027) e inventario de derechos en español | `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.principal-celebrations-and-cycles`; `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-tiempo-de-adviento`; `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`; `src/sources/inventories/liturgical-terms-es-us-v1.toml` | Calendario USCCB 2026 (`usccb-pdf-4bd9add0`, SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02`); calendario USCCB 2027 (*Títulos litúrgicos*, p. 54 impresa / p. 56 PDF, `usccb-pdf-d7997b57`) | Confirman localmente el domingo 30 de noviembre de 2025 como apertura del Año litúrgico 2026 (Año A, Ciclo ferial II), el título oficial **I Domingo de Adviento**, el régimen del *Leccionario* mexicano (CEPL–CEM, © 1987, 5.ª ed. 2004) y la advertencia de la USCCB sobre el salterio mexicano. **Límite sin conexión:** la página diaria en vivo `https://bible.usccb.org/es/bible/lecturas/113025.cfm` no obra en copia local; por ello no se infiere redacción, estribillo ni variante de frontera alguna del *Leccionario* mexicano. |
| Biblias de dominio público como textos de estudio (español y latín) y colación de facsímil | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-{21-salmos-cf02dd5e,27-isaias-9713dff8,47-mateo-ffe80191,52-romanos-873e1b3c}`; `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.{scan-collation-6fcf70b4,scan-corrections-26102476}`; `artifact.catholic-church.vulgata-clementina.ebible-latvuc.verse-text-{21-psalms-d20e21f8,27-isaias-0eb1c68d,47-matthew-2d02758d,52-romans-b5092f0e}` | Capítulos completos `Is 2`, `Sal 24 (25)`, `Sal 84 (85)`, `Sal 121 (122)`, `Rm 13` y `Mt 24` leídos directamente en Torres Amat (1883–1884) y Vulgata Clementina, y contrastados con `scan-collation-6fcf70b4` y `scan-corrections-26102476` | Todos los versículos asignados obran íntegros en Torres Amat y Vulgata Clementina. En `scan-collation-6fcf70b4`, `Sal 24, 1-4` y `Sal 84, 1-14` están cotejados contra los facsímiles (`AI158`, hojas 0022 y 0050, sin erratas en los versículos citados); `Is 2`, `Sal 121`, `Rm 13` y `Mt 24` aún no figuran en las tablas de colación de facsímil ni en `scan-corrections-26102476`, límite que se registra expresamente. La transcripción Emendatio aplana las cursivas explicativas de Torres Amat (por ejemplo, «ó de su Mesías» en `Is 2, 5`, «de la eternidad» en `Rm 13, 12`, «ó libertado / ó abandonado / ó se salvará / y perecerá» en `Mt 24, 40-41`); se conservan literales dentro del texto de estudio sin atribuirlas jamás al texto sagrado. |

---

## 2. Elementos del Leccionario del Año A, límites exactos y equivalencias de numeración

### 2.1 Primera lectura (`first-reading`)
- **Cita del OLM n. 1:** `Is 2, 1-5`
- **Equivalencia en Vulgata Clementina y Torres Amat:** Numeración idéntica (`Is 2, 1-5`).
- **Contexto literario y límites:** Encabeza la segunda sección del libro de Isaías tras el discurso de apertura (`Is 1, 1-31`) con el título propio `Verbum quod vidit Isaias, filius Amos, super Juda et Jerusalem` (`Is 2, 1`), despliega el oráculo paralelo a `Miq 4, 1-3` sobre el monte de la casa del Señor y la paz entre las naciones (`vv. 2-4`), y concluye con el llamamiento a la casa de Jacob para caminar en la luz del Señor (`v. 5`), deteniéndose justo antes del giro acusatorio contra la idolatría y soberbia de Judá en `Is 2, 6-22` (*Projecisti enim populum tuum, domum Jacob*).
- **Nota sobre glosa editorial de Torres Amat:** En `Is 2, 5`, la Vulgata lee *Domus Jacob, venite, et ambulemus in lumine Domini*; Torres Amat añade al final «ó de su Mesías» (glosa explicativa impresa originalmente en cursiva y aplanada en la transcripción). Se mantiene literal en el texto de estudio y nunca se atribuye al texto inspirado.
- **Formas larga o breve:** Ninguna (no hay forma breve en el OLM n. 1; cf. OLM *Praenotanda* n. 80).

### 2.2 Salmo responsorial (`responsorial-psalm`)
- **Cita del OLM n. 1 (numeración litúrgica / griega / Vulgata, con hebrea entre paréntesis):** `Sal 121 (122), 1-2. 4-5. 6-7. 8-9`
- **Numeración dual:** En todo el estudio se cita con doble numeración (`Sal 121 (122)`), nombrando primero la numeración litúrgica/Vulgata (seguida por el OLM y Torres Amat) y entre paréntesis la numeración hebrea/masorética (`Sal 122`). La numeración de los versículos `1-9` coincide uno a uno entre ambos sistemas.
- **Omisión interna y límite sobre el estribillo:** El OLM n. 1 selecciona los versículos `1-2`, `4-5`, `6-7` y `8-9`, omitiendo únicamente el `v. 3` (*Jerusalem, quae aedificatur ut civitas, cujus participatio ejus in idipsum*), que la exégesis patrística (san Hilario, Próspero, Casiodoro) lee como parte orgánica del salmo. Porque la página diaria `https://bible.usccb.org/es/bible/lecturas/113025.cfm` no está almacenada localmente sin conexión y `propers.yaml` consigna solo los versículos del OLM n. 1 sin transcribir la línea de estribillo, no se reproduce ni se infiere ninguna redacción del estribillo del *Leccionario* mexicano; el texto de estudio presenta los versículos asignados encabezados por `v. 1` («Gran contento tuve cuando se me dijo: Iremos á la Casa del Señor»).
- **Advertencia sobre el salterio mexicano y variantes permitidas (`branch-responsorial-psalm`):** Conforme a `liturgical-spanish-us-rights-v1.toml` `[the_leccionario]` (`psalm_caution`), la USCCB advierte que sus páginas en español presentan los salmos responsoriales del *Leccionario* usado en México por razones de permisos de impresión y que una parroquia en los Estados Unidos puede utilizar otro texto aprobado. Además, bajo IGMR n. 61 pueden cantarse los salmos comunes de Adviento (`Sal 24 [25]` o `Sal 84 [85]`, catalogados en el n. 174 del Leccionario estadounidense) o colecciones aprobadas de salmos (excluyendo cantos no salmódicos). Ninguna redacción protegida se reproduce aquí.

### 2.3 Segunda lectura (`second-reading`)
- **Cita del OLM n. 1:** `Rm 13, 11-14a`
- **Equivalencia Vulgata / griego / Torres Amat:** Numeración idéntica (`Rm 13, 11-14a`).
- **Límites y corte en `13, 14a`:** Sigue inmediatamente a la síntesis de la caridad como plenitud de la ley (`Rm 13, 8-10`, aludida por el *Et hoc scientes tempus* del v. 11) y concluye en la primera cláusula del v. 14 (*sed induimini Dominum Jesum Christum*; Torres Amat: «Mas revestíos de nuestro Señor Jesu-Christo»), omitiendo la cláusula final `13, 14b` (*et carnis curam ne feceritis in desideriis*) justo antes del paso a los débiles en la fe de `Rm 14, 1`. Sin omisiones internas ni forma breve.
- **Nota sobre glosa editorial de Torres Amat:** En `Rm 13, 11` («Cumplamos pues con él») y `13, 12` («el dia de la eternidad»), Torres Amat intercala palabras explicativas ausentes en la Vulgata (*Et hoc scientes tempus... dies autem appropinquavit*), que se preservan literalmente en el texto de estudio sin atribuirlas al texto inspirado.

### 2.4 Aclamación antes del Evangelio (`gospel-acclamation`)
- **Íncipit latino identificador:** *Ostende nobis, Domine*
- **Cita del OLM n. 1:** `Sal 84 (85), 8` (*Ostende nobis, Domine, misericordiam tuam, et salutare tuum da nobis*; Torres Amat: «Muéstranos, Señor, tu misericordia, y danos tu salud»).
- **Nota rubrical (IGMR n. 62):** Fuera de Cuaresma la aclamación antes del Evangelio conserva el *Aleluya* con versículo del Leccionario o del *Graduale*.

### 2.5 Evangelio (`gospel`)
- **Cita del OLM n. 1:** `Mt 24, 37-44`
- **Equivalencia Vulgata / griego / Torres Amat:** Numeración idéntica (`Mt 24, 37-44`).
- **Límites y contexto inmediato:** Pertenece al discurso escatológico de Jesús en el monte de los Olivos (`Mt 24–25`), abriendo justo después del versículo omitido `Mt 24, 36` (*De die autem illa et hora nemo scit, neque angeli caelorum, nisi solus Pater*) y concluyendo justo antes de la parábola del siervo fiel y el siervo malo (`Mt 24, 45-51`). Los Padres (san Jerónimo, san Juan Crisóstomo, san Hilario) explican `24, 37-44` en continuidad inseparable con `24, 36`. Sin omisiones internas ni forma breve.
- **Nota sobre glosas editoriales de Torres Amat:** En `Mt 24, 40-41`, la Vulgata dice sobria y lacónicamente *unus assumetur, et unus relinquetur* / *una assumetur, et una relinquetur*; Torres Amat agrega glosas explicativas («ó libertado», «ó abandonado», «ó se salvará», «y perecerá») que se mantienen literales dentro de la cita de estudio pero nunca se atribuyen al texto evangélico.

---

## 3. Régimen de derechos y aviso de texto bíblico de estudio

- **Clase de integridad:** `rights-limited` (conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` y `guidance/liturgy/postconciliar-propers.md`).
- **Distinción permanente obligatoria:** Los textos en español del *Misal Romano* (© 2014 USCCB–CEM; © 2017 USCCB) y de los *Leccionarios* I–III de la Conferencia del Episcopado Mexicano (© 1987, 5.ª ed. 2004) están protegidos por derechos de autor y no se reproducen ni se parafrasean estrechamente. Todas las citas bíblicas en español impresas en `propers/retrieved.txt` y en los tres documentos de esta hoja provienen de la traducción de dominio público de **Félix Torres Amat** (Barcelona: Montaner y Simón, 1883–1884, a través de la transcripción Emendatio CC0 rastreada en `src/sources/`), acompañada del aviso permanente donde la Escritura aparece por primera vez y en el apéndice de alcance indicando que es un texto de estudio de dominio público y **no** el texto proclamado en la Misa, señalando al *Leccionario* como texto litúrgico español rector (enlazado en `https://bible.usccb.org/es/bible/lecturas/113025.cfm`).

---

## 4. Límites abiertos de verificación (nivel de hoja)

1. **Página diaria en vivo de la USCCB (`113025.cfm`) y ejemplares impresos de los *Leccionarios* mexicanos (I–III):** La página diaria `https://bible.usccb.org/es/bible/lecturas/113025.cfm` no está almacenada localmente en modo sin conexión, ni se han inspeccionado físicamente los volúmenes impresos del *Leccionario* mexicano; la asignación de lecturas y el n. 1 descansan en la colación a 200 dpi del OLM (1981) registrada en `src/sources/calendars/postconciliar/propers.yaml` y en el calendario USCCB 2026 (`usccb-pdf-4bd9add0`). En consecuencia, no se infiere redacción, estribillo salmódico ni variante de límite propia del *Leccionario* mexicano.
2. **Colación contra facsímiles de Torres Amat (1883–1884):** En `scan-collation-6fcf70b4` constan cotejados `Sal 24 (25), 1-4` y `Sal 84 (85), 1-14`; los capítulos `Is 2`, `Sal 121 (122)`, `Rm 13` y `Mt 24` no figuran todavía en los registros locales de colación de facsímil y se apoyan en la transcripción Emendatio CC0 contrastada con la Vulgata Clementina.
3. **Estribillos y estrofas en español de los salmos comunes de Adviento (`Sal 24 [25]` y `Sal 84 [85]`):** Catalogados como variantes litúrgicas permitidas por IGMR n. 61; sus redacciones protegidas en español no obran en este repositorio y no se reproducen.
4. **Cláusula de omisión del Aleluya sin canto (IGMR n. 63):** No extraída en `src/sources/`; permanece abierta.
5. **Límites del Misal:** Véase el propietario compartido (`shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`, §4).
