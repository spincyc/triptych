# Contexto litúrgico e inventario de textos: Tercer Domingo de Adviento (*Missale Romanum* de 1962, edición es-US)

## 1. Identidad, autorización y relación con la edición inglesa

- **Identidad canónica:** `liturgy/roman-rite/1962/es-us/propers/temporal/03-third-sunday-of-advent` (proveedor `gemini`; registro temporal 1962 `03`; clave de calendario `advent-3` en `src/sources/calendars/roman-1962/propers.yaml`, verificada con `tools/tpt check-proper-identity`).
- **Autorización:** Autorizado el 13 de diciembre de 2026 en `guidance/liturgy/propers-production-plan.md` (línea 528: `- Authorized 2026-12-13: provider gemini, identity liturgy/roman-rite/1962/es-us/propers/temporal/03-third-sunday-of-advent.`) para el **domingo 13 de diciembre de 2026**, dirigido a una **asamblea parroquial adulta hispana de los Estados Unidos** (`es-US`, tratamiento de *ustedes*).
- **Contrato documental:** Contrato de tres documentos (`guidance/liturgy/propers-three-documents.md`) bajo `proper-components.toml` esquema 2 (`appointed_text_completeness = "complete"`, `format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v4"`) y tipo documental `proper-study-v1`.
- **Relación con la contraparte inglesa:** Comparte con `gemini/liturgy/roman-rite/1962/propers/temporal/03-third-sunday-of-advent` únicamente la arquitectura de secciones (mismas claves y clases de componentes en el mismo orden, mismas cuatro claves de líneas interpretativas y mismas diez claves de elementos) y el aprovechamiento de sus registros de investigación como pistas iniciales re-verificadas de modo independiente en `src/sources/`. Toda la redacción de los tres documentos se escribe nativamente en español (`es-US`), sin leer, traducir ni parafrasear las secciones de la edición inglesa.

## 2. Libros rectores, aislamiento del rito de 1962 y fecha de celebración

- **Rito y edición:** Rito Romano, *Missale Romanum* (edición típica vaticana de 1962, decreto *Novo rubricarum corpore* del 23 de junio de 1962), regido por el *Codex rubricarum* de 1960 (*AAS* 52, pp. 597-729) y la *Instructio de musica sacra* de 1958 (*AAS* 50, p. 654, nn. 81 a y 83 b). Aislamiento estricto respecto del Misal y Leccionario posconciliares: no existe ciclo dominical A/B/C en el Misal de 1962.
- **Título, clase y estación:** *Tercer Domingo de Adviento* (`es/library/traditional-latin-mass.md`), en latín `DOMINICA TERTIA ADVENTUS`, domingo de **I clase**, **`Statio ad S. Petrum`** (*Proprium de tempore*, pp. 4-5; PDF CMAA pp. 85-86; unidades 21-30).
- **Resolución del calendario para el domingo 13 de diciembre de 2026:** La Natividad de 2026 cae en viernes 25 de diciembre; el Primer Domingo de Adviento abre el año litúrgico 2026-2027 el domingo 29 de noviembre de 2026, y catorce días después el **domingo 13 de diciembre de 2026** corresponde al Tercer Domingo de Adviento (`advent-3`). La fiesta fija de santa Lucía, virgen y mártir (13 de diciembre, III clase, pp. 439-440), cede ante el domingo de I clase (`RG 11 a`, `RG 15`, `RG 91` filas 6 y 24), se omite sin conmemoración (`RG 109`, `RG 111 a`, `RGMR 434 a`) y no se traslada (`RG 95`). Quedan igualmente abolidas las oraciones estacionales anteriores a 1955 (*Variationes* 1960, II.13 y IV.18). Confirmado por el *Ordo du mois* de FSSP Francia (`passage.fssp-france.ordo-du-mois.2026-11-29-web.advent-3-2026-12-13`). En la semana siguiente (tercera de Adviento), las Témporas de invierno tienen Misas propias el miércoles 16, viernes 18 y sábado 19 de diciembre, mientras que las ferias sin Misa propia (lunes 14, martes 15 y jueves 17 de diciembre, feria mayor) reanudan el formulario dominical en modo ferial (morado, sin Aleluya, sin *Credo* y con Prefacio común; `RGMR 299`).

## 3. Terminología litúrgica en español (es-US) y régimen de testigos

- **Nombres de las partes de la Misa (1962 en español, anclados en `src/sources/inventories/liturgical-terms-es-us-v1.toml` donde coinciden):** *Introito*, *Colecta*, *Epístola*, *Gradual*, *Aleluya*, *Evangelio*, *Ofertorio*, *Secreta*, *Prefacio* (de la Santísima Trinidad), *Comunión* y *Poscomunión*.
- **Citas bíblicas:** Estilo litúrgico español (*Flp 4, 4-7*; *Jn 1, 19-28*; *Is 35, 4*; *Sal 79 (80), 2-3*; *Sal 84 (85), 2-3a*), nombrando expresamente que la numeración de los salmos sigue la de la Vulgata (con la hebrea entre paréntesis). Comillas angulares « » (con “ ” anidadas).
- **Estado de derechos y testigos en español / lenguas originales:**
  - Los diez cuerpos latinos del Propio están verificados y circulan lícitamente bajo 17 U.S.C. § 103(b) junto con Tours Mame 1922, Pustet 1862 y Tournai 1889.
  - No existe en `src/sources/` ningún misal manual en español en dominio público para el rito de 1962; por consiguiente, las oraciones (Colecta, Secreta, Poscomunión) y el Aleluya se imprimen en latín y se exponen descriptivamente en español, sin componer oración vocal traducida.
  - Todos los pasajes bíblicos nombrados (Flp 4, 4-7; Sal 79 [80], 2-3; Sal 84 [85], 2-3; Jn 1, 19-28; Is 35, 4) están íntegros y sin lagunas en los artefactos registrados de la *Sagrada Biblia* de **Félix Torres Amat** (Barcelona, 1883-1884; transcripción CC0 Emendatio), que se cita literalmente como texto bíblico de estudio en dominio público.
  - Para los Padres y Doctores citados en bloque (`spanishwitness`), el estudio emplea traducciones propias directas desde los testigos registrados en **griego** (san Juan Crisóstomo, PG 62) y **latín** (san Gregorio Magno, san Agustín sobre Juan y sobre los Salmos 79 y 84, san Jerónimo, santo Tomás de Aquino, san Buenaventura, san León Magno y Casiodoro), registradas una por una en `research/renderings.toml`. Para san Roberto Belarmino, el beato Ildefonso Schuster y dom Próspero Guéranger —de quienes `src/sources/works/` conserva únicamente ediciones históricas en inglés en dominio público— se exponen analíticamente sus argumentos verificados en prosa propia, sin introducir citas en bloque ni retraducciones del inglés.

## 4. Inventario de los diez elementos y cronología bíblica

| # | Clave | Propio | Texto / referencia (Vulgata; hebrea entre paréntesis) | Estado en cronología compartida |
| --- | --- | --- | --- | --- |
| 1 | `introit` | Introito | *Gaudete in Domino semper...* — Flp 4, 4-6 (adapt.); Sal 84 (85), 2 | `composition-only` (dividido en 2 filas) |
| 2 | `collect` | Colecta | *Aurem tuam, quaesumus, Domine...* (dirigida al Hijo) | Sin pasaje bíblico directo |
| 3 | `epistle` | Epístola | *Fratres: Gaudete in Domino semper...* — Flp 4, 4-7 (omite *enim* en v. 5) | `composition-only` |
| 4 | `gradual` | Gradual | *Qui sedes, Domine, super Cherubim...* — Sal 79 (80), 2b. 3b. 2a | `composition-only` |
| 5 | `alleluia` | Aleluya | *Alleluia... Excita, Domine, potentiam tuam...* (adapta Sal 79 [80], 3b; omitido en ferias) | Sin reclamo bíblico impreso |
| 6 | `gospel` | Evangelio | *In illo tempore: Miserunt Iudaei...* — Jn 1, 19-28; seguido de *Credo* | `dated` (registro actual en corpus) |
| 7 | `offertory` | Ofertorio | *Benedixisti, Domine... remisisti iniquitatem plebis tuae.* — Sal 84 (85), 2-3a | `composition-only` |
| 8 | `secret` | Secreta | *Devotionis nostrae...* + Prefacio de la Santísima Trinidad | Sin pasaje bíblico directo |
| 9 | `communion` | Comunión | *Dicite: pusillanimes... ecce Deus noster veniet, et salvabit nos.* — Is 35, 4 (adapt.) | `attribution-only` |
| 10 | `postcommunion` | Poscomunión | *Imploramus, Domine, clementiam tuam...* (transpuesta desde Gelasiano I.xxv) | Sin pasaje bíblico directo |
