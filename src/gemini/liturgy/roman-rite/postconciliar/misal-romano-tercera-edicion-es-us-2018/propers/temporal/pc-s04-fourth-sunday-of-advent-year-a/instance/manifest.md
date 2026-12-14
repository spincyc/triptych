# Manifiesto de instancia litúrgica — IV Domingo de Adviento, Año A (`PC-S04-A`)

## 1. Identidad y anclajes de registro

- **Proveedor:** `gemini` (producción nativa independiente en español `es-US` bajo el contrato de tres documentos `proper-study`, redactada directamente en español desde fuentes latinas, griegas y españolas verificadas, sin consultar otras ramas de proveedores ni la familia litúrgica de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de la edición-región:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2025.md`](../../../registry/occurrences-2025.md))
- **ID permanente padre / clave de fórmula:** `PC-S04` / `PC-S04-A`
- **Slug completo de publicación:** `pc-s04-fourth-sunday-of-advent-year-a`
- **Familia de calendario:** `temporal` (Rito romano posconciliar, `es-US`)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`](../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md) (esta hoja remite a ese propietario único y no duplica su evidencia de edición, localizadores, sumas de comprobación ni auditoría de variaciones del Misal)
- **Integridad del texto señalado:** `rights-limited` (etiqueta canónica en PDF: `Research PDF`)
- **Idioma y público destinatario:** Español para hispanos católicos de los Estados Unidos (`es-US`, tratamiento constante de *ustedes*; asamblea parroquial adulta hispana para la homilía)

## 2. Ediciones rectoras, idioma, territorio y calendarios

- **Base latina y Misal vernáculo rector:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008), y *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (`roman-missal-es-us-2018`; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018; base mexicana © 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB) — verificación del formulario fijo, régimen de derechos y límites abiertos a cargo del propietario compartido del formulario (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).
- **Leccionario rector:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 10** (Año A), verificado localmente mediante `src/sources/calendars/postconciliar/propers.yaml` (líneas 1326–1520) y `src/sources/inventories/postconciliar-seasonal-collation-v1.toml`. En español para los Estados Unidos se emplean los *Leccionarios* I, II y III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia Episcopal Mexicana (© 1987, 5.ª ed., septiembre de 2004), según la publicación oficial de la USCCB (**Leccionario n. 10**, enlace oficial del día: <https://bible.usccb.org/es/bible/lecturas/122125.cfm>), con la salvedad oficial de la USCCB de que los salmos responsoriales publicados corresponden al *Leccionario* mexicano y una parroquia puede usar otro texto aprobado. **Límite de verificación sin conexión:** la página viva <https://bible.usccb.org/es/bible/lecturas/122125.cfm> no está almacenada localmente; no se infiere redacción concreta ni variante de corte del *Leccionario* mexicano.
- **Texto bíblico de estudio en dominio público:** *Sagrada Biblia*, trad. Félix Torres Amat (Barcelona: Montaner y Simón, 1883–1884; transcripción CC0 Emendatio), comprobada contra `scan-collation-f5fb50f1` y `scan-corrections-26102476`, con aviso permanente de que es un texto de estudio en dominio público y **no** el texto proclamado en la Misa.
- **Idioma y territorio aprobados:** Español (`es-US`), diócesis de los Estados Unidos de América.
- **Calendarios rectores:** Calendario Romano General (2002/2008 y decretos posteriores) y Calendario Propio para las diócesis de los Estados Unidos de América (USCCB *Liturgical Calendar* 2026, pasaje verificado `principal-celebrations-and-cycles`, y apéndice *Títulos litúrgicos* del calendario USCCB 2027, p. 54 impresa / p. 56 del PDF: «IV Domingo de Adviento»).
- **Fecha de referencia:** `2026-12-14`

## 3. Ocurrencia fechada, ciclo y resolución de precedencia (`2025-12-21`)

- **Fecha civil resuelta:** Domingo **21 de diciembre de 2025** (`2025-12-21`), dentro de las ferias mayores de Adviento (17–24 de diciembre).
- **Año litúrgico:** 2026 (comienza en las Primeras Vísperas del I Domingo de Adviento, `2025-11-30`, y concluye el sábado `2026-11-28`; año civil final `Y = 2026`).
- **Tiempo litúrgico y grado:** Adviento (tramo del 17 al 24 de diciembre); Domingo de Adviento — Tabla de los días litúrgicos, Parte I, puesto 2 (NUALC n. 59).
- **Ciclo dominical del Leccionario:** `2026 mod 3 = 1` → **Año A** (coincide exactamente con el objetivo `PC-S04-A`).
- **Ciclo ferial independiente:** `Y = 2026` (par) → **Ciclo ferial II** (OLM *Praenotanda* nn. 65, 69; rige únicamente las ferias del Tiempo Ordinario, no los domingos ni las ferias de Adviento).
- **Forma y contexto ritual:** Misa dominical ordinaria (fórmula única; sin Misa propia de vigilia; la Misa vespertina anticipada del sábado `2025-12-20` emplea las mismas lecturas y oraciones).
- **Resolución de ocurrencia (`2025-12-21`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2025-12-21 --format json` arroja dos candidatos: `advent-4` (IV Domingo de Adviento) y `saint-peter-canisius-priest-doctor-church` (San Pedro Canisio, presbítero y doctor de la Iglesia, memoria libre del 21 de diciembre).
  - Conforme a **NUALC nn. 5, 14, 59 (Parte I, puesto 2 frente a Parte II, puesto 9 y Parte III, puesto 12) y 60**, el IV Domingo de Adviento prevalece íntegramente tanto sobre la feria privilegiada del 21 de diciembre (OLM n. 197) como sobre la memoria libre de San Pedro Canisio, que queda **omitida sin traslado ni conmemoración** en 2025. (No se invoca IGMR n. 355 para un domingo de Adviento, pues dicho número regula únicamente las memorias en ferias privilegiadas.)
  - Ninguna celebración propia nacional de los Estados Unidos cae el 21 de diciembre; los calendarios diocesanos, religiosos o parroquiales quedan fuera de esta resolución nacional y, en todo caso, aun una solemnidad propia (puesto 4) cedería ante un domingo de Adviento (puesto 2).

## 4. Universo semántico de variantes, selecciones resueltas y opciones abiertas

Estados controlados según `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| ID de variante | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s04-a-occurrence-feria-and-canisius` | NUALC nn. 5, 14, 59 (puesto 2 frente a puestos 9 y 12), 60; OLM n. 197; 21 de diciembre en domingo en 2025 | `omitted` | Feria privilegiada del 21 de diciembre y memoria libre de san Pedro Canisio, presbítero y doctor | Resuelta: ambas quedan desplazadas por el IV Domingo de Adviento sin traslado ni conmemoración; se celebra íntegramente `PC-S04-A`. |
| `pc-s04-a-entrance-chant` | IGMR n. 48 | `permitted` | Antífona de entrada (*Rorate, caeli*) / opciones cantadas | Opción rubrical abierta entre las opciones cantadas aprobadas en EE. UU. o la recitación de la antífona del Misal; el estudio trata la antífona del Misal sin suponer elección parroquial. |
| `pc-s04-a-penitential-or-sprinkling` | IGMR n. 51; *Ordo Missae* nn. 3–6 | `permitted` | Acto penitencial (formas A/B/C) o rito dominical de aspersión | Opción rubrical abierta; no se asume elección local. |
| `pc-s04-a-gloria` | IGMR n. 53 | `omitted` | *Gloria in excelsis* | Resuelta: omitido todos los domingos de Adviento. |
| `pc-s04-a-lectionary-readings` | OLM (1981) n. 10; Leccionario n. 10 | `required` | Primera lectura (`Is 7, 10-14`), Segunda lectura (`Rm 1, 1-7`), Evangelio (`Mt 1, 18-24`) | Resuelta: forma única señalada para cada lectura (sin forma breve ni lectura alternativa en OLM n. 10; `Mt 1, 25` queda fuera del corte litúrgico). |
| `pc-s04-a-responsorial-psalm-common` | IGMR n. 61; OLM n. 10 y salmos comunes de Adviento | `appointed alternative` | Salmo responsorial (`Sal 23 (24), 1-2. 3-4ab. 5-6`, R/. cf. `7c` y `10b`) frente a salmo común estacional de Adviento (`Sal 24 (25)` o `Sal 84 (85)`) o *Graduale* | El texto primario señalado es `Sal 23 (24), 1-2. 3-4ab. 5-6`; los salmos comunes estacionales de Adviento y la salvedad de la USCCB sobre el salterio del Leccionario mexicano permanecen abiertos. |
| `pc-s04-a-sequence` | IGMR n. 64 | `not applicable` | Secuencia | Resuelta: no hay secuencia en Adviento. |
| `pc-s04-a-creed-form` | IGMR n. 68; *Ordo Missae* | `required` (con alternativa `permitted` del Símbolo de los Apóstoles) | Profesión de fe | Credo obligatorio en domingo; elección abierta entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s04-a-offertory-chant` | IGMR n. 74 | `permitted` | Canto del ofertorio | Opción rubrical abierta (el Misal posconciliar no imprime antífona propia de ofertorio). |
| `pc-s04-a-preface-and-ep` | IGMR nn. 79, 364, 365(a)–(d); *Ordo Missae* | `required` (Prefacio estacional de Adviento acoplado a Plegaria Eucarística I, II o III; IV excluida) | Prefacio II de Adviento (`postconciliar:preface:advent-2`, 17–24 de diciembre) + Plegaria Eucarística | Variante acoplada: requiere Plegaria Eucarística compatible (I sin insertos propios de Adviento, II con prefacio estacional permitido por IGMR 365b, o III por IGMR 365c); **la Plegaria Eucarística IV queda excluida** por su prefacio invariable (IGMR 365d). Límites abiertos del Prefacio II en el propietario compartido. |
| `pc-s04-a-communion-chant` | IGMR n. 87 | `permitted` | Antífona de la Comunión (*Ecce Virgo concipiet*) / cantos de comunión | Opción rubrical abierta entre las opciones cantadas aprobadas o la recitación de la antífona del Misal. |
| `pc-s04-a-solemn-blessing` | IGMR n. 90; propietario compartido del formulario | `permitted` | Ritos de conclusión — Bendición solemne de Adviento (*In Adventu*) u Oración sobre el pueblo | Opción facultativa *ad libitum*; régimen de derechos y límites en el propietario compartido. |

## 5. Inventario ordenado de elementos propios

Claves canónicas ordenadas (sincronizadas con `proper-components.toml` y `research/chronology-inputs.toml`):

| Orden | Clave de elemento | Unidad textual | Propietario | Cita / identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido del Misal | *Rorate, caeli* (`Is 45, 8`) |
| 2 | `collect` | Oración colecta | Propietario compartido del Misal | *Gratiam tuam* (propiedad del formulario compartido) |
| 3 | `first-reading` | Primera lectura | Leccionario Año A (esta hoja) | `Is 7, 10-14` |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario Año A (esta hoja) | `Sal 23 (24), 1-2. 3-4ab. 5-6` (R/. cf. `7c` y `10b`) |
| 5 | `second-reading` | Segunda lectura | Leccionario Año A (esta hoja) | `Rm 1, 1-7` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario Año A (esta hoja) | *Ecce virgo concipiet* (`Mt 1, 23`) |
| 7 | `gospel` | Evangelio | Leccionario Año A (esta hoja) | `Mt 1, 18-24` |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido del Misal | *Altari tuo* |
| 9 | `preface-of-advent-ii` | Prefacio II de Adviento | Propietario compartido del Misal | `postconciliar:preface:advent-2` (propiedad del formulario compartido) |
| 10 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido del Misal | *Ecce Virgo concipiet* (`Is 7, 14`) |
| 11 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido del Misal | *Sumpto pignore* |
| 12 | `solemn-blessing-advent` | Bendición solemne de Adviento (facultativa) | Propietario compartido del Misal | *Benedictio sollemnis in tempore Adventus* (`In Adventu`, facultativa) |
