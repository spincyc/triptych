# Revisión a ciegas: Vértigo ontológico

- **Publicación revisada:** `gemini/articles/es-us/faith/ontological-vertigo` (*La criatura ante Dios*, Parte I)
- **Fecha de revisión:** `2026-12-21`
- **Modalidad:** Lectura en frío independiente de solo lectura (cuerpo, notas finales, tablas sinópticas, apéndice de alcance, *Referencias*, metadatos de publicación y registros de investigación; cotejo de paridad sustantiva con `gemini/articles/faith/ontological-vertigo` sin consulta alguna a otros proveedores).
- **Veredicto inicial:** `APROBADO CON CORRECCIONES MENORES` (`PASS WITH MINOR FIXES`)
- **Estado tras subsanación (`2026-12-21`):** `SUBSANADO Y VERIFICADO`

## Resumen general

El estudio alcanza plena paridad sustantiva, filosófica y doctrinal con su contraparte inglesa en un español católico (`es-US`) sobrio, cálido y digno, redactado desde dentro de la fe de la Iglesia. Respeta de manera estricta el orden epistémico fijado: las secciones 1 a 4 discurren en el plano puramente filosófico, la sección 5 marca el paso expreso a la Sagrada Escritura, los Padres y los concilios ecuménicos, la distinción real entre esencia y *esse* queda calificada con exactitud como tesis clásica de la escuela tomista debatida por Enrique de Gante, el beato Juan Duns Escoto y Francisco Suárez, y las secciones 8 y 9 sostienen tanto el alcance positivo como el techo exacto de la razón natural (*ST* I, q. 32, a. 1; Vaticano I, *Dei Filius*, cap. 2, canon 1 *De revelatione* y cap. 4) sin pretender demostrar la Santísima Trinidad ni recurrir a argumentos *Kalam* o cosmológicos sobre un comienzo temporal (*ST* I, q. 46, a. 2). Los títulos fijados del ciclo *La criatura ante Dios* coinciden literalmente en todos los archivos.

La inspección léxica, estilística y técnica confirma cero jerga artificial prohibida, cero voz de observador externo, cero apologética defensiva y cero formas de *vosotros* fuera de las citas literales de Torres Amat. Las 20 entradas `\item` de `sections/99-referencias.tex` comienzan en columna 0, las 13 citas en bloque `spanishwitness` corresponden 13/13 a `research/renderings.toml`, no existe reproducción literal del *Catecismo de la Iglesia Católica* (nn. 300–301), todos los caracteres no ASCII son seguros para `pdflatex` (codificación T1) y Pandoc, y `tools/check-content-preflight` supera todas las comprobaciones aplicables con código de salida `0`.

## Verificación directa de fuentes primarias

Se cotejaron directamente contra los archivos locales registrados bajo `src/sources/` todas las familias de testigos primarios citados: Biblia de Félix Torres Amat (11/11 loci exactos y control en Vulgata Clementina), san Ireneo de Lyon (*Contra las herejías* II, 34, 3–4 y IV, 39, 2 en Sabbatismus CC BY-SA 4.0), santo Tomás de Aquino (*De ente et essentia* caps. 4–5 y *ST* II-II qq. 129 y 161 en latín), san Agustín (*De Genesi ad litteram* IV, 12, 22–23 en PL 34 y *De civitate Dei* XI–XII en Hoffmann CSEL 40/1 TEI CC BY-SA 4.0), IV Concilio de Letrán (*Firmiter credimus*, DS 800) y Concilio Vaticano I (*Dei Filius* caps. 1, 2, 4 y cánones).

## Hallazgos y disposición (`2026-12-21`)

### Bloqueantes
Ninguno.

### Mayores
- **M-1 (`sections/05-el-que-es-escritura-padres-concilios.tex:8`, nota final 2):** Retiradas las comillas angulares alrededor de la expresión de *ST* I, q. 13, a. 11, c. (lugar catalogado sin cita literal en esta edición), dejándola en prosa doctrinal (`donde explica la expresión del Damasceno hablando de un piélago de sustancia infinito e indeterminado`). **Subsanado.**

### Menores
- **m-1 (`sections/08:22`):** Retiradas las comillas angulares en línea de *Dei Filius*, cap. 1, y añadida la mención `; traducción propia del latín` en la nota final correspondiente. **Subsanado.**
- **m-2 (`sections/04:12`):** `sobre pie propio` → `por sí mismos`. **Subsanado.**
- **m-3 (`sections/02:16`):** `Un vaso hermoso` → `Una vasija hermosa`. **Subsanado.**
- **m-4 (`sections/03:4` y `04:18`):** `incrustada en su naturaleza` → `inherente a su naturaleza`; `en cuadros intermitentes a cada latido del reloj` → `en destellos intermitentes a cada golpe del reloj`. **Subsanado.**
- **m-5 (`sections/06:16`):** `si me apetece` → `si quiero`. **Subsanado.**
- **m-6 (`sections/09:49`):** Añadida nota discreta al bloque de Rom 11, 33–36 indicando conservación fiel de la ortografía y redacción literal de Torres Amat (`las designios`). **Subsanado.**
- **m-7 (`sections/90:6`, `:22` y `research/source-audit.md:30`):** Aclarada la frase de pertenencia de los ensayos complementarios al ciclo completo, añadida en el Apéndice B la atribución local CC BY-SA 4.0 de la edición digital TEI de Leipzig / OpenGreekAndLatin (reservando el cotejo de Díaz de Beyral a `source-audit.md`) y consignadas en `source-audit.md` la incrustación de Gn 1 en *DCD* XI, 24 y la errata `dissponens` → `disponens` de *Dei Filius*, cap. 1. **Subsanado.**
