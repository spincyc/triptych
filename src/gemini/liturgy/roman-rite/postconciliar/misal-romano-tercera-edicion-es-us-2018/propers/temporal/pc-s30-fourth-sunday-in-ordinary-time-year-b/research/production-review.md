# Revisión de producción — IV Domingo del Tiempo Ordinario, Año B (`PC-S30-B`, `es-US`)

- **Hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s30-fourth-sunday-in-ordinary-time-year-b`
- **Ocurrencia:** Domingo 31 de enero de 2027 (Año litúrgico 2026--2027, Ciclo dominical B / Ciclo ferial I; Leccionario n. 71; omite sin conmemoración la memoria obligatoria de san Juan Bosco, presbítero).
- **Fecha de verificación (posremediación de revisión ciega):** 2026-12-29.

## 1. Contratos de contenido, derechos y fuentes

- **Límites de derechos de `weeks/04/propers/verified.md`:** Tanto la Oración colecta (`Concede nobis, Domine Deus noster`, `IGMR` n. 54) como la Oración sobre las ofrendas (`Altaribus tuis`, `IGMR` n. 77) constan con `body_status = "removed"` (`rights-withheld`); en las tres ediciones constan exclusivamente sus íncipits latinos verificados y reglas de conclusión, sin reproducción, reconstrucción, traducción ni paráfrasis de sus cuerpos. Las cuatro fórmulas colacionadas de dominio público (`Salvos nos fac`, `Illumina faciem tuam`, `Beati pauperes spiritu... Beati mites` y `Redemptionis nostrae munere vegetati`) remiten al propietario compartido `weeks/04`.
- **Escritura y Leccionario:** Citas bíblicas de estudio en español de Félix Torres Amat (1883--1884, Emendatio `CC0 1.0`, con aviso de que no sustituye un *Leccionario* español aprobado, no conserva las cursivas originales de Montaner y Simón y sus ocho perícopas citadas aquí permanecen pendientes de cotejo con facsímiles). Enlace oficial a la USCCB (`https://bible.usccb.org/es/bible/lecturas/013127.cfm`) con el aviso sobre permisos de impresión de los salmos del *Leccionario* mexicano (CEM--CEPL).
- **Vinculaciones, disposiciones y traducciones:** `120` fuentes registradas en `research/source-bindings.toml` con alineación 1:1 verificada en `research/source-dispositions.toml` (`42` controles `not-commentary`, `7` referencias catalográficas `lead`, `67` testigos `admitted` con `passage_ids` canónicos verificados y `4` testigos `deferred` pendientes de extracción de pasaje individual o arista canónica en `fragment-loci`). `45` claves en `research/renderings.toml` (`8` de Torres Amat `scripture-study-text`, `10` de Inversiones San Juan Diego / Sabbatismus `published-translation` bajo `CC BY-SA 4.0` verificadas carácter por carácter —incluido `hilary-mt-4` con su lema íntegro—, y `27` traducciones propias directas de pasajes contiguos originales latinos y griegos `own-rendering`), todas invocadas en el cuerpo (cero mediación inglesa y cero ensamblaje entre pasajes distantes).
- **Precisiones patrísticas, terminológicas y de licencia (posremediación `B1`--`B6`, `A1`--`A6`):** Cero ocurrencias de *Poscomunión* en toda la hoja (solo *Oración después de la Comunión* en uso posconciliar y `\latin{Postcommunio}` para el testigo latino de Pustet 1862); cero siglas sin desarrollar en su primer uso dentro de cada edición autónoma (`main`, `synthesis`, `homily`); cero léxico prohibido (`anclar`, `glosas`, `lectura(s)` no litúrgicas, `OCR`/`TEI`); Homilías sobre Hebreos de san Juan Crisóstomo ubicadas en **Constantinopla**; censura de Constantinopla II (553, *Tres Capítulos*) sobre Teodoreto de Ciro declarada tanto en el estudio amplio como en la síntesis autónoma; atribuciones completas `CC BY-SA 3.0` (Wikisource en latín, colaborador `Mizardellorsa`, para san Gregorio Magno) y `CC BY-SA 4.0` (Universidad de Leipzig `[2014]`, con reconocimiento óptico, corrección y codificación de Jouve en `OpenGreekAndLatin/csel-dev`, `Sophia Scriptura` incluido Próspero de Aquitania, `First1KGreek` Swete, Sabbatismus / Inversiones San Juan Diego). Véase el detalle completo en `research/cold-review.md`.

## 2. Inspección visual y maquetación de PDFs

Todos los PDFs fueron compilados con `tools/print-document build` en `.scratch/lane-pc-s30-b-es/` (con `pdf-homily` recompilado tras la edición final de `sections/homily/90-nota.tex`), con **0 desbordamientos (`Overfull \hbox`/`\vbox`)**, **0 referencias indefinidas** y **0 tipografías sin incrustar** en las tres ediciones:

- **Estudio amplio (`main.tex`):** **42 páginas** (dentro del rango 36--44 pp.; 26,049 palabras `pdftotext`). Inspección visual de `research-tail-40.png`--`42.png`: atribuciones `Universidad de Leipzig [2014]` limpias, p. 42 llena en un ~85 % con *Fuentes de la cronología bíblica* y el colofón de derechos, sin derrame.
- **Estudio conciso (`synthesis.tex`):** **12 páginas** (dentro del rango 10--12 pp.; 7,336 palabras `pdftotext`). Inspección visual de `synthesis-01.png` y `synthesis-08.png`--`12.png`:
  - P. 1: inventario completo con nombres litúrgicos oficiales íntegros (*Aclamación antes del Evangelio*, *Oración sobre las ofrendas*, *Antífona de la Comunión (1)/(2)*, *Oración después de la Comunión*) y panorama en los cuatro sentidos cerrados limpiamente en la página 1.
  - Pp. 2--3: tabla cronológica generada de 28 filas (límite abierto de plantilla compartida documentado en `sections/synthesis/90-aparato.tex` y `research/cold-review.md`, sin tocar `scripts/` ni `src/common/`, conforme al precedente de `pc-s06`, `pc-s10`, `pc-s05-vigil` y `pc-s30` en inglés).
  - Pp. 4--5: *Temas y movimiento* ocupa exactamente 2 páginas completas sin líneas huérfanas y con traducción en línea de todo tag latino excepto los dos íncipits retenidos.
  - Pp. 6--10: *Comentario integrado* ocupa exactamente 5 páginas equilibradas (7 citas en bloque `spanishwitness`; encabezado limpio con *Oración después de la Comunión* en p. 9).
  - Pp. 11--12: *Alcance, resolución litúrgica y referencias* junto con *Fuentes de la cronología bíblica* y el colofón ocupan 2 páginas llenas (~88 % en p. 12), con todas las siglas desarrolladas en primer uso y `Universidad de Leipzig [2014]`, sin derrame.
- **Homilía (`homily.tex`):** **4 páginas** (**1,508 palabras habladas**, dentro de 1,300--1,700; 2,672 palabras totales `pdftotext`). Inspección visual de las 4 páginas (`homily-1.png`--`4.png`):
  - Pp. 1--2: texto hablado en dos columnas equilibradas de principio a fin, sin clichés domésticos ni aparato erudito intercalado, sin encabezados internos ni derrame a la p. 3.
  - Pp. 3--4: *Nota sobre las fuentes y la predicación*, *Referencias* (con `PL`, `CSEL` desarrolladas en primer uso y `Universidad de Leipzig [2014]`) y colofón cerrados limpiamente al ~60 % de la p. 4.

## 3. Auditoría de ediciones web (`Markdown==3.11.4`)

Todas las salidas Markdown fueron regeneradas con el conversor canónico `tools/web-edition` en `.scratch/lane-pc-s30-b-es/web-out/` y sincronizadas con `web-edition.toml`:

- **Estudio amplio (`main`):** SHA-256 `542a31e6e14d08b5696fd53cbd8104c8f93f4e5636f5abd7a7bf5348930c2fc5`, 26,270 palabras renderizadas, 51/51 enlaces de fragmento resueltos, 0 fugas (`TRIPTYCHSPANCELL`, `:::`, TeX crudo, `<math>`, `<th>` vacío).
- **Estudio conciso (`synthesis`):** SHA-256 `6620b1d4ed81b62ec0d5085c80af2e6c54a420a79778e0f750b10cf427f9a75f`, 7,406 palabras renderizadas, 0/0 enlaces rotos, 0 fugas.
- **Homilía (`homily`):** SHA-256 `51bdfa4437fd1d549ab18d9ecc97011ba96285d3413ef9d1e06ee187da46f913`, 2,705 palabras renderizadas, 0/0 enlaces rotos, 0 fugas.

## 4. Compuertas deterministas verificadas

- `tools/document-types refresh --leaf gemini/.../pc-s30-fourth-sunday-in-ordinary-time-year-b --check`: **exit 0** (`current`).
- `tools/source-library validate --bindings .../research/source-bindings.toml`: **exit 0** (`bindings=120`).
- `python3 scripts/_proper_study.py source-dispositions --provider gemini --document ... --mode source`: **exit 0**.
- `tools/document-schema check --provider gemini --document ...`: **exit 0** (`1 documents, 3 outputs: 0 source schema errors`).
- `tools/check-proper-components --provider gemini --document ... --phase content`: **exit 0**.
- `tools/check-proper-components --phase artifacts` sobre `research` y `homily`: **exit 0**; sobre `synthesis`: **exit 1** únicamente en `triptych:concise:chronology:end must resolve to physical page 2` (límite abierto de plantilla compartida `A1`).
- `tools/check-content-preflight` sobre `leaf`, `research`, `synthesis` y `homily`: **exit 0** en las cuatro ejecuciones.
- `tools/check-web-edition --provider gemini --document ...`: **exit 0**.
- `tools/check-generation-metadata --provider gemini --document ...`: **exit 0**.
