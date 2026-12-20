# Contexto e inventario textual completo — I Domingo de Adviento, Año A (`PC-S01-A`)

## 1. Modo de publicación, idioma y límites de alcance

- **Identidad canónica:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-a`
- **Proveedor:** `gemini`
- **Hoja canónica:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-a`
- **Idioma y audiencia:** Español para los católicos hispanos de los Estados Unidos (`es-US`, tratamiento de *ustedes*, sin formas de *vosotros* fuera de citas textuales de testigos históricos como Torres Amat); la homilía se dirige a una asamblea parroquial adulta hispana en los Estados Unidos.
- **Contrato documental:** Contrato de tres documentos (`guidance/liturgy/propers-three-documents.md`; `proper-components.toml` esquema 2; tipo documental `proper-study-v1`; `format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v4"`).
- **Tres documentos desde un solo propietario:** Estudio completo (`main.tex`, ID base), estudio conciso / síntesis (`synthesis.tex`, `-synthesis`) y homilía (`homily.tex`, `-homily`).
- **Autoría nativa independiente:** Investigación y redacción realizadas íntegramente desde fuentes primarias registradas en sus lenguas originales (latín y griego) y controles oficiales del rito romano posconciliar en `src/sources/`, sin mediación de traducciones inglesas y con estricto aislamiento respecto de otros proveedores y del rito de 1962.
- **Integridad de textos asignados:** `appointed_text_completeness = "rights-limited"`, conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` y `guidance/liturgy/postconciliar-propers.md`.

## 2. Identidad de registro, libros rectores y propiedad compartida

| Campo | Valor resuelto |
| --- | --- |
| **Título litúrgico oficial** | **I Domingo de Adviento** (*Dominica I Adventus*), según *Títulos litúrgicos* del apéndice en español del calendario USCCB 2027 (p. 54 impresa / p. 56 PDF; `liturgical-spanish-us-rights-v1.toml` `[celebration_titles]`). |
| **ID permanente padre / fórmula** | `PC-S01` (`pc-s01-first-sunday-of-advent`) / `PC-S01-A` |
| **Slug completo** | `pc-s01-first-sunday-of-advent-year-a` |
| **Edición-región** | `misal-romano-tercera-edicion-es-us-2018` (`es-US`, diócesis de los Estados Unidos de América) |
| **Misal típico latino** | *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) |
| **Misal vernáculo rector** | *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; textos propios y adaptaciones © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018; designador `roman-missal-es-us-2018`; fila de adquisición `misal-romano-spanish-us-2018`, sin ejemplar local) |
| **Leccionario rector** | *Ordo lectionum Missae*, *editio typica altera* (1981), n. 1; *Leccionarios* I, II y III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia del Episcopado Mexicano (© 1987, 5.ª ed. septiembre de 2004), n. 1, enlazado en `https://bible.usccb.org/es/bible/lecturas/113025.cfm` (página diaria en vivo no almacenada localmente en modo sin conexión; sin reproducción de texto ni inferencia de redacción o estribillo del *Leccionario* mexicano; se mantiene la advertencia de la USCCB sobre el salterio mexicano) |
| **Texto bíblico de estudio en español** | Félix Torres Amat, *La Sagrada Biblia* (Barcelona: Montaner y Simón, 1883–1884; transcripción Emendatio CC0 rastreada en `src/sources/`), dominio público, conservando su ortografía original de 1884, sus glosas editoriales sin atribuirlas al texto inspirado y la numeración de la Vulgata (`Sal 24` y `Sal 84` cotejados en `scan-collation-6fcf70b4`; `Is 2`, `Sal 121`, `Rm 13` y `Mt 24` sin colación de facsímil local) |
| **Registro de edición-región** | `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/registry/` (`README.md`, `formula-dispositions.md`, `occurrences-2025.md`) |
| **Propietario compartido del Misal** | `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md` |
| **Rango litúrgico** | Domingo de Adviento — Tabla de los días litúrgicos, Parte I, puesto 2 (NUALC n. 59) |

## 3. Ocurrencia civil y resolución del ciclo (`2025-11-30`)

- El domingo **30 de noviembre de 2025** cae exactamente en la fecha ancla del 30 de noviembre (NUALC n. 40) y abre el **Año litúrgico 2026** (`2025-11-30` a `2026-11-28`).
- **Ciclo dominical:** `2026 mod 3 = 1` → **Año A** (coincide con el objetivo `PC-S01-A`).
- **Ciclo ferial independiente:** `2026` (par) → **Ciclo II** (rige únicamente las ferias del Tiempo Ordinario según OLM *Praenotanda* nn. 65 y 69).
- **Precedencia y ocurrencia con san Andrés, apóstol:** El 30 de noviembre corresponde ordinariamente a la fiesta de san Andrés, apóstol (Tabla de los días litúrgicos, Parte II, puesto 7). Por precedencia de los domingos de Adviento (Parte I, puesto 2; NUALC nn. 59–60; IGMR n. 355), la fiesta de san Andrés queda **omitida** ese año sin traslado ni conmemoración.
- **Verificación:** Corroborado en el pasaje `principal-celebrations-and-cycles` del calendario USCCB 2026 (`usccb-pdf-4bd9add0`), en `occurrences-2025.md` y en la aritmética de `tools/tpt calendar-days`.

## 4. Terminología litúrgica, citas bíblicas y régimen de derechos (`es-US`)

- **Nombres de las partes de la Misa** (`src/sources/inventories/liturgical-terms-es-us-v1.toml`): *Antífona de entrada*, *Oración colecta*, *Primera lectura*, *Salmo responsorial*, *Segunda lectura*, *Aclamación antes del Evangelio*, *Evangelio*, *Oración sobre las ofrendas*, *Prefacio*, *Antífona de la Comunión*, *Oración después de la Comunión*, *Bendición solemne*, *Homilía*.
- **Estilo español de cita bíblica y salmos:** Coma entre capítulo y versículo, punto entre versículos o grupos dentro del mismo capítulo, punto y coma entre capítulos (`Is 2, 1-5`; `Rm 13, 11-14a`; `Mt 24, 37-44`), y doble numeración en los salmos nombrando el sistema (`Sal 121 (122), 1-2. 4-5. 6-7. 8-9`; `Sal 24 (25), 1-3`; `Sal 84 (85), 8`; `Sal 84 (85), 13`).
- **Derechos del *Misal Romano* y *Leccionario*:** Cada oración del Misal se presenta solo por su íncipit latino de la *editio typica* (*Da, quaesumus, omnipotens Deus*; *Suscipe, quaesumus, Domine*; *Prosint nobis*) acompañado de una descripción original en español de lo que pide; no se reproduce ni se reconstruye el texto español del *Misal* ni del *Leccionario*, ni se compone ni traduce texto alguno para oración vocal.

## 5. Inventario ordenado de elementos asignados y variantes

1. `entrance-antiphon` — **Antífona de entrada** (*Ad te levavi*, `Sal 24 (25), 1-3`; `branch-entrance-chant`, IGMR n. 48).
2. `collect` — **Oración colecta** (*Da, quaesumus, omnipotens Deus*; sin *Gloria*, `branch-gloria` `omitted`, IGMR n. 53).
3. `first-reading` — **Primera lectura** (`Is 2, 1-5`, OLM n. 1).
4. `responsorial-psalm` — **Salmo responsorial** (`Sal 121 (122), 1-2. 4-5. 6-7. 8-9`, OLM n. 1; v. 3 omitido; `branch-responsorial-psalm`, IGMR n. 61; salmos comunes `Sal 24 (25)` y `Sal 84 (85)`; advertencia del salterio mexicano en la USCCB).
5. `second-reading` — **Segunda lectura** (`Rm 13, 11-14a`, OLM n. 1; concluye antes de `13, 14b`).
6. `gospel-acclamation` — **Aclamación antes del Evangelio** (*Ostende nobis, Domine*, `Sal 84 (85), 8`; `branch-gospel-acclamation`, IGMR n. 62; `branch-sequence` `not applicable`, IGMR n. 64).
7. `gospel` — **Evangelio** (`Mt 24, 37-44`, OLM n. 1, precedido por el v. 36 omitido; siguen la Homilía, el *Credo* [`branch-creed`, IGMR n. 68] y la Oración universal).
8. `prayer-over-the-offerings` — **Oración sobre las ofrendas** (*Suscipe, quaesumus, Domine*; `branch-offertory-chant`, IGMR n. 74).
9. `preface` — **Prefacio** (Prefacio de Adviento; `branch-preface-eucharistic-prayer`: PE I–III permitidas, PE IV omitida por IGMR n. 365d).
10. `communion-antiphon` — **Antífona de la Comunión** (*Dominus dabit benignitatem*, `Sal 84 (85), 13`; `branch-communion-chant`, IGMR n. 87).
11. `prayer-after-communion` — **Oración después de la Comunión** (*Prosint nobis*, IGMR n. 89).
12. `concluding-blessing` — **Bendición final** (bendición ordinaria o bendición solemne / oración sobre el pueblo opcional; `branch-concluding-blessing`, IGMR n. 90).
