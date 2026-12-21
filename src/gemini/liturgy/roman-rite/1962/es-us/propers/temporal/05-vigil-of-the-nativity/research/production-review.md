# Revisión de producción y remediación: La Vigilia de la Natividad del Señor (1962, es-US)

- **Hoja:** `src/gemini/liturgy/roman-rite/1962/es-us/propers/temporal/05-vigil-of-the-nativity`
- **Ocurrencia fechada:** Jueves 24 de diciembre de 2026 (*In vigilia Nativitatis Domini*, Vigilia de primera clase, *Statio ad S. Mariam maiorem*, *Missale Romanum* de 1962 pp. 15–16, unidades 98–107; *Codex rubricarum* de 1960, RG 30, 30 a, 71, 91 fila 5, 112 c, 128 a, 137; RGMR 427–510; *Instructio de musica sacra* de 1958, nn. 81 a y 83 c, AAS 50, p. 654).
- **Registro de revisión ciega:** `research/cold-review.md` permanece intacto sin modificaciones; todas las correcciones de abajo responden íntegramente a sus 18 hallazgos (`B1`–`B6`, `I1`–`I7`, `P1`–`P5`).

---

## 1. Registro completo de remediación de `research/cold-review.md`

### Hallazgos bloqueantes (`B1`–`B6`)

- **`B1` (Terminología posconciliar en 1962: `oración colecta`, `solemnidad`):**
  - *Antes:* `sections/20-homily.tex:13` decía `la oración colecta`; `sections/02-appointed-text.tex:144` decía `la solemnidad del viernes 25`; `sections/07-lane:9, 11` decían `la solemnidad de la Navidad`, `las solemnidades nocturnas` y `una solemnidad con dos Misas vigiliares`.
  - *Después:* Corregidos a `la Colecta` (`20-homily.tex`), `la fiesta de primera clase del viernes 25` (`02-appointed-text.tex`), `la fiesta de la Navidad`, `las celebraciones nocturnas` y `una fiesta con dos Misas vigiliares` (`07-lane`).
- **`B2` (Calco inglés `mesa de precedencia`):**
  - *Antes:* `sections/01-opening.tex:4` imprimía `En la mesa de precedencia de 1960`.
  - *Después:* Corregido a `En la tabla de precedencia de 1960`.
- **`B3` (Errores de lugar y redacción en fuentes primarias — cinco puntos):**
  1. **Antiguo Gelasiano `I.v` → `I.iv` (p. 5):** Corregido en los 9 archivos afectados (`03-detailed-commentary.tex`, `07-lane`, `10-references.tex`, `propers/verified.md`, `research/context.md`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml` y `research/source-dispositions.toml`, recalculando todos los `binding_sha256`).
  2. **Gregoriano *Hadrianum* (Wilson 1915, p. 9):** En `03-detailed-commentary.tex`, `07-lane`, `propers/verified.md`, `research/context.md` y `research/scope.md` se cita ahora el orden textual exacto del *Hadrianum* (`Da nobis, Domine, quaesumus, unigeniti Filii tui recensita nativitate respirare...`), señalando aparte la transposición del Misal de 1962 (`Da nobis, quaesumus, Domine:`).
  3. **San Bernardo de Claraval (`PL 183`):** Actualizados todos los rangos de columnas verificados sobre Migne 1854: *Sermo I* `cols. 87–89` (pasaje `88–89`), *Sermo III* `cols. 94–97` (§§ 1–5), `cols. 95–97` (§§ 3–5), `cols. 96–97` (§§ 4–5), `col. 96` (`respirare`), y *Sermo VI* `cols. 112–114` (§§ 8–10, `col. 114` para § 10) en `06-lane`, `07-lane`, `10-references.tex`, `14-concise-commentary.tex`, `15-concise-apparatus.tex`, `21-homily-note.tex`, `research/renderings.toml`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml` (añadiendo `column-97` y `column-112`) y `research/source-dispositions.toml`.
  4. **Ruperto de Deutz (`PL 170`, III, cap. 13):** Corregido de `cols. 69–72` a `cols. 69–71` (capítulo completo en `10-references.tex`, `scope.md`, `interpretations.md`, `source-bindings.toml`, `source-dispositions.toml`) y `cols. 69–70` (rango citado en `15-concise-apparatus.tex`, alineado con `14-concise-commentary.tex`).
  5. **San Pedro Crisólogo (`PL 52`, *Sermones CXLV–CXLVI*):** Precisados los rangos de pasajes citados (`cols. 588–589` para *Sermo CXLV*, sermón completo `588–591`; `cols. 592–593` para *Sermo CXLVI*, sermón completo `591–594`) en `03-detailed-commentary.tex`, `04-lane`, `10-references.tex`, `14-concise-commentary.tex`, `15-concise-apparatus.tex`, `21-homily-note.tex`, `research/renderings.toml` y `research/source-bindings.toml`.
- **`B4` (Fusión de dos sermones distintos de san Bernardo en un solo bloque `spanishwitness`):**
  - *Antes:* `bernardo-vigilia-1-5-6-belen` en `07-lane` y `renderings.toml` empalmaba *Sermo I, §§ 5–6* (`cols. 88–89`) y *Sermo VI, § 10* (`col. 114`) separados por `[...]`.
  - *Después:* Dividido en dos bloques `spanishwitness` independientes con frase de transición —`bernardo-vigilia-1-5-6-pobreza` (*Sermo I*, §§ 5–6, `cols. 88–89`) y `bernardo-vigilia-6-10-belen` (*Sermo VI*, § 10, `col. 114`)—, registrados 1 a 1 en `research/renderings.toml` (ahora 30 entradas: 7 de estudio bíblico + 23 traducciones propias directas del latín/griego).
- **`B5` (Cinco citas patrísticas de salmos sin numeración dual hebrea en `main.tex` y `scope.md`):**
  - *Antes:* `Sal 23` y `Sal 79` sin paréntesis/corchetes en `03-detailed-commentary.tex` (3 lugares), `05-lane` (2 lugares) y `research/scope.md` (3 celdas).
  - *Después:* Todas actualizadas a `Sal 23 [24]` / `Sal 79 [80]` (y `Sal 23 (24)` / `Sal 79 (80)` en `scope.md`).
- **`B6` (Estudio conciso: más de dos párrafos seguidos en `13-concise-themes.tex` y p. 4 desequilibrada):**
  - *Antes:* Tres párrafos seguidos bajo la segunda subsección; p. 3 = 707 palabras y p. 4 = 214 palabras (~70 % en blanco).
  - *Después:* Reorganizado en introducción de 2 párrafos + 4 subsecciones temáticas de exactamente 2 párrafos cada una (0 rachas > 2 párrafos; todos los párrafos entre 63 y 110 palabras, ≤ 120 palabras). En el PDF compilado de 11 páginas: p. 3 = **638 palabras** y p. 4 = **425 palabras**, manteniéndose todos los marcadores `interpretive-pagination-v1` en sus páginas exactas (p. 1 inventario + síntesis + 4 sentidos, p. 2 cronología, pp. 3–4 temas, p. 5 inicio de `14-concise-commentary.tex`).

### Hallazgos importantes (`I1`–`I7`)

- **`I1` (Imprecisiones léxicas y omisiones sin corchetes en `own-rendering`):**
  1. Cornelio a Lápide (*In Rm* 1, 4, `05-lane` y `14-concise-commentary.tex`): corregido `asumido por el Verbo` → `asumido por el Hijo de Dios` (`assumeretur a Filio Dei`), e incorporados `el siríaco y los griegos` y `por más que proteste Calvino` en `05-lane`.
  2. San Jerónimo (*In Is* XI, `06-lane`): eliminado el adverbio interpolado `solo` (`no se predican en Jerusalén, sino en la soledad de la Iglesia`).
  3. San Pedro Crisólogo (*Sermo CXLVI*, `04-lane`): eliminado el adverbio interpolado `solo` (`Si es madre, no es desposada`).
  4. San Agustín (*Enarr. in Ps. 23 [24]*, `05-lane` y `14-concise-commentary.tex`): ajustado al lema africano `Tollite portas, principes vestri` («Quiten las puertas, príncipes suyos») con nota breve en prosa.
  5. Rúbrica del Antiguo Gelasiano `I.i` (`07-lane`): citada íntegra según Wilson 1894 p. 1 (`Orationes et Preces in Vigiliis Natalis Domini. Ad Nonam.`).
- **`I2` (Fragmentos sin verbo y cuádruple exhortación final en `20-homily.tex`):**
  - *Antes:* Fragmentos sueltos `Volver a respirar.` (L23) y `Porque en esta mesa ya comienza Belén.` (L25); cierre con 4 exhortaciones encadenadas (L27); 1 542 palabras.
  - *Después:* Fundidos en oraciones gramaticales completas; cierre destilado en una única respuesta pastoral concreta y serena; recuento exacto actualizado a **1 483 palabras habladas** (verificado igual por `split()` y expresión regular) y reflejado en `21-homily-note.tex`.
- **`I3` (Voz editorial y anti-patrones estructurales en `01`–`07`):**
  - Suprimida la autonarración de mapa del libro al cierre de `01-opening.tex`.
  - Retirada la metodología de verificación visual de la prosa introductoria de `02-appointed-text.tex` (conservada exclusivamente en `09-scope.tex`).
  - Eliminados los recuentos cerrados elemento por elemento al final de `04-lane`, `05-lane` y `06-lane`, sustituidos por conclusiones teológicas orgánicas.
  - Suprimidas las cuatro subsecciones autorreferenciales idénticas `\subsection{Alcances y límites de esta interpretación}` de `04`–`07`, dejando la comparación cruzada íntegramente en `08-comparison.tex`.
- **`I4` (`lectura` interpretativa, clichés y jerga de aparato):**
  - `03-detailed-commentary.tex`: `lectura cercana` → `interpretación cercana`.
  - `04-lane`: `El nudo de Levítico 5` → `La dificultad de Levítico 5`; `divergencia genuina y fecunda` → `divergencia real`; `síntesis luminosa que ilumina` → `síntesis precisa que esclarece`.
  - `05-lane`: eliminado `el tejido litúrgico-estacional` junto con la subsección meta.
  - `06-lane`: `el hilo secreto que enlaza` → `el vínculo tipológico que une`.
  - `14-concise-commentary.tex`: `culmina este itinerario` → `culmina esta preparación`.
  - `09-scope.tex` y `15-concise-apparatus.tex`: `citas bíblicas en bloque` / `citas en bloque` → `citas bíblicas` / `citas patrísticas y teológicas`.
  - `10-references.tex`, `15-concise-apparatus.tex` y `21-homily-note.tex`: retirada la etiqueta `(resumido en prosa)` de las 7 fichas bibliográficas.
- **`I5` (Jerga `inside sandbox` en `web-edition.toml`):**
  - Eliminada `inside sandbox` en las tres entradas (`main`, `synthesis`, `homily`), sustituyendo por `without headless Chromium viewport capture`, y actualizados todos los recuentos y huellas `SHA-256` sobre las fuentes remediadas.
- **`I6` (Testigo del Prefacio común `Cummiskey 1861` y procedencia exacta de la Colecta 99):**
  - Añadido `Filadelfia (Cummiskey, 1861, p. xxviii, Prefacio común)` en `09-scope.tex` y `10-references.tex`.
  - Corregida la atribución de `temporal-vigil-nativity-lord-orations` (Secreta 105 y Poscomunión 107; Colecta 99 verificada en el inventario de procedencia latina de 1962) en `09-scope.tex`, `propers/verified.md`, `research/source-bindings.toml` y `research/source-dispositions.toml`.
- **`I7` (Homogeneidad de encabezados y referencias en `10`, `15` y `21`):**
  - Estandarizado `\section*{Referencias}` en `10-references.tex` igual que en `15` y `21`.
  - Retirado `Tours (Mame, 1922)` no citado en `synthesis` y ajustados los números `RGMR` (`431--432, 475--476, 482 y 498`) en `15-concise-apparatus.tex`.
  - Añadidos los traductores ingleses (`trad. John O'Sullivan`, `trad. Dom Laurence Shepherd`, `trad. Arthur Levelis-Marke`) en `15-concise-apparatus.tex` y `21-homily-note.tex`.

### Hallazgos menores y de pulido (`P1`–`P5`)

- **`P1`:** Añadida fecha de revisión/consulta (`rev. 22 de marzo de 2025; consulta 12 de diciembre de 2026`) en la atribución CC BY-SA 4.0 de san Agustín (parte 3) y `(Roma, 1903; texto digital en Corpus Thomisticum)` en santo Tomás de Aquino (`10-references.tex` y `15-concise-apparatus.tex`).
- **`P2`:** Reescrita `13-concise-themes.tex` como síntesis temática transversal en lugar de recorrido secuencial con las diez partes en negrita.
- **`P3`:** Alineadas las citas en línea de `RGMR 480--481`, `494 b` y `505` en `02-appointed-text.tex` con `09-scope.tex` y `10-references.tex`.
- **`P4`:** Ajustada la concisión de `21-homily-note.tex` eliminando el desborde huérfano a la página 4; `homily.pdf` cierra ahora en **3 páginas equilibradas** (p. 1: 746 palabras, p. 2: 788 palabras, p. 3: 564 palabras).
- **`P5`:** Retirado `\latin{...}` del término español `Aleluya` en `01-opening.tex` y `02-appointed-text.tex`.

---

## 2. Métricas finales tras la remediación

- **PDFs compilados (`tools/print-document build`, `HOME=/tmp`, salidas en `.scratch/lanes/b1/print-remediated/`, 0 errores, 0 referencias indefinidas, 0 `Overfull \hbox` / `\vbox`):**
  - Estudio amplio (`main.tex` / `research`): **42 páginas**
  - Estudio conciso (`synthesis.tex` / `synthesis`): **11 páginas** (`inventory` p. 1, `overview` + 4 sentidos p. 1, `chronology` p. 2, `themes` pp. 3–4 [638w / 425w], `commentary` inicio p. 5)
  - Homilía parroquial (`homily.tex` / `homily`): **3 páginas** (p. 1: 746w, p. 2: 788w, p. 3: 564w); **1 483 palabras habladas**
- **Auditoría web con Pandoc (`web-edition.toml`, `.scratch/lanes/b1/web-remediated2/`, 0 macros TeX sin expandir, 0 `<th>` vacíos, 0 enlaces rotos):**
  - `main`: **22 613 palabras renderizadas**, 11/11 enlaces internos resueltos, SHA-256 `d0170ff0f437e3602fae4666a8a3df514860df3e16aaf46df5b161b79d5fbe6d`
  - `synthesis`: **6 069 palabras renderizadas**, 0/0 enlaces rotos, SHA-256 `a0be505f4d700c2f57099997f6ee4b32ad1c172445529a142e3269885248ab32`
  - `homily`: **2 155 palabras renderizadas**, 0/0 enlaces rotos, SHA-256 `cac4ea0b9ded62982bd4551bfe38849bd5f2c5635567c8557ba14fa129076d15`

---

## 3. Batería final de verificación post-remediación (todos salida `0`)

| Verificación | Resultado | Código de salida |
|---|---|---|
| `tools/proper-chronology record --check` & `annotations --presentation orientation-v4 --check` | `current with the chronology corpus` | `0` |
| `tools/document-types refresh --leaf gemini/...` | `current` | `0` |
| `tools/print-document build` (`research`, `synthesis`, `homily`) | 42 pp. / 11 pp. / 3 pp.; 0 errores, 0 refs indefinidas, 0 overfull | `0` |
| `tools/check-proper-components --phase content` | `Proper component manifests valid: 1.` | `0` |
| `tools/check-proper-components --phase artifacts --build-root ...` | `Proper component manifests valid: 1.` (`interpretive-pagination-v1` íntegro) | `0` |
| `tools/check-generation-metadata` | `Generation metadata valid: 1 canonical record(s), 0 inherited record(s).` | `0` |
| `tools/document-schema check --leaf gemini/...` | `1 documents, 3 outputs: 0 source schema errors.` | `0` |
| `tools/check-web-edition` | `Web-edition declarations valid: 1 eligible, 0 conditional, 0 ineligible.` | `0` |
| `tools/check-content-preflight --edition leaf` | 17 comprobaciones aprobadas | `0` |
| `tools/check-content-preflight --edition research` | 17 comprobaciones aprobadas (30 citas, 18 referencias) | `0` |
| `tools/check-content-preflight --edition synthesis` | 17 comprobaciones aprobadas (10 citas, 17 referencias) | `0` |
| `tools/check-content-preflight --edition homily` | 17 comprobaciones aprobadas (0 citas en bloque, 7 referencias) | `0` |
