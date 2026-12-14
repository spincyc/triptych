# Manifiesto de instancia litúrgica — IV Domingo de Adviento, Año C (`PC-S04-C`)

## 1. Identidad y anclajes de registro

- **Proveedor:** `gemini` (producción nativa independiente en español `es-US` bajo el contrato de tres documentos `proper-study`, redactada directamente en español a partir de fuentes latinas, griegas y españolas de dominio público o con licencia verificada, sin tomar material de otros proveedores ni de la familia litúrgica de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de la edición-región:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2027.md`](../../../registry/occurrences-2027.md))
- **ID permanente padre:** `PC-S04`
- **Clave permanente de fórmula:** `PC-S04-C`
- **Slug completo de publicación:** `pc-s04-fourth-sunday-of-advent-year-c`
- **Familia de calendario:** `temporal` (Rito romano posconciliar)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`](../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md) — único propietario de la evidencia de edición del Misal, sumas de comprobación, auditoría de variantes de *Notitiae* 2008, cuerpo latino colacionado de *Gratiam tuam* y límites de colación del Misal; esta hoja lo referencia sin duplicarlo.
- **Integridad del texto señalado:** `rights-limited` (etiqueta canónica en PDF: `Research PDF`)
- **Idioma y público destinatario:** Español para hispanos católicos de los Estados Unidos (`es-US`, tratamiento de *ustedes*; asamblea parroquial adulta hispana para la homilía)

## 2. Ediciones rectoras, idioma, territorio y calendarios

- **Misal latino y vernáculo rector:** *Missale Romanum*, *editio typica tertia* (2002 / *reimpressio emendata* 2008) y *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (`roman-missal-es-us-2018`, © 2014 USCCB–CEM; textos propios y adaptaciones de EE. UU. © 2017 USCCB; confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018) — colación y límites de derechos a cargo del propietario compartido del formulario (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).
- **Leccionario rector:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **n. 12** (Año C); *Leccionarios* I–III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia Episcopal Mexicana (© 1987, quinta edición septiembre de 2004), según los publica la USCCB para las celebraciones en español en los Estados Unidos (**Leccionario n. 12**, enlace oficial del día: <https://bible.usccb.org/es/bible/lecturas/121927.cfm>, página diaria no almacenada localmente en este entorno sin conexión). Se conserva la advertencia de la USCCB de que sus páginas imprimen el salterio mexicano por razones de permisos y que una parroquia puede emplear otro texto aprobado. No existe un Leccionario estadounidense en español vigente.
- **Idioma y territorio aprobados:** Español (`es-US`), diócesis de los Estados Unidos de América
- **Calendarios rectores:** Calendario Romano General (2002/2008 y decretos posteriores) y Calendario Propio para las diócesis de los Estados Unidos de América (USCCB *Liturgical Calendar* 2028, pasaje preliminar verificado `principal-celebrations-and-cycles`; lista *Títulos litúrgicos* del apéndice en español de 2027, p. 54 impresa / p. 56 del PDF: «IV Domingo de Adviento»)
- **Fecha de referencia:** `2026-12-14`

## 3. Ocurrencia fechada, ciclo y resolución de precedencia

- **Fecha civil resuelta:** Domingo 19 de diciembre de 2027 (`2027-12-19`)
- **Año litúrgico:** 2027–2028 (comienza en las Primeras Vísperas del I Domingo de Adviento, `2027-11-28`, y concluye el sábado `2028-12-02`; año civil final `Y = 2028`)
- **Tiempo litúrgico y grado:** Adviento (tramo del 17 al 24 de diciembre); Domingo de Adviento — Tabla de los días litúrgicos, Parte I, puesto 2 (*Normae universales de anno liturgico et de calendario* [NUALC], n. 59).
- **Ciclo dominical del Leccionario:** `2028 mod 3 = 0` → **Año C** (coincide exactamente con el objetivo `PC-S04-C`)
- **Ciclo ferial independiente:** `Y = 2028` (par) → **Año II** (OLM *Praenotanda* nn. 65, 69; rige únicamente las ferias del Tiempo Ordinario, no los domingos ni las ferias de Adviento)
- **Color litúrgico:** Sin verificación local extraída en `src/sources/` (véase el límite consignado en el propietario compartido del formulario).
- **Forma y contexto ritual:** Misa dominical ordinaria (formulario único; no existe Misa propia de vigilia; la Misa vespertina anticipada del sábado 18 de diciembre emplea el mismo formulario)
- **Resolución de ocurrencia (`2027-12-19`):**
  - El **IV Domingo de Adviento** (Tabla de los días litúrgicos, Parte I, puesto 2) prevalece sobre la feria privilegiada del 19 de diciembre (Parte II, puesto 9; OLM n. 195), que queda desplazada sin traslado ni conmemoración conforme a **NUALC nn. 5, 14, 59–60**. (No se cita `IGMR n. 355`, cuya disposición atañe a memorias en ferias privilegiadas, nunca a un domingo de Adviento.)
  - Ninguna celebración santoral del Calendario Romano General ni del Calendario Propio de los Estados Unidos cae el 19 de diciembre. Los calendarios diocesanos, religiosos o parroquiales quedan fuera de la resolución nacional; aun una solemnidad propia (puesto 4) cedería ante un domingo de Adviento (puesto 2).
  - Respaldado por el pasaje preliminar verificado del *Liturgical Calendar* 2028 de la USCCB (`principal-celebrations-and-cycles`) y la verificación aritmética independiente de `tools/tpt calendar-days`.

## 4. Universo semántico de variantes, selecciones resueltas y opciones abiertas

Estados controlados según `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| ID de variante | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s04-c-occurrence-feria-dec-19` | NUALC nn. 5, 14, 59 (puesto 2 frente a puesto 9), 60; OLM `feriae-adventus-175-201`; 19 de diciembre en domingo en 2027 | `omitted` | Feria privilegiada del 19 de diciembre (OLM n. 195) | Resuelta: desplazada por el IV Domingo de Adviento (puesto 2) sin traslado ni conmemoración; se celebra íntegramente `PC-S04-C`. Sin celebración santoral coincidente en el calendario general ni en el propio de EE. UU. |
| `pc-s04-c-entrance-chant` | IGMR / GIRM 48 | `permitted` | Antífona de entrada (*Rorate, caeli*) / opciones cantadas | Opción rubrical abierta entre los cantos aprobados en EE. UU. o la recitación de la antífona del Misal; se estudia la antífona del Misal sin asumir elección local. |
| `pc-s04-c-penitential-or-sprinkling` | GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Acto penitencial (formas A/B/C) o rito dominical de aspersión | Opción rubrical abierta; no se asume elección parroquial. |
| `pc-s04-c-gloria` | IGMR latina 53; GIRM 53 | `omitted` | *Gloria in excelsis* | Resuelta: omitido todos los domingos de Adviento. |
| `pc-s04-c-lectionary-readings` | OLM (1981) n. 12; Leccionario n. 12 | `required` | Primera lectura (`Miq 5, 1-4a` [Vg `5, 2-5a`]), Segunda lectura (`Heb 10, 5-10`), Evangelio (`Lc 1, 39-45`) | Resuelta: forma única señalada para cada lectura (sin forma breve ni alternativa en OLM n. 12). Página USCCB `2027-12-19` no almacenada localmente. |
| `pc-s04-c-responsorial-psalm-common` | GIRM 61; OLM n. 12 y salmos comunes de Adviento | `appointed alternative` | Salmo responsorial (`Sal 79 (80), 2ac. 3b. 15-16. 18-19`, respuesta v. 4) frente a salmo común estacional de Adviento (`Sal 24 (25)` o `Sal 84 (85)`) o *Graduale* | El texto primario señalado es el **Salmo 79 (80), 2ac. 3b. 15-16. 18-19** (estudiado íntegro); los salmos comunes estacionales de Adviento y la salvedad de la USCCB sobre el salterio del Leccionario mexicano permanecen abiertos. |
| `pc-s04-c-sequence` | GIRM 64 | `not applicable` | Secuencia | Resuelta: no hay secuencia en Adviento. |
| `pc-s04-c-creed-form` | IGMR latina 68; GIRM 68; *Ordo Missae* pp. 303–308 | `required` (con alternativa `permitted` del Símbolo de los Apóstoles) | Profesión de fe | Credo obligatorio en domingo; elección abierta entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s04-c-offertory-chant` | GIRM 74 | `permitted` | Canto del ofertorio | Opción rubrical abierta (el Misal posconciliar no imprime antífona propia de ofertorio). |
| `pc-s04-c-preface-and-ep` | GIRM 364, 365(a)–(d); propietario compartido del formulario | `required` (Prefacio estacional de Adviento acoplado a Plegaria Eucarística I, II o III; IV excluida) | Prefacio II de Adviento (`postconciliar:preface:advent-2`, 17–24 de diciembre) + Plegaria Eucarística | Variante acoplada: requiere Plegaria Eucarística compatible (I sin cláusulas propias de Adviento, II según IGMR 365b o III según IGMR 365c); **la Plegaria Eucarística IV queda excluida** por su prefacio invariable (IGMR 365d). Límites abiertos del Prefacio II en el propietario compartido. |
| `pc-s04-c-communion-chant` | GIRM 87 | `permitted` | Antífona de la Comunión (*Ecce Virgo concipiet*) / cantos de comunión | Opción rubrical abierta entre los cantos aprobados o la recitación de la antífona del Misal. |
| `pc-s04-c-solemn-blessing` | GIRM 90; propietario compartido del formulario | `permitted` | Ritos de conclusión — Bendición solemne de Adviento (*In Adventu*) u Oración sobre el pueblo | Opción facultativa *ad libitum*; texto protegido (véase el propietario compartido). |

## 5. Inventario ordenado de elementos propios

Claves canónicas ordenadas (en correspondencia exacta con `proper-components.toml` y `research/chronology-inputs.toml`):

| Orden | Clave de elemento | Unidad textual | Propietario | Cita / identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido del Misal | *Rorate, caeli* (`Is 45, 8`) |
| 2 | `collect` | Oración colecta | Propietario compartido del Misal | *Gratiam tuam* (propietario compartido) |
| 3 | `first-reading` | Primera lectura | Leccionario Año C (esta hoja) | `Miq 5, 1-4a` (Vg/Torres Amat `5, 2-5a`) |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario Año C (esta hoja) | `Sal 79 (80), 2ac. 3b. 15-16. 18-19` (R/. `4`) |
| 5 | `second-reading` | Segunda lectura | Leccionario Año C (esta hoja) | `Heb 10, 5-10` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario Año C (esta hoja) | *Ecce ancilla Domini* (`Lc 1, 38`) |
| 7 | `gospel` | Evangelio | Leccionario Año C (esta hoja) | `Lc 1, 39-45` |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido del Misal | *Altari tuo* (propietario compartido) |
| 9 | `preface-of-advent-ii` | Prefacio II de Adviento | Propietario compartido del Misal | `postconciliar:preface:advent-2` (propietario compartido) |
| 10 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido del Misal | *Ecce Virgo concipiet* (`Is 7, 14`) |
| 11 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido del Misal | *Sumpto pignore* (propietario compartido) |
| 12 | `solemn-blessing-advent` | Bendición solemne de Adviento (facultativa) | Propietario compartido del Misal | *Benedictio sollemnis in tempore Adventus* (propietario compartido) |
