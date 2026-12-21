# Resolución de contexto — La Natividad del Señor: Misa de la aurora (`PC-S05-ABC-DAWN`)

## 1. Modo de publicación y autorización

- **Autorización:** Producción posconciliar en español (`es-US`) de Google Gemini para `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn` (`PC-S05-ABC-DAWN`), viernes **25 de diciembre de 2026**, bajo el contrato de tres documentos (`Estudio amplio`, `Estudio conciso`, `Homilía`).
- **Modo de integridad textual:** `appointed_text_completeness = "rights-limited"` (etiqueta canónica en exportación PDF: `Research PDF`, con acompañantes `-synthesis` y `-homily`).
- **Independencia litúrgica y de proveedor:** Hoja estrictamente posconciliar bajo `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/`. No importa textos ni interpretaciones de `src/gpt/`, `src/claude/` ni de la familia de 1962; mantiene la arquitectura de secciones y claves de su contraparte inglesa de Gemini sin traducir ni leer su prosa.
- **Audiencia de la homilía:** asamblea parroquial hispana adulta en los Estados Unidos (`es-US`, *ustedes*).

---

## 2. Identidad exacta, libros rectores, territorio y propietario compartido

- **Clave permanente padre / formulario:** `PC-S05` / `PC-S05-ABC-DAWN` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Slug de publicación:** `pc-s05-nativity-of-the-lord-abc-dawn`.
- **Directorio canónico:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn`.
- **Edición-región y territorio:** `misal-romano-tercera-edicion-es-us-2018` — Diócesis de los Estados Unidos de América (`es-US`).
- **Adopción registral:** Adoptada el 2026-12-20 en `propers/registry/formula-dispositions.md` y fechada en `propers/registry/occurrences-2026.md`.
- **Propietario canónico compartido del formulario del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`.
  - **Límite de propiedad:** Únicamente el propietario compartido guarda la colación del Misal para las cuatro Misas de Navidad, el ajuste de cita en *Notitiae* 44 (2008) p. 370 (`Cf. Is 9,1.5`), la auditoría de derechos y el cuerpo latino colacionado de dominio público de la Antífona de entrada (*Lux fulgebit hodie super nos*, Pustet 1862 pp. 17–18).
- **Libros litúrgicos rectores:**
  1. *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008).
  2. *Misal Romano, tercera edición* (EE. UU., 2018; confirmado 1 de julio de 2016, *Prot. n. 170/14*; obligatorio desde el 2 de diciembre de 2018).
  3. *Ordo Lectionum Missae* (OLM, 1981), **n. 15** (*Ad Missam in aurora*, artefacto pp. 65–66, pp. impresas 11–12), y *Leccionario* en español aprobado para EE. UU. (CEPL–CEM), **n. 15**.
  4. *Instrucción General del Misal Romano* (IGMR, título oficial de la USCCB; titulada *Ordenación General del Misal Romano* en la página de 2003 de la Santa Sede) y *Normae universales de anno liturgico et de calendario* (NUALC). Dado que el repositorio no conserva aún un testigo textual íntegro en español de la IGMR (como documenta `liturgical-terms-es-us-v1.toml`), la consulta de los números `51–365(d)` en la edición inglesa estadounidense de 2011 (junto con el original típico latino de 2002) es estrictamente normativa y sin reproducción textual, empleándose siempre la terminología rubrical canónica en español.

---

## 3. Fecha civil, ciclos y ocurrencia (`2026-12-25`)

- **Fecha civil:** Viernes **25 de diciembre de 2026** (`2026-12-25`).
- **Cálculo del año litúrgico:** El Año litúrgico 2026–2027 comienza en las Primeras Vísperas del I Domingo de Adviento (`2026-11-29`) y concluye el sábado `2027-11-27` (`Y = 2027`). El Tiempo de Navidad se abre en las Primeras Vísperas de la Natividad el jueves 24 de diciembre de 2026 (NUALC n. 33). El viernes 25 de diciembre de 2026 es la solemnidad de **La Natividad del Señor**, día de precepto en los Estados Unidos (USCCB *Liturgical Calendar 2027*, artefacto pp. 15–17).
- **Ciclos:** Ciclo dominical `2027 mod 3 = 2` -> **Año B**; ciclo ferial `2027` impar -> **Ciclo I** (OLM *Praenotanda* nn. 65, 69). Para `PC-S05-ABC-DAWN`, el ciclo de lecturas es **`not applicable`** porque el Leccionario n. 15 es invariable en los ciclos A, B y C.
- **Resultado exacto de `calendar-days`:** `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` devuelve `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = false`, `appointed = null`, `candidates = ["nativity", "nativity-lord"]` (resueltos como `same_celebration` en `rubrics.yaml`, puesto 2), `commemorations = []`, `unresolved = []`.
- **Precedencia y estructura de las cuatro Misas:** Tabla de los días litúrgicos, Parte I, puesto 2 (NUALC nn. 32–35, 59). Ninguna memoria santoral compite el 25 de diciembre en el calendario posconciliar (la antigua conmemoración de santa Anastasia no figura en el Calendario Romano General actual). La Misa de la aurora (n. 15) es la tercera de las cuatro Misas propias de Navidad (vigilia n. 13, noche n. 14, aurora n. 15, día n. 16; OLM nn. 14–16 permiten adaptación pastoral entre los tres conjuntos diurnos).
- **Límite documental abierto:** La página `https://bible.usccb.org/es/bible/lecturas/122526.cfm` no tiene copia local verificada, y los salmos responsoriales publicados en español por la USCCB siguen el *Leccionario* mexicano con salvedad expresa para las parroquias estadounidenses.

---

## 4. Inventario ordenado de los doce elementos propios y variantes

Las doce claves ordenadas (`entrance-antiphon`, `collect`, `first-reading`, `responsorial-psalm`, `second-reading`, `gospel-acclamation`, `gospel`, `prayer-over-the-offerings`, `preface-of-the-nativity`, `communion-antiphon`, `prayer-after-communion`, `solemn-blessing-nativity`) y las doce ramas semánticas (`pc-s05-abc-dawn-mass-form-choice`, `pc-s05-abc-dawn-entrance-chant`, `pc-s05-abc-dawn-penitential-act`, `pc-s05-abc-dawn-gloria`, `pc-s05-abc-dawn-lectionary-readings`, `pc-s05-abc-dawn-responsorial-psalm`, `pc-s05-abc-dawn-sequence`, `pc-s05-abc-dawn-creed-form`, `pc-s05-abc-dawn-offertory-chant`, `pc-s05-abc-dawn-preface-and-ep`, `pc-s05-abc-dawn-communion-chant`, `pc-s05-abc-dawn-solemn-blessing`) coinciden íntegramente con `instance/manifest.md`, `propers/verified.md`, `research/chronology-inputs.toml` y `proper-components.toml`.

---

## 5. Régimen de derechos y testigos lícitos

- **Prohibiciones absolutas:** No se reproduce, reconstruye ni parafrasea de cerca ningún texto español del *Misal Romano* (2018), ningún texto del *Leccionario* mexicano (CEPL–CEM), ni ninguno de los cuerpos latinos modernos retenidos (*Da, quaesumus, omnipotens Deus*; *Munera nostra, quaesumus, Domine*; Prefacios de la Natividad I–III; *Communicantes* propio; *Exsulta, filia Sion*; *Da nobis, Domine, Filii tui nativitatem*; Bendición solemne n. 2). No se cita ni enlaza ninguna edición no vinculada de Wilson (1894/1915).
- **Único cuerpo latino propio admitido:** Antífona de entrada *Lux fulgebit hodie super nos* (Pustet 1862 pp. 17–18, propiedad del propietario compartido), con ajuste de cita bíblica `Cf. Is 9,1.5` en *Notitiae* 44 (2008) p. 370.
- **Escritura de estudio en español:** *Sagrada Biblia* de Félix Torres Amat (Barcelona: Montaner y Simón, 1883–1884; transcripción CC0 Emendatio) con aviso expreso de texto de estudio no proclamado.
- **Testigos originales de Padres y Doctores:** Cien por ciento verificados directamente en latín, griego o traducciones españolas publicadas (`Sabbatismus`, CC BY-SA 4.0), sin traducciones inglesas intermedias (`npnf`, `catena-aurea-oxford`, `lasance`, `brenton`).
