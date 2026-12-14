# Revisión independiente en frío — I Domingo de Adviento, Año C (`PC-S01-C`)

- **Hoja revisada:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-c`
- **Revisor independiente a ciegas:** `0a126557`
- **Fecha de revisión y remediación:** `2026-12-14`
- **Veredicto inicial del revisor independiente:** `BLOCKING REMEDIATIONS REQUIRED` (7 hallazgos bloqueantes `B1`–`B7` y 3 recomendaciones de pulido no bloqueantes)
- **Disposición final:** Todas las 7 remediaciones bloqueantes (`B1`–`B7`) y las 3 recomendaciones de pulido fueron aplicadas íntegramente y verificadas nuevamente mediante los 7 controles automatizados, las pruebas `--edition research|synthesis|homily`, `--phase artifacts` (`interpretive-pagination-v1`) y las compilaciones PDF sin advertencias (`main`: 38 pp.; `synthesis`: 12 pp.; `homily`: 5 pp., 1\,607 palabras habladas).

---

## Hallazgos bloqueantes (`B1`–`B7`) y remediaciones aplicadas

### `B1` — Atribuciones completas de licencias CC BY-SA 4.0 y CC BY-SA 3.0
- **Hallazgo:** Faltaban créditos completos de colaboradores, URL de fuente y/o URL de licencia en `sections/90-alcance.tex`, `sections/95-referencias.tex`, `sections/sintesis/90-aparato.tex`, `sections/homilia/90-nota.tex` y `research/scope.md` para las obras bajo licencias CC BY-SA 3.0 y CC BY-SA 4.0.
- **Remediación aplicada:** Se completaron en los cinco archivos los créditos de colaboradores, los enlaces `\sourceurl` de origen y los enlaces `\sourceurl` de licencia para los cuatro testigos CC BY-SA:
  - San Gregorio Magno (`complete-extracted-text-dc25dd69`): `Mizardellorsa y colaboradores de Wikisource latina`, `https://la.wikisource.org/wiki/Homiliarum_in_Evangelia`, `https://creativecommons.org/licenses/by-sa/3.0/` (CC BY-SA 3.0 Unported).
  - San Agustín, *Enarr. in Ps. 24* (`wikisource-part-3-raw-7dc03d0b`): `Corpus Corporum (Universidad de Zúrich) y colaboradores de Wikisource latina`, `https://la.wikisource.org/wiki/Enarrationes_in_Psalmos_(ed._Migne)/3`, `https://creativecommons.org/licenses/by-sa/4.0/` (CC BY-SA 4.0 International).
  - San Ambrosio de Milán, *Expositio Lucam* (`complete-normalized-de3e03d6`): `Sophia Scriptura`, `https://sophiascriptura.com/fathers/ambrose-expositio-lucam/`, `https://creativecommons.org/licenses/by-sa/4.0/` (CC BY-SA 4.0).
  - Ambrosiáster, *In 1 Thess.* (`complete-normalized-db31b1f6`): `Sophia Scriptura`, `https://sophiascriptura.com/fathers/ambrosiaster-1-thessalonicenses/`, `https://creativecommons.org/licenses/by-sa/4.0/` (CC BY-SA 4.0).

### `B2` — Eliminación de jerga técnica de canalización, digitalización, colación y auditoría
- **Hallazgo:** Quedaban términos técnicos y fórmulas defensivas de auditoría en superficies lectoras (`eBible latvuc`, `OCR`, `EPUB`, `en caché local sin conexión`, `almacenada localmente sin conexión`, `archivos locales`, `acervo local`, `sin colación local`, `no han sido inspeccionados localmente`, `autores portadores`, `de apoyo`, `glosa(s)`, `formulario`, `los doce elementos`, `Testigos principales`, repeticiones defensivas de `Sin reproducir ni parafrasear...` y avisos reiterados sobre Teodoreto en el cuerpo).
- **Remediación aplicada:**
  - `sections/95-referencias.tex`: sustituido `eBible \texttt{latvuc}` por `\work{Biblia Sacra Vulgata Clementina} (dominio público)` y `EPUB` por `edición de Wikisource latina preparada por Mizardellorsa y colaboradores`; suprimidas las menciones de comprobación negativa en clave de auditoría.
  - `sections/90-alcance.tex`: sustituido `OCR` por `edición de Parma, t.~14, 1863, no cotejada con ejemplar impreso crítico` y reformulada toda la prosa de límites en español editorial limpio (`no pudo consultarse en línea al preparar este estudio`, `confirmados directamente`, `autores principales de ninguna interpretación`, `testigos complementarios`).
  - `sections/20-textos-asignados.tex`, `30-comentario-detallado.tex`, `40-via-dos-venidas.tex`, `50-via-caridad-corazon.tex`, `70-comparacion.tex`, `sintesis/30-temas-y-movimiento.tex`, `sintesis/40-comentario-integrado.tex`, `sintesis/90-aparato.tex` y `homilia/90-nota.tex`: sustituidos `glosa(s)` por `aclaraciones del traductor` / `incisos explicativos`, `formulario` / `los doce elementos` por `la Misa` / `los textos de la Misa`, `\textbf{Testigos principales}` por `\textbf{Padres y Doctores}` (y `\textbf{Testigos}` por `\textbf{Autores}` en `sintesis/40-comentario-integrado.tex`); eliminadas las cláusulas defensivas repetidas `Sin reproducir ni parafrasear...` y los avisos reiterados sobre Teodoreto en el cuerpo, manteniendo la declaración sobre la censura de Constantinopla II (553) de modo conciso en `90-alcance.tex`, `95-referencias.tex` y `sintesis/90-aparato.tex`.

### `B3` — Desarrollo de cada sigla en su primera aparición en cada edición independiente
- **Hallazgo:** Faltaban desarrollos de siglas en su primera aparición por edición independiente (`[OLM]` en `main`, siglas `PL`, `PG`, `CSEL`, `CC` y `CEM` en aparatos/referencias, y citas desnudas `PG 81` / `PG 82` en prosa del cuerpo).
- **Remediación aplicada:**
  - `main.tex`: añadido `[OLM]` en `sections/20-textos-asignados.tex:5`; retiradas las signaturas `PG 81` / `PG 82` del cuerpo (`30-comentario-detallado.tex`, `50-via-caridad-corazon.tex`); desarrollados `Creative Commons [CC]`, `Corpus Scriptorum Ecclesiasticorum Latinorum [CSEL]`, `Patrologia Latina [PL]` y `Patrologia Graeca [PG]` en su primera aparición en `sections/90-alcance.tex`.
  - `synthesis.tex`: retirada la signatura `PG 81` en `sections/sintesis/40-comentario-integrado.tex:11`; desarrollado `Conferencia del Episcopado Mexicano [CEM]` antes de la primera sigla `CEM` en `sections/sintesis/90-aparato.tex:5`; desarrollados `Creative Commons [CC]`, `Patrologia Latina [PL]`, `Corpus Scriptorum Ecclesiasticorum Latinorum [CSEL]` y `Patrologia Graeca [PG]` en su primera aparición en `sections/sintesis/90-aparato.tex`.
  - `homily.tex`: desarrollados `Creative Commons [CC]`, `Patrologia Latina [PL]` y `Patrologia Graeca [PG]` en su primera aparición en `sections/homilia/90-nota.tex` (junto con `USCCB` e `IGMR` ya desarrollados).

### `B4` — Colisión terminológica con *lectura* para designar vías interpretativas
- **Hallazgo:** `sections/30-comentario-detallado.tex:123` empleaba `lectura` al referirse a las líneas exegéticas del Evangelio.
- **Remediación aplicada:** Reescrito como `tres vías complementarias: la interpretación pastoral y escatológica de san Gregorio Magno, la exégesis espiritual de san Ambrosio de Milán y la enseñanza cristológica y ascética de san Cirilo de Alejandría, san Beda y san León Magno`.

### `B5` — Unificación del par de cotejo de Torres Amat y cita literal de `Jr 33, 15`
- **Hallazgo:** Los registros mezclaban identificadores antiguos y actuales de cotejo de Torres Amat, y `research/context.md:26` parafraseaba ligeramente `Jr 33, 15`.
- **Remediación aplicada:** Unificados `research/source-bindings.toml` (actualizando `source_fingerprint` de `scan-corrections-26102476` a `sha256:dcae97418be41f8dee31b480b3e5f54e31f7c0aabacbbb8151f2353d46957e08`), `research/source-dispositions.toml` (recalculando los `binding_sha256`), `instance/manifest.md`, `propers/verified.md`, `propers/retrieved.txt`, `research/context.md` y `research/scope.md` al par vigente del 2026-12-14 (`scan-collation-f5fb50f1` + `scan-corrections-26102476`). Corregida en `research/context.md` la cita de `Jr 33, 15` conforme a `28-jeremias.tsv` verbatim (`«yo haré brotar de la estirpe de David un pimpollo de justicia, el Mesías»`).

### `B6` — Marcación fiel de elisiones en `bernardo-adventu-5-1` y `agustin-sal-84-15`
- **Hallazgo:** Existían elisiones sin marcar con `[...]` en `bernardo-adventu-5-1` y cláusulas omitidas sin marcar en `agustin-sal-84-15` tanto en `sections/30-comentario-detallado.tex` como en `sections/sintesis/40-comentario-integrado.tex`.
- **Remediación aplicada:** Insertado `[...]` exactamente en los dos cortes de `bernardo-adventu-5-1` y traducidas íntegramente sin elisiones ocultas las cláusulas latinas de `agustin-sal-84-15` (incluyendo `de furtis...` y `cantica nugatoria... ad theatrum`) en ambos archivos.

### `B7` — Precisión `por razones de permisos de publicación` sobre el salterio publicado por la USCCB
- **Hallazgo:** Faltaba explicitar la razón editorial (`por razones de permisos de publicación`) al explicar el uso del salterio del *Leccionario* mexicano en la página española de la USCCB.
- **Remediación aplicada:** Incorporada la precisión exacta en `sections/20-textos-asignados.tex`, `sections/90-alcance.tex`, `sections/sintesis/30-temas-y-movimiento.tex`, `sections/sintesis/90-aparato.tex` y `sections/homilia/90-nota.tex`.

---

## Pulido no bloqueante aplicado

1. **Homilía (`sections/homilia/10-homilia.tex` y `90-nota.tex`):**
   - Reducida la enumeración nominal de siete Padres a tres menciones naturales de viva voz (**san Agustín**, **san Juan Crisóstomo** y **san Gregorio Magno**), integrando las aportaciones de santo Tomás de Aquino, Cornelio a Lápide, san Cirilo de Alejandría, san León Magno y san Bernardo de Claraval en la voz pastoral directa en *ustedes* (y reflejando con transparencia esa relación en `sections/homilia/90-nota.tex`).
   - Sustituida la apertura `parece duro` por `un Evangelio de gravedad solemne`; aligeradas las enumeraciones de experiencia cotidiana en los párrafos 4, 8 y 12; reemplazada la lista `Primero... Segundo... Tercero...` del penúltimo párrafo por una sola respuesta concreta brotada del Evangelio y del salmo (silencio diario de oración y caridad concreta en casa).
   - Recalculada y consignada la extensión hablada exacta en `sections/homilia/90-nota.tex`: **1\,607 palabras** (dentro de la franja 1\,350–1\,650).
2. **Numeración doble de salmos:** Normalizadas todas las referencias escuetas de salmos en las tres ediciones al formato Vulgata + hebreo entre paréntesis (`Sal 24 (25)`, `Sal 84 (85)` y `Sal 83 (84), 8`).
3. **Ajustes estilísticos y aparato de traducciones:** Corregidos `saltando` -> `omitiendo` (`10-apertura.tex`), `con exactitud clínica` -> `con lucidez` (`60-via-sobriedad-vigilante.tex`), `cierra el círculo abierto en` -> `responde directamente al aviso de` (`60-via-sobriedad-vigilante.tex`) y `El hecho único del Año C de tomar` -> `Que el Año C tome` (`sintesis/40-comentario-integrado.tex`); registrada en `research/renderings.toml` la normalización menor de puntuación y mayúscula en la cita de José Cayetano Díaz de Beyral (`agustin-ciudad-20-16`).

---

## Verificación posterior a la remediación (`2026-12-14`)

- `./tools/document-types refresh --leaf gemini/.../pc-s01-first-sunday-of-advent-year-c`: **exit 0**
- `./tools/document-schema check --provider gemini --document ...`: **exit 0** (`1 documents, 3 outputs: 0 source schema errors`)
- `./tools/check-proper-components --provider gemini --document ... --phase content`: **exit 0** (`Proper component manifests valid: 1`)
- `./tools/check-generation-metadata --provider gemini --document ...`: **exit 0** (`1 canonical record(s), 0 inherited record(s)`)
- `./tools/check-content-preflight --provider gemini --document ...` (`leaf` por defecto, `--edition research`, `--edition synthesis` y `--edition homily`): **exit 0 en los cuatro modos** (88 entradas en `source-bindings.toml`, 45 bloques `spanishwitness` sobre 30 registros en `renderings.toml`, 0 defectos)
- `python3 scripts/_proper_study.py source-dispositions --mode source --provider gemini --document ...`: **exit 0**
- `./tools/print-document build` (`main`, `synthesis`, `homily`): **exit 0 en las tres ediciones**, con **cero** advertencias de LaTeX, fuentes, `Overfull \hbox` o `Underfull \hbox` en los tres archivos `.log`:
  - Estudio completo (`main`): **38 páginas**
  - Estudio conciso (`synthesis`): **12 páginas**; `./tools/check-proper-components --phase artifacts --edition synthesis --build-root ... --aux ...` (**exit 0**, apertura `interpretive-pagination-v1` exacta: inventario y cuatro sentidos p. 1, cronología p. 2, temas pp. 3–4, comentario integrado desde p. 5)
  - Homilía (`homily`): **5 páginas** (**1\,607 palabras habladas**)
- `./tools/check-web-edition --provider gemini --document ...`: **exit 0** (`1 eligible, 0 conditional, 0 ineligible`)
