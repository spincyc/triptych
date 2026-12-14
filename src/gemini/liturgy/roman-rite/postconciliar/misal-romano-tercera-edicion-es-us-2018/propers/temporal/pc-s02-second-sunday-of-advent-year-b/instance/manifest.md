# Manifiesto de instancia litúrgica — II Domingo de Adviento, Año B (`PC-S02-B`)

## 1. Identidad y anclas de registro

- **Proveedor:** `gemini` (producción nativa en español `es-US` en tres documentos bajo `proper-study`; mantiene la arquitectura de secciones y las claves del par en inglés de Gemini sin traducir ni parafrasear su prosa, y sin tomar nada de GPT, Claude ni del rito romano de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de edición-localidad (`es-US`):** [`propers/registry/`](../../registry/README.md) ([`formula-dispositions.md`](../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../registry/occurrences-2026.md))
- **Autorización del plan de producción:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../guidance/liturgy/propers-production-plan.md) — autorizado para el proveedor `gemini` e identidad `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s02-second-sunday-of-advent-year-b`
- **ID permanente padre / clave de fórmula:** `PC-S02` / `PC-S02-B`
- **Slug de publicación completo:** `pc-s02-second-sunday-of-advent-year-b`
- **Familia de calendario:** `temporal` (rito romano posconciliar, `es-US`)
- **Propietario canónico compartido del formulario del Misal:** [`../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md`](../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md) (esta hoja remite a ese propietario y no duplica su cotejo del Misal)
- **Integridad de los textos señalados:** `rights-limited`
- **Destinatarios (`ARGS.audience`):** asamblea parroquial adulta hispana en los Estados Unidos (tratamiento constante de *ustedes*)
- **Dossier de traspaso (`ARGS.research_handoff`):** `.scratch/phase2/handoffs/pc-s02-second-sunday-of-advent-year-b.md` (solo pistas de investigación y arquitectura, todas reverificadas en fuentes originales o en español)

## 2. Ediciones rectoras, lengua, territorio y calendarios

- **Base latina del Misal:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — verificación y límites bajo el propietario compartido del formulario
- **Misal vernáculo rector:** *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB; confirmación el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018). Ningún ejemplar del libro de altar está depositado aquí y no se reproduce ni parafrasea su texto en español (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).
- **Leccionario rector:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 5** (Año B); *Leccionarios* I, II y III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia Episcopal Mexicana (© 1987, 5.ª ed., septiembre de 2004), según los publica la USCCB en `https://bible.usccb.org/es/bible/lecturas/120626.cfm` (**Leccionario n. 5**), con la salvedad de la USCCB de que los salmos responsoriales publicados corresponden al *Leccionario* usado en México y una parroquia puede utilizar otro texto. No existe un *Leccionario* propio estadounidense vigente en español (el proyecto aprobado en 2009 y confirmado en 2013 fue abandonado).
- **Texto bíblico de estudio en dominio público:** *Sagrada Biblia*, trad. Félix Torres Amat (Barcelona, Montaner y Simón, 1883–1884; transcripción CC0 Emendatio), con aviso obligatorio de que es un texto de estudio en dominio público y **no** el texto proclamado en la Misa.
- **Lengua y territorio:** español de los Estados Unidos (`es-US`), diócesis de los Estados Unidos de América
- **Calendarios rectores:** Calendario Romano General y Calendario Propio para las Diócesis de los Estados Unidos de América (USCCB *Liturgical Calendar* 2026 y 2027, apéndice en español *Títulos litúrgicos*, 2027 p. impresa 54 / PDF p. 56: «II Domingo de Adviento»; la página de lecturas de la USCCB para el día encabeza «Segundo Domingo de Adviento»)
- **Fecha de referencia:** `2026-12-13`

## 3. Fecha civil, ciclo y resolución de concurrencia (`2026-12-06`)

- **Fecha civil:** domingo 6 de diciembre de 2026 (`2026-12-06`)
- **Año litúrgico:** 2026–2027 (comienza en las Primeras Vísperas del I Domingo de Adviento, `2026-11-29`, y concluye el sábado `2027-11-27`; año civil final `Y = 2027`)
- **Tiempo y rango:** Adviento; domingo de Adviento — Tabla de días litúrgicos, Parte I, puesto 2 (NUALC n. 59)
- **Ciclo dominical del Leccionario:** `2027 mod 3 = 2` → **Año B** (coincidencia exacta con `PC-S02-B`)
- **Ciclo ferial independiente:** `Y = 2027` (impar) → **Ciclo ferial I** (OLM *Praenotanda* nn. 65, 69; registrado solo para plenitud del año litúrgico, pues no rige domingos ni ferias de Adviento)
- **Forma de Misa y contexto ritual:** Misa dominical ordinaria (una sola fórmula; sin Misa de vigilia propia; una Misa vespertina anticipada el sábado `2026-12-05` emplea el mismo formulario)
- **Resultado de ocurrencia y precedencia (`2026-12-06`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-06 --format json` arroja dos candidatos: `advent-2` (II Domingo de Adviento) y `saint-nicholas-bishop` (San Nicolás, obispo, memoria libre el 6 de diciembre).
  - Según NUALC nn. 5, 14, 59–60 e IGMR n. 355, el II Domingo de Adviento (Parte I, puesto 2) prevalece enteramente sobre la memoria libre de San Nicolás, obispo (Parte III, puesto 12), **sin conmemoración alguna**; San Nicolás se omite en 2026.
  - Ninguna celebración propia nacional de EE. UU. cae el 6 de diciembre (la Inmaculada Concepción cae el martes `2026-12-08` y Nuestra Señora de Guadalupe el sábado `2026-12-12`). Las celebraciones diocesanas, religiosas o parroquiales quedan fuera de la resolución nacional y, en todo caso, incluso una solemnidad propia (puesto 4) cedería ante el domingo de Adviento (puesto 2).

## 4. Universo semántico de variantes y selecciones abiertas

Estados controlados conforme a `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| ID de variante | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s02-b-occurrence-st-nicholas` | NUALC nn. 5, 14, 59–60; IGMR n. 355; fecha fija `12-06` en domingo de Adviento | `omitted` | Memoria libre de San Nicolás, obispo | Resuelta: omitida en 2026 sin conmemoración; se celebra íntegro el II Domingo de Adviento (`PC-S02-B`). |
| `pc-s02-b-entrance-chant` | GIRM (EE. UU.) n. 48 | `permitted` | Antífona de entrada (*Populus Sion*) / opciones de canto | Elección rubrical abierta entre las cuatro opciones de canto o la recitación de la antífona del Misal cuando no hay canto; el estudio trata la antífona del Misal sin inventar selección local. |
| `pc-s02-b-penitential-or-sprinkling` | GIRM n. 51; *Ordo Missae* nn. 3–6 | `permitted` | Acto penitencial (formas A/B/C) o aspersión dominical | Elección rubrical abierta; no se asume opción parroquial. |
| `pc-s02-b-gloria` | IGMR n. 53 | `omitted` | *Gloria in excelsis* | Resuelta: omitido en todos los domingos de Adviento. |
| `pc-s02-b-lectionary-readings` | OLM (1981) n. 5; Leccionario n. 5 | `required` | Primera lectura (`Is 40, 1-5. 9-11`), Segunda lectura (`2 Pe 3, 8-14`), Evangelio (`Mc 1, 1-8`) | Resuelta: forma única señalada para cada lectura (sin forma breve ni alternativa). |
| `pc-s02-b-responsorial-psalm-common` | GIRM n. 61; salmos comunes de Adviento / salvedad del *Leccionario* mexicano | `appointed alternative` | Salmo responsorial (`Sal 84 (85), 9ab-10. 11-12. 13-14`) frente a salmos comunes estacionales u otra versión aprobada del salterio | El texto principal señalado es `Sal 84 (85), 9ab-10. 11-12. 13-14`; la USCCB advierte que sus páginas imprimen el salterio del *Leccionario* usado en México y que cada parroquia puede emplear otro texto aprobado o salmo común estacional. |
| `pc-s02-b-sequence` | GIRM n. 64 | `not applicable` | Secuencia | Resuelta: no hay secuencia en Adviento. |
| `pc-s02-b-creed-form` | IGMR n. 68; *Ordo Missae* pp. 303–308 | `required` (con alternativa `permitted`) | Profesión de fe | Credo obligatorio el domingo; queda abierta la elección entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s02-b-offertory-chant` | GIRM n. 74 | `permitted` | Canto de ofertorio | Elección rubrical abierta (el Misal posconciliar no imprime antífona propia de ofertorio). |
| `pc-s02-b-preface-and-ep` | GIRM nn. 364, 365(a)–(d); *Ordo Missae* | `required` (Prefacio estacional acoplado a Plegaria Eucarística I, II o III; Plegaria IV excluida) | Prefacio I de Adviento (`postconciliar:preface:advent-1`) + Plegaria Eucarística | Variante acoplada: el prefacio estacional exige una Plegaria Eucarística compatible (I sin *Communicantes*/*Hanc igitur* propios, II con prefacio estacional o III; queda excluida la IV por su prefacio invariable). Título, rúbrica de fechas y texto del prefacio permanecen sin cotejo sin conexión. |
| `pc-s02-b-communion-chant` | GIRM n. 87 | `permitted` | Antífona de la Comunión (*Ierusalem, surge*) / opciones de canto | Elección rubrical abierta; el estudio trata la antífona del Misal sin inventar selección local. |
| `pc-s02-b-solemn-blessing` | GIRM n. 90; *Variationes* 2008 p. 616 | `permitted` | Ritos conclusivos — Bendición solemne de Adviento u Oración sobre el pueblo | Opción *ad libitum*; texto retenido por derechos y sin cotejo sin conexión. |

## 5. Inventario ordenado de elementos del propio

Claves estables idénticas al par en inglés para mantener paridad de arquitectura en `proper-components.toml` y `research/chronology-inputs.toml`:

| Orden | Clave de elemento | Elemento litúrgico | Propietario | Cita / Identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido del Misal | *Populus Sion* (adaptación de `Is 30, 19. 30`) |
| 2 | `collect` | Oración colecta | Propietario compartido del Misal | *Omnipotens et misericors Deus* |
| 3 | `first-reading` | Primera lectura | Leccionario Año B (esta hoja) | `Is 40, 1-5. 9-11` |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario Año B (esta hoja) | `Sal 84 (85), 9ab-10. 11-12. 13-14` (numeración Vulgata/litúrgica `84`, hebrea `85`) |
| 5 | `second-reading` | Segunda lectura | Leccionario Año B (esta hoja) | `2 Pe 3, 8-14` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario Año B (esta hoja) | *Parate viam Domini* (`Lc 3, 4. 6`) |
| 7 | `gospel` | Evangelio | Leccionario Año B (esta hoja) | `Mc 1, 1-8` |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido del Misal | *Placare, Domine* |
| 9 | `preface-of-advent-i` | Prefacio I de Adviento | Propietario compartido del Misal | `postconciliar:preface:advent-1` (título, rúbrica de fechas y texto sin extraer sin conexión) |
| 10 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido del Misal | *Ierusalem, surge* (adaptación de `Bar 5, 5; 4, 36`) |
| 11 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido del Misal | *Repleti cibo* |
| 12 | `solemn-blessing-advent` | Bendición solemne de Adviento (opcional) | Propietario compartido del Misal | *Benedictio sollemnis in tempore Adventus* (opcional) |
