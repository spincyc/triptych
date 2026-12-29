# Manifiesto de instancia litúrgica — V Domingo del Tiempo Ordinario (Año B) (`PC-S31-B`)

## 1. Identidad y anclajes de registro

- **Proveedor:** `gemini` (producción nativa directa en español `es-US` en tres documentos complementarios; `generation-metadata.tex` declara el registro canónico `unknown` propio de una autoría directa sin invocación automática de plantilla de flujo; guarda paridad arquitectónica de componentes, claves de elementos e interpretaciones con su contraparte en inglés y se redacta íntegramente en español sin leer ni traducir prosa inglesa ni cruzar fronteras de proveedor ni de la familia de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de la edición-región:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2027.md`](../../../registry/occurrences-2027.md))
- **ID permanente padre:** `PC-S31`
- **Clave permanente de fórmula:** `PC-S31-B`
- **Slug completo de publicación:** `pc-s31-fifth-sunday-in-ordinary-time-year-b`
- **Familia de calendario:** `temporal` (Rito romano posconciliar, domingos del Tiempo Ordinario)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/ordinary-time/weeks/05/propers/verified.md`](../../shared/ordinary-time/weeks/05/propers/verified.md) (propietario computable `31 - 26 = 05`) — **único propietario de la colación del Misal para el V Domingo del Tiempo Ordinario, de sus testigos latinos históricos, reconstrucción de estudio, localizadores de página y artefacto, régimen de derechos (incluida la retención del cuerpo de la Oración después de la Comunión) y límites abiertos de colación**. Esta hoja referencia a dicho propietario y no duplica su evidencia ni sus cuadros de colación.
- **Integridad del texto señalado:** `rights-limited` (etiqueta canónica en PDF: `Research PDF`)
- **Idioma y público destinatario:** Español para hispanos católicos de los Estados Unidos (`es-US`, tratamiento de *ustedes*; asamblea parroquial adulta hispana para la homilía)

## 2. Ediciones rectoras, idioma, territorio y calendarios

- **Misal latino típico:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — verificación, colación histórica, reconstrucción de estudio y límites delegados íntegramente a [`../../shared/ordinary-time/weeks/05/propers/verified.md`](../../shared/ordinary-time/weeks/05/propers/verified.md).
- **Misal vernáculo rector:** *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; textos propios y adaptaciones de EE. UU. © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018; designador `roman-missal-es-us-2018`). Su texto español permanece protegido y no se reproduce ni parafrasea (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).
- **Leccionario rector:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 74** (*Dominica V per annum*, Año B). No existe un *Leccionario* propio en español para los Estados Unidos; las normas de la USCCB permiten proclamar cualquier *Leccionario* en español aprobado por una conferencia episcopal y confirmado por la Sede Apostólica (habitualmente los *Leccionarios* I–III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia del Episcopado Mexicano, © 1987, 5.ª ed. 2004, empleados con permiso en el sitio de la USCCB bajo **Leccionario n. 74**, <https://bible.usccb.org/es/bible/lecturas/020727.cfm>, con el aviso explícito de que **por motivos de permisos de impresión** los salmos responsoriales publicados corresponden al *Leccionario* de México y una parroquia puede proclamar otro texto aprobado). La correspondencia estructural de la página fechada en español está registrada como metadatos de recurso restringido en `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2027-02-07.lectionary-74-web-text-fb867210` (SHA-256 `fb8672107d37176ad56c9b082c35bb8ba4fd772b6361adcd2d6a185621630738`; título mostrado: *V Domingo Ordinario*; cuerpo restringido no retenido ni reproducido).
- **Idioma y territorio aprobados:** Español (`es-US`), diócesis de los Estados Unidos de América.
- **Calendarios rectores:** Calendario Romano General y Calendario Propio para las diócesis de los Estados Unidos de América (USCCB *Liturgical Calendar* 2027, `ordinary-time-week-numbering`, `principal-celebrations-and-cycles` y *Títulos litúrgicos*, p. 54 / PDF p. 56: título oficial del Misal **V Domingo del Tiempo Ordinario**; la página web de lecturas del día de la USCCB muestra el encabezado *V Domingo Ordinario*).
- **Fecha de referencia:** `2026-12-29`.

## 3. Ocurrencia fechada, ciclo y resolución de precedencia

- **Fecha civil resuelta:** Domingo 7 de febrero de 2027 (`2027-02-07`)
- **Año litúrgico:** 2026–2027 (I Domingo de Adviento `2026-11-29` al sábado `2027-11-27`; año civil final `Y = 2027`)
- **Tiempo litúrgico y grado:** Tiempo Ordinario (*Tempus per annum*), Semana V; **Domingo del Tiempo Ordinario** — Tabla de los días litúrgicos, **Parte II, n. 6** (NUALC nn. 4, 43–44, 59). Dado que la Pascua cae el 28 de marzo de 2027 y el Miércoles de Ceniza el **10 de febrero de 2027**, el domingo 7 de febrero de 2027 es el **último domingo del Tiempo Ordinario antes de la Cuaresma** en el Año litúrgico 2027 (el VI Domingo del Tiempo Ordinario queda omitido antes de Cuaresma).
- **Resolución de concurrencia:** No coincide ninguna solemnidad, fiesta ni memoria del Calendario Romano General ni del Calendario Propio de los Estados Unidos el 7 de febrero. Rige el precepto dominical (CIC 1983 c. 1247).
- **Ciclos del año litúrgico:** Ciclo dominical `2027 mod 3 = 2` → **Año B**; ciclo ferial independiente `Y = 2027` (impar) → **Año I** (OLM *Praenotanda* nn. 65, 69).
- **Resultado literal del ayudante de cálculo de calendario (`tools/tpt calendar-days day --calendar postconciliar --date 2027-02-07 --format json`):**
  ```json
  {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-02-07","days":[{"appointed":"ot-5","calendar":"postconciliar","candidates":[{"key":"ot-5","name":"Fifth Sunday in Ordinary Time","origin":"temporal","rule":"the Sunday of Ordinary Time week 5, counted from the Baptism","section":"seasonal"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":true,"season":"ordinary-time","unresolved":[],"week":5,"year":2027}],"status":"ok","v":1}
  ```
- **Confirmación oficial de ocurrencia (`2027-02-07`):** Confirmada por los pasajes verificados `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.ordinary-time-week-numbering` y `principal-celebrations-and-cycles`, junto con el registro fechado en español `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2027-02-07.lectionary-74-web-text-fb867210` (véase [`occurrences-2027.md`](../../../registry/occurrences-2027.md)).

## 4. Inventario ordenado de los 12 elementos propios

Claves canónicas ordenadas (en paridad exacta con `proper-components.toml` y `research/chronology-inputs.toml`):

| # | Clave de elemento | Unidad textual | Propietario y disposición |
| :-: | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido `weeks/05` — íncipit sin colación textual *Venite, adoremus Deum* (`Sal 95 [94], 6-7`; límites en `weeks/05`; IGMR 48). |
| 2 | `collect` | Oración colecta | Propietario compartido `weeks/05` — íncipit *Familiam tuam, quaesumus, Domine* (colación latina y límites en `weeks/05`; conclusión larga IGMR 54). |
| 3 | `first-reading` | Primera lectura | Hoja — `Jb 7, 1-4. 6-7` (OLM n. 74; lectura armonizada temáticamente con el Evangelio sobre el dolor humano y la brevedad de la vida). |
| 4 | `responsorial-psalm` | Salmo responsorial | Hoja — `Sal 147 (146), 1-2. 3-4. 5-6` (OLM n. 74; respuesta sálmica a la Primera lectura; estribillo oficial en el *Leccionario* parroquial bajo el aviso de la USCCB; IGMR 61). |
| 5 | `second-reading` | Segunda lectura | Hoja — `1 Cor 9, 16-19. 22-23` (OLM n. 74; curso semicontinuo independiente de la Primera Carta a los Corintios). |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Hoja — `Mt 8, 17` (OLM n. 74; aclamación previa al Evangelio que cita `Is 53, 4`; IGMR 62). |
| 7 | `gospel` | Evangelio | Hoja — `Mc 1, 29-39` (OLM n. 74; curso semicontinuo de san Marcos: curación de la suegra de Simón, curaciones al ocaso, oración antes del alba y predicación por toda Galilea). |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido `weeks/05` — íncipit *Domine Deus noster, qui has potius creaturas* (reconstrucción latina de estudio no oficial y límites en `weeks/05`; conclusión breve IGMR 77). |
| 9 | `preface-ordinary-time-sundays` | Prefacio de los domingos del Tiempo Ordinario (I–VIII) | Propietario compartido `weeks/05` — uno de los ocho Prefacios dominicales del Tiempo Ordinario acoplado a las Plegarias Eucarísticas I–III, o el prefacio propio invariable de la Plegaria IV (IGMR 365 a–d). |
| 10 | `communion-antiphon-psalm-107` | Antífona de la Comunión (Opción 1) | Propietario compartido `weeks/05` — íncipit *Confiteantur Domino misericordiae eius* (`Sal 107 [106], 8-9`; colación latina y límites en `weeks/05`; IGMR 87). |
| 11 | `communion-antiphon-matthew-5` | Antífona de la Comunión (Opción 2) | Propietario compartido `weeks/05` — íncipit *Beati qui lugent* (Vulgata `Mt 5, 5-6` / griego `Mt 5, 4. 6`; bajo *Vel*, rúbrica 6 del Tiempo Ordinario; colación latina y límites en `weeks/05`; IGMR 87). |
| 12 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido `weeks/05` — **solo íncipit** *Deus, qui nos de uno pane* (`body_status = "removed"`, `rights-withheld` en `weeks/05`; cero reproducción ni reconstrucción del cuerpo; conclusión breve IGMR 89). |

## 5. Cuadro de variantes litúrgicas (domingo 7 de febrero de 2027)

Identificadores semánticos estables sincronizados 1 a 1 con `propers/verified.md` y `sections/80-resolucion-liturgica.tex`:

| ID de variante | Autoridad y condición | Estado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `br-last-ordinary-sunday` | NUALC Tabla Parte II n. 6; nn. 4, 43–44, 59; USCCB *Liturgical Calendar* 2027 | `required` | Ocurrencia dominical del 7 de febrero de 2027 | El V Domingo del Tiempo Ordinario se celebra sin memoria concurrente y cierra la primera etapa del Tiempo Ordinario antes del Miércoles de Ceniza (10 de febrero de 2027). |
| `br-opening-sprinkling` | IGMR 51 (acto penitencial o aspersión dominical); IGMR 53 (*Gloria*) | `permitted` / `required` | Ritos iniciales | Elección abierta entre las fórmulas A, B o C del acto penitencial o el rito dominical de bendición y aspersión del agua; sigue obligatoriamente el himno *Gloria*. |
| `br-entrance-communion-chants` | IGMR 48, 61, 74, 87; opciones musicales aprobadas | `permitted` | `entrance-antiphon`, `responsorial-psalm`, canto de la presentación de las ofrendas, `communion-antiphon-*` | Canto del *Graduale*, himno aprobado o recitación de la antífona del Misal; opciones del salmo responsorial bajo IGMR 61 con el aviso de la USCCB sobre permisos de impresión del *Leccionario* mexicano. |
| `br-communion-antiphon-vel` | Rúbrica 6 del Tiempo Ordinario (*Vel*); IGMR 87 | `appointed alternative` | `communion-antiphon-psalm-107`, `communion-antiphon-matthew-5` | Elección abierta entre las dos alternativas del Misal (*Confiteantur Domino misericordiae eius*, `Sal 107 [106], 8-9`, y *Beati qui lugent*, Vg. `Mt 5, 5-6` / griego `Mt 5, 4. 6`), prefiriendo la que mejor armoniza con el Evangelio de la Misa. |
| `br-preface-ep-coupling` | IGMR 363–365 a–d; IGMR 77, 89 | `permitted` (elección acoplada) | `prayer-over-the-offerings`, `preface-ordinary-time-sundays`, Plegaria Eucarística, `prayer-after-communion` | Elección libre entre los ocho Prefacios de los domingos del Tiempo Ordinario (I–VIII) con las Plegarias Eucarísticas I, II o III, o bien la Plegaria Eucarística IV con su prefacio propio invariable. Las oraciones sobre las ofrendas y después de la Comunión concluyen con fórmula breve. |
| `br-final-blessing` | IGMR 90; *Misal Romano* | `permitted` | Ritos de conclusión | Se imparte la bendición ordinaria dominical o, a discreción pastoral, una bendición solemne u oración sobre el pueblo del Tiempo Ordinario. |
