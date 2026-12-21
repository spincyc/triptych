# Manifiesto de instancia litúrgica — La Epifanía del Señor: Misa de la Vigilia (`PC-S09-ABC-VIGIL`)

## 1. Identidad y anclajes de registro

- **Proveedor:** `gemini` (producción independiente de Gemini en tres documentos en español estadounidense `es-US`; no toma nada de GPT, Claude ni de la familia de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de edición y lengua:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2027.md`](../../../registry/occurrences-2027.md))
- **Identificador permanente padre:** `PC-S09`
- **Clave permanente de fórmula:** `PC-S09-ABC-VIGIL`
- **Identificador de publicación:** `pc-s09-epiphany-of-the-lord-abc-vigil`
- **Familia de calendario:** `temporal` (Rito romano posconciliar)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md) — único propietario de la colación del Misal, localizadores de testimonios y auditoría de derechos para las formas de la Vigilia y del día. Esta hoja remite a ese propietario y no duplica su colación del Misal.
- **Integridad del texto señalado:** `rights-limited`
- **Destinatario editorial:** `asamblea parroquial adulta` (diócesis de los Estados Unidos, celebración en español)

## 2. Ediciones vigentes, lengua, territorio y calendarios

- **Ediciones vigentes del Misal:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), y *Misal Romano, tercera edición* para uso en las diócesis de los Estados Unidos de América (español `es-US`, 2018) — colación de edición y límites de derechos bajo responsabilidad del propietario compartido.
- **Leccionario vigente:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 20** (*In Epiphania Domini*, serie única de lecturas compartida por la Misa de la Vigilia y la Misa del día, invariable en los años A, B y C); *Leccionario* (México I–III en uso para las diócesis de los Estados Unidos), **n. 20** (conservando la advertencia de la USCCB de que los salmos responsoriales de las páginas españolas proceden del *Leccionario* mexicano y que las parroquias pueden emplear otro texto aprobado).
- **Lengua y territorio aprobados:** Español (`es-US`), diócesis de los Estados Unidos de América.
- **Calendarios vigentes:** Calendario Romano General y Calendario Propio para las diócesis de los Estados Unidos de América (donde la Epifanía se traslada del 6 de enero al domingo comprendido entre el 2 y el 8 de enero inclusive conforme a NUALC n. 7 a).
- **Fecha de corte:** `2026-12-21`.

## 3. Ocurrencia fechada, ciclo y resolución de precedencia

- **Fecha civil solicitada:** Tarde del sábado 2 de enero de 2027 (`2027-01-02`, antes o después de las Primeras Vísperas de la Epifanía, anticipando la celebración dominical estadounidense del 3 de enero de 2027)
- **Año litúrgico:** 2026–2027 (del I Domingo de Adviento `2026-11-29` al sábado `2027-11-27`; año civil de clausura `Y = 2027`)
- **Tiempo y grado:** Tiempo de Navidad (*Tempus Nativitatis*); Solemnidad del Señor — Tabla de los días litúrgicos, **Parte I, puesto 2** (NUALC nn. 7, 11, 37, 59). Conforme a NUALC n. 7 a en las diócesis de los Estados Unidos de América, la Epifanía del Señor se traslada al domingo 3 de enero de 2027; conforme a NUALC n. 11 y al *Missale Romanum* (véase el propietario compartido), la Misa propia de la Vigilia (*Ad Missam in Vigilia*) puede celebrarse en la tarde del día precedente, sábado 2 de enero de 2027, antes o después de las Primeras Vísperas de la Epifanía. La Misa matutina del sábado 2 de enero de 2027 conserva la memoria obligatoria de los santos Basilio Magno y Gregorio Nacianceno, obispos y doctores de la Iglesia (Leccionario n. 205). La celebración vespertina anticipada del sábado satisface el precepto dominical (*Codex Iuris Canonici* 1983, c. 1248 §1).
- **Ciclos dominical y ferial del año litúrgico:** Ciclo dominical `2027 mod 3 = 2` -> **Año B**; ciclo ferial independiente `Y = 2027` (impar) -> **Año I** (OLM *Praenotanda* nn. 65, 69; no rigen en solemnidades ni durante el Tiempo de Navidad).
- **Ciclo de lecturas de la celebración (`PC-S09-ABC-VIGIL`):** **`no aplicable`**. `ABC` es un marcador de cobertura invariable que indica que el formulario propio de la Vigilia y la serie única de lecturas del Leccionario n. 20 sirven por igual a los años A, B y C, sin constituir un cuarto ciclo leccionario.
- **Forma de Misa y contexto ritual:** **Misa de la Vigilia** (*Ad Missam in Vigilia*, `PC-S09-ABC-VIGIL`, Leccionario n. 20), distinta de la Misa del día (`PC-S09-ABC-DAY`) por sus propios exclusivos del Misal (véase el propietario compartido), mientras comparte con la Misa del día la serie única del Leccionario n. 20, el Prefacio de la Epifanía, la opción del *Communicantes* propio del Canon Romano y la Bendición solemne facultativa n. 4.
- **Ayudas de cálculo del calendario registradas literalmente (`tools/tpt calendar-days`):**
  - Día civil precedente (`2027-01-02`, candidaturas matutinas antes de la Vigilia vespertina):
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-02","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"christmas-january-2","name":"2 January, a Weekday of Christmas Time","origin":"temporal","rule":"2 January, a weekday of Christmas Time","section":"seasonal"},{"key":"saints-basil-great-gregory-nazianzen-bishops","name":"Saints Basil the Great and Gregory Nazianzen, Bishops and Doctors of the Church","origin":"fixed-date","rank":"Memorial","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
  - Día de la solemnidad anticipada (`2027-01-03`, celebración dominical estadounidense):
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-03","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"epiphany","name":"The Epiphany of the Lord","origin":"temporal","rule":"the Sunday falling 2-8 January","section":"seasonal","territorial":"epiphany-transferred-to-sunday"},{"key":"second-sunday-after-nativity","name":"Second Sunday after the Nativity","origin":"temporal","rule":"the Sunday falling 2-5 January","section":"seasonal","territorial":"epiphany-january-6"},{"key":"most-holy-name-jesus","name":"The Most Holy Name of Jesus","origin":"fixed-date","rank":"Optional memorial","rule":"the calendar's own index pins this mass to this month and day","section":"christological"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
- **Resultado de ocurrencia y precedencia (tarde del `2027-01-02`):**
  - Bajo el traslado territorial estadounidense (`epiphany-transferred-to-sunday`, NUALC n. 7 a), La Epifanía del Señor (Parte I, puesto 2) ocupa el domingo 3 de enero de 2027, desplaza al II Domingo después de Navidad y omite la memoria libre del Santísimo Nombre de Jesús. En la tarde del sábado 2 de enero de 2027, antes o después de las Primeras Vísperas (NUALC n. 11), la Misa propia de la Vigilia (*Ad Missam in Vigilia*) inaugura la solemnidad, mientras que las celebraciones de la mañana del 2 de enero mantienen la memoria obligatoria de los santos Basilio Magno y Gregorio Nacianceno.
  - Corroborado sin conexión en el pasaje verificado `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027`, NUALC n. 11 y `src/sources/calendars/postconciliar/propers.yaml`. No existe página HTML en español de `bible.usccb.org/es` archivada localmente para la Misa de la Vigilia del 2 de enero de 2027.

## 4. Universo semántico de variantes, selecciones resueltas y opciones abiertas

Estados controlados conforme a `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Los detalles de colación y derechos del Misal pertenecen al propietario compartido.

| ID de variante | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s09-vigil-mass-form-selection` | *Missale Romanum* (*In Epiphania Domini*); NUALC n. 11 | `appointed alternative` | Misa de la Vigilia (`PC-S09-ABC-VIGIL`, tarde del 2 de enero de 2027) frente a Misa del día (`PC-S09-ABC-DAY`, domingo 3 de enero de 2027) | Esta hoja estudia la Misa de la Vigilia (*Ad Missam in Vigilia*, `PC-S09-ABC-VIGIL`, Leccionario n. 20); `PC-S09-ABC-DAY` se trata aparte en su propia hoja bajo el mismo propietario `PC-S09`. |
| `pc-s09-vigil-entrance-chant` | IGMR 48 | `permitted` | Antífona de entrada (`*Surge, Ierusalem*`, `Bar 5, 5`; véase el propietario compartido) / cantos de entrada permitidos | Opción rubrical abierta entre cantos aprobados en EE. UU. o la antífona del Misal; no se supone elección local. |
| `pc-s09-vigil-penitential-act` | IGMR 51; *Ordo Missae* nn. 3–6 | `permitted` | Acto penitencial (fórmulas A/B/C) o Rito de bendición y aspersión del agua bendita (propio de los domingos, incluida su celebración anticipada vespertina) | Puede emplearse una fórmula del Acto penitencial o, al anticipar esta Vigilia la celebración dominical de la solemnidad, el Rito de bendición y aspersión del agua bendita (IGMR 51); no se supone elección local. |
| `pc-s09-vigil-gloria` | IGMR 53 | `required` | *Gloria in excelsis* | Obligatorio en la Solemnidad de la Epifanía del Señor, incluida su Misa de la Vigilia. |
| `pc-s09-vigil-responsorial-psalm-options` | IGMR 61 | `appointed alternative` | Salmo responsorial (`Sal 71 [72], 1-2. 7-8. 10-11. 12-13`) frente al *Graduale* o salmos comunes del tiempo | Se estudia íntegramente el salmo propio señalado; siguen abiertas las opciones pastorales del *Graduale Romanum*, el *Graduale Simplex* o los salmos comunes del Tiempo de Navidad (IGMR 61), así como la advertencia de la USCCB respecto al salterio del *Leccionario* mexicano. |
| `pc-s09-vigil-sequence` | IGMR 64 | `not applicable` | Secuencia | No hay secuencia señalada para la Epifanía del Señor. |
| `pc-s09-vigil-announcement-of-easter` | *Missale Romanum* (*In Epiphania Domini*); pista USCCB | `permitted` | Anuncio facultativo del día de Pascua y de las fiestas movibles después del Evangelio | Antigua costumbre facultativa permitida tras el Evangelio de la Epifanía; texto oficial retenido sin conexión (nunca reconstruido) y elección local abierta. |
| `pc-s09-vigil-creed-form` | IGMR 68 | `required` (con alternativa `permitted` del Símbolo de los Apóstoles) | Profesión de fe (Credo) | Obligatoria en la solemnidad; queda abierta la elección entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s09-vigil-offertory-chant` | IGMR 74 | `permitted` | Canto para la presentación de los dones | Opción rubrical abierta (sin antífona propia impresa en el Misal); no se supone elección local. |
| `pc-s09-vigil-preface-and-ep` | IGMR 364, 365 a–d; *Ordo Missae*; propietario compartido | `required` (elección acoplada) | Prefacio de la Epifanía + Plegaria Eucarística compatible (Plegaria I con *Communicantes* propio, Plegaria II o Plegaria III; Plegaria IV excluida) | Prefacio propio acoplado con la Plegaria I (*Communicantes* propio), la Plegaria II (IGMR 365 b) o la Plegaria III (IGMR 365 c); la Plegaria IV queda excluida por IGMR 365 d. No se supone elección local. |
| `pc-s09-vigil-communion-chant` | IGMR 87 | `permitted` | Antífona de la Comunión (`*Claritas Dei illuminavit*`, `Ap 21, 23`; véase el propietario compartido) / cantos de comunión permitidos | Opción rubrical abierta entre cantos aprobados en EE. UU. o la antífona del Misal; no se supone elección local. |
| `pc-s09-vigil-solemn-blessing` | IGMR 90; *Ordo Missae*; propietario compartido | `permitted` | Ritos de conclusión — Bendición solemne facultativa n. 4 (*In Epiphania Domini*) | Enriquecimiento *ad libitum* de la bendición final (véase el propietario compartido); no se supone elección local. |

## 5. Inventario ordenado de los doce elementos propios

Claves canónicas ordenadas que sincronizan este manifiesto, `research/context.md`, `research/chronology-inputs.toml` y `proper-components.toml`:

| Orden | Clave de elemento | Unidad textual | Propietario | Cita / Identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido | `*Surge, Ierusalem*` (`Bar 5, 5`; véase el propietario compartido) |
| 2 | `collect` | Oración colecta | Propietario compartido | Íncipit `*Corda nostra, quaesumus, Domine*` (véase el propietario compartido) |
| 3 | `first-reading` | Primera lectura | Leccionario n. 20 (esta hoja) | `Is 60, 1-6` |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario n. 20 (esta hoja) | `Sal 71 (72), 1-2. 7-8. 10-11. 12-13` (Vg. 71, 2 fusiona hebr. 72, 1-2) |
| 5 | `second-reading` | Segunda lectura | Leccionario n. 20 (esta hoja) | `Ef 3, 2-3a. 5-6` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario n. 20 (esta hoja) | `Mt 2, 2` |
| 7 | `gospel` | Evangelio | Leccionario n. 20 (esta hoja) | `Mt 2, 1-12` |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido | Íncipit `*Suscipe, quaesumus, Domine, munera nostra*` (véase el propietario compartido) |
| 9 | `preface-of-the-epiphany` | Prefacio de la Epifanía | Propietario compartido | Prefacio propio de la Epifanía (véase el propietario compartido) |
| 10 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido | `*Claritas Dei illuminavit*` (`Ap 21, 23`; véase el propietario compartido) |
| 11 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido | Íncipit `*Sacra alimonia renovati*` (véase el propietario compartido) |
| 12 | `solemn-blessing-epiphany` | Bendición solemne de la Epifanía del Señor (facultativa) | Propietario compartido | *Benedictio sollemnis n. 4: In Epiphania Domini* (véase el propietario compartido) |
