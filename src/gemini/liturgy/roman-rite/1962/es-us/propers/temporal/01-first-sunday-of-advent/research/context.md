# Contexto e inventario completo: Primer Domingo de Adviento (*Missale Romanum* de 1962, edición en español `es-US`)

## 1. Identidad de la edición, destinatarios y separación litúrgica

- **Hoja canónica:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent`
- **Proveedor:** `gemini`
- **Idioma y registro de publicación:** Español para los Estados Unidos (`es-US`), redactado de forma nativa para una asamblea parroquial hispana adulta en los Estados Unidos; tratamiento de *ustedes* en toda la prosa del estudio y de la homilía (nunca *vosotros* fuera de citas literales de Torres Amat o testimonios históricos).
- **Relación con la contraparte inglesa:** Su contraparte en idioma predeterminado es `gemini/liturgy/roman-rite/1962/propers/temporal/01-first-sunday-of-advent`. Los registros de investigación de la contraparte se consultaron únicamente como pistas (mediante el dossier de transferencia) y cada locus utilizado fue reverificado directamente en `src/sources/`. Se conserva exactamente la arquitectura de secciones (mismas claves y tipos de componentes en las mismas regiones y orden, mismas claves de interpretaciones y de elementos); jamás se consultaron, tradujeron ni parafrasearon las secciones redactadas de la contraparte inglesa (`sections/`, `main.tex`, `synthesis.tex`, `homily.tex`).
- **Aislamiento litúrgico estricto de 1962:** Esta edición pertenece exclusivamente al rito romano de 1962 (*Missale Romanum* de 1962 y *Codex Rubricarum* de 1960), sin mezclar ningún ciclo dominical (A/B/C), lectura del *Leccionario* ni rúbrica del rito posconciliar.
- **Modo de publicación del texto propio:** `appointed_text_completeness = "complete"` (etiqueta derivada `Full PDF`), bajo `proper-components.toml` esquema 2 (`calendar = "roman-1962"`, `format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v4"`) y tipo de documento `proper-study-v1`.

## 2. Título, rango, color y ocurrencia del 29 de noviembre de 2026

- **Título latino (1962, p. impresa 1 / p. PDF 82):** *DOMINICA PRIMA ADVENTUS* (`PROPRIUM DE TEMPORE` / `TEMPUS ADVENTUS`, `I classis`, `Statio ad S. Mariam maiorem`).
- **Título español establecido:** **Primer Domingo de Adviento** (coincidente con `es/library/traditional-latin-mass.md`, ID `01`).
- **Rango y color:** Domingo de I clase (`RG 11`, `RG 15`, `RG 91` fila 6); color litúrgico **morado** (atestiguado en el registro del Ordo FSSP 2026 `ordo-2404c50f`; `RG 131` verificado en *AAS* 52 reserva el rosado para el III Domingo de Adviento y el IV de Cuaresma; el texto latino de `RG 128` no está archivado localmente).
- **Ocurrencia fechada:** **Domingo 29 de noviembre de 2026**, apertura del año litúrgico 2026–2027 (cuarto domingo antes del 25 de diciembre / domingo más próximo al 30 de noviembre según `RG 20`, verificado con `calendar-days`). La conmemoración ordinaria de san Saturnino mártir (29 de noviembre, `RG 109`) se omite en la Misa conforme a `RG 111 a` y `RGMR 434`. Las segundas y terceras oraciones estacionales anteriores a 1955 quedaron suprimidas en 1960 (*Variationes* II.13 y IV.18; *AAS* 52, pp. 708–709). En el calendario romano universal de 1962 la Misa tiene una sola Colecta, una sola Secreta y una sola Poscomunión.

## 3. Inventario de los diez elementos propios y terminología española

Nombres de las partes de la Misa en español para 1962 (anclados en `src/sources/inventories/liturgical-terms-es-us-v1.toml` para los términos compartidos y en el uso tradicional hispano del rito de 1962): *Introito*, *Colecta*, *Epístola*, *Gradual*, *Aleluya*, *Evangelio*, *Ofertorio*, *Secreta*, *Prefacio*, *Comunión* y *Poscomunión*. Estilo de cita bíblica: abreviaturas españolas (*Sal*, *Rm*, *Lc*, *Is*, *Dn*, *Ap*, *1 Co*, *2 Pe*, *Mt*, *St*, *Hab*, *Tt*, *Qo*, *Ct*, *Gn*), coma entre capítulo y versículo, punto entre versículos no contiguos, y doble numeración en los salmos (*Sal 24 (25)*, *Sal 84 (85)*, *Sal 79 (80)*, *Sal 47 (48)* — primero la numeración de la Vulgata del Misal, seguida entre paréntesis de la numeración hebrea).

| # | Clave | Elemento | Texto / cita bíblica (Vulgata; hebrea entre paréntesis) | Lugar en 1962 (p. impresa / PDF / unidad) |
| ---: | --- | --- | --- | --- |
| 1 | `introit` | Introito | *Ad te levavi* — Sal 24 (25), 1-3. 4b (vetus latino *exspectant*; versículo galicano *demonstra mihi*; *Gloria Patri* conservado) | p. 1 / PDF 82 / unidad 1 |
| 2 | `collect` | Colecta | *Excita, quaesumus, Domine...* (dirigida al Hijo, *Qui vivis*; eco verbal de Sal 79 [80], 3) | p. 1 / PDF 82 / unidad 2 |
| 3 | `epistle` | Epístola | *Fratres: Scientes quia hora est...* — Rm 13, 11-14a (omite el inicio de v. 11 y el cierre de v. 14b) | pp. 1–2 / PDF 82–83 / unidad 3 |
| 4 | `gradual` | Gradual | *Universi, qui te exspectant...* — Sal 24 (25), 3b. 4b (vetus latino *exspectant* y *notas fac mihi*) | p. 2 / PDF 83 / unidad 4 |
| 5 | `alleluia` | Aleluya | *Ostende nobis, Domine...* — Sal 84 (85), 8 (obligatorio el domingo; omitido si la Misa se retoma en feria de Adviento) | p. 2 / PDF 83 / unidad 5 |
| 6 | `gospel` | Evangelio | *In illo tempore: Dixit Iesus discipulis suis: Erunt signa...* — Lc 21, 25-33 (seguido del *Credo* dominical) | p. 2 / PDF 83 / unidad 6 |
| 7 | `offertory` | Ofertorio | *Ad te levavi...* — Sal 24 (25), 1-3 (repite la antífona del Introito) | p. 2 / PDF 83 / unidad 7 |
| 8 | `secret` | Secreta | *Haec sacra nos, Domine...* (oración compuesta sobre las ofrendas, dicha *secreto*) | p. 2 / PDF 83 / unidad 8 |
| 9 | `communion` | Comunión | *Dominus dabit benignitatem...* — Sal 84 (85), 13 (omite *Etenim*) | p. 2 / PDF 83 / unidad 9 |
| 10 | `postcommunion` | Poscomunión | *Suscipiamus, Domine...* (oración compuesta; eco verbal de Sal 47 [48], 10 en subjuntivo) | p. 2 / PDF 83 / unidad 10 |

- **Elementos variables del Ordinario:** Sin *Gloria in excelsis*; *Credo* dominical; **Prefacio de la Santísima Trinidad** (*Praefatio de Sanctissima Trinitate*, n. 1082; Prefacio común en ferias); Canon Romano común; despedida *Ite, missa est* (`RGMR 507`, *AAS* 52, pp. 680–681); Último Evangelio ordinario (Jn 1, 1-14); dalmática y tunicela conservadas (`RG 137`).

## 4. Derechos y disponibilidad de testigos en español

- **Latín de 1962:** Dominio público como material preexistente anterior a 1931 (17 U.S.C. § 103(b)) corroborado en Pustet 1862, Tournai 1889, Tours Mame 1922 y Cummiskey 1861; el facsímil CMAA 1962 permanece como control remoto (`rights_status = "unresolved"`).
- **Oraciones latinas:** Sin misal manual español de dominio público en `src/sources/`; se presenta el latín verificado acompañado de exposición descriptiva fiel en español, sin componer jamás traducciones de oración vocal.
- **Biblia de Félix Torres Amat (1883–1884, Emendatio CC0):** Todos los **19 versículos bíblicos asignados** (Sal 24, 1-4; Rm 13, 11-14; Sal 84, 8 y 13; Lc 21, 25-33) están completos y verificados en los archivos TSV de `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/`. No falta ningún versículo. Se conservan su ortografía original de 1884 y su numeración de la Vulgata, señalando las glosas explicativas del traductor y las diferencias frente al texto litúrgico latino.
- **Cronología bíblica compartida:** Resuelta mecánicamente mediante `tools/tpt proper-chronology` para los siete elementos bíblicos (`introit`, `epistle`, `gradual`, `alleluia`, `gospel`, `offertory`, `communion`) con presentación `orientation-v4`.
