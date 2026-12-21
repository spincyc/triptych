# Revisión en frío: Al término de todo porqué

- **Fecha:** `2026-12-21`
- **Publicación:** `articles/es-us/faith/at-the-end-of-every-why` (`gemini`, *La criatura ante Dios*, Parte III)
- **Alcance:** Auditoría independiente en frío (solo lectura) sobre naturalidad del español católico (`es-US`), ausencia de jerga sintética o voz de observador externo, paridad doctrinal y sustantiva con la edición inglesa, coherencia de la serie *La criatura ante Dios*, verificación directa de fuentes primarias (Torres Amat, testigos latinos, castellanos y franceses), cumplimiento de licencias abiertas (CC BY-SA 4.0, CC BY 4.0, CC0 1.0) y seguridad técnica para `pdflatex` y Pandoc.
- **Dictamen inicial:** `PASS WITH MINOR FIXES` (`0` bloqueantes, `0` mayores, `5` ajustes menores).
- **Estado tras subsanación (`2026-12-21`):** `SUBSANADO Y VERIFICADO`

## Resumen de la verificación automatizada y de fuentes

1. **Verificación previa (`tools/check-content-preflight`):** Todas las comprobaciones aplicables salieron con código `0` (`bindings-valid`: 41 vínculos; `quotation-sources`: 15 citas en bloque respaldadas por `research/renderings.toml` sin mediación inglesa; `spanish-verb-forms`: cero *vosotros* en prosa propia y 7 traducciones propias; `references-used`: 17 entradas usadas; `restricted-not-reproduced`: 3 fuentes protegidas, cero reproducción literal).
2. **Escritura (Biblia de Félix Torres Amat, 1883-1884):** Cotejadas las 42 citas bíblicas literales frente a los diecinueve archivos `verse-text-*`, `src/sources/bibles/torres-amat/projection.tsv` y la concordancia de Salmos: **42/42 exactas**.
3. **Testigos patrísticos, escolásticos, magisteriales y espirituales:** Cotejados directamente en disco santo Tomás (*De veritate* q. 8, a. 3; *ST* II-II qq. 17, 23 y 27; *Super Colossenses* cap. 1, lect. 6), Concilio Vaticano I (*Dei Filius* caps. 1-2), papa Benedicto XII (*Benedictus Deus* § 3), san Ireneo (Sabbatismus IV, 13, 2; 13, 4; 14, 1), santa Teresa de Jesús (*Libro de la vida* caps. VIII y XI, ed. 1915), san Francisco de Sales (*Introduction à la vie dévote* III, 3 y IV, 13-14, ed. 1832) y san Agustín (*De civitate Dei* XXII, 30 en CSEL 40/2 y Díaz de Beyral 1893). Todas las atribuciones CC BY-SA 4.0 y CC BY 4.0 quedan preservadas.
4. **Paridad, doctrina, estilo y seguridad técnica:** Paridad sustantiva completa con la edición inglesa; títulos fijados del ciclo *La criatura ante Dios* exactos; cero jerga sintética prohibida ni narración de repositorio; todos los `\item` de `sections/99-referencias.tex` en columna 0; entornos `threestable`, `spanishwitness` y `format.tex` seguros para `pdflatex` y Pandoc.

## Hallazgos menores y disposición (`2026-12-21`)

- **Bloqueantes:** Ninguno.
- **Mayores:** Ninguno.
- **m-1 (`sections/05-eucaristia-sufrimiento-y-projimo.tex:29`):** Corregido `Hae verba` → `Haec verba` y comillas rectas ASCII `"..."` → `“...”` dentro de la nota latina de *Super Colossenses*. **Subsanado.**
- **m-2 (`research/source-audit.md:18`, `research/renderings.toml:106`, `sections/02:47`):** Documentada con franqueza la normalización extensa del OCR sin colación de facsímil del *Bullarium Romanum* IV conforme a DH 1000 en los tres lugares. **Subsanado.**
- **m-3 (`sections/02-vision-mas-alla-de-la-naturaleza.tex:14`):** `por encima de su techo nativo` → `por encima de su límite natural`. **Subsanado.**
- **m-4 (`sections/04-esperanza-oracion-y-sequedad.tex:4`):** `el largo entretiempo de la vida mortal` → `el largo tiempo intermedio de la vida mortal`. **Subsanado.**
- **m-5 (`sections/06-grados-del-amor-y-sabado-eterno.tex:36`):** `todo \emph{por qué} humano` → `todo \emph{porqué} humano`. **Subsanado.**
