# Revisión de producción y registro de remediaciones — Inmaculada Concepción de la Santísima Virgen María (1962, es-US)

- **Hoja:** `liturgy/roman-rite/1962/es-us/propers/temporal/f03-immaculate-conception`
- **Fecha de remediación y verificación final:** 2026-12-20
- **Revisión en frío de origen:** `research/cold-review.md` (conservada intacta como registro independiente permanente).
- **Resultado:** Todos los hallazgos bloqueantes (**`B1`–`B6`**), importantes (**`I1`–`I4`**) y mejoras menores (**`P1`–`P6`**) han sido remediados íntegramente y verificados con código de salida `0`.

---

## 1. Remediación de hallazgos bloqueantes (`B1`–`B6`)

- **`B1` — Traducción de santo Tomás de Aquino (*ST* III, q. 27, a. 5):** Corregida en `sections/07-lane-redemption.tex` (`tomas-st-iii-27-5-plenitud`): `quia ex ea accepit humanam naturam` se traduce limpiamente como «porque de ella tomó [Cristo] la naturaleza humana», eliminando la inversión anterior y la nota disculpatoria entre paréntesis que la seguía.
- **`B2` — Eliminación total de terminología posconciliar en la hoja de 1962:**
  - `sections/20-homily.tex`: sustituido «la primera lectura del libro de los Proverbios» por «el pasaje del libro de los Proverbios que hemos escuchado hoy en la lección de la Misa»; evitada también toda expresión posconciliar para la Secreta («oración secreta que el sacerdote rezará en voz baja ante el altar»).
  - `sections/13-concise-themes.tex`: sustituidos «En la liturgia de la Palabra» por «Antes del Evangelio, tres pasajes del Antiguo Testamento» y «Al abrirse la liturgia del sacrificio» por «Al pasar al Ofertorio y al sacrificio del altar».
  - `sections/01-opening.tex`: sustituido «Al entrar en la liturgia del sacrificio» por «Al pasar al Ofertorio y al sacrificio del altar».
- **`B3` — Eliminación de vocabulario de entorno de ejecución y auditoría interna:**
  - Sustituida la mención al entorno sin red y al facsímil remoto en `sections/09-scope.tex` y `sections/15-concise-apparatus.tex` por una fórmula editorial sobria que preserva íntegro el hecho de colación («quedando pendiente su cotejo visual directo sobre las láminas impresas de la edición típica de 1962»).
  - Eliminados «testigos principales» (`04-lane-wisdom.tex`), «control negativo» / «controles negativos» (`09-scope.tex`, `10-references.tex`), «consulta analítica en prosa» / «exposición analítica…» (`09-scope.tex`, `10-references.tex`, `15-concise-apparatus.tex`), y sustituidas las apariciones reiteradas de «formulario» en prosa expositiva (`02`, `03`, `04`, `08`) por «la Misa propia» o «toda la Misa», dejando una única mención técnica en `09-scope.tex`.
- **`B4` — Reescritura focalizada de la homilía (`sections/20-homily.tex`) y actualización de `sections/21-homily-note.tex`:**
  - Reescrita alrededor de un único eje exegético-pastoral: Colecta (*en previsión de la muerte de tu Hijo*, con la parábola del caminante sostenido antes de caer) → Evangelio breve de Nazaret (`Lc 1, 26-28` en la cadencia tradicional hispana del Avemaría) → conmemoración ferial de la segunda semana de Adviento (*donde no bastan nuestros méritos*) y curación sacramental en la Poscomunión.
  - Eliminados los siete imperativos de atril (`Deténganse`, `Piensen`, `Miren`, `No piensen`, `Escuchen`, `Fíjense`), las preguntas retóricas respondidas a renglón seguido, el inventario de nueve propios y siete autoridades (reducido a santo Tomás / papa Pío IX, san Ambrosio de Milán y san Pedro Crisólogo), el catálogo genérico cotidiano, el giro externo «a muchos católicos», el desliz temporal de Comunión («cuando nos acerquemos hoy a recibir al Señor en la Comunión») y el cambio de persona en Sal 29 (30), 2.
  - Extensión hablada exacta: **1 651 palabras** (dentro del rango 1 300–1 700), reflejada junto con las 6 referencias efectivamente usadas en `sections/21-homily-note.tex`.
- **`B5` — Corrección de loci patrísticos de san Ambrosio y coherencia del testigo de san Gregorio Magno:**
  - San Ambrosio, *De Mysteriis*: corregido a `cap. VII, nn. 39 y 41` (`loci = ["39", "41"]`) en `05-lane-bride.tex`, `10-references.tex`, `research/renderings.toml`, `research/source-bindings.toml`, `research/source-dispositions.toml` y `research/scope.md` (manteniendo `n. 39` solo en `14-concise-commentary.tex` y `15-concise-apparatus.tex`, donde únicamente se resume el n. 39).
  - San Ambrosio, *De institutione virginis*: corregido a `cap. V, n. 33` en `06-lane-judith.tex`, `10-references.tex`, `research/renderings.toml`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/scope.md` y `research/interpretations.md`.
  - San Gregorio Magno, *Homiliae in Evangelia* II, hom. 34, n. 9: armonizado `research/scope.md` para reflejar el testigo realmente vinculado en dominio público (Migne `PL 76`, París: Garnier, 1878, col. 1251), eliminando la referencia fantasma a Wikisource CC BY-SA 3.0.
- **`B6` — Atribución completa CC BY-SA 4.0 de san Jerónimo y URLs de licencia:**
  - Añadido `rev. 229802` (`https://la.wikisource.org/w/index.php?title=Commentaria_in_Isaiam_(Hieronymus)/17&oldid=229802`) para san Jerónimo (*In Isaiam* XVII) en `09-scope.tex`, `10-references.tex`, `15-concise-apparatus.tex`, `research/scope.md`, `research/renderings.toml`, `research/source-bindings.toml` y `research/source-dispositions.toml`.
  - Completadas todas las URLs de licencia CC BY-SA 4.0 y CC0 1.0 faltantes en `10-references.tex`, `15-concise-apparatus.tex` y `21-homily-note.tex`.

---

## 2. Remediación de hallazgos importantes (`I1`–`I4`) y mejoras menores (`P1`–`P6`)

- **`I1` — Voz católica interior, eliminación de clichés IA, intención no documentada y colisiones de *lectura*:** Eliminados `clave` (`04`, `06`, `14`), `espejo` (`05`, `14`), `ancla` (`08`) y `nervio` (`06`, `08`); suprimida la aseveración «Esta brevedad no es accidental» (`03-detailed-commentary.tex`); sustituidas las fórmulas de observador externo («teología católica», «mariología católica», «fe católica» en `04`, `07`, `08`) por voz interior de la Iglesia; y despejadas las colisiones de «lectura» (`exégesis`, `interpretación`, `visiones parciales`, `variante`/`versión`).
- **`I2` — Atribución a Juan de Maldonado y exactitud de metadatos:**
  - Reconocido expresamente Juan de Maldonado (*ut recte ait Maldonatus*, «como bien dice Maldonado») junto a Cornelio a Lápide en la comparación de la fuente, el río y el arroyo (`07-lane-redemption.tex`, `14-concise-commentary.tex`, `research/renderings.toml`, `research/scope.md`).
  - Actualizado `passage.bede.in-principium-genesis.latin-migne-pl-91.1-74` al estado `verified` en `research/source-bindings.toml` y `admitted` (con `passage_ids`) en `research/source-dispositions.toml`, recalculando los digestiones `binding_sha256`.
  - Precisado `context` de `rubricae-generales-missalis` en `research/source-bindings.toml` para no atribuirle `RGMR 436–437` (controlado en `rubrics.yaml`).
  - Unificado san Agustín, *De natura et gratia*, como `cap. 36, n. 42` en `research/scope.md`, `research/interpretations.md`, `research/renderings.toml` y `09-scope.tex`.
- **`I3` — Expansión de siglas y doble numeración salmódica:** Expandida `Compañía de Jesús (S.J.)` en su primera aparición en `main.tex` (`06-lane-judith.tex`) y en `synthesis.tex` (`14-concise-commentary.tex`); expandida `Beatae Mariae Virginis` / `beata Maria Virgine` en `15-concise-apparatus.tex` (sin `B. M. V.`); corregido `\latin{In Psalmum 86 (87)}` en `04-lane-wisdom.tex`; expandida `Creative Commons Atribución-CompartirIgual 4.0 (CC BY-SA 4.0)` en primera aparición independiente en `09-scope.tex`, `15-concise-apparatus.tex` y `21-homily-note.tex`.
- **`I4` — Ortografía y línea de ocasión:** Corregido `plenísimamente` con tilde dos veces en `06-lane-judith.tex`; armonizado `occasion-line` en `publication.toml` a `(con conmemoración de la feria de la II semana de Adviento)` con regeneración de `synthesis.tex` y `homily.tex`; expandido `+ Adviento II` en `11-concise-inventory.tex` conservando toda la p. 1 intacta.
- **`P1`–`P6` — Pulido textual y verificación física:**
  - `P1`: traducido literalmente `dominum maiestatis` como «al Señor de la majestad» en san Ambrosio (`06-lane-judith.tex`).
  - `P2`: alineado Cornelio a Lápide (*In Proverbia Salomonis*) como `cap. 8, vv. 22--24` en todo el expediente (verificado directamente en `complete-reading-text-b42f23c4/text.txt`: notas *Mystice* marianas en vv. 22, 23 y v. 24 línea 1354 —*thalamus et thronus veri Salomonis nostri*—, además de *Preliminares* línea 21).
  - `P3`: puestos en cursiva `\latin{Gaudens gaudebo}` y `\latin{monilibus suis}` en la rúbrica del Introito (`02-appointed-text.tex`).
  - `P4`: variadas las aperturas de los cuatro cierres `Alcances y límites` (`04`–`07`) y sustituido «El contraste es luminoso:» en `03-detailed-commentary.tex`.
  - `P6`: unificados «el papa Pío IX» y «Dom Prosper Guéranger» en toda la prosa.
  - `P5`: compilados los tres PDFs (3 pasadas de `pdflatex`), verificadas las anclas `zref` de `synthesis.aux` con `check-proper-components --phase artifacts --aux` y refrescados los digests de `web-edition.toml`.

---

## 3. Verificación posterior a la remediación

- **PDFs compilados (`.scratch/lanes/a1/`):**
  - `main.pdf`: **38 páginas** (rango 20–50 pp.; 0 errores LaTeX).
  - `synthesis.pdf`: **11 páginas** (rango 10–12 pp.; `inventory` + `overview` + 4 sentidos en p. 1; cronología en p. 2; temas en pp. 3–4; comentario desde p. 5).
  - `homily.pdf`: **5 páginas** (rango 4–6 pp.; 1 651 palabras habladas exactas + nota de fuentes).
- **Ediciones web Pandoc (`.scratch/lanes/a1/web-rem/` y `web-edition.toml`):**
  - `main`: 20 469 palabras renderizadas, SHA-256 `e38b4b8503d63b6e872ee9081b15d107b533eeed76ab3f4dad780356059c45f4` (0 macros TeX crudas, 0 cabeceras vacías, 0 enlaces rotos).
  - `synthesis`: 5 861 palabras renderizadas, SHA-256 `3b9a54ec913384d99be6d527d270b71fdd1ce594cba75e325df942e42a1cba40` (0 macros TeX crudas, 0 cabeceras vacías, 0 enlaces rotos).
  - `homily`: 2 360 palabras renderizadas, SHA-256 `fce9ab1b815934193f0ff6c15283b339f28bde8a97217f2587182d5c0b0124de` (0 macros TeX crudas, 0 cabeceras vacías, 0 enlaces rotos).
- **Compuertas mecánicas ejecutadas con salida `0`:** `proper-chronology record --check`, `proper-chronology annotations --check`, `document-types refresh`, `check-proper-components --phase content`, `check-proper-components --phase artifacts --build-root ... --aux ...`, `check-generation-metadata`, `document-schema check`, `check-web-edition`, y `check-content-preflight` (sobre `--edition leaf` y por edición individual `research`, `synthesis`, `homily`).
