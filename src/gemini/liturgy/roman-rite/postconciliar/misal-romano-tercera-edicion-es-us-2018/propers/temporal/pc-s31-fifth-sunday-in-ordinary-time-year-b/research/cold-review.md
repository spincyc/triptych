# Revisión independiente ciega (`es-US`) — V Domingo del Tiempo Ordinario (Año B) (`PC-S31-B`)

- **Hoja revisada:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s31-fifth-sunday-in-ordinary-time-year-b/`
- **Propietario canónico compartido del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/ordinary-time/weeks/05/propers/verified.md`
- **Fecha de la revisión ciega y de su remediación:** `2026-12-29`
- **Veredicto inicial de la revisión ciega independiente:** `FAIL — REVISE BEFORE RELEASE` (**7 hallazgos bloqueantes `B1`–`B7`**, **6 hallazgos consultivos `A1`–`A6`**)
- **Estado tras la remediación:** Todos los hallazgos bloqueantes (`B1`–`B7`) y consultivos (`A1`–`A6`) remediados y revalidados contra los testigos primarios en `src/sources/`, los 3 PDF compilados (inspección visual completa en PNG de las 11 páginas de `synthesis`, las 4 páginas de `homily` y las páginas 36–38 de `main`), las 3 ediciones web canónicas (`Markdown 3.11.4`) y la batería íntegra de validadores del repositorio (todos con código de salida `0`).

---

## 1. Registro íntegro del dictamen de la revisión ciega independiente

### Hallazgos bloqueantes (`B1`–`B7`)

1. **`B1` — Identificadores semánticos de variante desincronizados:** `sections/80-resolucion-liturgica.tex` usaba `\bid{br-feb-7-calendar}` (l. 22) y `\bid{br-chants-and-psalm}` (l. 24), mientras `instance/manifest.md` y `propers/verified.md` declaraban `br-last-ordinary-sunday` y `br-entrance-communion-chants`.
2. **`B2` — Guiones TeX crudos (`---`) en `publication.toml` `pdfsubject`:** `[document.synthesis]` y `[document.homily]` incluían `---` en `pdfsubject`, que el renderizador web imprimía literalmente en los subtítulos Markdown y HTML de ambas ediciones.
3. **`B3` — Empalme fuera de orden en la cita griega de san Cirilo de Alejandría (`cyril-lk-4-38-40`):** Tanto `sections/30-comentario-detallado.tex:176` como `sections/synthesis/40-comentario.tex:36` situaban el pasaje sobre la suegra de Pedro antes de la imagen del vaso de bronce encendido por el fuego bajo `[...]`, invirtiendo la secuencia real de PG 72; además, `synthesis/40-comentario.tex:36` parafraseaba la apertura griega del vaso de bronce.
4. **`B4` — Desajuste de autores entre `proper-components.toml`, `research/interpretations.md`, las vías `40`/`50`/`60` y `70-comparacion.tex`:** San Juan Crisóstomo (Vía 2) y san Gregorio de Nisa (Vía 3) figuraban como autores principales sin aparecer en el texto de sus vías; Teodoreto figuraba en Vía 1 sin citarse en `40`; y autores desarrollados en prosa (san Beda, san Gregorio de Nisa y Ambrosiáster en Vía 1; san Gregorio Magno y san Roberto Belarmino en Vía 2; san Beda en Vía 3) faltaban en los manifiestos o en la tabla comparativa.
5. **`B5` — Atribuciones legales CC BY-SA 4.0 / 3.0 y enlaces incompletos:** En `sections/synthesis/90-aparato.tex` faltaba `Inversiones San Juan Diego` para Beda, Jerónimo y Gregorio Magno, faltaba el enlace `CC BY-SA 3.0` y Wikisource para PL 76, faltaba el enlace de Wikisource para Agustín (`Enarrationes`) y faltaban el crédito de la Universidad de Leipzig / Jouve (2014) y el enlace `OpenGreekAndLatin/csel-dev` para Ambrosio (`CSEL 32.2`), igualmente ausentes en `sections/95-referencias.tex:33`.
6. **`B6` — Cadenas internas de digitalización prohibidas y error aritmético de capítulos:** `sections/95-referencias.tex:13–15` imprimía los tokens internos `eBible.org latVUC`, `XML/TEI` y `{byztxt}`; y `sections/90-alcance.tex:10` decía *«los seis capítulos»* al enumerar 8 capítulos bíblicos (`Jb 7`, `Sal 94`, `Sal 106`, `Sal 146`, `1 Cor 9`, `Mt 5`, `Mt 8` y `Mc 1`).
7. **`B7` — Fugas de jerga de colación/auditoría, desliz factual en Vía 2 y clichés homiléticos:** Jerga de colación (`sin colación textual local`, `sin colación`, `doce elementos`) en prosa de cuerpo (`10`, `20`, `30`, `synthesis/10`, `30`, `40`); fuga de regla interna (*«y no a san Juan Crisóstomo ni a san Beda»*) en `30-comentario-detallado.tex:181` y `90-alcance.tex:13`; contradicción de *«madrugada luminosa»* frente a la oscuridad de `Mc 1, 35` y tropo *«en una mirada apresurada»* en `50-interpretacion-ocaso-aurora.tex:8`; anáfora triple (`Quien ha... quien ha... quien ha...`), calco `el solo hecho de que`, indicaciones de púlpito y trinomio parroquial genérico en `sections/homily/10-homilia.tex:8, 16, 22, 24`.

### Hallazgos consultivos (`A1`–`A6`)

- **`A1`:** Registrar con franqueza en `90-alcance.tex` y `synthesis/90-aparato.tex` que la atribución a Teofilacto de Ocrida en `Mc 1, 32` descansa en el registro remoto español de la *Catena Aurea in Marcum* (`role = "lead"`) sin colación textual local.
- **`A2`:** Restaurar la cláusula omitida `postremo furari potest` («o por último robarlas») en `augustine-ps-94-10-11` (`30-comentario-detallado.tex:21`) y reemplazar el calco `el hecho de que` por `el que` en `nyssa-beat-3` (`30-comentario-detallado.tex:246`).
- **`A3`:** Desplegar todas las siglas eruditas en su primer uso dentro de cada edición autónoma (`PL`, `PG`, `CSEL`, `CC BY-SA`, `ST`, `CC0`, `CEM--CEPL`) y reemplazar `(LXX)` por `(Septuaginta)` en `70-comparacion.tex:39`.
- **`A4`:** Añadir en `synthesis` y `homily` la cláusula explícita sobre la conservación de la numeración de la Vulgata en citas históricas de Torres Amat y los Padres.
- **`A5`:** Evitar el salto de `(1)` y `(2)` en `synthesis-01.png` (`Antífona de Comunión~(1)/(2)`) y eliminar la palabra suelta `salido.` en `homily-2.png`.
- **`A6`:** Pulir *«conviene distinguir»* (`10-apertura.tex:14`), *«formulario»* (`10-apertura.tex:17`, `20-textos-senalados.tex:121`) y la repetición de *«luminoso»* en prosa (`40`, `synthesis/30`, `40`).

---

## 2. Remediación aplicada hallazgo por hallazgo

| Hallazgo | Remediación aplicada y archivos actualizados |
| :--- | :--- |
| **`B1`** | Sincronizados 1 a 1 los 6 identificadores de variante en `sections/80-resolucion-liturgica.tex` (`\bid{br-last-ordinary-sunday}` y `\bid{br-entrance-communion-chants}`), en paridad exacta con `instance/manifest.md` y `propers/verified.md`. |
| **`B2`** | Reemplazado `---` por la raya tipográfica Unicode `—` en `pdfsubject` de `[document.synthesis]` y `[document.homily]` en `publication.toml` y regenerados `synthesis.tex` y `homily.tex` mediante `tools/document-types refresh`. Verificado `0` fugas `---` en los 3 archivos Markdown y HTML web. |
| **`B3`** | Restaurada la secuencia griega exacta de PG 72 en `cyril-lk-4-38-40` (Job → vaso de bronce encendido por el fuego con apertura fiel *«No te asombres demasiado...»* → casa de Pedro y mano de su suegra → bendición mística eucarística) en `sections/30-comentario-detallado.tex`, `sections/synthesis/40-comentario.tex` y las notas de `research/renderings.toml`. |
| **`B4`** | Integrados los desarrollos doctrinales faltantes en la prosa y los cuatro sentidos de cada vía (`san Hilario` y `santo Tomás` en prosa de `40`; `san Juan Crisóstomo` sobre `Sal 147 [146], 4` en `50`; `san Gregorio de Nisa` sobre `penthountes` y `san Gregorio Magno` en `60`) y sincronizados 1 a 1 todos los autores y `carrying_authors` en `proper-components.toml`, `research/interpretations.md` y `sections/70-comparacion.tex`. |
| **`B5`** | Completadas todas las atribuciones legales CC BY-SA 4.0 y 3.0 y sus enlaces en `sections/95-referencias.tex` y `sections/synthesis/90-aparato.tex`: crédito `Universidad de Leipzig / Jouve, 2014` y enlace `OpenGreekAndLatin/csel-dev` para Ambrosio (`CSEL 32.2`), enlace de Wikisource para Agustín (`Enarrationes`), atribución `Inversiones San Juan Diego / Sabbatismus` para Beda, Jerónimo y Gregorio Magno, y enlaces `Homiliarum_in_Evangelia` y `CC BY-SA 3.0` para `PL 76`. |
| **`B6`** | Eliminados los tokens internos `latVUC` (del texto visible), `XML/TEI` y `{byztxt}` en `sections/95-referencias.tex:13–15` con citas bibliográficas limpias, y corregido `sections/90-alcance.tex:10` a *«los ocho capítulos citados aquí»*. |
| **`B7`** | Sustituida la jerga de colación y `doce elementos` en el cuerpo (`10`, `20`, `30`, `synthesis/10`, `30`, `40`) por prosa editorial natural, conservando los límites técnicos únicamente en `90-alcance.tex` y `synthesis/90-aparato.tex`; eliminada la fuga de regla interna sobre Crisóstomo y Beda en `30` y `90` (y el listado interno de obras inglesas excluidas en `90-alcance.tex`); corregido `50-interpretacion-ocaso-aurora.tex:8` a *«la madrugada todavía oscura en que Jesús sale al lugar desierto antes del alba»* sin *«en una mirada apresurada»*; reescritos `sections/homily/10-homilia.tex:8, 16, 22, 24` suprimiendo la anáfora triple, `el solo hecho de que`, las indicaciones de púlpito y el trinomio parroquial, dejando **1 430 palabras habladas** actualizadas en `sections/homily/90-nota.tex`. |
| **`A1`–`A6`** | Añadida transparencia sobre el registro remoto de Teofilacto (`A1`) en `90-alcance.tex` y `synthesis/90-aparato.tex`; restaurado `o por último robarlas` en `augustine-ps-94-10-11` y corregido `el que` en `nyssa-beat-3` (`A2`); desplegadas todas las siglas en primer uso en `main` (`PL`, `PG`, `CSEL`, `CC BY-SA`, `ST`) y `synthesis` (`CC BY-SA`, `CSEL`, `PG`, `PL`, `CC0`, `CEM--CEPL`), y cambiado `(LXX)` a `(Septuaginta)` en `70-comparacion.tex` (`A3`); añadida la cláusula de numeración Vulgata-primero en citas históricas en `synthesis/90-aparato.tex` y `homily/90-nota.tex` (`A4`); cambiados los rótulos de `synthesis/10-inventario.tex` a `Antífona de Comunión~(1)/(2)`, eliminada la palabra suelta `salido.` en `homily-2.png` y añadido `\clearpage` en `95-referencias.tex` para corregir la cabecera de `main` p. 36 (`A5`); pulidos `conviene distinguir`, `formulario` y `ojo luminoso` → `ojo de Dios, más brillante que el sol` (`A6`). |

---

## 3. Verificación posremediación

- **PDFs compilados e inspeccionados visualmente en PNG:**
  - `main.pdf`: **38 pp.** (0 errores, 0 desbordes; pp. 36–38 verificadas visualmente con cabecera exacta `Alcance y límites` en p. 36, `Referencias` en pp. 37–38 y colofón integrado sin desborde).
  - `synthesis.pdf`: **11 pp.** (`inventory` + `overview` + 4 sentidos en p. 1 sin cortes huérfanos en `(1)/(2)`; cronología sola en p. 2; temas en pp. 3–4; comentario integrado en pp. 5–9; aparato, referencias y colofón integrado en pp. 10–11; todas las 11 páginas PNG verificadas visualmente).
  - `homily.pdf`: **4 pp.** (**1 430 palabras habladas** en pp. 1–2 a dos columnas exactamente equilibradas sin palabra suelta `salido.`; nota, referencias y colofón en pp. 3–4; todas las 4 páginas PNG verificadas visualmente).
- **Ediciones web canónicas (`tools/web-edition`, `Markdown 3.11.4`):**
  - `main`: **22 747 palabras renderizadas**, `56/56` enlaces internos resueltos, `SHA-256 3b8f9f3114419f540692ae4f55a07c69b2049b781476c8c6d3adba59c4850cc7`.
  - `synthesis`: **6 543 palabras renderizadas**, `0/0` enlaces internos, subtítulo con raya `—`, `SHA-256 e8b3cac37b5324eefdeda36bec5bd1a1e3d48eb88978b758cf6ff2007edef24b`.
  - `homily`: **2 463 palabras renderizadas**, `0/0` enlaces internos, subtítulo con raya `—`, `SHA-256 a5f5790a53acc43ae5687f62f5b38dec571e93dbbda3cc91f80733b309b9e0ac`.
  - `0` fugas `---`, `0` macros TeX crudas, `0` `TRIPTYCHSPANCELL`, `0` `:::`, `0` `<math>`, `0` `<th>` vacíos en las tres ediciones.
- **Validadores del repositorio:** `tools/document-types refresh --check`, `tools/source-library validate --bindings` (74 enlaces), `scripts/_proper_study.py --mode source source-dispositions` (74 disposiciones), `tools/document-schema check --phase content`, `tools/check-proper-components` (`--phase content` y `--phase artifacts --aux` en las 3 ediciones), `tools/check-content-preflight` (ediciones `research`, `synthesis`, `homily`), `tools/check-web-edition` y `tools/check-generation-metadata` — todos con código de salida `0`.
