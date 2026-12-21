# Revisión de producción y cierre de remediación — La Natividad del Señor: Misa de la aurora (`PC-S05-ABC-DAWN`)

- **Identidad del documento:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn`
- **Proveedor y lengua:** Google Gemini (`gemini`), español para las diócesis de los Estados Unidos (`es-US`, tratamiento exclusivo de *ustedes*)
- **Ocurrencia y calendario:** Viernes **25 de diciembre de 2026** (Año litúrgico 2027, Ciclo dominical B, Ciclo ferial I; lecturas anuales invariables A, B y C en *Ordo Lectionum Missae* [OLM] n. 15; Solemnidad del Señor, Tabla de los días litúrgicos Parte I, puesto 2; día de precepto en EE. UU.).
- **Fecha de verificación post-remediación:** `2026-12-20`
- **Revisión fría permanente (intacta):** `research/cold-review.md` (sin edición ni supresión).

---

## 1. Métricas finales verificadas tras la remediación

| Edición | Archivo TeX | Páginas PDF | Palabras habladas / renderizadas | SHA-256 Markdown web | Estado PDF / web |
| :--- | :--- | :---: | :---: | :--- | :---: |
| **Estudio amplio** | `main.tex` | **37 pp.** (rango 20–50) | 22,982 palabras (web) | `0d021159ba8581a6d39c40f66f21965fabbb63290bde82051ff7b3dc7e36eb78` | 0 errores, 0 advertencias, 0 *overfull*; 0 macros TeX, 0 cabeceras vacías |
| **Estudio conciso** | `synthesis.tex` | **10 pp.** (rango 10–12) | 5,775 palabras (web) | `6d7dedd2b7a11d3ff76b9d85cdf5779dc302a3f9cfe5a31d1e4adfb7d0c69dc9` | 0 errores, 0 advertencias, 0 *overfull*; 0 macros TeX, 0 cabeceras vacías |
| **Homilía parroquial** | `homily.tex` | **5 pp.** (rango 4–6) | **1,557 habladas** (rango 1,450–1,650); 2,773 web | `5f9701f3561249923fd3b4b8270c136b474d40694fba7989852f47b1b311be9c` | 0 errores, 0 advertencias, 0 *overfull*; 0 macros TeX, 0 cabeceras vacías |

### Marcadores exactos de `interpretive-pagination-v1` (`synthesis.aux`)

- `triptych:concise:inventory:start` = **p. 1**, `inventory:end` = **p. 1**
- `triptych:concise:overview:start` = **p. 1**, cuatro sentidos (`literal`, `allegorical`, `moral`, `anagogical`) = **p. 1**, `overview:end` = **p. 1**
- `triptych:concise:chronology:start` = **p. 2**, `chronology:end` = **p. 2**
- `triptych:concise:themes:start` = **p. 3**, `themes:end` = **p. 4** (párrafos de 57–84 palabras ≤ 120; máximo 2 párrafos consecutivos de prosa)
- `triptych:concise:commentary:start` = **p. 5** (comentario intercalado sobre cuatro cuestiones comunes entre las tres interpretaciones)

---

## 2. Registro pormenorizado de remediación de la revisión fría (`B1`–`B7`, `I1`–`I6`, `P1`–`P6`)

### Bloqueantes (`B1`–`B7`)

| ID | Antes (hallazgo en `research/cold-review.md`) | Después (corrección verificada en disco) |
| :-: | :--- | :--- |
| **`B1`** | `sections/30-comentario-detallado.tex:12`, `research/scope.md`, `source-bindings.toml` y `source-dispositions.toml` atribuían a san Cirilo de Alejandría (`1-5-21`) exégesis sobre los títulos «Dios fuerte» y «Príncipe de la paz» ausentes de la Septuaginta y del pasaje griego enlazado. | Reescrito directamente desde el griego de `1-5-21.toml` en los cuatro archivos: Cirilo refuta el docetismo maniqueo (`Μανικαίων`) afirmando el parto verdadero del Hijo en la carne como rescate, e interpreta «el principado sobre su hombro» como la cruz llevada sobre los hombros y la fuerza del brazo de Dios Padre. |
| **`B2`** | `sections/10-apertura.tex:15`, `sections/40-interpretacion-luz-rey-manso.tex:8` y `sections/synthesis/40-comentario.tex:9` atribuían «Dios fuerte» a la antífona *Lux fulgebit*, contradiciendo el cuerpo latino verificado en `20-textos-senalados.tex` (que omite *Consiliarius* y *Fortis*). | Sustituido en los tres lugares por los títulos efectivamente impresos en *Lux fulgebit* («Admirable, Dios, Príncipe de la paz y Padre del siglo venidero», advirtiendo en `40:8` que el texto completo de *Is 9, 6* en la *Vulgata* añade Consejero y Fuerte). |
| **`B3`** | Faltaban en `95-referencias.tex`, `synthesis/90-aparato.tex`, `homily/90-nota.tex` y `research/scope.md` la licencia **CC BY-SA 4.0** y atribución de Swete / First1KGreek (`ed91552c`), el editor **Michael W. Holmes** en SBLGNT v1.2, el crédito de Open Greek and Latin / Universidad de Leipzig en Jerónimo *In Zachariam* (PL 25), y URLs de `sophiascriptura.com` en `homily/90` y `synthesis/90`. | Añadidas todas las atribuciones completas y URLs verificadas en las tres listas de referencias y en `research/scope.md`, incluidas las cuatro traducciones españolas publicadas de Sabbatismus adoptadas en `I4`. |
| **`B4`** | `source-bindings.toml`, `source-dispositions.toml` y `propers/verified.md` enlazaban `scan-collation-f5fb50f1` y `scan-corrections-26102476` declarando colación facsímil sin discrepancias en estas siete perícopas, cuando esos TSV no cubren estas lecturas. | Eliminados ambos enlaces falsos de `source-bindings.toml` y `source-dispositions.toml` (pasando de 86 a 88 enlaces reales al añadir los 4 testigos españoles de `I4`); declarado honestamente en `propers/verified.md`, `research/scope.md` y `sections/90-alcance.tex` que las siete perícopas proceden de los TSV digitales CC0 de Emendatio verificados en sentido frente a Vulgata/griego y quedan pendientes de colación facsímil impresa. |
| **`B5`** | Cuatro errores de localización: (1) san Bernardo («cuanto más pequeño en la carne...») atribuido al *Sermón I en la Natividad* en vez del *Sermón I en la Epifanía*, §2 («en la humanidad»); (2) san Cirilo sobre `Zac 9, 9` citado como `PG 71` en vez de `PG 72, col. 143`; (3) san León Magno *Sermón XXIV* citado como `§1`/`24.1` en vez de `§5`/`24.5`; (4) Ruperto de Deutz III, 21 citado como `col. 82`/`cols. 80--82` en vez de `col. 81`/`cols. 80--81`. | Corregidos los cuatro en todos los archivos afectados (`30`, `50`, `70`, `90`, `95`, `synthesis/40`, `synthesis/90`, `renderings.toml`, `scope.md`, `source-bindings.toml`, `source-dispositions.toml`), añadiendo el locus de *Sermón I en la Epifanía* (§2) en `source-bindings.toml` y `95-referencias.tex`. |
| **`B6`** | Cinco desvíos en traducciones directas (`cyril-is-62-11-12`, `jerome-is-62-11-12` omitiendo *propter negationem*, `bede-hom-6-aurora` traduciendo *castigatione* como «pureza», `chrysostom-tit-5` traduciendo `ἄνωθεν` como «desde lo alto/arriba», `gregory-hom-8-1-manger` traduciendo *aeternae intelligentiae* como «sabiduría eterna») y dos citas en línea inexactas de Torres Amat (`tiene` por `lleva` en `Is 9, 6`; «su galardón para sus siervos» por «la recompensa para sus siervos» en `Is 62, 11`). | Corregidos todos: Cirilo «tiene el poder de otorgar recompensas»; Jerónimo «sea entre los judíos por su negación, sea entre los gentiles a causa de la idolatría»; Beda «con solícita disciplina de corazón y de cuerpo»; Crisóstomo «desde el principio» / «enteramente de nuevo» en las 5 apariciones; Gregorio adoptado de Sabbatismus español («del pasto de la inteligencia eterna»); citas en línea de Torres Amat corregidas a `lleva` y `«la recompensa para sus siervos»`. |
| **`B7`** | En `sections/homily/10-homilia.tex`: L32 suponía Comunión en la mano («a nuestras manos y a nuestro corazón») y L14 decía «con cinco palabras» para la frase de cuatro palabras «es misericordia, no impotencia». | L32 sustituida por «a nuestro encuentro y a nuestro corazón» (litúrgicamente neutral respecto de recibir en la boca o en la mano); L14 corregida a «con cuatro palabras». |

### Importantes (`I1`–`I6`)

| ID | Antes | Después |
| :-: | :--- | :--- |
| **`I1`** | Párrafos de autodescargo editorial al inicio de `40`, `50` y `60`; etiquetas internas (`testigo secundario no portador`, `propietario compartido`, `pista bíblica`) y repeticiones mecánicas de avisos de derechos dentro de prosa interpretativa. | Eliminados los tres párrafos de autodescargo editorial de `40:6`, `50:6` y `60:6` (manteniendo el registro de compilación en `research/`); retiradas todas las etiquetas internas de rango y jerga de repositorio de `10`, `20`, `30`, `40`, `50`, `60`, `90`, `95`, `synthesis/10,40,90`; concentrados los avisos de derechos en `20`, `90-alcance` y `synthesis/90`. |
| **`I2`** | Clichés y metáforas sintéticas (`en una distinción luminosa`, `pórtico`, `entrelazando`/`se entrelazan`, `Desde el primer compás`, `sitúa el centro de gravedad`, `desconcierta a menudo al oyente desprevenido`, `ilumina orgánicamente`, `recoge todo el itinerario`). | Sustituidos íntegramente por prosa teológica sobria y concreta en `10`, `30`, `40`, `50`, `60` y `synthesis/40`. |
| **`I3`** | Repetición en la hoja de evidencia de edición propia del propietario compartido (`Notitiae 44 [2008], p. 370`, `Pustet 1862 pp. 17--18` y variante `veniet/venit`). | Retirados los localizadores repetidos de colación y la auditoría `veniet/venit` de `20`, `30`, `90-alcance`, `synthesis/40`, `synthesis/90`, `homily/90` y `propers/verified.md`, conservando Pustet (1862) únicamente en las citas bibliográficas de referencia y remitiendo al estudio común de la Natividad. |
| **`I4`** | Cinco traducciones españolas publicadas ya rastreadas en `src/sources/works/` sin adoptar ni documentar. | Inspeccionadas las cinco en disco: adoptadas como `published-translation` (Sabbatismus español, CC BY-SA 4.0) y enlazadas en `source-bindings.toml`, `source-dispositions.toml`, `renderings.toml` y `30`/`synthesis/40` las de **san Gregorio Magno** (*Homilía VIII, 1*), **san Jerónimo** (*In Titum* `3, 3-7` e *In Zachariam* `9, 9-10`) y **san Agustín** (*La Ciudad de Dios* XVIII, 35, preferida sobre Díaz de Beyral 1793 por fidelidad léxica); documentado explícitamente en `research/scope.md` y `renderings.toml` por qué en Jerónimo *In Isaiam* XVII se mantuvo traducción propia directa de PL 24 (la versión española de Sabbatismus reproduce la errata OCR «¿por la negociación?»). |
| **`I5`** | Tres pares de pregunta-respuesta inmediata (`10-homilia.tex:10,16,20`), dataciones históricas en púlpito (`hace más de dieciséis siglos`, `hace trece siglos`) y giro escolástico/calco (`el giro de la segunda lectura`, `realizado primero`) en la homilía. | Convertidas las tres preguntas en transiciones declarativas fluidas (conservando solo la pregunta genuina de L12); suprimidas ambas dataciones en púlpito; pulida L18 («Tal vez a más de uno de ustedes le sorprenda escuchar... obras de justicia que nosotros hubiéramos hecho...»). |
| **`I6`** | Errata `apunta con maderos` en `sections/synthesis/30-temas.tex:25`. | Corregido a `apuntala con maderos` junto con `B6.4`. |

### Menores y pulido (`P1`–`P6`)

| ID | Antes | Después |
| :-: | :--- | :--- |
| **`P1`** | Desajustes de `locus`/`notes` en `research/renderings.toml` (`leo-serm-26-1-2`, `athanasius-ps-96`, `jerome-is-62-11-12`). | Alineados exactamente a `Sermón XXVI, §2` (anotando §1 en línea), `Sal 96 (97), 1-4 y 11`, y eliminada la mención a «centinelas de Jerusalén». |
| **`P2`** | Acrónimo inglés `GIRM` en el propietario compartido `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md:51,53-54` (fuera de la raíz exclusiva de esta hoja). | **Sin edición local por respeto a la propiedad exclusiva de la hoja; señalado explícitamente al coordinador** para sustituir `GIRM` por `IGMR` en esas tres líneas antes de la confirmación en Git. |
| **`P3`** | `Mal 4, 2` sin doble numeración en `30-comentario-detallado.tex:78`; desarrollo repetido de `[OLM]` y `[ST]` en `synthesis/90-aparato.tex:6,12`. | Actualizado a `Mal 3, 20 (4, 2)` en `30:78`, y usado directamente `\work{OLM}` y `\work{ST}` en `synthesis/90`. |
| **`P4`** | `se regresaron` en `homily/10-homilia.tex:26`; compresión excesiva de Ambrosiáster en `synthesis/30-temas.tex:30`. | Corregido a `los pastores regresaron` (`homily/10`) y a `la belleza espiritual que el Espíritu graba en el alma y sostiene las buenas obras` (`synthesis/30`). |
| **`P5`** | Actualizar `research/production-review.md` con la remediación completa, conteo final de palabras habladas (1,557), PDFs y SHA-256 web. | Registrado íntegramente en este documento y en `web-edition.toml`. |
| **`P6`** | Nota documental sobre los enlaces de IGMR de 2011 en inglés en `research/context.md`. | Añadida nota explícita en `research/context.md` (§2, punto 4) aclarando su carácter estrictamente normativo sin reproducción textual. |

---

## 3. Batería completa de validación post-remediación (todos con salida `0`)

| Puerta de verificación | Resultado post-remediación | Salida |
| :--- | :--- | :---: |
| `tools/proper-chronology record --check` y `annotations --presentation orientation-v4 --check` | 7 elementos escriturísticos, 19 aserciones, 14 filas de orientación, 15 candidatos, al día con el corpus | `0` |
| `tools/document-types refresh --leaf gemini/<DOC>` | `current` (envolturas TeX y cuadros cronológicos al día) | `0` |
| Compilación PDF en 3 pasadas (`tools/print-document`, `HOME=/tmp`) | `main` 37 pp., `synthesis` 10 pp., `homily` 5 pp.; 0 errores, 0 advertencias, 0 *overfull* | `0` |
| `tools/check-proper-components --phase content` | `Proper component manifests valid: 1.` | `0` |
| `tools/check-proper-components --phase artifacts --build-root ...` | `Proper component manifests valid: 1.` (zref y orden final verificados) | `0` |
| `tools/check-generation-metadata` | `Generation metadata valid: 1 canonical record(s), 0 inherited record(s).` | `0` |
| `tools/document-schema check --leaf gemini/<DOC>` | `1 documents, 3 outputs: 0 source schema errors.` | `0` |
| Auditoría Pandoc web + `tools/check-web-edition` | `1 eligible, 0 conditional, 0 ineligible`; 0 macros TeX, 0 cabeceras vacías, 0 enlaces rotos | `0` |
| `tools/check-content-preflight --edition leaf` | 17/17 pantallas aprobadas (**88 enlaces verificados**, 33 fuentes restringidas no reproducidas) | `0` |
| `tools/check-content-preflight --edition research` | 17/17 pantallas aprobadas (35 citas en bloque, 29 loci verificados) | `0` |
| `tools/check-content-preflight --edition synthesis` | 17/17 pantallas aprobadas (9 citas en bloque, 13 loci verificados) | `0` |
| `tools/check-content-preflight --edition homily` | 17/17 pantallas aprobadas (0 citas en bloque, 0 formas de *vosotros*) | `0` |
