# Resolución de contexto — El Bautismo del Señor (Año B) (`PC-S10-B`)

## 1. Modo de publicación e identidad

- **Modo de publicación:** Contrato posconciliar de tres documentos con **`appointed_text_completeness = "rights-limited"`** (etiqueta canónica de exportación impresa `Research PDF`, con compañeros `-synthesis` y `-homily`).
- **Independencia de familia litúrgica y de proveedor:** Producción nativa independiente de Google Gemini en español (`es-US`) bajo `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/`. No toma nada de GPT, Claude ni de la familia litúrgica de 1962, ni lee ni traduce la prosa de su contraparte en inglés.
- **Público de la homilía:** Asamblea parroquial adulta hispana en los Estados Unidos (tratamiento de *ustedes*).
- **ID padre / clave permanente de fórmula:** `PC-S10` / `PC-S10-B` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Slug completo de publicación:** `pc-s10-baptism-of-the-lord-year-b`.
- **Directorio canónico de la hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s10-baptism-of-the-lord-year-b`.
- **Edición-región y territorio:** `misal-romano-tercera-edicion-es-us-2018` — Diócesis de los Estados Unidos de América (`es-US`).
- **Propietario canónico compartido del formulario del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md`. Él solo posee la colación del Misal para El Bautismo del Señor, el régimen de derechos, la advertencia sobre las antífonas sin colación y el cuerpo latino colacionado de dominio público de la Oración colecta alternativa (*Deus, cuius Unigenitus in substantia nostrae carnis apparuit*, Mame 1922 p. 51).

---

## 2. Libros rectores, fecha civil, ciclo y resolución de ocurrencia (`2027-01-10`)

- **Libros litúrgicos rectores:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 21** (*In Baptismate Domini*, doble serie preevangélica en el Año B ante el Evangelio fijo `Mc 1, 7–11`); *Leccionarios* I–III de la CEPL de la CEM (© 1987, 5.ª ed. 2004), según los publica la USCCB (**Leccionario n. 21**, <https://bible.usccb.org/es/bible/lecturas/011027.cfm>, con salvedad oficial sobre el salmo responsorial mexicano).
  4. *Instrucción General del Misal Romano* (IGMR); *Normae universales de anno liturgico et de calendario* (NUALC, nn. 33, 38 y 59, Tabla Parte II, n. 5); *Código de Derecho Canónico* (CIC 1983), c. 1247; *Directorio Homilético* (2014, nn. 6–15 y 25).
- **Fecha civil resuelta:** Domingo **10 de enero de 2027** (`2027-01-10`), cierre del Tiempo de Navidad (la Semana I del Tiempo Ordinario se abre el lunes 11 de enero de 2027).
- **Año litúrgico y ciclos:** Año litúrgico 2026–2027 (`Y = 2027`; Ciclo dominical **B**, Ciclo ferial **I**). Sin celebración competidora el 10 de enero; rige la obligación dominical; el traslado al lunes con la rúbrica de una sola lectura de OLM n. 21 y omisión del Credo bajo IGMR 68 no se activa en 2027 porque la Epifanía trasladada cayó el domingo 3 de enero.
- **Límite fuera de línea:** `bible.usccb.org/es/bible/lecturas/011027.cfm` no está almacenada localmente; la estructura del Leccionario n. 21 para `2027-01-10` se corrobora por el registro de metadatos `lectionary-21-bf48bc75` (metadatos solamente).

---

## 3. Inventario ordenado de los 16 elementos con texto (`PC-S10-B`)

| # | Clave | Fase | Unidad textual | Locus / identificador | Propietario | Estado |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Ritos iniciales | Antífona de entrada | Pista sin colación *Baptizato Domino* (`Mt 3, 16–17`) | Propietario compartido | `permitted` (`br-entrance-communion-chants`, IGMR 48); no leída sobre el Misal. |
| 2 | `collect-primary` | Ritos iniciales | Oración colecta (principal) | *Omnipotens sempiterne Deus, qui Christum* (`occurrence = 1`) | Propietario compartido | `appointed alternative` (`br-collect-vel`, IGMR 54); cuerpo retenido. |
| 3 | `collect-alternative` | Ritos iniciales | Oración colecta alternativa | *Deus, cuius Unigenitus in substantia nostrae carnis apparuit* (`occurrence = 2`, Mame 1922 p. 51 / *Hadrianum* Wilson 1915 pp. 17–18) | Propietario compartido | `appointed alternative` (`br-collect-vel`, IGMR 54); latín colacionado de dominio público. |
| 4 | `first-reading-common` | Liturgia de la Palabra | Primera lectura (serie común) | `Is 42, 1–4. 6–7` (omite v. 5) | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`). |
| 5 | `first-reading-year-b` | Liturgia de la Palabra | Primera lectura (opción Año B) | `Is 55, 1–11` | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`). |
| 6 | `responsorial-psalm-common` | Liturgia de la Palabra | Salmo responsorial (serie común) | `Sal 29 (Vg. 28), 1–2. 3–4. 3b. 9b–10. 11b` | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`, IGMR 61; salvedad mexicana). |
| 7 | `responsorial-psalm-year-b` | Liturgia de la Palabra | Salmo responsorial (opción Año B) | `Is 12, 2–3. 4bcd. 5–6` | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`, IGMR 61; salvedad mexicana). |
| 8 | `second-reading-common` | Liturgia de la Palabra | Segunda lectura (serie común) | `Hch 10, 34–38` | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`). |
| 9 | `second-reading-year-b` | Liturgia de la Palabra | Segunda lectura (opción Año B) | `1 Jn 5, 1–9` | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`). |
| 10 | `acclamation-common` | Liturgia de la Palabra | Aclamación antes del Evangelio (serie común) | `Cf. Mc 9, 6` (Vg. / OLM) = `Mc 9, 7` (gr.) | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`, IGMR 62). |
| 11 | `acclamation-year-b` | Liturgia de la Palabra | Aclamación antes del Evangelio (opción Año B) | `Cf. Jn 1, 29` | Leccionario n. 21 | `appointed alternative` (`br-pre-gospel-path`, IGMR 62). |
| 12 | `gospel` | Liturgia de la Palabra | Evangelio (Año B) | `Mc 1, 7–11` | Leccionario n. 21 | `required` (siempre usado en el Año B). |
| 13 | `prayer-over-the-offerings` | Liturgia Eucarística | Oración sobre las ofrendas | *Suscipe munera, Domine* | Propietario compartido | `required` (IGMR 77; cuerpo retenido). |
| 14 | `preface-baptism-of-the-lord` | Liturgia Eucarística | Prefacio propio | Prefacio propio del Bautismo del Señor (`b-3`) | Propietario compartido | `required` acoplado a Plegarias I (sin *Communicantes* propio), II o III; IV excluida (`br-preface-ep-coupling`, IGMR 364–365 d; texto retenido). |
| 15 | `communion-antiphon` | Rito de la Comunión | Antífona de la Comunión | Pista sin colación *Ecce de quo dicebat Ioannes* (`Jn 1, 32. 34`) | Propietario compartido | `permitted` (`br-entrance-communion-chants`, IGMR 87); no leída sobre el Misal. |
| 16 | `prayer-after-communion` | Rito de la Comunión | Oración después de la Comunión | *Sacro munere satiati* | Propietario compartido | `required` (IGMR 89; cuerpo retenido). |
