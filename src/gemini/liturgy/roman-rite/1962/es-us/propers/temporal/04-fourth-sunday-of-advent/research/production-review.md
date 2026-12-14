# Revisión de producción — Cuarto Domingo de Adviento (1962, es-US)

- **Hoja:** `liturgy/roman-rite/1962/es-us/propers/temporal/04-fourth-sunday-of-advent`
- **Proveedor:** `gemini` (`gemini-4-neon`)
- **Fecha de producción y verificación:** 2026-12-14
- **Ocurrencia fechada verificada:** Domingo 20 de diciembre de 2026 (*Dominica quarta Adventus*, I clase, *Statio ad SS. XII Apostolos*, morado; sin fiesta santoral universal concurrente bajo `RG 30`).

## Iteraciones de extensión, diseño y verificación

1. **Verificación de fuentes primarias y rango canónico:**
   - Todos los Padres, Doctores y comentaristas medievales se verificaron en sus textos originales latinos o griegos en `src/sources/` (64 vínculos en `research/source-bindings.toml`, 67 disposiciones en `research/source-dispositions.toml`, 32 traducciones y textos bíblicos de estudio registrados en `research/renderings.toml`). Ninguna transcripción web inglesa fue vinculada ni citada como sustituto.
   - Durante la auditoría contra `author-standing-v1.toml` se verificó que Próspero de Aquitania tiene rango `ecclesiastical-writer` (no `saint`), ajustándose todas las menciones a «Próspero de Aquitania».
   - En la colación directa del encabezamiento de la *Homilía XX* de san Gregorio Magno (PL 76, col. 1159 C) y del cap. L de Juan Beleth (PL 202, cols. 56-57) se precisó la predicación original gregoriana el Sábado de las Témporas en Letrán y el horario tardío de las ordenaciones sabatinas en Beleth.
2. **Extensión de los tres PDFs y compaginación (`interpretive-pagination-v1`):**
   - Primera compilación: `main` = 40 pp. (2 pp. sobre el rango 24–38 pp. por tres páginas huérfanas breves en `03-detailed-commentary.tex`, `04-lane-straightening-the-way.tex` y `09-scope.tex`), `synthesis` = 12 pp. (cumpliendo `interpretive-pagination-v1`: p. 1 inventario y cuatro sentidos, p. 2 cronología, pp. 3–4 temas, pp. 5–10 comentario cruzado, pp. 11–12 aparato), `homily` = 5 pp.
   - Ajuste de `main`: se comprimieron los párrafos finales de `03-detailed-commentary.tex`, `04-lane-straightening-the-way.tex` y `09-scope.tex` sin omitir ninguna cita ni fuente, y se ajustó la referencia al apéndice cronológico «precedente». Segunda compilación: **`main` = 37 pp.** (dentro de 24–38 pp.), cero advertencias de LaTeX, tipografía o desbordamiento (`>2pt`).
   - Ajuste de la homilía: primera redacción = 1 739 palabras (sobre 1 650) y una mención impropia al rito de 1962 («en nuestras manos»); se ajustó a **1 613 palabras habladas** (dentro de 1 350–1 650) y recepción propia de 1962, con tono pastoral cálido en *ustedes*.
3. **Auditoría lingüística y de edición web:**
   - Cero formas de *vosotros* fuera de los bloques literales de Torres Amat (verificado por `spanish-verb-forms` y revisión propia).
   - Cero vocabulario prohibido de jerga sintética, cero apologética secular, cero oraciones vocales compuestas en español, y plena preservación de licencias CC BY-SA 3.0 (Wikisource latín), CC BY-SA 4.0 (Sophia Scriptura) y CC0 1.0.
   - Conversión web verificada con `tools/web-edition` (Markdown 3.10.3) para las tres salidas (`main`: 20 628 palabras; `synthesis`: 6 503 palabras; `homily`: 2 425 palabras; cero enlaces rotos, cero macros TeX crudas, cero encabezados de tabla vacíos).
