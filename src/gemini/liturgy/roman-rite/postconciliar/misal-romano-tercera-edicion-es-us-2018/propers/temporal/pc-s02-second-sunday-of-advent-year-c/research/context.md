# Resolución de contexto — II Domingo de Adviento, Año C (`PC-S02-C`, `es-US`)

## 1. Identidad, edición-localidad e independencia

- **Identidad canónica:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s02-second-sunday-of-advent-year-c` (`PC-S02-C`, padre `PC-S02`)
- **Proveedor y lengua:** `gemini`, español estadounidense (`es-US`), dirigido a una asamblea parroquial adulta hispana en los Estados Unidos (tratamiento constante de *ustedes* en la prosa propia y en todas las traducciones propias de fuentes originales latinas y griegas; *vosotros* únicamente dentro de citas textuales de la Biblia de Torres Amat).
- **Independencia estricta:** Investigación y redacción enteramente nativas en español a partir de `src/sources/` (testigos originales en latín y griego y Biblia de Torres Amat en español), sin consultar `src/gpt/`, `src/claude/`, el rito romano de 1962 ni traducciones inglesas intermedias.
- **Modo de publicación:** Tres documentos posconciliares bajo contrato `schema = 2` con `appointed_text_completeness = "rights-limited"`, `presentation_contract = "interpretive-pagination-v1"` y `chronology_presentation = "orientation-v4"` (Estudio extenso `main.tex`, Estudio conciso `synthesis.tex` y Homilía `homily.tex`).

## 2. Libros rectores, título litúrgico y derechos en español (`es-US`)

- **Título litúrgico oficial:** **II Domingo de Adviento** (*Dominica II Adventus*), tomado del apéndice *Títulos litúrgicos* del calendario de la USCCB (`2027`, p. impresa 54 / PDF p. 56; posición de derechos en `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` `[celebration_titles]`).
- **Misal Romano:** *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América (© 2014 USCCB–CEM; propios y adaptaciones de EE. UU. © 2017 USCCB; confirmación el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018), sobre la base latina del *Missale Romanum*, *editio typica tertia* (2002 / *reimpressio emendata* 2008). Cada oración se presenta por su íncipit latino y una descripción original en español de su petición, sin reproducir ni parafrasear el Misal ni componer oraciones vocales.
- **Leccionario:** *Ordo Lectionum Missae* (1981), **n. 6**; en español para EE. UU. se emplean los *Leccionarios* I, II y III de la Comisión Episcopal de Pastoral Litúrgica de la CEM (© 1987, 5.ª ed., septiembre de 2004), con enlace a `https://bible.usccb.org/es/bible/lecturas/120527.cfm` (**Leccionario n. 6**) y la salvedad de la USCCB de que los salmos responsoriales corresponden al *Leccionario* usado en México y cada parroquia puede emplear otro texto aprobado. La página diaria en vivo no está almacenada localmente sin conexión, por lo cual no se infiere su redacción ni eventuales cortes locales.
- **Texto bíblico de estudio:** *Sagrada Biblia* de Félix Torres Amat (Barcelona, Montaner y Simón, 1883–1884; transcripción CC0 Emendatio), cotejada frente a `scan-collation-f5fb50f1`, `scan-corrections-26102476` y la Vulgata Clementina.
- **Terminología litúrgica española:** Controlada por `src/sources/inventories/liturgical-terms-es-us-v1.toml` (*Antífona de entrada*, *Oración colecta*, *Primera lectura*, *Salmo responsorial*, *Segunda lectura*, *Aclamación antes del Evangelio*, *Evangelio*, *Oración sobre las ofrendas*, *Prefacio*, *Antífona de la Comunión*, *Oración después de la Comunión*, *Bendición solemne*, *Homilía*; documento rector *Instrucción General del Misal Romano*, IGMR).
- **Propietario compartido consumido:** `../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md` (sin duplicación).

## 3. Fecha civil, ciclo y precedencia (`2027-12-05`)

- **Fecha:** domingo 5 de diciembre de 2027 (`2027-12-05`), siete días después del I Domingo de Adviento (`2027-11-28`), dentro del año litúrgico 2027–2028 (año civil final `Y = 2028`).
- **Ciclos:** `2028 mod 3 = 0` → **Año C** (coincide con `PC-S02-C`); `Y = 2028` par → **Ciclo ferial II** (no rige domingos ni ferias de Adviento).
- **Precedencia:** Verificada mediante `tools/tpt calendar-days day --calendar postconciliar --date 2027-12-05 --format json`, el calendario de la USCCB para 2028 (`principal-celebrations-and-cycles`) y NUALC nn. 5, 59–60: no existe ninguna celebración fija coincidente el 5 de diciembre en el Calendario Romano General ni en el Propio de los Estados Unidos, y el domingo de Adviento (Parte I, puesto 2) se celebra íntegro.
