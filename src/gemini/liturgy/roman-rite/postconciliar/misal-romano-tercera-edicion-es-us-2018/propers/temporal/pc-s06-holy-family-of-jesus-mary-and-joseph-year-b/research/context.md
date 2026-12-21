# Resolución de contexto — La Sagrada Familia de Jesús, María y José (`PC-S06-B`)

## 1. Modo de publicación e identidad

- **Modo de publicación:** Contrato posconciliar de tres documentos con **`appointed_text_completeness = "rights-limited"`** (etiqueta impresa derivada `Research PDF`, con compañeros `-synthesis` y `-homily`).
- **Independencia litúrgica y de proveedor:** Producción independiente de Google Gemini en español para los Estados Unidos (`es-US`) bajo `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/`. No importa ni adapta prosa de GPT, Claude ni del rito romano de 1962. Mantiene la arquitectura de secciones, los dieciocho elementos y las tres claves interpretativas de su contraparte inglesa de Gemini (`roman-missal-third-edition-en-us-2011`), redactando toda la prosa originalmente en español a partir de fuentes en latín, griego y español.
- **Público destinatario de la homilía:** asamblea parroquial hispana adulta en los Estados Unidos (`ustedes`).
- **Identificador permanente padre / clave de fórmula:** `PC-S06` / `PC-S06-B` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Slug completo de publicación:** `pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`.
- **Directorio canónico de esta hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`.
- **Edición-localidad y territorio:** `misal-romano-tercera-edicion-es-us-2018` — Diócesis de los Estados Unidos de América (`es-US`).
- **Propietario canónico compartido del formulario del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`.

---

## 2. Libros rectores, fecha civil, ciclos y resolución de la ocurrencia (`2026-12-27`)

- **Libros litúrgicos rectores:**
  1. *Missale Romanum, editio typica tertia* (2002) / *reimpressio emendata* (2008) — colación del formulario en el propietario compartido.
  2. *Misal Romano, tercera edición* para uso en las diócesis de los Estados Unidos de América (confirmado el 1 de julio de 2016, *Prot. n. 170/14*; obligatorio desde el 2 de diciembre de 2018; © 2014 USCCB–CEM; propios de EE. UU. © 2017 USCCB).
  3. *Ordo Lectionum Missae* (OLM), *editio typica altera* (1981), **n. 17** (*Sanctae Familiae Iesu, Mariae et Ioseph*, pp. impresas 13–14 / pp. de artefacto 67–68); *Leccionarios* I–III de la CEM (© 1987 CEPL–CEM), n. 17 (Año B).
  4. *Institutio Generalis Missalis Romani* (2002) / *Instrucción General del Misal Romano* (IGMR, USCCB); *Normae universales de anno liturgico et de calendario* (NUALC).
- **Fecha civil:** Domingo **27 de diciembre de 2026** (`2026-12-27`).
- **Resolución del año litúrgico y de los ciclos:**
  - Año litúrgico 2026–2027 (del I Domingo de Adviento `2026-11-29` al sábado `2027-11-27`; año civil final `Y = 2027`).
  - **Ciclo dominical:** `2027 mod 3 = 2` → **Año B** (coincide con `PC-S06-B`).
  - **Ciclo ferial independiente:** `Y = 2027` (impar) → **Ciclo I** (OLM *Praenotanda* nn. 65, 66 y 69; rige solo las ferias del Tiempo Ordinario).
- **Precedencia y herramienta computacional (`2026-12-27`):**
  - Salida literal sin editar de `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-27 --format json`:
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2026-12-27","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"holy-family","name":"The Holy Family of Jesus, Mary, and Joseph","origin":"temporal","rule":"Universal Norms 6: the Sunday within the octave of the Nativity","section":"seasonal"},{"key":"saint-john-apostle-evangelist","name":"Saint John, Apostle and Evangelist","origin":"fixed-date","rank":"Feast","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
  - Según las NUALC nn. 35 a y 59–60, La Sagrada Familia de Jesús, María y José es **Fiesta del Señor** (Tabla de los días litúrgicos, Parte II, **n. 5**), prevaleciendo sobre **San Juan, Apóstol y Evangelista** (fiesta, Parte II, **n. 7**), que se omite sin traslado ni conmemoración en 2026. Corroborado en el *Liturgical Calendar* 2027 de la USCCB (pp. 15–17; *Títulos litúrgicos* p. 54 impresa / PDF p. 56).

---

## 3. Inventario ordenado de los dieciocho elementos propios (`PC-S06-B`)

| Orden | Clave | Fase litúrgica | Unidad textual | Cita / Identificador | Propietario | Estado y ramas |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Ritos iniciales | Antífona de entrada | *Venerunt pastores festinantes* (`Lc 2, 16`; pista sin colación en el propietario compartido) | Propietario del Misal | `required` salvo canto aprobado (`pc-s06-b-entrance-chant`, IGMR 48); texto de estudio en Torres Amat. |
| — | *(Ordinario)* | Ritos iniciales | Acto penitencial / Aspersión y *Gloria* | IGMR nn. 51 y 53 | Ordinario | Acto penitencial o aspersión dominical (`pc-s06-b-penitential-or-sprinkling`); *Gloria* `required` (`pc-s06-b-gloria`). |
| 2 | `collect` | Ritos iniciales | Oración colecta | *Deus, qui praeclara nobis* (conclusión larga IGMR n. 54) | Propietario del Misal | `required`; texto retenido en el propietario compartido. |
| 3 | `first-reading-common` | Liturgia de la Palabra | Primera lectura (vía común) | `Eclo 3, 2-6. 12-14` (gr./EE. UU.) = `Eclo 3, 3-7. 14-17a` (OLM 1981 / Vg. / Torres Amat) | Leccionario n. 17 | `appointed alternative` — vía común principal (`pc-s06-b-reading-provision-path`). |
| 4 | `first-reading-year-b` | Liturgia de la Palabra | Primera lectura (vía Año B) | `Gn 15, 1-6; 21, 1-3` | Leccionario n. 17 | `appointed alternative` — vía facultativa Año B (`pc-s06-b-reading-provision-path`). |
| 5 | `responsorial-psalm-common` | Liturgia de la Palabra | Salmo responsorial (vía común) | `Sal 127 (128), 1-2. 3. 4-5` | Leccionario n. 17 | `appointed alternative` — vía común; opciones de IGMR 61 y salvedad mexicana vigentes (`pc-s06-b-responsorial-psalm-options`). |
| 6 | `responsorial-psalm-year-b` | Liturgia de la Palabra | Salmo responsorial (vía Año B) | `Sal 104 (105), 1b-2. 3-4. 5-6. 8-9` | Leccionario n. 17 | `appointed alternative` — vía facultativa Año B; opciones de IGMR 61 y salvedad mexicana vigentes. |
| 7 | `second-reading-common` | Liturgia de la Palabra | Segunda lectura (vía común, larga) | `Col 3, 12-21` | Leccionario n. 17 | `appointed alternative` — vía común íntegra (`pc-s06-b-reading-provision-path`). |
| 8 | `second-reading-common-short` | Liturgia de la Palabra | Segunda lectura (vía común, breve) | `Col 3, 12-17` | Leccionario n. 17 | `appointed alternative` — alternativa breve estadounidense (`pc-s06-b-second-reading-common-short`). |
| 9 | `second-reading-year-b` | Liturgia de la Palabra | Segunda lectura (vía Año B) | `Heb 11, 8. 11-12. 17-19` | Leccionario n. 17 | `appointed alternative` — vía facultativa Año B (`pc-s06-b-reading-provision-path`). |
| — | *(Ordinario)* | Liturgia de la Palabra | Secuencia | IGMR n. 64 | Ordinario | `not applicable` (`pc-s06-b-sequence`). |
| 10 | `acclamation-common` | Liturgia de la Palabra | Aclamación antes del Evangelio (vía común) | `Col 3, 15a. 16a` | Leccionario n. 17 | `appointed alternative` — vía común (`pc-s06-b-reading-provision-path`, IGMR 62). |
| 11 | `acclamation-year-b` | Liturgia de la Palabra | Aclamación antes del Evangelio (vía Año B) | `Heb 1, 1-2` | Leccionario n. 17 | `appointed alternative` — vía facultativa Año B (`pc-s06-b-reading-provision-path`, IGMR 62). |
| 12 | `gospel-long` | Liturgia de la Palabra | Evangelio (Año B, largo) | `Lc 2, 22-40` | Leccionario n. 17 | `appointed alternative` — forma larga (`pc-s06-b-gospel-form`). |
| 13 | `gospel-short` | Liturgia de la Palabra | Evangelio (Año B, breve) | `Lc 2, 22. 39-40` | Leccionario n. 17 | `appointed alternative` — forma breve OLM n. 17 (`pc-s06-b-gospel-form`). |
| — | *(Ordinario)* | Liturgia de la Palabra | Homilía, Credo y Oración universal | IGMR n. 68 | Ordinario | Homilía y Credo `required` en domingo (`pc-s06-b-creed-form`). |
| 14 | `prayer-over-the-offerings` | Liturgia Eucarística | Oración sobre las ofrendas | *Hostiam tibi placationis offerimus* (conclusión breve IGMR n. 77) | Propietario del Misal | `required`; texto retenido en el propietario compartido. |
| 15 | `prefaces-of-the-nativity` | Liturgia Eucarística | Prefacios de la Natividad I–III | Prefacios de la Natividad I–III (propietario compartido) | Propietario del Misal | `required` acoplados con Plegarias I (*Communicantes* propio), II o III; IV excluida (`pc-s06-b-preface-and-ep`, IGMR 365). |
| 16 | `communion-antiphon` | Rito de la Comunión | Antífona de la Comunión | *Deus noster in terris visus est* (`Bar 3, 38`; pista sin colación en el propietario compartido) | Propietario del Misal | `required` salvo canto aprobado (`pc-s06-b-communion-chant`, IGMR 87); texto de estudio en Torres Amat. |
| 17 | `prayer-after-communion` | Rito de la Comunión | Oración después de la Comunión | *Quos caelestibus reficis sacramentis* (conclusión breve IGMR n. 89) | Propietario del Misal | `required`; texto retenido en el propietario compartido. |
| 18 | `solemn-blessing-nativity` | Ritos de conclusión | Bendición solemne facultativa de Navidad | Bendición solemne n. 2 de Navidad (propietario compartido) | Propietario del Misal | `permitted` enriquecimiento *ad libitum* (`pc-s06-b-solemn-blessing`, IGMR 90). |
