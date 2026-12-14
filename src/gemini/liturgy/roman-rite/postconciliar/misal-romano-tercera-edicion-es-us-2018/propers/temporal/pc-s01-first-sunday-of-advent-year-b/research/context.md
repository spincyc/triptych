# Contexto e inventario textual completo — I Domingo de Adviento, Año B (`PC-S01-B`)

## 1. Modo de publicación, idioma y límites de alcance

- **Identidad canónica:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-b`
- **Proveedor:** `gemini`
- **Hoja canónica:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-b`
- **Idioma y audiencia:** Español para los católicos hispanos de los Estados Unidos (`es-US`, tratamiento de *ustedes*, sin formas de *vosotros* fuera de citas textuales de testigos históricos como Torres Amat); la homilía se dirige a una asamblea parroquial adulta hispana en los Estados Unidos.
- **Contrato documental:** Contrato de tres documentos (`guidance/liturgy/propers-three-documents.md`; `proper-components.toml` esquema 2; tipo documental `proper-study-v1`; `format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v4"`).
- **Tres documentos desde un solo propietario:** Estudio completo (`main.tex`, ID base), estudio conciso / síntesis (`synthesis.tex`, `-synthesis`) y homilía (`homily.tex`, `-homily`).
- **Relación con la edición inglesa de Gemini (`roman-missal-third-edition-en-us-2011`):** Conforme a `guidance/liturgy/postconciliar-propers.md` («Published text in Spanish (es-US)») y el expediente de traspaso `.scratch/phase2/handoffs/pc-s01-first-sunday-of-advent-year-b.md`, esta edición lee únicamente los registros de investigación del homólogo inglés como pistas que se vuelven a verificar en sus fuentes originales, conserva su arquitectura de componentes, claves de elementos y claves de interpretaciones, y redacta los tres documentos de forma íntegramente nativa en español sin leer, traducir ni parafrasear la prosa de la edición inglesa.
- **Integridad de textos asignados:** `appointed_text_completeness = "rights-limited"`, conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` y `guidance/liturgy/postconciliar-propers.md`.

## 2. Identidad de registro, libros rectores y propiedad compartida

| Campo | Valor resuelto |
| --- | --- |
| **Título litúrgico oficial** | **I Domingo de Adviento** (*Dominica I Adventus*), según *Títulos litúrgicos* del apéndice en español del calendario USCCB 2027 (p. 54 impresa / p. 56 PDF; `liturgical-spanish-us-rights-v1.toml` `[celebration_titles]`). La página de lecturas en español de la USCCB titula el día «Primer Domingo de Adviento» (citado solo como encabezado propio de esa página). |
| **ID permanente padre / fórmula** | `PC-S01` (`pc-s01-first-sunday-of-advent`) / `PC-S01-B` |
| **Slug completo** | `pc-s01-first-sunday-of-advent-year-b` |
| **Edición-región** | `misal-romano-tercera-edicion-es-us-2018` (`es-US`, diócesis de los Estados Unidos de América) |
| **Misal típico latino** | *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) |
| **Misal vernáculo rector** | *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; textos propios y adaptaciones © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018; designador `roman-missal-es-us-2018`; fila de adquisición `misal-romano-spanish-us-2018`, sin ejemplar en este repositorio) |
| **Leccionario rector** | *Ordo lectionum Missae*, *editio typica altera* (1981), n. 2; *Leccionarios* I, II y III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia del Episcopado Mexicano (© 1987, 5.ª ed. septiembre de 2004), n. 2, publicados por la USCCB en `https://bible.usccb.org/es/bible/lecturas/112926.cfm` (sin reproducción de texto; con advertencia de que el salmo responsorial impreso allí es el del *Leccionario* mexicano y una parroquia puede usar otro texto aprobado) |
| **Texto bíblico de estudio en español** | Félix Torres Amat, *La Sagrada Biblia* (Barcelona: Montaner y Simón, 1883–1884; transcripción Emendatio CC0 rastreada en `src/sources/`), dominio público, conservando su ortografía original de 1884 y la numeración de la Vulgata; todos los versículos asignados están disponibles íntegramente |
| **Registro de edición-región** | `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/registry/` (`README.md`, `formula-dispositions.md`, `occurrences-2026.md`) |
| **Propietario compartido del Misal** | `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md` |
| **Rango litúrgico** | Domingo de Adviento — Tabla de los días litúrgicos, Parte I, puesto 2 (NUALC n. 59) |

## 3. Ocurrencia civil y resolución del ciclo (`2026-11-29`)

- El domingo **29 de noviembre de 2026** es el domingo más cercano al 30 de noviembre (NUALC n. 40) y abre el **Año litúrgico 2027** (`2026-11-29` a `2027-11-27`).
- **Ciclo dominical:** `2027 mod 3 = 2` → **Año B** (coincide con el objetivo `PC-S01-B`).
- **Ciclo ferial independiente:** `2027` (impar) → **Ciclo I** (rige únicamente las ferias del Tiempo Ordinario según OLM *Praenotanda* nn. 65 y 69).
- **Precedencia:** Puesto 2 de la Parte I (NUALC n. 59); ninguna memoria ni fiesta coincide el 29 de noviembre en el calendario general ni en el propio de los Estados Unidos, y cualquier solemnidad concurrente se trasladaría sin conmemoración (NUALC n. 60; IGMR n. 355).
- **Verificación:** Corroborado en los pasajes `principal-celebrations-and-cycles` de los calendarios USCCB 2026 y 2027, en `occurrences-2026.md` y en el aviso de `liturgical-spanish-us-rights-v1.toml`.

## 4. Terminología litúrgica, citas bíblicas y régimen de derechos (`es-US`)

- **Nombres de las partes de la Misa** (`src/sources/inventories/liturgical-terms-es-us-v1.toml`): *Antífona de entrada*, *Oración colecta*, *Primera lectura*, *Salmo responsorial*, *Segunda lectura*, *Aclamación antes del Evangelio*, *Evangelio*, *Oración sobre las ofrendas*, *Prefacio*, *Antífona de la Comunión*, *Oración después de la Comunión*, *Bendición solemne*, *Homilía*.
- **Estilo español de cita bíblica y salmos:** Coma entre capítulo y versículo, punto entre versículos o grupos dentro del mismo capítulo, punto y coma entre capítulos (`Is 63, 16b-17. 19b; 64, 2b-7`; `1 Co 1, 3-9`; `Mc 13, 33-37`), y doble numeración en los salmos nombrando el sistema (`Sal 79 (80), 2ac y 3b. 15-16. 18-19`; `Sal 24 (25), 1-3`; `Sal 84 (85), 8`; `Sal 84 (85), 13`).
- **Derechos del *Misal Romano* y *Leccionario*:** Cada oración del Misal se presenta solo por su íncipit latino de la *editio typica* (*Da, quaesumus, omnipotens Deus*; *Suscipe, quaesumus, Domine*; *Prosint nobis*) acompañado de una descripción original en español de lo que pide; no se reproduce ni se reconstruye el texto español del *Misal* ni del *Leccionario*, ni se compone ni traduce texto alguno para oración vocal.
- **Disponibilidad de Torres Amat:** Los cuatro archivos de texto por versículos rastreados en `src/sources/` (`21-salmos`, `27-isaias`, `48-marcos`, `53-1-corintios`) contienen íntegramente todos los versículos asignados (`Sal 24, 1-3`; `Is 63, 16-17; 64, 1. 3-8`; `Sal 79, 2-4. 15-16. 18-19`; `1 Co 1, 3-9`; `Sal 84, 8. 13`; `Mc 13, 33-37`), sin lagunas.

## 5. Inventario ordenado de elementos asignados y variantes

1. `entrance-antiphon` — **Antífona de entrada** (*Ad te levavi*, `Sal 24 (25), 1-3`; `branch-entrance-chant`, IGMR n. 48).
2. `collect` — **Oración colecta** (*Da, quaesumus, omnipotens Deus*; sin *Gloria*, `branch-gloria` `omitted`, IGMR n. 53).
3. `first-reading` — **Primera lectura** (`Is 63, 16b-17. 19b; 64, 2b-7` [Vulgata/Torres Amat: `Is 63, 16b-17; 64, 1. 3b-8`]; nota explícita sobre `64, 2b` vs. `64, 2`).
4. `responsorial-psalm` — **Salmo responsorial** (`Sal 79 (80), 2ac y 3b. 15-16. 18-19`, R. `v. 4`; `branch-responsorial-psalm`, IGMR n. 61; salmos comunes `Sal 24 (25)` y `Sal 84 (85)`; advertencia del salterio mexicano en la página de la USCCB).
5. `second-reading` — **Segunda lectura** (`1 Co 1, 3-9`).
6. `gospel-acclamation` — **Aclamación antes del Evangelio** (*Ostende nobis, Domine*, `Sal 84 (85), 8`; `branch-gospel-acclamation`, IGMR n. 62; `branch-sequence` `not applicable`, IGMR n. 64).
7. `gospel` — **Evangelio** (`Mc 13, 33-37`, precedido por el versículo omitido `Mc 13, 32`; sigue la Homilía, el *Credo* [`branch-creed`, IGMR n. 68] y la Oración universal).
8. `prayer-over-the-offerings` — **Oración sobre las ofrendas** (*Suscipe, quaesumus, Domine*; `branch-offertory-chant`, IGMR n. 74).
9. `preface` — **Prefacio** (Prefacio de Adviento; `branch-preface-eucharistic-prayer`: PE I–III permitidas, PE IV omitida por IGMR n. 365d).
10. `communion-antiphon` — **Antífona de la Comunión** (*Dominus dabit benignitatem*, `Sal 84 (85), 13`; `branch-communion-chant`, IGMR n. 87).
11. `prayer-after-communion` — **Oración después de la Comunión** (*Prosint nobis*, IGMR n. 89).
12. `concluding-blessing` — **Bendición final** (bendición ordinaria o bendición solemne / oración sobre el pueblo opcional; `branch-concluding-blessing`, IGMR n. 90).
