# Manifiesto de instancia litúrgica — II Domingo de Adviento, Año A (`PC-S02-A`)

## 1. Identidad y anclas de registro

- **Proveedor:** `gemini` (producción nativa e independiente en español `es-US` en tres documentos bajo `proper-study`; sin consultar otras ramas de proveedores ni hojas de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de edición-localidad (`es-US`):** [`propers/registry/`](../../registry/README.md) ([`formula-dispositions.md`](../../registry/formula-dispositions.md), [`occurrences-2025.md`](../../registry/occurrences-2025.md))
- **Autorización del plan de producción:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../guidance/liturgy/propers-production-plan.md) — autorizado para el proveedor `gemini` e identidad `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s02-second-sunday-of-advent-year-a`
- **ID permanente padre / clave de fórmula:** `PC-S02` / `PC-S02-A`
- **Slug de publicación completo:** `pc-s02-second-sunday-of-advent-year-a`
- **Familia de calendario:** `temporal` (rito romano posconciliar, `es-US`)
- **Propietario canónico compartido del formulario del Misal:** [`../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md`](../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md) (esta hoja remite a ese propietario y no duplica su cotejo del Misal)
- **Integridad de los textos señalados:** `rights-limited`
- **Destinatarios:** asamblea parroquial adulta hispana en los Estados Unidos (tratamiento constante de *ustedes* en toda la prosa propia y traducciones propias)

## 2. Ediciones rectoras, lengua, territorio y calendarios

- **Base latina del Misal:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — verificación y límites bajo el propietario compartido del formulario.
- **Misal vernáculo rector:** *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB; confirmación el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018). Ningún ejemplar del libro de altar está depositado aquí y no se reproduce ni parafrasea su texto en español (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).
- **Leccionario rector:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 4** (Año A), verificado localmente en `src/sources/calendars/postconciliar/propers.yaml` y `src/sources/inventories/postconciliar-seasonal-collation-v1.toml`. En español para los Estados Unidos se emplean los *Leccionarios* I, II y III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia Episcopal Mexicana (© 1987, 5.ª ed., septiembre de 2004), según la publicación oficial de la USCCB en `https://bible.usccb.org/es/bible/lecturas/120725.cfm` (**Leccionario n. 4**), con la salvedad de la USCCB de que los salmos responsoriales publicados corresponden al *Leccionario* usado en México y una parroquia puede utilizar otro texto aprobado. **Límite de verificación sin conexión:** la página viva `https://bible.usccb.org/es/bible/lecturas/120725.cfm` no está almacenada en caché local sin conexión; por tanto, no se infiere redacción alguna ni variante de límites del *Leccionario* mexicano.
- **Texto bíblico de estudio en dominio público:** *Sagrada Biblia*, trad. Félix Torres Amat (Barcelona, Montaner y Simón, 1883–1884; transcripción CC0 Emendatio), con aviso obligatorio de que es un texto de estudio en dominio público y **no** el texto proclamado en la Misa.
- **Lengua y territorio:** español de los Estados Unidos (`es-US`), diócesis de los Estados Unidos de América.
- **Calendarios rectores:** Calendario Romano General y Calendario Propio para las Diócesis de los Estados Unidos de América (USCCB *Liturgical Calendar* 2026, SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02`, pasaje verificado `principal-celebrations-and-cycles`; y apéndice en español *Títulos litúrgicos* del calendario USCCB 2027, p. impresa 54 / PDF p. 56: «II Domingo de Adviento»).
- **Fecha de referencia:** `2026-12-14`

## 3. Fecha civil, ciclo y resolución de concurrencia (`2025-12-07`)

- **Fecha civil:** domingo 7 de diciembre de 2025 (`2025-12-07`), siete días después del I Domingo de Adviento (`2025-11-30`).
- **Año litúrgico:** 2026 (comienza en las Primeras Vísperas del I Domingo de Adviento, `2025-11-30`, y concluye el sábado `2026-11-28`; año civil final `Y = 2026`).
- **Tiempo y rango:** Adviento; domingo de Adviento — Tabla de días litúrgicos, Parte I, puesto 2 (NUALC n. 59).
- **Ciclo dominical del Leccionario:** `2026 mod 3 = 1` → **Año A** (coincidencia exacta con `PC-S02-A`).
- **Ciclo ferial independiente:** `Y = 2026` (par) → **Ciclo ferial II** (OLM *Praenotanda* nn. 65, 69; registrado para plenitud del año litúrgico, pues no rige domingos ni ferias de Adviento).
- **Forma de Misa y contexto ritual:** Misa dominical ordinaria (una sola fórmula; sin Misa de vigilia propia; una Misa vespertina anticipada el sábado `2025-12-06` emplea el mismo formulario).
- **Resultado de ocurrencia y precedencia (`2025-12-07`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2025-12-07 --format json` arroja dos candidatos: `advent-2` (II Domingo de Adviento) y `saint-ambrose-bishop-doctor-church` (San Ambrosio, obispo y doctor de la Iglesia, memoria obligatoria del 7 de diciembre).
  - Según NUALC nn. 5, 14, 59–60, el II Domingo de Adviento (Parte I, puesto 2) prevalece enteramente sobre la memoria obligatoria de San Ambrosio (Parte III, puesto 10), que queda **omitida sin traslado ni conmemoración** en 2025 (cf. IGMR n. 355 sobre memorias en ferias).
  - Ninguna celebración propia nacional de EE. UU. cae el 7 de diciembre (la Inmaculada Concepción cae el lunes `2025-12-08`, de precepto en EE. UU., y Nuestra Señora de Guadalupe el viernes `2025-12-12`). Las celebraciones diocesanas, religiosas o parroquiales quedan fuera de la resolución nacional y, en todo caso, incluso una solemnidad propia (puesto 4) cedería ante el domingo de Adviento (puesto 2).

## 4. Universo semántico de variantes y selecciones abiertas

Estados controlados conforme a `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| ID de variante | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s02-a-occurrence-st-ambrose` | NUALC nn. 5, 14, 59–60 (cf. IGMR n. 355 sobre memorias en ferias); fecha fija `12-07` en domingo de Adviento | `omitted` | Memoria obligatoria de San Ambrosio, obispo y doctor de la Iglesia | Resuelta: omitida en 2025 sin traslado ni conmemoración; se celebra íntegro el II Domingo de Adviento (`PC-S02-A`). |
| `pc-s02-a-entrance-chant` | IGMR (EE. UU.) n. 48 | `permitted` | Antífona de entrada (*Populus Sion*) / opciones de canto | Elección rubrical abierta entre las cuatro opciones de canto o la recitación de la antífona del Misal cuando no hay canto; el estudio trata la antífona del Misal sin inventar selección local. |
| `pc-s02-a-penitential-or-sprinkling` | IGMR n. 51; *Ordo Missae* nn. 3–6 | `permitted` | Acto penitencial (formas A/B/C) o aspersión dominical | Elección rubrical abierta; no se asume opción parroquial. |
| `pc-s02-a-gloria` | IGMR n. 53 | `omitted` | *Gloria in excelsis* | Resuelta: omitido en todos los domingos de Adviento. |
| `pc-s02-a-lectionary-readings` | OLM (1981) n. 4; Leccionario n. 4 | `required` | Primera lectura (`Is 11, 1-10`), Segunda lectura (`Rm 15, 4-9`), Evangelio (`Mt 3, 1-12`) | Resuelta: forma única señalada para cada lectura (sin forma breve ni alternativa en el OLM). |
| `pc-s02-a-responsorial-psalm-common` | IGMR n. 61; salmos comunes de Adviento / salvedad del *Leccionario* mexicano | `appointed alternative` | Salmo responsorial (`Sal 71 (72), 2. 7-8. 12-13. 17`) frente a salmos comunes estacionales u otra versión aprobada del salterio | La asignación principal del OLM n. 4 es `Sal 71 (72), 2. 7-8. 12-13. 17`; la USCCB advierte que sus páginas emplean el salterio del *Leccionario* mexicano y que cada parroquia puede emplear otro texto aprobado o un salmo común estacional. |
| `pc-s02-a-sequence` | IGMR n. 64 | `not applicable` | Secuencia | Resuelta: no hay secuencia en Adviento. |
| `pc-s02-a-creed-form` | IGMR n. 68; *Ordo Missae* pp. 303–308 | `required` (con alternativa `permitted`) | Profesión de fe | Credo obligatorio el domingo; queda abierta la elección entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s02-a-offertory-chant` | IGMR n. 74 | `permitted` | Canto de ofertorio | Elección rubrical abierta (el Misal posconciliar no imprime antífona propia de ofertorio). |
| `pc-s02-a-preface-and-ep` | IGMR nn. 364, 365(a)–(d); *Ordo Missae* | `required` (Prefacio estacional acoplado a Plegaria Eucarística I, II o III; Plegaria IV excluida) | Prefacio I de Adviento (`postconciliar:preface:advent-1`) + Plegaria Eucarística | Variante acoplada: el prefacio estacional exige una Plegaria Eucarística compatible (I sin *Communicantes* ni *Hanc igitur* propios, II con prefacio estacional o III; queda excluida la IV por su prefacio invariable). Título, rúbrica de fechas y texto del prefacio permanecen sin cotejo sin conexión. |
| `pc-s02-a-communion-chant` | IGMR n. 87 | `permitted` | Antífona de la Comunión (*Ierusalem, surge*) / opciones de canto | Elección rubrical abierta; el estudio trata la antífona del Misal sin inventar selección local. |
| `pc-s02-a-solemn-blessing` | IGMR n. 90; *Variationes* 2008 p. 616 | `permitted` | Ritos conclusivos — Bendición solemne de Adviento u Oración sobre el pueblo | Opción *ad libitum*; texto retenido por derechos y sin cotejo sin conexión. |

## 5. Inventario ordenado de elementos del propio

| Orden | Clave de elemento | Elemento litúrgico | Propietario | Cita / Identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido del Misal | *Populus Sion* (adaptación de `Is 30, 19. 30`) |
| 2 | `collect` | Oración colecta | Propietario compartido del Misal | *Omnipotens et misericors Deus* |
| 3 | `first-reading` | Primera lectura | Leccionario Año A (esta hoja) | `Is 11, 1-10` |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario Año A (esta hoja) | `Sal 71 (72), 2. 7-8. 12-13. 17` (numeración Vulgata/litúrgica `71`, hebrea `72`) |
| 5 | `second-reading` | Segunda lectura | Leccionario Año A (esta hoja) | `Rm 15, 4-9` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario Año A (esta hoja) | *Parate viam Domini* (`Lc 3, 4. 6`) |
| 7 | `gospel` | Evangelio | Leccionario Año A (esta hoja) | `Mt 3, 1-12` |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido del Misal | *Placare, Domine* |
| 9 | `preface-of-advent-i` | Prefacio I de Adviento | Propietario compartido del Misal | `postconciliar:preface:advent-1` (título, rúbrica de fechas y texto sin extraer sin conexión) |
| 10 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido del Misal | *Ierusalem, surge* (adaptación de `Bar 5, 5; 4, 36`) |
| 11 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido del Misal | *Repleti cibo* |
| 12 | `solemn-blessing-advent` | Bendición solemne de Adviento (opcional) | Propietario compartido del Misal | *Benedictio sollemnis in tempore Adventus* (opcional) |
