# Manifiesto de instancia litúrgica — La Natividad del Señor: Misa de la Vigilia (`PC-S05-ABC-VIGIL`)

## 1. Identidad y anclajes de registro

- **Proveedor:** `gemini` (producción independiente de Google Gemini en tres documentos en español `es-US`; redactada nativamente en español sin tomar prosa ni interpretaciones de `gpt`, `claude` ni del rito romano de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de edición-territorio:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md), [`occurrences-2027.md`](../../../registry/occurrences-2027.md))
- **Identificador permanente padre:** `PC-S05`
- **Clave permanente de fórmula:** `PC-S05-ABC-VIGIL`
- **Slug completo de publicación:** `pc-s05-nativity-of-the-lord-abc-vigil`
- **Familia de calendario:** `temporal` (rito romano posconciliar)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) — único propietario de la colación del Misal, límites de la edición típica de 2002/2008, sumas de comprobación, auditoría de derechos y testigos latinos de dominio público colacionados para las cuatro Misas de Navidad. Esta hoja remite a ese propietario y no duplica su aparato de colación del Misal.
- **Integridad del texto señalado:** `rights-limited` (rótulo canónico al exportar PDF: `Research PDF`)
- **Público solicitado para la homilía:** `asamblea parroquial hispana adulta en los Estados Unidos`

## 2. Ediciones rectoras, lengua, territorio y calendarios

- **Ediciones rectoras del Misal:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), y *Misal Romano, tercera edición* para las diócesis de los Estados Unidos (confirmado el 1 de julio de 2016, *Prot. n. 170/14*; obligatorio desde el 2 de diciembre de 2018; © 2014 USCCB y Conferencia del Episcopado Mexicano [CEM]; propios y adaptaciones de EE. UU. © 2017 USCCB) — colación del Misal y límites de derechos en el propietario compartido.
- **Leccionario rector:** *Ordo Lectionum Missae* (OLM), *editio typica altera* (1981), **n. 13** (*Ad Missam in vigilia*, invariable en los años A, B y C); *Leccionario* I–III de la Comisión Episcopal de Pastoral Litúrgica (CEPL) de la CEM (© 1987, 5.ª ed. 2004), utilizado en español en las diócesis de los Estados Unidos (**n. 13**), con la salvedad constante de la USCCB respecto a que los salmos responsoriales publicados en español proceden del *Leccionario* mexicano y las parroquias pueden emplear otro texto aprobado.
- **Lengua aprobada y territorio:** Español estadounidense (`es-US`, trato pastoral y expositivo en *ustedes*), Diócesis de los Estados Unidos de América.
- **Calendarios rectores:** Calendario Romano General y Calendario Propio para las Diócesis de los Estados Unidos de América (*Liturgical Calendar for the Dioceses of the United States of America* 2026 y 2027, con el apéndice *Títulos litúrgicos*, 2027 p. 54).
- **Fecha de referencia (*as-of*):** `2026-12-20`.

## 3. Resolución fechada de ocurrencia, ciclo y precedencia

- **Fecha civil solicitada:** Tarde del jueves 24 de diciembre de 2026 (`2026-12-24`, Misa vespertina de la Vigilia de la solemnidad celebrada el viernes 25 de diciembre de 2026)
- **Año litúrgico:** 2026–2027 (del I Domingo de Adviento, `2026-11-29`, al sábado `2027-11-27`; año civil de cierre `Y = 2027`)
- **Tiempo y grado litúrgico:** Umbral entre la feria privilegiada de Adviento (`2026-12-24` por la mañana) y la apertura del Tiempo de Navidad — Solemnidad del Señor (*In Nativitate Domini*), Tabla de los días litúrgicos, Parte I, puesto 2 (NUALC nn. 11, 32–35 y 59); día de precepto en los Estados Unidos.
- **Ciclo dominical del Leccionario:** `2027 mod 3 = 2` → **Año B** (no varía en la Natividad del Señor: las cuatro Misas navideñas son invariables en los años A, B y C, marcadas `ABC`).
- **Ciclo ferial independiente:** `Y = 2027` (impar) → **Ciclo I** (OLM *Praenotanda* nn. 65 y 69; no rige en solemnidades).
- **Forma de Misa y contexto ritual:** Misa propia de la vigilia (*Ad Missam in vigilia*, Leccionario n. 13), celebrada la tarde del jueves 24 de diciembre de 2026, antes o después de las Primeras Vísperas de la Natividad (NUALC n. 11; *Missale Romanum* 2002). Distinta de la Misa matutina del 24 de diciembre (`advent-december-24`) y de los otros tres formularios de Navidad (Noche n. 14, Aurora n. 15, Día n. 16).
- **Salida literal del motor de calendario (`tools/tpt calendar-days`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-24 --format json`:
    `{"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2026-12-24","days":[{"appointed":"advent-december-24","calendar":"postconciliar","candidates":[{"key":"advent-december-24","name":"24 December, Morning Mass","origin":"temporal","rule":"24 December, a weekday of Advent from 17 to 24 December","section":"seasonal"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":true,"season":"advent","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}` (corresponde a la Misa matutina del 24 de diciembre antes de la celebración vespertina de la Vigilia).
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json`:
    `{"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2026-12-25","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"nativity","name":"The Nativity of the Lord","origin":"temporal","rule":"25 December","section":"seasonal"},{"key":"nativity-lord","name":"The Nativity of the Lord","origin":"fixed-date","rank":"Solemnity","rule":"the calendar's own index pins this mass to this month and day","section":"christological"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}` (`ranked = false`, `appointed = null` por entradas duplicadas no jerarquizadas en el índice local del motor).
- **Confirmación en testigo oficial del calendario:** `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artefacto pp. 15–17) confirma sin impedimento la Solemnidad de la Natividad del Señor como día de precepto el viernes 25 de diciembre de 2026 (Tabla de los días litúrgicos, Parte I, puesto 2), con sus cuatro Misas (Vigilia n. 13, Noche n. 14, Aurora n. 15, Día n. 16), y distingue la Misa matutina del 24 de diciembre de la Misa vespertina de la Vigilia. No concurre ninguna celebración del santoral el 24 ni el 25 de diciembre.
- **Límite documental `bible.usccb.org/es`:** La página diaria `https://bible.usccb.org/es/bible/lecturas/122426.cfm` no está almacenada localmente en el entorno sin conexión; las lecturas se verifican en OLM n. 13 y se remite al lector al portal oficial de la USCCB manteniendo la salvedad sobre el salmo responsorial del *Leccionario* mexicano.

## 4. Universo semántico de ramas, selecciones resueltas y opciones abiertas

Estados controlados según `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| ID de rama | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s05-vigil-timing-vs-morning` | NUALC n. 11; *Missale Romanum* 2002 (*Ad Missam in vigilia*); USCCB Calendar 2027 pp. 15–16 | `conditional` | Misa matutina del 24 dic. (`advent-december-24`) frente a Misa vespertina de la Vigilia (`PC-S05-ABC-VIGIL`) | Las Misas matutinas del 24 de diciembre usan la feria tardía de Adviento; las celebraciones vespertinas del 24 de diciembre (antes o después de las Primeras Vísperas) usan `PC-S05-ABC-VIGIL`. |
| `pc-s05-vigil-mass-form-selection` | *Missale Romanum* 2002; OLM (1981) nn. 13–16; USCCB Calendar 2027 | `appointed alternative` | Cuatro formularios navideños (Vigilia n. 13, Noche n. 14, Aurora n. 15, Día n. 16) | Esta hoja estudia íntegramente la Misa de la Vigilia (`PC-S05-ABC-VIGIL`, n. 13); eventuales intercambios pastorales permitidos por normas locales quedan fuera del texto resuelto aquí. |
| `pc-s05-vigil-entrance-chant` | IGMR n. 48 (adaptación EE. UU.) | `permitted` | Antífona de entrada (*Hodie scietis*) / cantos aprobados | Elección abierta entre las cuatro opciones cantadas aprobadas en EE. UU. o la antífona del Misal (testigo latino colacionado en el propietario compartido). |
| `pc-s05-vigil-penitential-act` | IGMR n. 51; *Ordo Missae* nn. 3–6 | `permitted` | Acto penitencial (formas A, B o C) | Elección abierta entre las tres formas del acto penitencial (jueves por la tarde; el rito dominical de aspersión no aplica). |
| `pc-s05-vigil-gloria` | IGMR n. 53 | `required` | *Gloria in excelsis* | Obligatorio en la solemnidad de la Natividad del Señor, incluida su Misa de la Vigilia. |
| `pc-s05-vigil-first-second-readings` | OLM (1981) n. 13; *Leccionario* n. 13 | `required` | Primera lectura (`Is 62, 1-5`) y Segunda lectura (`Hch 13, 16-17. 22-25`) | Forma única obligatoria para cada lectura (sin forma breve ni alternativa). |
| `pc-s05-vigil-responsorial-psalm` | IGMR n. 61; OLM (1981) n. 13; salvedad USCCB sobre *Leccionario* mexicano | `required` (con opciones cantadas `permitted`) | Salmo responsorial (`Sal 88 [89], 4-5. 16-17. 27. 29`) | Salmo primario estudiado íntegramente; la antífona exacta y eventuales opciones estacionales o del *Graduale* se comprueban en el *Leccionario* oficial. |
| `pc-s05-vigil-sequence` | IGMR n. 64 | `not applicable` | Secuencia | No hay secuencia señalada para la Natividad del Señor. |
| `pc-s05-vigil-gospel-form` | OLM (1981) *Praenotanda* n. 80 (*Circa formam longiorem vel breviorem*) y n. 13; *Leccionario* n. 13 | `appointed alternative` | Evangelio forma larga (`Mt 1, 1-25`) frente a forma breve (`Mt 1, 18-25`) | **Ambas formas tratadas explícitamente** como elementos separados (`gospel-long` y `gospel-short`); la elección pastoral entre la genealogía completa (`1, 1-25`) y el anuncio a José (`1, 18-25`) permanece abierta conforme al criterio pastoral de OLM n. 80. |
| `pc-s05-vigil-creed-form` | IGMR n. 68 | `required` (con alternativa `permitted` del Símbolo de los Apóstoles) | Profesión de fe | Obligatoria en solemnidad; elección abierta entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s05-vigil-offertory-chant` | IGMR n. 74 | `permitted` | Canto del ofertorio | Elección abierta (sin antífona propia impresa en el Misal). |
| `pc-s05-vigil-preface-and-ep` | IGMR nn. 79, 364, 365 a–d; *Ordo Missae* n. 86; propietario compartido | `required` (elección acoplada) | Prefacios I–III de la Natividad (`postconciliar:preface:nativity-1..3`) + Plegaria Eucarística compatible | Elección acoplada de uno de los tres Prefacios de Navidad con la Plegaria Eucarística I (Canon Romano con *Communicantes* propio de Navidad), II o III; Plegaria Eucarística IV excluida (IGMR 365 d). |
| `pc-s05-vigil-communion-chant` | IGMR n. 87 | `permitted` | Antífona de la Comunión (*Revelabitur gloria Domini*) / cantos aprobados | Elección abierta entre las opciones cantadas aprobadas en EE. UU. o la antífona del Misal (testigo latino colacionado en el propietario compartido). |
| `pc-s05-vigil-solemn-blessing` | IGMR n. 90; *Benedictiones in fine Missae* n. 2; propietario compartido | `permitted` | Ritos de conclusión — Bendición solemne facultativa n. 2 (*In Nativitate Domini*) | Enriquecimiento facultativo *ad libitum* de la bendición final; texto retenido en el libro de altar. |

## 5. Inventario ordenado de los trece elementos del propio

Claves de elementos sincronizadas con `research/context.md`, `research/chronology-inputs.toml` y `proper-components.toml`:

| Orden | Clave de elemento | Unidad textual | Propietario | Cita / Identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido del Misal | *Hodie scietis* (adaptación de `Ex 16, 6-7`; latín de dominio público colacionado) |
| 2 | `collect` | Oración colecta | Propietario compartido del Misal | *Deus, qui nos redemptionis* (cuerpo moderno retenido; conclusión larga, IGMR 54) |
| 3 | `first-reading` | Primera lectura | Leccionario n. 13 (esta hoja) | `Is 62, 1-5` |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario n. 13 (esta hoja) | `Sal 88 (89), 4-5. 16-17. 27. 29` (Vulgata `88` = hebreo `89`) |
| 5 | `second-reading` | Segunda lectura | Leccionario n. 13 (esta hoja) | `Hch 13, 16-17. 22-25` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario n. 13 / Propietario compartido | *Crastina die delebitur* (no bíblica; latín de dominio público colacionado) |
| 7 | `gospel-long` | Evangelio (forma larga) | Leccionario n. 13 (esta hoja) | `Mt 1, 1-25` |
| 8 | `gospel-short` | Evangelio (forma breve) | Leccionario n. 13 (esta hoja) | `Mt 1, 18-25` |
| 9 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido del Misal | *Tanto nos, Domine* (latín de dominio público colacionado; conclusión breve, IGMR 77) |
| 10 | `prefaces-of-nativity` | Prefacios I–III de la Natividad del Señor | Propietario compartido del Misal | `postconciliar:preface:nativity-1`, `-2`, `-3` (textos modernos retenidos) |
| 11 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido del Misal | *Revelabitur gloria Domini* (adaptación de `Is 40, 5` LXX; latín de dominio público colacionado) |
| 12 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido del Misal | *Da nobis, quaesumus, Domine* (cuerpo moderno retenido; conclusión breve, IGMR 89) |
| 13 | `solemn-blessing-nativity` | Bendición solemne facultativa de la Natividad del Señor | Propietario compartido del Misal | *In Nativitate Domini*, n. 2 (`postconciliar:2002:solemn-blessings:2`, facultativa; texto retenido) |
