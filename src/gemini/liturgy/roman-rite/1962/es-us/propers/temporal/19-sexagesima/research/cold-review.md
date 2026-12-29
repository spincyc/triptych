# Revisión independiente en frío y remediación — Domingo de Sexagésima (1962, `es-US`)

- **Hoja revisada:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/19-sexagesima/`
- **Fecha de revisión en frío y remediación:** 2026-12-29
- **Dictamen inicial de la revisión en frío:** `FAIL — REVISE BEFORE RELEASE` (7 hallazgos bloqueantes `B1`–`B7`; 5 observaciones asesoras `A1`–`A5`)
- **Estado tras remediación y nueva verificación:** **TODOS LOS HALLAZGOS `B1`–`B7` Y `A1`–`A5` RESUELTOS Y VERIFICADOS**

---

## 1. Remediación de los 7 hallazgos bloqueantes (`B1`–`B7`)

### `B1` — Fidelidad directa de los 17 bloques `own-rendering` señalados (y auditoría de los 21 bloques `own-rendering`)

Cada uno de los 17 bloques `spanishwitness` etiquetados como traducción propia del griego o del latín señalados en la revisión en frío fue reabierto directamente sobre su archivo primario griego o latino en `src/sources/` y retraducido directamente al español católico natural de EE.\,UU. (*ustedes*, sin *vosotros*, usando `[...]` únicamente para elisiones explícitas dentro del mismo pasaje, sin cláusulas inventadas, sin transiciones editoriales artificiales y sin empalmes entre salmos distintos). También se revisaron y afinaron los 4 bloques ya aprobados (`tomas-2cor12-emplasto`, `tomas-2cor12-fuego`, `agustin-de-genesi-12-visiones`, `agustin-de-genesi-12-paraiso`), actualizando `research/renderings.toml` 1:1 (33 registros totales: 7 Torres Amat, 5 Sabbatismus CC BY-SA 4.0, 21 `own-rendering`):

| # | Clave en `renderings.toml` | Archivo fuente verificado en `src/sources/` | Remediación aplicada |
| --- | --- | --- | --- |
| 1 | `crisostomo-2cor-hom24-ironia` | `john-chrysostom/.../passages/homily-24.toml` (PG 61) | Traducción directa de `Ἔγκλημα μὲν οὖν... [...] Οὐ γὰρ ἵνα ἐμαυτὸν...` (*ustedes*; suprimido el falso giro «Fíjense»). |
| 2 | `crisostomo-2cor-hom25-cesta` | `john-chrysostom/.../passages/homily-25.toml` (PG 61) | Traducción directa de `Ἡ μέριμνα πασῶν τῶν Ἐκκλησιῶν... [...] Ταῦτα ψυχῆς ἀποστολικῆς... οὕτως ἦν νήφων καὶ ἐγρηγορώς` (sobriedad apostólica al escapar en la cesta). |
| 3 | `crisostomo-2cor-hom26-gracia` | `john-chrysostom/.../passages/homily-26.toml` (PG 61) | Traducción directa de `Ἄγγελον τοίνυν σατᾶν λέγει Ἀλέξανδρον τὸν χαλκέα... [...] Καὶ εἶπέ μοι· Ἀρκεῖ σοι...` (Alejandro el herrero, Himeneo y Fileto; milagros apostólicos y victoria en la persecución; replicado fielmente en `14-concise-commentary.tex`). |
| 4 | `teodoreto-2cor-12-aguijon` | `theodoret-of-cyrus/.../complete-normalized-10c0da62/source.txt` (PG 82) | Traducción directa contigua de `Ἄγγελον γὰρ Σατᾶν... τοῦ κηρυττομένου τὴν δύναμιν` (sin elisiones ni añadidos). |
| 5 | `agustin-ps43-gratis` | `augustine/.../wikisource-part-5-latin/enarrationes-part-5.txt` (PL 36, § 26) | Traducción directa contigua de `Exsurge, Domine, adjuva nos... sed propter nomen tuum` (suprimidas todas las cláusulas inexistentes). |
| 6 | `cirilo-lc8-terrenos` | `cyril-of-alexandria/.../complete-normalized-a06d343b/source.txt` (PG 72) | Traducción directa de `Σκληρὰ καὶ ἀνήροτος... [...] Ἐνίησι μὲν οὖν... τοῦ ποιῆσαι ἄλευρον` (camino, piedra, gavilla sin harina; corregida la cita de Cirilo a `1 Cor 7, 7`). |
| 7 | `crisostomo-mt-hom44-libertad` | `john-chrysostom/.../passages/homily-44.toml` (Field / PG 57) | Traducción directa de `Καθάπερ γὰρ ὁ σπείρων... [...] Ὁ μὲν γὰρ γεωργὸς... μὴ βουλομένους μεταβληθῆναι` (replicado fielmente en `14-concise-commentary.tex`). |
| 8 | `beda-in-lc8-frutos` | `bede/.../ia-djvu-text-2681d6ae/patrologiaecur92mign_djvu.txt` (PL 92, col. 432) | Traducción directa de `Bona terra... [...] Quod vero secundum Matthaeum... exprimit virginitatis coronam` (cómputo digital de 30/60/100; la lámpara de Lc 8, 16 pasa a prosa ordinaria fiel a `PL 92`, cols. 432–433). |
| 9 | `tomas-2cor12-raptus` | `thomas-aquinas/.../book-ocr-2b7b11dc/source.txt` (Dessain 1857, t. II, pp. 421–426) | Traducción directa de `Raptus est... [...] Similiter et lumen gloriae... [...] Et ideo dicendum est...`; corregidas las páginas de Dessain 1857 (`pp. 421--426` para lect. 1; `pp. 429--435` para lect. 3). |
| 10 | `agustin-ps42-altar` | `augustine/.../wikisource-part-5-latin/enarrationes-part-5.txt` (PL 36, § 5) | Traducción directa contigua de `Et introibo ad altare Dei... stabo gaudens in novitate` (suprimidas todas las cláusulas inventadas; replicado fielmente en `14-concise-commentary.tex`). |
| 11 | `belarmino-ps42-altar` | `robert-bellarmine/.../vol-1-psalms-16-28-42-1be35ecf/text.txt` (Vivès 1874) | Traducción directa contigua de `Nec solum ad altare introibo... plenitudinis Christi`, restituyendo la exposición escatológica *in patria* de Belarmino (Sal 102; Ef 4). |
| 12 | `atanasio-ps43-longanimidad` | `athanasius-of-alexandria/.../complete-normalized-48704193/source.txt` (PG 27) | Eliminado el empalme de dos salmos y el puente editorial artificial; bloque restringido exclusivamente a Sal 43, 23–26 (`Ἐξεγέρθητι, ἵνα τί ὑπνοῖς... [...] Ἐκολλήθη εἰς χοῦν...`); Sal 82 de Atanasio expuesto en prosa ordinaria en la subsección del Gradual. |
| 13 | `crisostomo-ps43-macabeos` | `john-chrysostom/.../complete-normalized-e8138258/source.txt` (PG 55, L69) | Traducción directa de `Ἵνα τί ἐπιλανθάνῃ τῆς πτωχείας ἡμῶν... [...] Ἀνάστα, Κύριε... εἰς τὸν Θεὸν τὸ πᾶν ἀνέφερον`. |
| 14 | `ambrosio-lucae-6-timonel` | `ambrose/.../wikisource-liber-vi-4364bd35/liber-06.wiki` (PL 15, VI, §§ 40–43) | Traducción directa de `Subjecti igitur sumus... [...] Et si corpus dormit... [...] Atque utinam... nobis dormiat et quiescat`. |
| 15 | `ambrosio-ps43-vela` | `ambrose/.../complete-normalized-da427b24/source.txt` (CSEL 64, §§ 27 y 84) | Traducción directa de §§ 27 y 84 suprimiendo la oración inventada final y cerrando con la sentencia auténtica `Denique et qui fidelis est intrat ad deum et a neglegente deus uidetur exire atque discedere` (replicado fielmente en `14-concise-commentary.tex`). |
| 16 | `agustin-ps82-rueda` | `augustine/.../wikisource-part-9-latin-text/enarrationes-part-9.txt` (PL 37, §§ 11 y 14) | Traducción directa de `Deus meus, pone illos ut rotam... [...] Rursusque ad hos redit... sic pereant, ut permaneant`. |
| 17 | `belarmino-ps16-senda` | `robert-bellarmine/.../vol-1-psalms-16-28-42-1be35ecf/text.txt` (Vivès 1874) | Traducción directa de vv. 5 y 7 con `[...]` explícito y sin interpolación de la Colecta. |

### `B2` — Errores de colación textual y contradicción en `propers/verified.md`
- `sections/02-appointed-text.tex` (L44): sustituidos los ejemplos inexistentes de Torres Amat (`«de la ley de Moisés»`, `«diciendo»`) por incisos reales verificados en `54-2-corintios.tsv` (`«estafándoos»` en 11, 20; `«ni exagero»` en 11, 31; `«ó explicarlas»` en 12, 4).
- `sections/02-appointed-text.tex` (L73): corregido `quoniam commota est` a **`quia commota est`** conforme a `21-psalms.tsv` (`Ps 59, 4`).
- `propers/verified.md` (L6): corregido para declarar explícitamente que las tres oraciones se acompañan de exposición descriptiva fiel en tercera persona desde el latín verificado de 1962, sin redactar fórmulas de oración vocal.

### `B3` — Correcciones de la homilía (`sections/20-homily.tex` y `sections/21-homily-note.tex`)
- L5 reescrita en tercera persona pastoral (*«En la oración colecta la Iglesia reconoce ante Dios que no confiamos en ninguna acción nuestra y le pide que nos defienda contra toda adversidad bajo la protección del Doctor de los Gentiles»*), eliminando la traducción vocativa directa en segunda persona.
- Eliminada la muletilla prohibida `Y fíjense en la última palabra del Evangelio:` (L19) y los inventarios modernos/domésticos (`pantallas`, `lloran en un retiro`, `primera burla en el trabajo, el primer pleito en casa`, lista familiar de L3), anclando la predicación directamente en los textos de la Misa y los Padres (y ajustando el comentario de Crisóstomo sobre la cesta a su argumento real en la Homilía XXV).
- Extensión verificada: **1,359 palabras habladas** (actualizada exactamente en `21-homily-note.tex` L6), asentada limpiamente en dos columnas equilibradas en pp. 1–2.

### `B4` — Eliminación total de jerga prohibida de IA en español
- Barrido léxico completo en los 17 archivos de `sections/*.tex`: **0 apariciones** de `arquitectura`, `arco` metafórico (solo se conserva `arco` literal del Sal 59, 6 *a facie arcus*), `horizonte`, `en clave de` y `vertebra`/`vertebran`.

### `B5` — Eliminación de atribuciones infundadas de intención del compilador
- Suprimidos `omite deliberadamente` (`03-detailed-commentary.tex`), `Lejos de ser lecturas y cantos yuxtapuestos al azar... responden a un mismo principio interior` (`08-comparison.tex`) y `escenario deliberado` (`04-lane`), sustituidos por prosa litúrgica sobria y fundada.

### `B6` — Eliminación de fugas de flujo de trabajo, etiquetas de rol y colisiones de `lectura`
- Eliminadas todas las apariciones de `carril`/`carriles`, `escritor eclesiástico de apoyo`/`testigo de apoyo`, `hidratados en el archivo del proyecto`, `proyecciones editoriales registradas del proyecto`, `archivo fuente`, `tomos latinos locales`, `colación`, `glosa`/`glosar`, `formulario` repetido en prosa y colisiones de `lectura` con las lecturas de la Misa (en todo `sections/*.tex` solo subsiste `lectura` para las lecturas bíblicas, la lectura textual `electi tui` o el título latino de santo Tomás).

### `B7` — URLs y créditos completos de licencias CC BY-SA 4.0 / 3.0 y CC0 1.0 en todas las secciones `Referencias` autónomas
- Añadidas en `sections/15-concise-apparatus.tex` las URLs exactas para Hilario `CSEL 22` (Sophia Scriptura, CC BY-SA 4.0), Ambrosio `CSEL 64` (OpenGreekAndLatin/csel-dev, Sophia Scriptura, CC BY-SA 4.0), Agustín `PL 36` parte 5 (Corpus Corporum / Wikisource latina, CC BY-SA 4.0) y Gregorio `PL 76` (Wikisource latina, colaborador `Mizardellorsa`, CC BY-SA 3.0).
- Añadidas en `sections/10-references.tex`, `sections/15-concise-apparatus.tex` y `sections/21-homily-note.tex` la URL de Sophia Scriptura para Crisóstomo *In Matth.* XLIV (`https://sophiascriptura.com/fathers/chrysostom-hom-matthaeum/read/`, CC0 1.0) y la URL + crédito `Mizardellorsa` para Gregorio `PL 76`.

---

## 2. Remediación de las 5 observaciones asesoras (`A1`–`A5`)

- **`A1`:** Eliminada la coma tras `semper` en el Prefacio de la Santísima Trinidad (`02-appointed-text.tex` L115: `nos tibi semper et ubique gratias agere:`), coincidiendo literalmente con Tours (Mame, 1922, p. 335).
- **`A2`:** Estandarizado `Cornelio a Lápide` en toda la tabla comparativa de `14-concise-commentary.tex` (fila II).
- **`A3`:** Aligerada la cadena de siglas rubricales en la apertura de `13-concise-themes.tex` (p. 3 de `synthesis`, dejando las siglas detalladas en `15-concise-apparatus.tex`) y equilibrada la p. 4 (~70% de llenado) con sustento patrístico adicional dentro del contrato `interpretive-pagination-v1`.
- **`A4`:** Regeneradas las tres ediciones web Markdown bajo `Markdown==3.11.4` y actualizados en `web-edition.toml` los conteos exactos de palabras y los nuevos resúmenes SHA-256.
- **`A5`:** Sintetizado `03-detailed-commentary.tex` para centrarlo en la secuencia litúrgica y el contexto textual inmediato, dejando el desarrollo patrístico pleno en su sede propia dentro de `04`–`07`.

---

## 3. Recibos posteriores a la remediación

- **PDFs reconstruidos en `.scratch/lane-1962-19-es/pdf/` (0 Overfull hboxes en las tres ediciones):**
  - Estudio amplio (`research`): **40 páginas** (colas pp. 39–40 inspeccionadas visualmente vía PNG; `Referencias` y colofón limpios en p. 40).
  - Estudio conciso (`synthesis`): **11 páginas** (contrato `interpretive-pagination-v1` validado por `.aux`: p. 1 mapa + 4 sentidos, p. 2 cronología sola, pp. 3–4 temas, p. 5 inicio del comentario, p. 11 colofón limpio sin página sobrante; las 11 páginas PNG inspeccionadas visualmente).
  - Homilía (`homily`): **3 páginas** (**1,359 palabras habladas**; pp. 1–2 a dos columnas equilibradas, p. 3 nota, referencias y colofón sin desborde; las 3 páginas PNG inspeccionadas visualmente).
- **Ediciones web Markdown regeneradas en `.scratch/lane-1962-19-es/web/` (`Markdown==3.11.4`, 0 fugas `TRIPTYCHSPANCELL` / `:::` / TeX / `<math>` / enlaces rotos):**
  - `19-sexagesima-main.md`: 21,476 palabras (21,564 HTML), 10/10 anclas `proper-*`, SHA-256 `dd526433c70324cfd40163d319f3e78eaf87c6b129283d9068c396ca8ab93037`.
  - `19-sexagesima-synthesis.md`: 6,464 palabras (6,453 HTML), SHA-256 `c203c4d572f7f3e8b74240b7ef73938af322ed5c14d46d593896ba7284e315dc`.
  - `19-sexagesima-homily.md`: 1,970 palabras (2,003 HTML), SHA-256 `be93e72fa3034e98121ed8a6f7367609656ad3f677ba9ccc6abd1f7c6f589251`.
- **Controles mecánicos (todos en verde, código de salida 0):** `tools/document-types refresh --check`, `tools/source-library validate` (54 vínculos), `scripts/_proper_study.py --mode source source-dispositions`, `scripts/_proper_study.py architecture_parity`, `tools/document-schema check`, `tools/check-proper-components` (`--phase content` y `--phase artifacts --aux` en las tres ediciones), `tools/check-content-preflight` (hoja, `research`, `synthesis`, `homily`), `tools/check-web-edition` y `tools/check-generation-metadata`.
