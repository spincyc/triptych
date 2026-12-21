# Resolución de contexto — Solemnidad de Santa María, Madre de Dios (`PC-S07-ABC`)

## 1. Modo de publicación e identidad

- **Modo de publicación:** Contrato posconciliar de tres documentos con **`appointed_text_completeness = "rights-limited"`** (estudio amplio `main.tex`, estudio conciso `synthesis.tex` y homilía `homily.tex`).
- **Independencia de familia litúrgica y de proveedor:** Producción independiente de Gemini en español estadounidense (`es-US`) bajo `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/`. No importa textos ni interpretaciones de GPT, de Claude ni del rito romano de 1962; mantiene la arquitectura seccional de la contraparte inglesa de Gemini sin traducir su prosa.
- **Destinatario de la homilía:** `asamblea parroquial hispana adulta en los Estados Unidos`.
- **Identificador padre y clave de fórmula:** `PC-S07` / `PC-S07-ABC` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Slug completo de publicación:** `pc-s07-mary-holy-mother-of-god-abc`.
- **Propietario canónico compartido del formulario del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md`.

---

## 2. Libros rectores, fecha civil, ciclo y precedencia (`2027-01-01`)

- **Libros litúrgicos rectores:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 18** (*In Octava Nativitatis Domini — Sollemnitas Sanctae Dei Genetricis Mariae*, artefacto p. 68 / impreso p. 14); *Leccionario* mexicano en uso en Estados Unidos (© 1987 CEPL de la CEM), **n. 18** (<https://bible.usccb.org/es/bible/lecturas/010127.cfm>).
  4. *Instrucción General del Misal Romano* (IGMR / *Institutio Generalis Missalis Romani*); *Normae universales de anno liturgico et de calendario* (NUALC); *Codex Iuris Canonici* (1983), cc. 1246–1247, con la norma complementaria de la USCCB de 1991 al c. 1246 §2 (confirmada el 4 de julio de 1992, en vigor desde el 1 de enero de 1993).
- **Fecha civil resuelta:** Viernes **1 de enero de 2027** (`2027-01-01`) — Octava de la Natividad del Señor, día de precepto en las diócesis de los Estados Unidos (la abrogación solo rige cuando el 1 de enero cae en sábado o lunes).
- **Año litúrgico y ciclos:** Año litúrgico 2026–2027 (`Y = 2027`, Ciclo dominical **B**, Ciclo ferial **I**). El ciclo de lecturas de la solemnidad es **`no aplicable`** por tratarse de lecturas anuales invariables (`ABC`, OLM n. 18).
- **Precedencia:** Tabla de los días litúrgicos, **Parte I, puesto 3** (NUALC, nn. 35 f, 59), sin celebración coincidente en el Calendario General ni en el Propio de los Estados Unidos; corroborado por `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (pp. 15–17).

---

## 3. Inventario ordenado de los trece elementos variables (`PC-S07-ABC`)

| Orden | Clave | Lugar litúrgico | Unidad textual | Locus / Identificador | Propietario | Estado |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon-salve` | Ritos iniciales | Antífona de entrada (Opción 1) | *Salve, sancta Parens* (Sedulio; véase propietario compartido) | Propietario compartido | `appointed alternative` (*Vel* con Opción 2; IGMR 48) |
| 2 | `entrance-antiphon-lux-fulgebit` | Ritos iniciales | Antífona de entrada (Opción 2, *Vel*) | *Lux fulgebit hodie super nos* (`Is 9, 1. 5 [Vg. 9, 2. 6]; Lc 1, 33`; véase propietario compartido) | Propietario compartido | `appointed alternative` (*Vel* con Opción 1; IGMR 48) |
| 3 | `collect` | Ritos iniciales | Oración colecta | *Deus, qui salutis aeternae* (IGMR 54; véase propietario compartido) | Propietario compartido | `required` |
| 4 | `first-reading` | Liturgia de la Palabra | Primera lectura | `Nm 6, 22-27` | Leccionario n. 18 | `required` |
| 5 | `responsorial-psalm` | Liturgia de la Palabra | Salmo responsorial | `Sal 67 (66), 2-3. 5. 6. 8` | Leccionario n. 18 | `required` (opciones abiertas IGMR 61) |
| 6 | `second-reading` | Liturgia de la Palabra | Segunda lectura | `Gál 4, 4-7` | Leccionario n. 18 | `required` |
| 7 | `gospel-acclamation` | Liturgia de la Palabra | Aclamación antes del Evangelio | **Aleluya** — `Hb 1, 1-2` | Leccionario n. 18 | `required` (IGMR 62; sin secuencia, IGMR 64) |
| 8 | `gospel` | Liturgia de la Palabra | Evangelio | `Lc 2, 16-21` | Leccionario n. 18 | `required` |
| 9 | `prayer-over-the-offerings` | Liturgia Eucarística | Oración sobre las ofrendas | Íncipit *Deus, qui bona cuncta inchoas* (IGMR 77; cuerpo retenido) | Propietario compartido | `required` |
| 10 | `preface-bvm-1` | Liturgia Eucarística | Prefacio I de Santa María Virgen | `postconciliar:preface:mary-1` (*Et te in sollemnitate*; acoplado a Plegarias I, II o III; IV excluida) | Propietario compartido | `required` (acoplada, IGMR 364–365) |
| 11 | `communion-antiphon` | Rito de la Comunión | Antífona de la Comunión | Pista no colacionada *Iesus Christus heri et hodie* (`Hb 13, 8`; IGMR 87) | Propietario compartido | `required` salvo canto aprobado |
| 12 | `prayer-after-communion` | Rito de la Comunión | Oración después de la Comunión | Íncipit *Sumpsimus, Domine, laeti* (IGMR 89; cuerpo retenido) | Propietario compartido | `required` |
| 13 | `solemn-blessing-new-year` | Rito de conclusión | Bendición solemne facultativa al comienzo del año | *Initio anni*, n. 3 (`postconciliar:2002:solemn-blessings:3`; IGMR 90) | Propietario compartido | `permitted` |
