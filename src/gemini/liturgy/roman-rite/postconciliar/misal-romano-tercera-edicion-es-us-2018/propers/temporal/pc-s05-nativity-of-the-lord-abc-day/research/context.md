# Resolución de contexto — La Natividad del Señor: Misa del día (`PC-S05-ABC-DAY`)

## 1. Modo de publicación e identidad

- **Modo de publicación:** Contrato posconciliar de tres documentos con **`appointed_text_completeness = "rights-limited"`** (etiqueta canónica de exportación impresa `Research PDF`, con compañeros `-synthesis` y `-homily`).
- **Independencia de familia litúrgica y de proveedor:** Producción nativa independiente de Google Gemini en español (`es-US`) bajo `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/`. No toma nada de GPT, Claude ni de la familia litúrgica de 1962, ni traduce la prosa de su contraparte en inglés.
- **Público de la homilía:** Asamblea parroquial adulta hispana en los Estados Unidos (tratamiento de *ustedes*).
- **ID padre / clave permanente de fórmula:** `PC-S05` / `PC-S05-ABC-DAY` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Slug completo de publicación:** `pc-s05-nativity-of-the-lord-abc-day`.
- **Directorio canónico de la hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-day`.
- **Edición-región y territorio:** `misal-romano-tercera-edicion-es-us-2018` — Diócesis de los Estados Unidos de América (`es-US`).
- **Propietario canónico compartido del formulario del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`. Él solo posee la colación del Misal para las cuatro Misas de la Natividad, los límites de *Notitiae* 2008, el régimen de derechos y las cuatro unidades latinas colacionadas de dominio público (*Puer natus est nobis*, *Dies sanctificatus*, *Viderunt omnes fines terrae* y *Praesta, misericors Deus*).

---

## 2. Libros rectores, fecha civil, ciclo y resolución de ocurrencia (`2026-12-25`)

- **Libros litúrgicos rectores:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; textos propios y adaptaciones de EE. UU. © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 16** (*Ad Missam in die*); *Leccionarios* I–III de la CEPL de la CEM (© 1987, 5.ª ed. 2004), según los publica la USCCB (**Leccionario n. 16**, <https://bible.usccb.org/es/bible/lecturas/122526.cfm>, con salvedad del salterio mexicano).
  4. *Instrucción General del Misal Romano* (IGMR / GIRM); *Normae universales de anno liturgico et de calendario* (NUALC); *Código de Derecho Canónico* (CIC 1983), cc. 1246 y 1251.
- **Fecha civil solicitada:** Viernes **25 de diciembre de 2026** (`2026-12-25`).
- **Año litúrgico y ciclos:**
  - Año litúrgico 2026–2027 (I Domingo de Adviento `2026-11-29` al sábado `2027-11-27`; año civil final `Y = 2027`; Ciclo dominical **B**, Ciclo ferial **I**).
  - **Ciclo de lecturas de la celebración (`PC-S05-ABC-DAY`):** **`not applicable`**. `ABC` denota lecturas anuales invariables en los ciclos A, B y C.
  - **Precepto y abstinencia:** La Natividad del Señor es día de precepto en los Estados Unidos (CIC c. 1246; USCCB *Liturgical Calendar 2027*, artefacto pp. 15–17). Al caer en viernes con rango de solemnidad, queda levantada la abstinencia universal del viernes (CIC c. 1251).
- **Precedencia y consulta de calendario:**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` devuelve `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = false`, `appointed = null`, `candidates = ["nativity", "nativity-lord"]`, `commemorations = []`, `unresolved = []`. Ambas claves candidatas se unifican bajo `same_celebration` en `rubrics.yaml` y se confirman con NUALC nn. 32–35, 59–60 y USCCB *Liturgical Calendar 2027* (Tabla de los días litúrgicos, Parte I, puesto 2).
  - Límite fuera de línea: `bible.usccb.org/es/bible/lecturas/122526.cfm` no está almacenada localmente.

---

## 3. Inventario ordenado completo de elementos con texto (`PC-S05-ABC-DAY`)

| Orden | Clave | Fase | Unidad textual | Locus / identificador | Propietario | Estado y variantes |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Ritos iniciales | Antífona de entrada | *Puer natus est nobis* (`Is 9, 5 [Vg. 6]`; latín colacionado en propietario compartido) | Propietario compartido | `required` salvo canto aprobado (`pc-s05-day-entrance-chant`, IGMR 48); español del Misal retenido. |
| — | *(Ordinario)* | Ritos iniciales | Acto penitencial y *Gloria in excelsis* | *Ordo Missae* nn. 3–6; IGMR 51, 53 | Ordinario de la Misa | Formas A/B/C (`pc-s05-day-penitential-act`); *Gloria* **`required`** (`pc-s05-day-gloria`). |
| 2 | `collect` | Ritos iniciales | Oración colecta | *Deus, qui humanae substantiae dignitatem* (retenida; conclusión larga IGMR 54) | Propietario compartido | `required`; latín moderno y español del Misal retenidos (`body_status = "removed"`). |
| 3 | `first-reading` | Liturgia de la Palabra | Primera lectura | `Is 52, 7-10` | Leccionario n. 16 | `required` (4 versículos continuos; opción pastoral OLM nn. 14–16 `pc-s05-day-pastoral-readings-swap`). |
| 4 | `responsorial-psalm` | Liturgia de la Palabra | Salmo responsorial | `Sal 97 (98), 1. 2-3ab. 3cd-4. 5-6` | Leccionario n. 16 | `required` salmo primario (`pc-s05-day-responsorial-psalm-options`, IGMR 61; salvedad salterio mexicano). |
| 5 | `second-reading` | Liturgia de la Palabra | Segunda lectura | `Heb 1, 1-6` | Leccionario n. 16 | `required` (6 versículos continuos). |
| — | *(Ordinario)* | Liturgia de la Palabra | Secuencia | IGMR 64 | Ordinario de la Misa | `not applicable` (`pc-s05-day-sequence`). |
| 6 | `gospel-acclamation` | Liturgia de la Palabra | Aclamación antes del Evangelio | *Dies sanctificatus illuxit nobis* (latín colacionado en propietario compartido) | Propietario compartido / Leccionario n. 16 | `required` (OLM n. 16; IGMR 62); español del Leccionario retenido. |
| 7 | `gospel-long` | Liturgia de la Palabra | Evangelio (forma larga) | `Jn 1, 1-18` | Leccionario n. 16 | `appointed alternative` (forma larga primaria, `pc-s05-day-gospel-form`). |
| 8 | `gospel-short` | Liturgia de la Palabra | Evangelio (forma breve) | `Jn 1, 1-5. 9-14` | Leccionario n. 16 | `appointed alternative` (*brevior*, omite vv. 6–8 y 15–18, `pc-s05-day-gospel-form`). |
| — | *(Ordinario)* | Liturgia de la Palabra | Homilía, Credo y Oración universal | IGMR 68; *Ordo Missae* | Ordinario de la Misa | Homilía y Credo **`required`** (`pc-s05-day-creed-form`). |
| 9 | `prayer-over-the-offerings` | Liturgia Eucarística | Oración sobre las ofrendas | *Oblatio tibi sit, Domine* (retenida; conclusión breve IGMR 77) | Propietario compartido | `required`; latín moderno y español del Misal retenidos (`body_status = "removed"`). |
| 10 | `prefaces-of-the-nativity` | Liturgia Eucarística | Prefacios de la Natividad I–III | `postconciliar:preface:nativity-1..3` (en propietario compartido) | Propietario compartido | `required` elección acoplada con Plegaria Eucarística I (*Communicantes* propio), II o III; IV excluida (`pc-s05-day-preface-and-ep`, IGMR 365). |
| 11 | `communion-antiphon` | Rito de la Comunión | Antífona de la Comunión | *Viderunt omnes fines terrae* (`Sal 97 [98], 3`; latín colacionado en propietario compartido) | Propietario compartido | `required` salvo canto aprobado (`pc-s05-day-communion-chant`, IGMR 87); español del Misal retenido. |
| 12 | `prayer-after-communion` | Rito de la Comunión | Oración después de la Comunión | *Praesta, misericors Deus* (latín colacionado en propietario compartido) | Propietario compartido | `required`; latín colacionado admitido; español del Misal retenido. |
| 13 | `solemn-blessing-nativity` | Ritos de conclusión | Bendición solemne de la Natividad del Señor (facultativa) | *In Nativitate Domini*, n. 2 (`postconciliar:2002:solemn-blessings:2`, en propietario compartido) | Propietario compartido | `permitted` enriquecimiento facultativo (`pc-s05-day-solemn-blessing`, IGMR 90); texto retenido. |
