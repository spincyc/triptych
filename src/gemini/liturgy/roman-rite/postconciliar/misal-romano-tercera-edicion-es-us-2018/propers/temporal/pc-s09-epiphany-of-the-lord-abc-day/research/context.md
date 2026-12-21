# Resolución de contexto — La Epifanía del Señor: Misa del día (`PC-S09-ABC-DAY`)

## 1. Modo de publicación e identidad

- **Modo de publicación:** Contrato posconciliar de tres documentos con **`appointed_text_completeness = "rights-limited"`** (etiqueta canónica de exportación impresa `Research PDF`, con compañeros `-synthesis` y `-homily`).
- **Independencia de familia litúrgica y de proveedor:** Producción nativa independiente de Google Gemini en español (`es-US`) bajo `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/`. No toma nada de GPT, Claude ni de la familia litúrgica de 1962, ni traduce la prosa de su contraparte en inglés.
- **Público de la homilía:** Asamblea parroquial adulta hispana en los Estados Unidos (tratamiento de *ustedes*).
- **ID padre / clave permanente de fórmula:** `PC-S09` / `PC-S09-ABC-DAY` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Slug completo de publicación:** `pc-s09-epiphany-of-the-lord-abc-day`.
- **Directorio canónico de la hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s09-epiphany-of-the-lord-abc-day`.
- **Edición-región y territorio:** `misal-romano-tercera-edicion-es-us-2018` — Diócesis de los Estados Unidos de América (`es-US`).
- **Propietario canónico compartido del formulario del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`. Él solo posee la colación del Misal para la Epifanía del Señor, el régimen de derechos, la advertencia sobre las antífonas sin colación y los cuerpos latinos colacionados de dominio público de las tres oraciones propias de la Misa del día (*Deus, qui hodierna die Unigenitum tuum*, *Ecclesiae tuae, quaesumus, Domine* y *Caelesti lumine, quaesumus, Domine*).

---

## 2. Libros rectores, fecha civil, ciclo y resolución de ocurrencia (`2027-01-03`)

- **Libros litúrgicos rectores:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; textos propios y adaptaciones de EE. UU. © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 20** (*In Epiphania Domini*); *Leccionarios* I–III de la CEPL de la CEM (© 1987, 5.ª ed. 2004), según los publica la USCCB (**Leccionario n. 20**, <https://bible.usccb.org/es/bible/lecturas/010327.cfm>, con salvedad del salterio mexicano).
  4. *Instrucción General del Misal Romano* (IGMR); *Normae universales de anno liturgico et de calendario* (NUALC); *Código de Derecho Canónico* (CIC 1983), c. 1247; *Directorio homilético* (n. 145).
- **Fecha civil solicitada:** Domingo **3 de enero de 2027** (`2027-01-03`, traslado dominical en las diócesis de los Estados Unidos).
- **Año litúrgico y ciclos:**
  - Año litúrgico 2026–2027 (I Domingo de Adviento `2026-11-29` al sábado `2027-11-27`; año civil final `Y = 2027`; Ciclo dominical **B**, Ciclo ferial **I**).
  - **Ciclo de lecturas de la celebración (`PC-S09-ABC-DAY`):** **`not applicable`**. `ABC` denota lecturas anuales invariables en los ciclos A, B y C.
  - **Traslado y precedencia:** Solemnidad del Señor, Tabla de los días litúrgicos, Parte I, puesto 2 (NUALC nn. 7, 37, 59). Bajo el traslado estadounidense al domingo entre el 2 y el 8 de enero (NUALC n. 7 a; USCCB *Liturgical Calendar 2027*, artefacto pp. 15–17), La Epifanía del Señor ocupa el domingo 3 de enero de 2027, desplazando al II Domingo después de Navidad y omitiendo sin conmemoración la memoria libre del Santísimo Nombre de Jesús (NUALC nn. 59–60).
  - Límite fuera de línea: `bible.usccb.org/es/bible/lecturas/010327.cfm` no está almacenada localmente; la estructura del Leccionario n. 20 para `2027-01-03` se corrobora por el registro de metadatos `lectionary-20-955a7bb3` (metadatos solamente).

---

## 3. Inventario ordenado completo de elementos con texto (`PC-S09-ABC-DAY`)

| Orden | Clave | Fase | Unidad textual | Locus / identificador | Propietario | Estado y variantes |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Ritos iniciales | Antífona de entrada | Pista sin colación *Ecce advenit Dominator Dominus* (`Mal 3, 1; 1 Cro 29, 12`) | Propietario compartido | `required` salvo canto aprobado (`pc-s09-day-entrance-chant`, IGMR 48); no leída sobre el Misal; texto del Misal retenido. |
| — | *(Ordinario)* | Ritos iniciales | Acto penitencial / aspersión dominical y *Gloria* | *Ordo Missae* nn. 3–6; IGMR 51, 53 | Ordinario de la Misa | Formas A/B/C o rito dominical de aspersión (`pc-s09-day-penitential-act`); *Gloria* **`required`** (`pc-s09-day-gloria`). |
| 2 | `collect` | Ritos iniciales | Oración colecta | *Deus, qui hodierna die Unigenitum tuum* (latín Mame 1922 p. 47; conclusión larga IGMR 54) | Propietario compartido | `required`; cuerpo latino colacionado de dominio público en el propietario compartido; español del Misal retenido. |
| 3 | `first-reading` | Liturgia de la Palabra | Primera lectura | `Is 60, 1-6` | Leccionario n. 20 | `required` (6 versículos continuos). |
| 4 | `responsorial-psalm` | Liturgia de la Palabra | Salmo responsorial | `Sal 72 (Vg. 71), 1-2. 7-8. 10-11. 12-13` | Leccionario n. 20 | `required` salmo primario (`pc-s09-day-responsorial-psalm-options`, IGMR 61; salvedad salterio mexicano y auditoría de fusión `Vg. 71, 2`). |
| 5 | `second-reading` | Liturgia de la Palabra | Segunda lectura | `Ef 3, 2-3a. 5-6` | Leccionario n. 20 | `required` (omite `vv. 3b-4`). |
| — | *(Ordinario)* | Liturgia de la Palabra | Secuencia | IGMR 64 | Ordinario de la Misa | `not applicable` (`pc-s09-day-sequence`). |
| 6 | `gospel-acclamation` | Liturgia de la Palabra | Aclamación antes del Evangelio | Aleluya — `Mt 2, 2` | Leccionario n. 20 | `required` (OLM n. 20; IGMR 62); español del Leccionario retenido. |
| 7 | `gospel` | Liturgia de la Palabra | Evangelio | `Mt 2, 1-12` | Leccionario n. 20 | `required` (12 versículos continuos); Anuncio facultativo de la Pascua permitido tras el Evangelio (`pc-s09-day-announcement-of-easter`; texto retenido). |
| — | *(Ordinario)* | Liturgia de la Palabra | Homilía, Credo y Oración universal | IGMR 68; *Ordo Missae* | Ordinario de la Misa | Homilía y Credo **`required`** (`pc-s09-day-creed-form`). |
| 8 | `prayer-over-the-offerings` | Liturgia Eucarística | Oración sobre las ofrendas | *Ecclesiae tuae, quaesumus, Domine* (latín Mame 1922 pp. 48–49; conclusión breve IGMR 77) | Propietario compartido | `required`; cuerpo latino colacionado de dominio público en el propietario compartido; español del Misal retenido. |
| 9 | `preface-of-the-epiphany` | Liturgia Eucarística | Prefacio de la Epifanía | `postconciliar:preface:epiphany-1` (en propietario compartido) | Propietario compartido | `required` elección acoplada con Plegaria Eucarística I (*Communicantes* propio), II o III; IV excluida (`pc-s09-day-preface-and-ep`, IGMR 365). |
| 10 | `communion-antiphon` | Rito de la Comunión | Antífona de la Comunión | Pista sin colación *Vidimus stellam eius in Oriente* (`Mt 2, 2`) | Propietario compartido | `required` salvo canto aprobado (`pc-s09-day-communion-chant`, IGMR 87); no leída sobre el Misal; texto del Misal retenido. |
| 11 | `prayer-after-communion` | Rito de la Comunión | Oración después de la Comunión | *Caelesti lumine, quaesumus, Domine* (latín Mame 1922 p. 52; conclusión breve IGMR 89) | Propietario compartido | `required`; cuerpo latino colacionado de dominio público en el propietario compartido; español del Misal retenido. |
| 12 | `solemn-blessing-epiphany` | Ritos de conclusión | Bendición solemne de la Epifanía del Señor (facultativa) | *In Epiphania Domini*, n. 4 (`postconciliar:2002:solemn-blessings:4`, en propietario compartido) | Propietario compartido | `permitted` enriquecimiento facultativo (`pc-s09-day-solemn-blessing`, IGMR 90); texto retenido. |
