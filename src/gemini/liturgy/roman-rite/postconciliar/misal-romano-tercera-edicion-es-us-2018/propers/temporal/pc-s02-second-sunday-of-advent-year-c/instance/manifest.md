# Manifiesto de instancia litúrgica — II Domingo de Adviento, Año C (`PC-S02-C`)

## 1. Identidad y anclas de registro

- **Proveedor:** `gemini` (producción independiente nativa en español `es-US` en tres documentos bajo `proper-study` esquema 2; sin lectura ni préstamo de `src/gpt/`, `src/claude/`, del rito romano de 1962 ni de prosa en inglés)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de edición-localidad (`es-US`):** [`propers/registry/`](../../registry/README.md) ([`formula-dispositions.md`](../../registry/formula-dispositions.md), [`occurrences-2027.md`](../../registry/occurrences-2027.md))
- **Autorización del plan de producción:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../guidance/liturgy/propers-production-plan.md) — autorizado el `2026-12-14` para el proveedor `gemini` e identidad `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s02-second-sunday-of-advent-year-c`
- **ID permanente padre / clave de fórmula:** `PC-S02` / `PC-S02-C`
- **Slug de publicación completo:** `pc-s02-second-sunday-of-advent-year-c`
- **Familia de calendario:** `temporal` (rito romano posconciliar, `es-US`)
- **Propietario canónico compartido del formulario del Misal:** [`../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md`](../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md) (esta hoja remite a ese propietario y no duplica su cotejo del Misal)
- **Integridad de los textos señalados:** `rights-limited`
- **Destinatarios:** asamblea parroquial adulta hispana en los Estados Unidos (tratamiento constante de *ustedes* en toda la prosa propia y en las traducciones propias de fuentes originales)

## 2. Ediciones rectoras, lengua, territorio y calendarios

- **Base latina del Misal:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — verificación, límites y derechos bajo el propietario compartido del formulario.
- **Misal vernáculo rector:** *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB; confirmación el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018). Ningún ejemplar del libro de altar está depositado aquí y no se reproduce ni parafrasea su texto en español (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).
- **Leccionario rector:** *Ordo Lectionum Missae* (OLM), *editio typica altera* (1981), **n. 6** (Año C); en las diócesis de los Estados Unidos se emplean los *Leccionarios* I, II y III de la Comisión Episcopal de Pastoral Litúrgica (CEPL) de la Conferencia del Episcopado Mexicano (CEM, © 1987, 5.ª ed., septiembre de 2004), según la publicación en español de la USCCB en `https://bible.usccb.org/es/bible/lecturas/120527.cfm` (**Leccionario n. 6**), con la salvedad de la USCCB de que los salmos responsoriales publicados corresponden al *Leccionario* usado en México y una parroquia puede emplear otro texto aprobado. No existe un *Leccionario* propio estadounidense vigente en español (el proyecto aprobado en 2009 y confirmado en 2013 fue abandonado). **Límite de verificación sin conexión:** las asignaciones del OLM n. 6 y el calendario de la USCCB para 2028 se verificaron localmente, pero la página en vivo `bible.usccb.org/es/bible/lecturas/120527.cfm` no está almacenada sin conexión; por ello no se infiere redacción ni variante de límites del *Leccionario* mexicano.
- **Texto bíblico de estudio en dominio público:** *Sagrada Biblia*, trad. Félix Torres Amat (Barcelona, Montaner y Simón, 1883–1884; transcripción CC0 Emendatio), con aviso obligatorio de que es un texto de estudio en dominio público y **no** el texto proclamado en la Misa.
- **Lengua y territorio:** español de los Estados Unidos (`es-US`), diócesis de los Estados Unidos de América.
- **Calendarios rectores:** Calendario Romano General y Calendario Propio para las Diócesis de los Estados Unidos de América (USCCB *Liturgical Calendar* 2028, SHA-256 `2115e0240517c8d2ba1f0b684ab809921e1fe9cc67fa25ae20a7d98261663116`, pasaje verificado `principal-celebrations-and-cycles`; y apéndice en español *Títulos litúrgicos* del calendario 2027, p. impresa 54 / PDF p. 56: «II Domingo de Adviento»).
- **Fecha de referencia:** `2026-12-14`

## 3. Fecha civil, ciclo y resolución de concurrencia (`2027-12-05`)

- **Fecha civil:** domingo 5 de diciembre de 2027 (`2027-12-05`)
- **Año litúrgico:** 2027–2028 (comienza en las Primeras Vísperas del I Domingo de Adviento, `2027-11-28`, y concluye el sábado `2028-12-02`; año civil final `Y = 2028`)
- **Tiempo y rango:** Adviento; domingo de Adviento — Tabla de días litúrgicos, Parte I, puesto 2 (*Normae universales de anno liturgico et de calendario* [NUALC], n. 59)
- **Ciclo dominical del Leccionario:** `2028 mod 3 = 0` → **Año C** (coincidencia exacta con `PC-S02-C`, OLM *Praenotanda* n. 66)
- **Ciclo ferial independiente:** `Y = 2028` (par) → **Ciclo ferial II** (OLM *Praenotanda* nn. 65, 69; registrado únicamente por plenitud del año litúrgico, pues no rige domingos ni ferias de Adviento)
- **Forma de Misa y contexto ritual:** Misa dominical ordinaria (una sola fórmula; sin Misa de vigilia propia; una Misa vespertina anticipada el sábado `2027-12-04` emplea el mismo formulario)
- **Resultado de ocurrencia y precedencia (`2027-12-05`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2027-12-05 --format json` arroja un único candidato: `advent-2` (II Domingo de Adviento).
  - Ninguna celebración fija del Calendario Romano General ni del Calendario Propio de los Estados Unidos cae el 5 de diciembre (San Juan Damasceno cae el sábado `2027-12-04`; San Nicolás el lunes `2027-12-06`; la Inmaculada Concepción el miércoles `2027-12-08`; Nuestra Señora de Guadalupe el domingo `2027-12-12`). En todo caso, el domingo de Adviento (Parte I, puesto 2, NUALC nn. 5, 59–60) prevalece sobre cualquier solemnidad, fiesta o memoria sin conmemoración admitida. Las celebraciones diocesanas, religiosas o parroquiales quedan fuera de la resolución nacional.

## 4. Universo semántico de variantes y selecciones abiertas

Estados controlados conforme a `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| ID de variante | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s02-c-occurrence-2027-12-05` | NUALC nn. 5, 59–60; Calendario USCCB 2028 (`2027-12-05`) | `required` | Celebración íntegra del II Domingo de Adviento (`PC-S02-C`) | Resuelta: sin celebración coincidente el 5 de diciembre en el calendario general ni en el propio de EE. UU.; se celebra íntegro el II Domingo de Adviento, Año C. |
| `pc-s02-c-entrance-chant` | IGMR n. 48 | `permitted` | Antífona de entrada (*Populus Sion*) / opciones de canto | Elección rubrical abierta entre las opciones de canto permitidas o la recitación de la antífona del Misal cuando no hay canto; el estudio trata la antífona del Misal sin inventar selección local. |
| `pc-s02-c-penitential-or-sprinkling` | IGMR n. 51; *Ordo Missae* nn. 3–6 | `permitted` | Acto penitencial (formas A/B/C) o aspersión dominical | Elección rubrical abierta; no se asume opción parroquial. |
| `pc-s02-c-gloria` | IGMR n. 53 | `omitted` | *Gloria in excelsis* | Resuelta: omitido en todos los domingos de Adviento. |
| `pc-s02-c-lectionary-readings` | OLM (1981) n. 6; *Leccionario* n. 6 | `required` | Primera lectura (`Bar 5, 1-9`), Segunda lectura (`Flp 1, 4-6. 8-11`), Evangelio (`Lc 3, 1-6`) | Resuelta: forma única señalada para cada lectura (en la Segunda lectura, el OLM omite el v. 7 conforme a OLM *Praenotanda* n. 77). |
| `pc-s02-c-responsorial-psalm-common` | IGMR n. 61; salmos comunes de Adviento / salvedad del *Leccionario* mexicano | `appointed alternative` | Salmo responsorial (`Sal 125 (126), 1-2ab. 2cd-3. 4-5. 6`) frente a salmos comunes estacionales u otro salterio aprobado | El texto principal señalado es `Sal 125 (126), 1-2ab. 2cd-3. 4-5. 6`; la USCCB advierte que sus páginas publican el salterio del *Leccionario* usado en México y que una parroquia puede emplear otro texto aprobado o un salmo común estacional. |
| `pc-s02-c-sequence` | IGMR n. 64 | `not applicable` | Secuencia | Resuelta: no hay secuencia en Adviento. |
| `pc-s02-c-creed-form` | IGMR n. 68; *Ordo Missae* pp. 303–308 | `required` (con alternativa `permitted`) | Profesión de fe | Credo obligatorio el domingo; queda abierta la elección entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s02-c-offertory-chant` | IGMR n. 74 | `permitted` | Canto de ofertorio | Elección rubrical abierta (el Misal posconciliar no imprime antífona propia de ofertorio). |
| `pc-s02-c-preface-and-ep` | IGMR nn. 364, 365(a)–(d); *Ordo Missae* | `required` (Prefacio estacional acoplado a Plegaria Eucarística I, II o III; Plegaria IV excluida) | Prefacio I de Adviento (`postconciliar:preface:advent-1`) + Plegaria Eucarística | Variante acoplada: el prefacio estacional exige una Plegaria Eucarística compatible (I sin *Communicantes*/*Hanc igitur* propios, II con prefacio estacional o III; la IV queda excluida por su prefacio invariable). Título, rúbrica de fechas y texto del prefacio permanecen sin cotejo sin conexión. |
| `pc-s02-c-communion-chant` | IGMR n. 87 | `permitted` | Antífona de la Comunión (*Ierusalem, surge*) / opciones de canto | Elección rubrical abierta; el estudio trata la antífona del Misal sin inventar selección local. |
| `pc-s02-c-solemn-blessing` | IGMR n. 90; *Variationes* 2008 p. 616 | `permitted` | Ritos conclusivos — Bendición solemne de Adviento u Oración sobre el pueblo | Opción *ad libitum*; texto retenido por derechos y sin cotejo sin conexión. |

## 5. Inventario ordenado de elementos del propio

| Orden | Clave de elemento | Elemento litúrgico | Propietario | Cita / Identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido del Misal | *Populus Sion* (adaptación de `Is 30, 19. 30`) |
| 2 | `collect` | Oración colecta | Propietario compartido del Misal | *Omnipotens et misericors Deus* |
| 3 | `first-reading` | Primera lectura | Leccionario Año C (esta hoja) | `Bar 5, 1-9` |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario Año C (esta hoja) | `Sal 125 (126), 1-2ab. 2cd-3. 4-5. 6` (numeración Vulgata/litúrgica `125`, hebrea `126`) |
| 5 | `second-reading` | Segunda lectura | Leccionario Año C (esta hoja) | `Flp 1, 4-6. 8-11` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario Año C (esta hoja) | *Parate viam Domini* (`Lc 3, 4. 6`) |
| 7 | `gospel` | Evangelio | Leccionario Año C (esta hoja) | `Lc 3, 1-6` |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido del Misal | *Placare, Domine* |
| 9 | `preface-of-advent-i` | Prefacio I de Adviento | Propietario compartido del Misal | `postconciliar:preface:advent-1` (título, rúbrica de fechas y texto sin extraer sin conexión) |
| 10 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido del Misal | *Ierusalem, surge* (adaptación de `Bar 5, 5; 4, 36`) |
| 11 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido del Misal | *Repleti cibo* |
| 12 | `solemn-blessing-advent` | Bendición solemne de Adviento (opcional) | Propietario compartido del Misal | *Benedictio sollemnis in tempore Adventus* (opcional) |
