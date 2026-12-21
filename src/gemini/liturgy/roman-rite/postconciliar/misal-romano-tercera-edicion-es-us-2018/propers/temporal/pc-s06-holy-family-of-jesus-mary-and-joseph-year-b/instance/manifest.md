# Manifiesto litúrgico de instancia — La Sagrada Familia de Jesús, María y José (`PC-S06-B`)

## 1. Identidad y anclas de registro

- **Proveedor:** `gemini` (producción independiente de Google Gemini en español para los Estados Unidos [`es-US`]; no toma prosa ni interpretaciones de GPT, Claude ni del rito romano de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de la edición-localidad:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Identificador permanente padre:** `PC-S06`
- **Clave permanente de fórmula:** `PC-S06-B`
- **Slug completo de publicación:** `pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`
- **Familia de calendario:** `temporal` (rito romano posconciliar)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md) — único responsable de la verificación del Misal para los años A, B y C, de los localizadores de testigos, del régimen de derechos, del color litúrgico y del estatuto de las piezas propias y estacionales. Esta hoja remite a ese propietario sin duplicar sus cuadros ni resúmenes de colación.
- **Integridad del texto señalado:** `rights-limited` (etiqueta canónica en exportación impresa: `Research PDF`)
- **Público destinatario de la homilía:** asamblea parroquial hispana adulta en los Estados Unidos (`es-US`, trato de *ustedes*)

## 2. Libros litúrgicos rectores, idioma, territorio y calendarios

- **Misales rectores:** *Missale Romanum, editio typica tertia* (2002) / *reimpressio emendata* (2008), y *Misal Romano, tercera edición* para uso en las diócesis de los Estados Unidos de América (confirmado el 1 de julio de 2016, *Prot. n. 170/14*; obligatorio desde el 2 de diciembre de 2018; © 2014 USCCB–CEM; propios de EE. UU. © 2017 USCCB) — verificación de edición, localizadores y límites de derechos en el propietario compartido del formulario.
- **Leccionario rector:** *Ordo Lectionum Missae* (OLM), *editio typica altera* (1981), **n. 17** (*Sanctae Familiae Iesu, Mariae et Ioseph*, pp. impresas 13–14 / pp. de artefacto 67–68); *Leccionarios* I–III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia del Episcopado Mexicano (© 1987 CEPL–CEM), empleados en español en las diócesis de los Estados Unidos bajo el **n. 17** (Año B, que reúne el ciclo común principal de cuatro piezas y el ciclo facultativo propio del Año B de cuatro piezas, la forma breve estadounidense de Colosenses `Col 3, 12-17` y las formas larga y breve del Evangelio de Lucas).
- **Idioma y territorio aprobados:** Español de los Estados Unidos (`es-US`), Diócesis de los Estados Unidos de América.
- **Calendarios rectores:** Calendario Romano General y Calendario Propio para las Diócesis de los Estados Unidos de América (*Liturgical Calendar for the Dioceses of the United States of America* 2027, apéndice español *Títulos litúrgicos*, p. impresa 54 / PDF p. 56).
- **Fecha de referencia (*as-of*):** `2026-12-20`.

## 3. Resolución de la ocurrencia fechada, ciclos y precedencia

- **Fecha civil solicitada:** Domingo **27 de diciembre de 2026** (`2026-12-27`).
- **Año litúrgico:** 2026–2027 (del I Domingo de Adviento `2026-11-29` al sábado `2027-11-27`; año civil final `Y = 2027`).
- **Tiempo y grado litúrgico:** Tiempo de Navidad (*Tempus Nativitatis*), dentro de la Octava de la Natividad; **Fiesta del Señor** — Tabla de los días litúrgicos, **Parte II, n. 5** (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 35 a y 59). Se celebra el domingo dentro de la Octava de Navidad (26–31 de diciembre) o el 30 de diciembre cuando no cae domingo en ese lapso (NUALC n. 35 a). Al caer la Natividad del Señor en viernes 25 de diciembre de 2026, el domingo 27 de diciembre de 2026 es el domingo dentro de la Octava.
- **Ciclos dominical y ferial del año litúrgico:** Ciclo dominical `2027 mod 3 = 2` → **Año B** (coincide exactamente con `PC-S06-B`); ciclo ferial independiente `Y = 2027` (impar) → **Ciclo I** (OLM *Praenotanda* nn. 65, 66 y 69; rige únicamente las ferias del Tiempo Ordinario y no los domingos ni el Tiempo de Navidad).
- **Resultado de ocurrencia y precedencia (`2026-12-27`):**
  - Salida literal sin editar de `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-27 --format json`:
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2026-12-27","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"holy-family","name":"The Holy Family of Jesus, Mary, and Joseph","origin":"temporal","rule":"Universal Norms 6: the Sunday within the octave of the Nativity","section":"seasonal"},{"key":"saint-john-apostle-evangelist","name":"Saint John, Apostle and Evangelist","origin":"fixed-date","rank":"Feast","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
  - La herramienta computacional deja deliberadamente sin jerarquizar ambas candidatas (`ranked = false`, `appointed = null`). La precedencia se resuelve a partir de las NUALC verificadas en latín (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`, nn. 35 a y 59–60): **La Sagrada Familia de Jesús, María y José** es **Fiesta del Señor** (Tabla de los días litúrgicos, Parte II, **n. 5**), por lo cual prevalece sobre **San Juan, Apóstol y Evangelista** (fiesta del Calendario Romano General, Parte II, **n. 7**). San Juan queda **omitido** en 2026 sin traslado ni conmemoración.
  - Corroborado mediante los pasajes verificados del *Liturgical Calendar for the Dioceses of the United States of America* 2027 (`christmas-handbook-pc-christmas-time-2026-2027`, pp. 15–17: `"Holy Family Sunday 27 December (17, with the Year B alternative), so Saint John is not kept"`) y 2026 (`christmas-handbook-pc-december-2026`). La página en español de la USCCB para el 27 de diciembre de 2026 (`https://bible.usccb.org/es/bible/lecturas/122726.cfm`) no obra almacenada localmente y se remite directamente al lector junto con la salvedad oficial de la USCCB respecto al salmo responsorial del *Leccionario* mexicano.
- **Color litúrgico:** Propiedad del registro compartido del formulario del Misal (`../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`; IGMR 346 sin extracción local).

## 4. Universo de ramas semánticas, selecciones resueltas y opciones abiertas

Estados controlados conforme a `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted` y `not applicable`. Los identificadores de rama de esta tabla concuerdan uno a uno con `sections/80-resolucion-liturgica.tex`.

| ID de rama | Autoridad y disparador | Estado controlado | Unidades afectadas | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s06-b-sanctoral-collision` | NUALC nn. 35 a, 59–60; *Liturgical Calendar* USCCB 2027 pp. 15–17 | `omitted` | San Juan, Apóstol y Evangelista (`12-27`, fiesta, n. 7) | Desplazada por La Sagrada Familia (Fiesta del Señor, n. 5) el domingo 27 de diciembre de 2026; omitida sin conmemoración ni traslado. |
| `pc-s06-b-entrance-chant` | IGMR n. 48; propietario compartido | `permitted` | Antífona de entrada (pista `Lc 2, 16`) / opciones de canto aprobadas | Elección rubrical abierta entre las opciones cantadas aprobadas en EE. UU. o la recitación de la antífona del Misal (pista sin colación y texto retenido en el propietario compartido); sin elección local presupuesta. |
| `pc-s06-b-penitential-or-sprinkling` | IGMR n. 51; propietario compartido | `permitted` | Acto penitencial (formas A/B/C) o rito dominical de bendición y aspersión del agua | Elección abierta; por celebrarse en domingo (27 de diciembre de 2026), el rito dominical de aspersión puede sustituir al acto penitencial (IGMR n. 51). Sin elección local presupuesta. |
| `pc-s06-b-gloria` | IGMR n. 53 | `required` | *Gloria in excelsis Deo* | Obligatorio tanto por Fiesta del Señor como por domingo fuera de Adviento y Cuaresma. |
| `pc-s06-b-reading-provision-path` | OLM (1981) n. 17, pp. 13–14; Leccionario n. 17; Calendarios USCCB 2019, 2023, 2024 y 2027 | `appointed alternative` | Cuatro piezas previas al Evangelio en dos vías completas: **vía común principal** (`Eclo 3, 2-6. 12-14` [Vg. `3, 3-7. 14-17a`] / `Sal 127 (128), 1-2. 3. 4-5` / `Col 3, 12-21` / `Col 3, 15a. 16a`) frente a **vía facultativa del Año B** (`Gn 15, 1-6; 21, 1-3` / `Sal 104 (105), 1b-2. 3-4. 5-6. 8-9` / `Heb 11, 8. 11-12. 17-19` / `Heb 1, 1-2`) | Ambas vías legítimas de cuatro piezas se estudian íntegramente y se mantienen diferenciadas a lo largo de los tres documentos; sin elección parroquial presupuesta. |
| `pc-s06-b-second-reading-common-short` | Leccionario n. 17; OLM *Praenotanda* n. 80; Calendarios USCCB 2019 y 2023 | `appointed alternative` | Segunda lectura común: forma larga (`second-reading-common`, `Col 3, 12-21`) frente a forma breve estadounidense (`second-reading-common-short`, `Col 3, 12-17`) | Ambas formas figuran como elementos explícitos; la forma breve omite el código doméstico (`vv. 18-21`: esposas, esposos, hijos, padres). Sin elección local presupuesta. |
| `pc-s06-b-responsorial-psalm-options` | IGMR n. 61; salvedad USCCB sobre el *Leccionario* mexicano | `appointed alternative` | Salmos responsoriales propios (`Sal 127 (128)` o `Sal 104 (105)`) frente a opciones del *Graduale* o salmos comunes del tiempo | Ambos salmos propios se estudian íntegramente; las opciones del *Graduale* o salmos comunes estacionales (IGMR n. 61) y la redacción parroquial del salterio mexicano quedan abiertos. |
| `pc-s06-b-sequence` | IGMR n. 64 | `not applicable` | Secuencia | No corresponde secuencia en la Fiesta de la Sagrada Familia. |
| `pc-s06-b-gospel-form` | OLM (1981) n. 17 y *Praenotanda* n. 80; Leccionario n. 17; Calendario USCCB 2024 | `appointed alternative` | Evangelio del Año B: forma larga (`gospel-long`, `Lc 2, 22-40`) frente a forma breve (`gospel-short`, `Lc 2, 22. 39-40`) | Ambas formas señaladas figuran explícitamente; la forma breve omite la ley del primogénito y las tórtolas (`vv. 23-24`), el *Nunc dimittis* y la profecía de Simeón (`vv. 25-35`) y el testimonio de Ana (`vv. 36-38`). Sin elección local presupuesta. |
| `pc-s06-b-creed-form` | IGMR n. 68 | `required` (con alternativa `permitted` del Símbolo de los Apóstoles) | Profesión de fe (Credo) | Obligatoria el **domingo** 27 de diciembre de 2026 (IGMR n. 68; en la ocurrencia ferial del 30 de diciembre la fiesta omite el Credo); elección abierta entre el Símbolo niceno-constantinopolitano y el de los Apóstoles. |
| `pc-s06-b-offertory-chant` | IGMR n. 74 | `permitted` | Canto del ofertorio | Elección rubrical abierta (sin antífona propia impresa en el Misal); sin elección local presupuesta. |
| `pc-s06-b-preface-and-ep` | IGMR nn. 364 y 365 a–d; propietario compartido | `required` (elección acoplada) | Prefacios de la Natividad I–III + Plegaria Eucarística compatible (I con *Communicantes* propio de la Octava, II o III; Plegaria IV excluida) | Elección acoplada entre los Prefacios I, II o III con la Plegaria Eucarística I (*Communicantes* de la Octava), II (IGMR 365 b) o III (IGMR 365 c); la Plegaria IV queda excluida por IGMR 365 d (localizadores y derechos en el propietario compartido). |
| `pc-s06-b-communion-chant` | IGMR n. 87; propietario compartido | `permitted` | Antífona de la Comunión (pista `Bar 3, 38`) / cantos eucarísticos aprobados | Elección abierta entre los cantos aprobados o la recitación de la antífona del Misal (pista sin colación y texto retenido en el propietario compartido); sin elección local presupuesta. |
| `pc-s06-b-solemn-blessing` | IGMR n. 90; propietario compartido | `permitted` | Ritos de conclusión — Bendición solemne facultativa n. 2 de Navidad | Enriquecimiento facultativo *ad libitum* de la bendición final (localizadores y derechos en el propietario compartido); sin elección local presupuesta. |

## 5. Inventario ordenado de los dieciocho elementos propios

Claves canónicas ordenadas que sincronizan este manifiesto, `research/context.md`, `research/chronology-inputs.toml` y `proper-components.toml`:

| Orden | Clave del elemento | Unidad textual | Propietario | Cita / Identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario del Misal | *Venerunt pastores festinantes* (`Lc 2, 16`; pista sin colación y texto retenido en el propietario compartido) |
| 2 | `collect` | Oración colecta | Propietario del Misal | *Deus, qui praeclara nobis* (texto retenido; conclusión larga IGMR n. 54; propietario compartido) |
| 3 | `first-reading-common` | Primera lectura (vía común) | Leccionario n. 17 (esta hoja) | `Eclo 3, 2-6. 12-14` (gr./EE. UU.) = `Eclo 3, 3-7. 14-17a` (OLM 1981 / Vg. / Torres Amat) |
| 4 | `first-reading-year-b` | Primera lectura (vía facultativa Año B) | Leccionario n. 17 (esta hoja) | `Gn 15, 1-6; 21, 1-3` |
| 5 | `responsorial-psalm-common` | Salmo responsorial (vía común) | Leccionario n. 17 (esta hoja) | `Sal 127 (128), 1-2. 3. 4-5` (Vg. `127` / hebr. `128`, sin desplazamiento de versículos) |
| 6 | `responsorial-psalm-year-b` | Salmo responsorial (vía facultativa Año B) | Leccionario n. 17 (esta hoja) | `Sal 104 (105), 1b-2. 3-4. 5-6. 8-9` (Vg. `104` / hebr. `105`, sin desplazamiento de versículos) |
| 7 | `second-reading-common` | Segunda lectura (vía común, forma larga) | Leccionario n. 17 (esta hoja) | `Col 3, 12-21` |
| 8 | `second-reading-common-short` | Segunda lectura (vía común, forma breve) | Leccionario n. 17 (esta hoja) | `Col 3, 12-17` (alternativa breve señalada en EE. UU.) |
| 9 | `second-reading-year-b` | Segunda lectura (vía facultativa Año B) | Leccionario n. 17 (esta hoja) | `Heb 11, 8. 11-12. 17-19` |
| 10 | `acclamation-common` | Aclamación antes del Evangelio (vía común) | Leccionario n. 17 (esta hoja) | `Col 3, 15a. 16a` |
| 11 | `acclamation-year-b` | Aclamación antes del Evangelio (vía facultativa Año B) | Leccionario n. 17 (esta hoja) | `Heb 1, 1-2` |
| 12 | `gospel-long` | Evangelio (Año B, forma larga) | Leccionario n. 17 (esta hoja) | `Lc 2, 22-40` |
| 13 | `gospel-short` | Evangelio (Año B, forma breve) | Leccionario n. 17 (esta hoja) | `Lc 2, 22. 39-40` (alternativa breve señalada en OLM n. 17) |
| 14 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario del Misal | *Hostiam tibi placationis offerimus* (texto retenido; conclusión breve IGMR n. 77; propietario compartido) |
| 15 | `prefaces-of-the-nativity` | Prefacios de la Natividad I–III | Propietario del Misal | Prefacios propios de la Octava de Navidad I–III con Plegarias I–III (propietario compartido) |
| 16 | `communion-antiphon` | Antífona de la Comunión | Propietario del Misal | *Deus noster in terris visus est* (`Bar 3, 38` [LXX Rahlfs `3, 37`; Swete `3, 38`]; pista sin colación y texto retenido en el propietario compartido) |
| 17 | `prayer-after-communion` | Oración después de la Comunión | Propietario del Misal | *Quos caelestibus reficis sacramentis* (texto retenido; conclusión breve IGMR n. 89; propietario compartido) |
| 18 | `solemn-blessing-nativity` | Bendición solemne facultativa de Navidad | Propietario del Misal | *Benedictio sollemnis n. 2: In Nativitate Domini* (facultativa; texto retenido en el propietario compartido) |
