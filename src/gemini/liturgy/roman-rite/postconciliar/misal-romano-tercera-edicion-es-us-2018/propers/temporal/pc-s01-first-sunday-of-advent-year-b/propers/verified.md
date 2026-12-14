# Composición verificada del Leccionario — I Domingo de Adviento, Año B (`PC-S01-B`)

- **Ruta de la hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-b`
- **Identificador de fórmula:** `PC-S01-B` (*Ordo lectionum Missae* [OLM] n. 2; *Leccionario* n. 2 en `https://bible.usccb.org/es/bible/lecturas/112926.cfm`)
- **Fecha de ocurrencia:** `2026-11-29` (domingo 29 de noviembre de 2026 — Año B, Ciclo ferial I, Año litúrgico 2027)
- **Propietario canónico compartido del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`
  - Toda colación del Misal, localizadores de edición, resúmenes SHA-256, antecedentes en sacramentarios antiguos y rúbricas propias de Antífona de entrada, Oración colecta, Oración sobre las ofrendas, Prefacio, Antífona de la Comunión, Oración después de la Comunión y Bendición final pertenecen exclusivamente a ese archivo compartido y no se duplican aquí.
- **Integridad de textos asignados:** `rights-limited`
- **Fecha de colación:** 2026-12-13

---

## 1. Testigos del Leccionario propios del ciclo B y sus límites

| Función de control | ID registrado en `src/sources/` | Localizador exacto / SHA-256 | Alcance verificado y límites |
| :--- | :--- | :--- | :--- |
| Esquema latino universal del Leccionario (OLM 1981) | `artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e` (referencia catalogada del PDF completo) | PDF p. 59 / p. 5 impresa, n. 2 (*Dominica I Adventus*, Annus B); SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d` | PDF restringido no distribuido en Git. Las citas del Año B constan verificadas a 200 dpi en `src/sources/calendars/postconciliar/propers.yaml` (`advent-1`, Año B) y en `postconciliar-seasonal-collation-v1.toml` (`Isaías 64, 2b`). |
| *Praenotanda* del Leccionario (latín) | `passage.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.{praenotanda-65,praenotanda-66,praenotanda-69,praenotanda-70-71,praenotanda-76,praenotanda-77,praenotanda-80,praenotanda-82-84}` | OLM latino nn. 65–66, 69, 70–71, 76, 77, 80 (`inspected`), 82–84 | Inspeccionados directamente y vinculados uno a uno en `research/source-bindings.toml`: independencia de ciclos dominical (3 años) y ferial (2 años), determinación de Años A/B/C con apertura en el I Domingo de Adviento del año civil anterior, omisión pastoral de versículos manteniendo intacto el sentido esencial (n. 77) y criterios para textos difíciles (n. 76). |
| Calendario estadounidense (2026 y 2027) y página de lecturas en español de la USCCB | `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.principal-celebrations-and-cycles`; `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.principal-celebrations-and-cycles`; `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`; `src/sources/inventories/liturgical-terms-es-us-v1.toml` | Calendarios USCCB 2026 (`usccb-pdf-4bd9add0`) y 2027 (`usccb-pdf-d7997b57`, *Títulos litúrgicos* p. 54 impresa / p. 56 PDF); página USCCB `https://bible.usccb.org/es/bible/lecturas/112926.cfm` (auditada el 2026-12-12 en `liturgical-spanish-us-rights-v1.toml`, SHA-256 `de3b4b4794ef97834a0652b51c4dba91e67b0170e9018e1af8339b91c951e1c5`) | Los pasajes del calendario confirman el 29 de noviembre de 2026 como I Domingo de Adviento, Año B / Ciclo ferial I. Los inventarios de derechos y terminología registran el aviso del *Leccionario* mexicano (CEPL–CEM, © 1987, 5.ª ed. 2004), el número `Lectionary: 2`, las citas `Isaías 63, 16b-17. 19b; 64, 2b-7`, `Salmo 79, 2ac y 3b. 15-16. 18-19` y `Marcos 13, 33-37`, la advertencia sobre el salmo responsorial mexicano y el uso de *ustedes*. |
| Biblias de dominio público como textos de estudio (español y latín) | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-{21-salmos-cf02dd5e,27-isaias-9713dff8,48-marcos-2985cc80,53-1-corintios-b8295cde}`; `artifact.catholic-church.vulgata-clementina.ebible-latvuc.verse-text-{21-psalms-d20e21f8,27-isaias-0eb1c68d,48-mark-ab7b8b95,53-1-corinthians-82f86d50}` | Capítulos completos `Is 63–64`, `Sal 24 (25)`, `Sal 79 (80)`, `Sal 84 (85)`, `1 Co 1` y `Mc 13` leídos directamente en Torres Amat (1883–1884) y Vulgata Clementina | Todos los versículos asignados existen íntegros en los archivos rastreados de Torres Amat y Vulgata Clementina (sin lagunas textuales). Torres Amat conserva su ortografía de 1884 y la numeración de la Vulgata, y se presenta siempre como texto bíblico de estudio de dominio público, nunca como el texto proclamado del *Leccionario*. |

---

## 2. Elementos del Leccionario del Año B, límites exactos y equivalencias de numeración

### 2.1 Primera lectura (`first-reading`)
- **Cita del OLM n. 2 / página en español de la USCCB (numeración hebrea/litúrgica):** `Is 63, 16b-17. 19b; 64, 2b-7`
- **Equivalencia en Vulgata Clementina y Torres Amat:** **`Is 63, 16b-17; 64, 1. 3b-8`** (versículos completos portadores: `Is 63, 16-17; 64, 1. 3-8`).
- **Nota sobre la frontera `64, 2b` frente a `64, 2`:** El OLM (1981), `postconciliar-seasonal-collation-v1.toml` y la página en español de la USCCB comienzan la segunda sección en `Is 64, 2b` (equivalente a `64, 3b` en Vulgata y Torres Amat: «has descendido del cielo, y al verte los montes, se han derretido»), omitiendo la cláusula `64, 2a` (Vulgata `64, 3a`: «Cuando tú habrás hecho estas maravillas, no podremos soportarlas»). Algunas ediciones inglesas del Leccionario estadounidense encabezan el pasaje con `64, 2`; aquí se conserva con precisión la frontera `Is 64, 2b` del OLM y de la página de la USCCB en español.
- **Desplazamiento de capítulo y omisiones verificadas (cf. OLM *Praenotanda* n. 77):**
  - **Se omite `63, 16a`:** La lectura abre en la segunda mitad del v. 16 (*Tu, Domine, pater noster, redemptor noster, a saeculo nomen tuum*; Torres Amat: «Sí, tú, oh Señor, eres nuestro Padre, nuestro Redentor: este es tu nombre desde la eternidad»), omitiendo la comparación con Abraham e Israel.
  - **Se omite `63, 18-19a` (hebreo) = `63, 18-19` (Vulgata/Torres Amat):** Se omite el lamento por el santuario pisoteado y la condición semejante a quienes nunca tuvieron a Dios por dueño.
  - **Salto de capítulo (`63, 19b` hebreo/Leccionario = `64, 1` Vulgata/Torres Amat):** En el texto masorético y el Leccionario moderno, la súplica por rasgar los cielos cierra el capítulo 63 (`63, 19b`), desplazando en una unidad toda la numeración del capítulo 64 respecto de la Vulgata y Torres Amat (`64, 1`: «¡Oh si rasgaras los cielos, y descendieras! A tu presencia se derretirian como cera los montes»).
  - **Se omite `64, 1-2a` (hebreo) = `64, 2-3a` (Vulgata/Torres Amat):** Se omiten la imagen del horno y el agua hirviendo, la manifestación del Nombre a los enemigos y la primera mitad del v. 3 (Vulgata), reanudando directamente en el pretérito `64, 2b` = `64, 3b` Vulgata (*descendisti, et a facie tua montes defluxerunt*) hasta concluir en `64, 7` = `64, 8` Vulgata (*et opera manuum tuarum omnes nos*; Torres Amat: «obras somos todos de tus manos»).
- **Formas larga o breve:** Ninguna (no hay forma breve en el OLM n. 2; cf. OLM *Praenotanda* n. 80).

### 2.2 Salmo responsorial (`responsorial-psalm`)
- **Cita del OLM n. 2 y de la página en español de la USCCB (numeración litúrgica / griega / Vulgata):** `Sal 79 (80), 2ac y 3b. 15-16. 18-19`; Estribillo: `Sal 79 (80), 4` (*Deus, converte nos, et ostende faciem tuam, et salvi erimus*).
- **Numeración dual:** En todo el estudio se cita con doble numeración (`Sal 79 (80)`), nombrando primero la numeración litúrgica/Vulgata (que siguen el OLM, la página en español de la USCCB y Torres Amat) y entre paréntesis la numeración hebrea/masorética (`Sal 80`). Porque tanto la Vulgata/Torres Amat como el texto masorético cuentan el título del salmo como versículo 1, la numeración de los versículos coincide uno a uno (`2ac, 3b, 4, 15-16, 18-19`).
- **Omisiones internas:** En la estrofa 1 se omiten `2b` (pastorear a José como rebaño) y `3a` (ante Efraín, Benjamín y Manasés); se omite el lamento central y la alegoría de la viña devastada (`vv. 5-14`); se omite la imprecación del `v. 17` (quemada al fuego y arrancada).
- **Advertencia sobre el salterio mexicano y variantes permitidas (`branch-responsorial-psalm`):** Conforme a `liturgical-spanish-us-rights-v1.toml` `[the_leccionario]` (`psalm_caution`), la página en español de la USCCB advierte que, por razones de permisos de impresión, presenta los salmos responsoriales del *Leccionario* usado en México y que una parroquia en los Estados Unidos puede utilizar otro texto aprobado. Además, bajo IGMR n. 61 pueden cantarse los salmos comunes de Adviento (`Sal 24 [25]` o `Sal 84 [85]`, catalogados en el n. 174 del Leccionario estadounidense) o colecciones aprobadas de salmos (excluyendo cantos no salmódicos). Ninguna redacción protegida del salterio mexicano ni de los salmos comunes se reproduce aquí.

### 2.3 Segunda lectura (`second-reading`)
- **Cita del OLM n. 2 / Leccionario n. 2:** `1 Co 1, 3-9`
- **Equivalencia Vulgata / griego / Torres Amat:** Numeración idéntica (`1 Co 1, 3-9`).
- **Límites y omisiones:** Comienza inmediatamente después del encabezamiento epistolar (`1, 1-2`, Pablo y Sóstenes a la Iglesia santificada en Corinto), abre con el saludo apostólico (`1, 3`) y abarca entera la acción de gracias (`1, 4-9`) justo antes de la exhortación contra las divisiones y partidos (`1, 10`). Sin omisiones internas ni forma breve.

### 2.4 Aclamación antes del Evangelio (`gospel-acclamation`)
- **Íncipit latino identificador:** *Ostende nobis, Domine*
- **Cita del OLM n. 2 / Leccionario n. 2:** `Sal 84 (85), 8` (*Ostende nobis, Domine, misericordiam tuam, et salutare tuum da nobis*; Torres Amat: «Muéstranos, Señor, tu misericordia, y danos tu salud»).
- **Nota rubrical (IGMR n. 62):** Fuera de Cuaresma la aclamación antes del Evangelio es el *Aleluya* con versículo del Leccionario o del *Graduale*.

### 2.5 Evangelio (`gospel`)
- **Cita del OLM n. 2 / Leccionario n. 2:** `Mc 13, 33-37`
- **Equivalencia Vulgata / griego / Torres Amat:** Numeración idéntica (`Mc 13, 33-37`).
- **Límites y omisiones:** Constituye el cierre del discurso escatológico de Jesús en el monte de los Olivos (`Mc 13, 1-37`), comenzando justo después del versículo omitido `Mc 13, 32` (*De die autem illo vel hora nemo scit, neque angeli in caelo, neque Filius, nisi Pater*), omisión de importancia directa tanto para OLM *Praenotanda* nn. 76–77 como para la exégesis patrística (san Hilario, san Beda), que lee `13, 33-37` en continuidad inmediata con `13, 32`. Sin omisiones internas ni forma breve.

---

## 3. Régimen de derechos y aviso de texto bíblico de estudio

- **Clase de integridad:** `rights-limited` (conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` y `guidance/liturgy/postconciliar-propers.md`).
- **Distinción permanente obligatoria:** Los textos en español del *Misal Romano* (© 2014 USCCB–CEM; © 2017 USCCB) y de los *Leccionarios* I–III de la Conferencia del Episcopado Mexicano (© 1987, 5.ª ed. 2004) están protegidos por derechos de autor y no se reproducen ni se parafrasean estrechamente. Todas las citas bíblicas en español impresas en `propers/retrieved.txt` y en los tres documentos de esta hoja provienen de la traducción de dominio público de **Félix Torres Amat** (Barcelona, Montaner y Simón, 1883–1884, a través de la transcripción Emendatio CC0 rastreada en `src/sources/`), acompañada del aviso permanente donde la Escritura aparece por primera vez y en el apéndice de alcance indicando que es un texto de estudio de dominio público y **no** el texto proclamado en la Misa, señalando al *Leccionario* como texto litúrgico español rector (enlazado en `https://bible.usccb.org/es/bible/lecturas/112926.cfm`).

---

## 4. Límites abiertos de verificación (nivel de hoja)

1. **Ejemplares impresos de los *Leccionarios* mexicanos (I–III):** No han sido inspeccionados físicamente; la asignación de lecturas y el número 2 descansan en el OLM (1981, verificado en `propers.yaml` y `postconciliar-seasonal-collation-v1.toml`) y en el registro verificado de la página diaria de la USCCB (`112926.cfm`, auditada en `liturgical-spanish-us-rights-v1.toml` y `liturgical-terms-es-us-v1.toml`).
2. **Estribillos y estrofas en español de los salmos comunes de Adviento (`Sal 24 [25]` y `Sal 84 [85]`):** Catalogados como variantes litúrgicas permitidas por IGMR n. 61; sus redacciones protegidas en español no obran en este repositorio y no se reproducen.
3. **Cláusula de omisión del Aleluya sin canto (IGMR n. 63):** No extraída en `src/sources/`; permanece abierta.
4. **Límites del Misal:** Véase el propietario compartido (`shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`, §4).
