# Revisión a ciegas: El retorno debido

- **Publicación revisada:** `gemini/articles/es-us/faith/the-due-return` (*La criatura ante Dios*, Parte II)
- **Fecha de revisión:** `2026-12-21`
- **Modalidad:** Lectura en frío independiente de solo lectura (cuerpo, notas, tablas, apéndice de alcance, *Referencias*, metadatos y registros de investigación; paridad sustantiva cotejada con `gemini/articles/faith/the-due-return` sin consulta alguna a otros proveedores).
- **Veredicto inicial:** `APROBADO CON CORRECCIONES MENORES` (`PASS WITH MINOR FIXES`)
- **Estado tras subsanación (`2026-12-21`):** `SUBSANADO Y VERIFICADO`

## Resumen general

El ensayo alcanza plena paridad sustantiva y doctrinal con su contraparte inglesa en un español católico (`es-US`) cálido, sobrio y clásico, redactado desde dentro de la fe de la Iglesia. No contiene jerga artificial prohibida, voz de observador externo, apologética defensiva ni formas de *vosotros* fuera de las citas literales de Torres Amat. La distinción entre razón natural y revelación, la doctrina sobre la religión anexa a la justicia, el sacrificio de Cristo y la gracia, y los límites canónicos de la disciplina dominical latina universal (CIC 1983 cc. 1, 11, 87 § 1, 1245, 1246-1248 y Libro VI reformado por *Pascite gregem Dei*, 2021, excluyendo expresamente las Iglesias orientales *sui iuris* regidas por el CCEO de 1990) son precisos y fieles. Los títulos fijados de la serie *La criatura ante Dios* (*Vértigo ontológico*, *El retorno debido*, *Al término de todo porqué*, *Contra los instrumentalistas* y *En defensa de lo particular*) son exactos.

La verificación técnica confirma cero caracteres griegos politónicos crudos ni ligaduras incompatibles con T1/`pdflatex` tras la limpieza en `sections/01`, `06` y `07`, 21 entradas `\item` en columna 0 en `sections/99-referencias.tex`, correspondencia exacta 39/39 entre bloques `spanishwitness` y `research/renderings.toml`, cero citas mediadas por el inglés, cero reproducción literal de obras con derechos reservados y paso limpio de `tools/check-content-preflight`.

## Hallazgos por gravedad y disposición

### Bloqueantes
Ninguno.

### Mayores
1. **Calcos en dos subtítulos de la sección 7 (`sections/07-caida-reconciliacion-y-mesura.tex:5` y `:23`):**
   - `Gracia, esperanza y mérito sin autocompra` y `Penitencia y satisfacción: la absolución nunca es autopago` calcaban *self-purchase* y *self-payment* (además, en `es-US`, *autopago* evoca las cajas automáticas de comercio).
   - **Subsanado:** sustituidos por `Gracia, esperanza y un mérito que no se compra` y `Penitencia y satisfacción: la absolución jamás se compra`.

### Menores
1. **Doble numeración versicular del Salmo 115 (heb. 116) e inconsistencia interna en nota (`sections/01`, `02`, `04`, `08`):** **Subsanado** explicando el desplazamiento versicular en cada rótulo y cita (`Salmo 115, 3 [heb. 116, 12]`, `115, 4 [heb. 116, 13]`, `115, 7-8 [heb. 116, 16-17]`) y unificando la nota en `02`.
2. **Comillas secundarias (`“...”`) como primer nivel dentro de bloques `spanishwitness` (`sections/02`, `06`):** **Subsanado** sustituyéndolas por comillas angulares `«...»`.
3. **Precisión léxica en santo Tomás (`sections/02`):** **Subsanado** cambiando `no disminuye el mérito de la virtud` por `no disminuye la alabanza de la virtud`, fiel a *non diminuit laudem virtutis* (*ST* II-II, q. 81, a. 6, ad 1).
4. **Dos calcos léxicos leves (`sections/01`, `07`):** **Subsanado** cambiando `ofrecer de vuelta a Dios` por `ofrecer en retorno a Dios` y `nuestro expediente` por `nuestro propio historial`.
5. **Presentación de san Francisco de Sales y nota sobre dos citas en línea del Crisóstomo (`sections/07`, `06`):** **Subsanado** retirando el inciso intrusivo en `07` (manteniendo las citas de san Francisco de Sales en línea porque `scripts/_spanish_screens.py` restringe `original_language` de `own-rendering` en `spanishwitness` a `la|grc|hbo|arc|syc`, con atribución explícita al francés original en la nota inmediata) y añadiendo `traducciones propias directas del griego` en la nota de `06`.
6. **Residuos de terminología de catálogo/producción y orden alfabético en apéndices (`sections/90`, `99`):** **Subsanado** sustituyendo `los registros catalogados` / `en este volumen` / `los registros latinos` por prosa de lector (`los textos latinos oficiales publicados en línea por la Santa Sede`, `en este estudio`, `el texto latino`) y reubicando `Concilio Vaticano II` inmediatamente después de `Concilio Vaticano I`.

## Verificación directa de fuentes primarias

Se cotejaron directamente contra los artefactos rastreados en `src/sources/` ocho familias de testigos primarios:
- **Biblia de Félix Torres Amat (1883-1884) y `projection.tsv`:** 34/34 citas literales coinciden exactamente carácter por carácter; numeración reiniciada de Sal 115, 3-4 y 7-8 confirmada.
- **Vulgata Clementina:** todas las cláusulas latinas verificadas exactamente.
- **San Ireneo de Lyon (*Contra las herejías* IV, Sabbatismus CC BY-SA 4.0):** 7/7 citas exactas con atribución completa preservada.
- **San Juan Crisóstomo (*Homiliae in Matthaeum* 50, 3-4 y 67, 2, griego de Field, CC0 1.0):** traducciones propias directas y transliteraciones verificadas contra el texto griego.
- **San Agustín (*De civitate Dei* X, 3, 5-6 y 19-20, Hoffmann *CSEL* 40/1, CC BY-SA 4.0):** traducciones propias directas y citas latinas exactas con atribución íntegra preservada.
- **Santo Tomás de Aquino (*ST* II-II, qq. 17, 58, 81 y 106; III, q. 85, *Corpus Thomisticum*):** traducciones propias fieles al latín (matiz `laudem` ya subsanado).
- **San Benito (*Regula Benedicti* 49 y 72) y Concilio Vaticano I (*Dei Filius*, cap. III):** texto latino y traducciones propias verificados.
- **San Francisco de Sales (*Introduction à la vie dévote*, Périsse Frères 1832):** traducciones propias directas y notas en francés verificadas.
