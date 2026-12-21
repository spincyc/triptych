# Revisión independiente en frío: En defensa de lo particular

- **Hoja auditada:** `gemini/articles/es-us/faith/in-defense-of-the-particular`
- **Fecha de revisión:** 2026-12-21
- **Modalidad:** Lectura ciega independiente (solo lectura), cotejo doctrinal y de paridad frente a la edición inglesa (`gemini/articles/faith/in-defense-of-the-particular`), verificación directa de fuentes primarias en disco y comprobación mecánica de preflight (`tools/check-content-preflight`).
- **Dictamen inicial:** `NEEDS REMEDIATION` (1 bloqueante de compilación, 3 hallazgos mayores y 5 ajustes menores).
- **Estado tras subsanación (`2026-12-21`):** `SUBSANADO Y VERIFICADO`

## Valoración general

El ensayo alcanza una prosa católica nativa de muy alto nivel en español de los Estados Unidos (`es-US`): serena, reverente, libre de jerga sintética prohibida y de tono de observador externo, y con paridad doctrinal y argumentativa plena respecto de la versión inglesa. Conserva los títulos fijados del ciclo *La criatura ante Dios*, expone los documentos conciliares y magisteriales recientes exclusivamente en paráfrasis doctrinal independiente y mantiene íntegras todas las atribuciones de licencia requeridas (CC BY-SA 4.0 y CC0 1.0).

## Hallazgos y disposición (`2026-12-21`)

### Bloqueante
1. **Carácter Unicode `ṓ` (`U+1E53`) no admitido por `pdflatex` (`sections/06:65`):** **Subsanado** sustituyendo la transliteración griega de la nota 9 por transliteración sin macrones segura para `pdflatex` T1 y Pandoc, con `[\dots]` normalizado.

### Mayores
1. ***Vosotros* (`dejasteis`) en traducción propia en línea de Crisóstomo Hom. 50, 3 y ausencia del lugar `50.3` (`sections/06:62`, `source-bindings.toml`, `80`, `99`, `source-audit.md`):** **Subsanado** traduciendo directamente del griego de Field con *ustedes* («En cuanto no lo hicieron con uno de estos más pequeños, tampoco conmigo lo hicieron»), añadiendo `"50.3"` en `source-bindings.toml` y consignando `Homilía 50, 3-4` en sinopsis, referencias y auditoría.
2. **Cláusula final truncada sin verbo en `agustin-ep-137-4-8` (`sections/07:11`):** **Subsanado** completando literalmente la oración desde Sabbatismus (`epistolas.txt`) hasta su predicado principal (`fecundó el útero virginal no con un parto advenedizo, sino indígena: ella se adaptó un alma racional...`).
3. **Custodia del OCR DjVu sin colación de imagen de página en *PL* 54 (`ia-djvu-text-581056f8`):** **Subsanado** retirando las notas latinas tomadas del OCR DjVu en los *Sermones* 21, 54 y 74 (que quedan respaldados por el texto español limpio de Sabbatismus CC BY-SA 4.0), exponiendo la *Carta 28* (*Tomo a Flaviano*, 3-4) en prosa doctrinal fiel sin cita literal desde OCR no colacionado y sustituyendo el vínculo del artefacto DjVu por la referencia bibliográfica `edition.jacques-paul-migne.patrologia-latina-volume-54.1881-paris-garnier` (`states = ["cataloged"]`).

### Menores
1. `prorumpe` → `prorrumpe` (`sections/03:46`). **Subsanado.**
2. `se corresponde una triple confesión` → `responde una triple confesión` (`sections/07:34`). **Subsanado.**
3. `agua corriente` → `agua común` (`01:12`, `06:28`); `defecto del poder` → `mengua del poder` (`04:38`); repeticiones pulidas en `07:14`; `millones de veces el tamaño` → `miles de millones de veces el volumen` (`07:16`). **Subsanado.**
4. Añadida nota de normalización ortográfica latina (`u`/`v`, ligaduras, `atque` por `adque`) en `sections/90` y `\latin{sed contra}` en `sections/04:46`. **Subsanado.**
5. Precisado `pasaje principal distinto` para Crisóstomo Hom. 50, 4 en `research/scope.md` y `research/source-audit.md`. **Subsanado.**
