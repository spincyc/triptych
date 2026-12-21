# Manifiesto de instancia litúrgica — La Natividad del Señor: Misa de la aurora (`PC-S05-ABC-DAWN`)

## 1. Identidad y anclas registrales

- **Proveedor:** `gemini` (producción independiente de Google Gemini bajo el contrato de tres documentos en español `es-US`; nada tomado de `src/gpt/`, `src/claude/` ni del calendario del rito romano de 1962)
- **Registro estable:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Registro de la edición-región:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Plan de producción:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../../../guidance/liturgy/propers-production-plan.md) — autorizado para `gemini`, identidad `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn` (modo posconciliar ordinario en tres documentos; NO `reference-only`)
- **Identificador permanente padre:** `PC-S05`
- **Clave permanente del formulario:** `PC-S05-ABC-DAWN`
- **Slug completo de publicación:** `pc-s05-nativity-of-the-lord-abc-dawn`
- **Familia de calendario:** `temporal` (rito romano posconciliar)
- **Propietario canónico compartido del formulario del Misal:** [`../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) — único propietario de la colación del Misal para las cuatro Misas de Navidad, sumas de comprobación de testigos, variantes de *Notitiae* 44 (2008), régimen de derechos y el único cuerpo latino colacionado en dominio público de esta Misa (*Lux fulgebit hodie super nos*, Pustet 1862 pp. 17–18). Esta hoja remite a ese propietario y no duplica su colación del Misal.
- **Integridad del texto señalado:** `rights-limited` (etiqueta de exportación PDF canónica: `Research PDF`)
- **Audiencia de la homilía:** asamblea parroquial hispana adulta en los Estados Unidos (`es-US`, tratamiento de *ustedes*)

## 2. Ediciones rectoras, lengua, territorio y calendarios

- **Ediciones rectoras del Misal:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), y *Misal Romano, tercera edición* para las diócesis de los Estados Unidos (confirmado el 1 de julio de 2016, *Prot. n. 170/14*; obligatorio desde el 2 de diciembre de 2018; © 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB) — colación y límites de derechos bajo el propietario compartido.
- **Leccionario rector:** *Ordo Lectionum Missae* (OLM), *editio typica altera* (1981), **n. 15** (*Ad Missam in aurora*, artefacto pp. 65–66, pp. impresas 11–12); *Leccionarios* I–III de la Comisión Episcopal de Pastoral Litúrgica (CEPL) de la Conferencia del Episcopado Mexicano (CEM, © 1987, 5.ª ed. septiembre de 2004) usados en las diócesis de los Estados Unidos (**Leccionario n. 15**, invariable en los años A, B y C). Se mantiene la advertencia de la USCCB de que los salmos responsoriales publicados en español proceden del *Leccionario* mexicano y las parroquias pueden emplear otro texto aprobado.
- **Lengua y territorio aprobados:** Español (`es-US`), Diócesis de los Estados Unidos de América.
- **Calendarios rectores:** Calendario Romano General y Calendario Propio para las Diócesis de los Estados Unidos de América (*Liturgical Calendar for the Dioceses of the United States of America* 2026 y 2027, con el apéndice español *Títulos litúrgicos*).
- **Fecha de referencia (*as-of*):** `2026-12-20`.

## 3. Resolución de la ocurrencia, ciclo y precedencia (`2026-12-25`)

- **Fecha civil solicitada:** Viernes **25 de diciembre de 2026** (`2026-12-25`)
- **Año litúrgico:** 2026–2027 (iniciado en las Primeras Vísperas del I Domingo de Adviento, `2026-11-29`, hasta el sábado `2027-11-27`; año civil final `Y = 2027`)
- **Tiempo litúrgico y grado:** Tiempo de Navidad (*Tempus Nativitatis*), abierto en las Primeras Vísperas del 24 de diciembre (NUALC n. 33); Solemnidad del Señor — Tabla de los días litúrgicos, Parte I, puesto 2 (NUALC nn. 32–35, 59); día de precepto en los Estados Unidos.
- **Ciclos del año litúrgico frente al ciclo de lecturas de la celebración:**
  - Ciclo dominical del año litúrgico: `2027 mod 3 = 2` -> **Año B**; ciclo ferial independiente: `Y = 2027` (impar) -> **Ciclo ferial I** (OLM *Praenotanda* nn. 65, 69; no rigen en solemnidades ni en Tiempo de Navidad).
  - **Ciclo de lecturas de la celebración (`PC-S05-ABC-DAWN`):** **`not applicable`** (`ABC` es marcador verificado de cobertura anual invariable para el Leccionario n. 15 en los tres ciclos dominicales).
- **Forma de Misa y contexto ritual:** Tercera de las cuatro Misas propias de Navidad — **Misa de la aurora** (*Ad Missam in aurora*, Leccionario n. 15), celebrada al despuntar el alba del 25 de diciembre (entre la Misa de la noche [n. 14] y la Misa del día [n. 16], tras la Misa vespertina de la vigilia del 24 de diciembre [n. 13]). Conforme a OLM nn. 14–16, por necesidad pastoral cualquier Misa del día de Navidad puede escoger las lecturas más oportunas entre los tres conjuntos diurnos; esta hoja estudia íntegramente el conjunto propio de la Misa de la aurora (n. 15).
- **Resultado del cálculo determinista y verificación del calendario (`2026-12-25`):**
  - Salida exacta de `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json`:
    - `status = "ok"`, `date = "2026-12-25"`, `calendar = "postconciliar"`, `year = 2027`, `season = "christmas"`, `week = null`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, **`ranked = false`**, **`appointed = null`**, `candidates = [{"key": "nativity", "origin": "temporal", "rule": "25 December", "section": "seasonal"}, {"key": "nativity-lord", "origin": "fixed-date", "rank": "Solemnity", "section": "christological"}]`, `commemorations = []`, `ferial_formulary = []`, `unresolved = []`.
  - En `src/sources/calendars/postconciliar/rubrics.yaml`, ambos candidatos resuelven como `same_celebration` (puesto 2 `place-2-great-day`). Ninguna memoria ni fiesta santoral compite el 25 de diciembre en el Calendario Romano General ni en el Propio de los Estados Unidos (la antigua conmemoración romana de santa Anastasia en la Misa de la aurora no figura en el Calendario Romano General posconciliar).
  - Confirmado directamente por el testigo fechado local *Liturgical Calendar for the Dioceses of the United States of America 2027*, `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artefacto pp. 15–17: viernes 25 de diciembre de 2026, La Natividad del Señor, Solemnidad, día de precepto, cuatro Misas con Leccionario nn. 13–16). La página HTML de `https://bible.usccb.org/es/bible/lecturas/122526.cfm` para el 25 de diciembre de 2026 no cuenta con copia local verificada (límite documental explícito; se mantiene la salvedad del salmo responsorial del *Leccionario* mexicano).

## 4. Universo semántico de variantes, resoluciones y elecciones abiertas

Los estados controlados siguen `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Los detalles de colación y derechos propios del Misal residen en el propietario compartido.

| ID de variante | Autoridad y condición | Estado controlado | Elementos afectados | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s05-abc-dawn-mass-form-choice` | OLM (1981) nn. 14–16; *Missale Romanum* *In Nativitate Domini* | `appointed alternative` | Cuatro Misas de Navidad (nn. 13–16); selección pastoral entre los tres conjuntos diurnos (nn. 14–16) | Se estudia íntegramente la Misa de la aurora (*Ad Missam in aurora*, Leccionario n. 15); queda abierta la selección pastoral entre los conjuntos de noche (n. 14) o día (n. 16) según la utilidad de la asamblea. |
| `pc-s05-abc-dawn-entrance-chant` | IGMR n. 48 (adaptación EE. UU.) | `permitted` | Antífona de entrada (*Lux fulgebit hodie super nos*) / opciones de canto de entrada | Elección abierta entre las cuatro opciones aprobadas en EE. UU. o la antífona del Misal (cuerpo latino de dominio público en el propietario compartido); no se supone ninguna selección local. |
| `pc-s05-abc-dawn-penitential-act` | IGMR n. 51; *Ordo Missae* nn. 3–6 | `required` | Acto penitencial (fórmulas A, B o C) | Obligatorio (solemnidad en viernes; no aplica el rito dominical de aspersión); elección abierta entre las fórmulas A, B y C. |
| `pc-s05-abc-dawn-gloria` | IGMR n. 53 | `required` | *Gloria in excelsis* | Obligatorio en toda solemnidad. |
| `pc-s05-abc-dawn-lectionary-readings` | OLM (1981) n. 15; Leccionario n. 15 | `required` | Primera lectura (`Is 62, 11-12`), Segunda lectura (`Tit 3, 4-7`), Evangelio (`Lc 2, 15-20`) | Forma única señalada para cada lectura dentro de la Misa de la aurora (sin forma breve en el n. 15). |
| `pc-s05-abc-dawn-responsorial-psalm` | IGMR n. 61; OLM (1981) n. 15; salvedad USCCB sobre el *Leccionario* mexicano | `required` (con opciones `permitted`) | Salmo responsorial (`Sal 96 [97], 1. 6. 11-12`) | Se estudia íntegramente el salmo propio; permanecen abiertas las opciones cantadas del *Graduale* / *Graduale Simplex*, el salmo común de Navidad y la salvedad de la USCCB sobre el salterio mexicano. |
| `pc-s05-abc-dawn-sequence` | IGMR n. 64 | `not applicable` | Secuencia | No hay secuencia en la Natividad del Señor. |
| `pc-s05-abc-dawn-creed-form` | IGMR n. 68 | `required` (con alternativa `permitted`) | Profesión de fe | Credo obligatorio en solemnidad; elección abierta entre el Símbolo niceno-constantinopolitano y el Símbolo de los Apóstoles. |
| `pc-s05-abc-dawn-offertory-chant` | IGMR n. 74 | `permitted` | Canto del ofertorio | Elección rubrical abierta (sin antífona propia impresa en el Misal); no se supone ninguna selección local. |
| `pc-s05-abc-dawn-preface-and-ep` | IGMR nn. 364, 365 a–d; propietario compartido | `required` (elección acoplada) | Prefacios de la Natividad I–III (`postconciliar:preface:nativity-1`, `-2`, `-3`) + Plegaria Eucarística compatible (Plegaria I con *Communicantes* propio de Navidad, Plegaria II o Plegaria III; Plegaria IV excluida) | Elección acoplada de Prefacio propio (tres Prefacios de Navidad permitidos; textos retenidos) junto con la Plegaria Eucarística I (*Communicantes* propio), II (IGMR 365b) o III (IGMR 365c); **Plegaria IV excluida** por IGMR 365d. |
| `pc-s05-abc-dawn-communion-chant` | IGMR n. 87 | `permitted` | Antífona de la Comunión (*Exsulta, filia Sion*, referencia bíblica `Zac 9, 9`) / opciones de canto | Elección abierta entre las opciones cantadas aprobadas en EE. UU. o la antífona del Misal (redacciones latina moderna y española retenidas; texto de estudio de `Zac 9, 9` en Torres Amat con aviso, distinguido de la antífona abreviada). |
| `pc-s05-abc-dawn-solemn-blessing` | IGMR n. 90; propietario compartido | `permitted` | Ritos de conclusión — Bendición solemne facultativa n. 2 (*In Nativitate Domini*, `postconciliar:2002:solemn-blessings:2`) | Enriquecimiento facultativo de la bendición final (texto retenido); no se supone ninguna selección local. |

## 5. Inventario ordenado de elementos del propio

Claves canónicas sincronizadas entre este manifiesto, `research/context.md`, `research/chronology-inputs.toml` y `proper-components.toml`:

| Orden | Clave de elemento | Unidad textual | Propietario | Cita / Identificador |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Antífona de entrada | Propietario compartido del Misal | *Lux fulgebit hodie super nos* (`Cf. Is 9, 1. 5; Lc 1, 33` [Vulgata `Is 9, 2. 6`]; cuerpo latino colacionado en el propietario compartido) |
| 2 | `collect` | Oración colecta | Propietario compartido del Misal | *Da, quaesumus, omnipotens Deus* (retenida; conclusión larga, IGMR 54) |
| 3 | `first-reading` | Primera lectura | Leccionario n. 15 (esta hoja) | `Is 62, 11-12` |
| 4 | `responsorial-psalm` | Salmo responsorial | Leccionario n. 15 (esta hoja) | `Sal 96 (97), 1. 6. 11-12` (Vulgata 96 / Hebreo 97) |
| 5 | `second-reading` | Segunda lectura | Leccionario n. 15 (esta hoja) | `Tit 3, 4-7` |
| 6 | `gospel-acclamation` | Aclamación antes del Evangelio | Leccionario n. 15 (esta hoja) | *Aleluya* — `Lc 2, 14` |
| 7 | `gospel` | Evangelio | Leccionario n. 15 (esta hoja) | `Lc 2, 15-20` |
| 8 | `prayer-over-the-offerings` | Oración sobre las ofrendas | Propietario compartido del Misal | *Munera nostra, quaesumus, Domine* (retenida; conclusión breve, IGMR 77) |
| 9 | `preface-of-the-nativity` | Prefacios de la Natividad del Señor I–III | Propietario compartido del Misal | `postconciliar:preface:nativity-1`, `-2`, `-3` (retenidos) |
| 10 | `communion-antiphon` | Antífona de la Comunión | Propietario compartido del Misal | *Exsulta, filia Sion* (referencia bíblica `Zac 9, 9`; redacciones latina moderna y española retenidas) |
| 11 | `prayer-after-communion` | Oración después de la Comunión | Propietario compartido del Misal | *Da nobis, Domine, Filii tui nativitatem* (retenida; conclusión breve, IGMR 89) |
| 12 | `solemn-blessing-nativity` | Bendición solemne facultativa de la Natividad del Señor | Propietario compartido del Misal | `postconciliar:2002:solemn-blessings:2` (*In Nativitate Domini*, facultativa; retenida) |
