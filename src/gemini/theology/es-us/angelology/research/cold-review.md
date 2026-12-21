# Revisión independiente en frío y registro de remediaciones (`theology/es-us/angelology`)

- **Fecha de revisión y remediación:** 2026-12-14
- **Objeto revisado:** *La ciudad de los espíritus invisibles* (`src/gemini/theology/es-us/angelology/`, 71 páginas, 13 secciones y 11 apéndices).
- **Veredicto inicial de la revisión en frío:** `BLOCKING REMEDIATIONS REQUIRED` (7 hallazgos bloqueantes `B1`–`B7` y 7 puntos de pulido editorial).
- **Estado actual:** Todos los hallazgos bloqueantes (`B1`–`B7`) y los 7 puntos de pulido han sido remediados íntegramente y re-verificados sobre PDF, edición web y puertas de preflight.

---

## 1. Hallazgos bloqueantes (`B1`–`B7`) y su disposición

### B1 — Errores sistemáticos en el *sed contra* (57/118 artículos) e inversión de Zac 2, 3-4 en la Sección 9
- **Hallazgo:** En 57 de los 118 artículos de `research/question-inventory.md` y `appendices/03-article-census.tex`, la columna *Sed Contra Authority* reproducía objeciones invertidas o argumentos del *corpus* en lugar de la autoridad real del *sed contra* de santo Tomás (entre otros, I q. 51 a. 1; q. 52 a. 1; q. 54 a. 5; q. 55 a. 2; q. 57 a. 5; q. 58 a. 2; q. 63 a. 5; q. 107 a. 2; q. 108 a. 7; q. 112 a. 3; q. 114 a. 5). Además, `sections/09-st-hierarchy-qq106-109.tex` atribuía a Zacarías 2, 3-4 (donde un ángel superior manda a uno inferior) el habla del ángel inferior al superior (I q. 107 a. 2).
- **Remediación aplicada:**
  - Se extrajeron íntegramente los 72 *sed contra* latinos de *ST* I, qq. 50–64 desde `sth1050-historical-latin-3e44340c` y se verificaron los 46 *sed contra* de *ST* I, qq. 106–114 contra los testigos de referencia del Corpus Thomisticum / *ST*.
  - Se regeneraron en sincronía exacta 1 a 1 `research/question-inventory.md` y `appendices/03-article-census.tex` con las 118 autoridades exactas del *sed contra* (corrigiendo todas las objeciones invertidas y las sustituciones del *corpus*, con citas bíblicas en formato español y doble numeración salmódica).
  - En `sections/09-st-hierarchy-qq106-109.tex` (`sec:q107` y `sec:q108`) se reemplazó `Zacarías 2, 3-4` por `el Salmo 23 (24), 8 según la interpretación de La jerarquía celeste (VII)` y se alinearon las autoridades del recuadro de q. 107 y q. 108 (`Jue 5, 20`, `Is 6, 2-3`, `Lc 16, 24`). En `sections/04-celestial-hierarchy.tex` se retiró la referencia cruzada errónea `y q. 107, a. 2` junto a Zacarías 2, 3-4.

### B2 — Defectos de fidelidad textual y omisiones silenciosas en 5 bloques `spanishwitness`
- **Hallazgo:** Cinco citas en bloque presentaban desviaciones o elisiones sin marcar frente a sus fuentes:
  1. `dm-q16-a11-ad9` (`sections/10-st-ministry-qq110-114.tex`): omitía silenciosamente el sujeto `Daemon` («el demonio») y cláusulas subordinadas.
  2. `swete-dt-32-43` (`sections/02-pre-christian-continuities.tex`): añadía «todos» antes de «los hijos de Dios» (ausente en el griego de Swete) y parafraseaba `ἐνισχυσάτωσαν αὐτῷ` con «su alabanza».
  3. `bonav-brev-2-6` (`sections/12-schools-and-byzantine.tex`): traducía `propter rationem insitam` como «de su mente ínsita» y no documentaba la variante gráfica `vultuositas` frente a `virtuositas` de Quaracchi.
  4. `st-1-q61-a3-co` (`sections/07-st-will-grace-qq59-62.tex`) y `st-3-q30-a2-co` (`sections/11-christ-mary-angels.tex`): omitían silenciosamente `ut dicitur Deut. XXXII`, `spiritu superbiae` y la tercera razón del artículo sin `[\ldots{}]`.
  5. `ta-ef-1-20-22` (`sections/09-st-hierarchy-qq106-109.tex`): convertía en minúscula la `S` inicial de «Sobre todo principado» del versículo 21 en Torres Amat.
- **Remediación aplicada:**
  1. Restaurado íntegramente `el demonio` y las cláusulas latinas completas en `dm-q16-a11-ad9` sin omisiones silenciosas.
  2. Corregido `swete-dt-32-43` exactamente sobre el griego verificado de Swete: «y adórenlo los hijos de Dios […] y muéstrense fuertes para él todos los ángeles de Dios».
  3. Corregido `bonav-brev-2-6` a «por su razón ínsita» y añadido un paréntesis textual transparente señalando la lectura crítica de Quaracchi (`virtuositas in operando`) frente a la variante gráfica `vultuositas` de la transcripción latina histórica.
  4. Restaurado «como se dice en Deuteronomio 32» en `st-1-q61-a3-co`, restaurado «con espíritu de soberbia» y añadido `[\ldots{}]` final tras la segunda razón en `st-3-q30-a2-co`.
  5. Restaurada la mayúscula literal `Sobre todo principado` en `ta-ef-1-20-22`.

### B3 — Fuga de vocabulario de repositorio, flujo técnico y macros LaTeX en páginas de lectura
- **Hallazgo:** Presencia de referencias internas de repositorio (`research/question-inventory.md`, `\texttt{spanishwitness}`, `repositorio local`, `ediciones de catálogo`, `ejemplares remotos`, `verificados en disco`, `eBible \texttt{latvuc}`, `TEI`, `digitalización normalizada`, y etiquetas repetitivas `expuesto en prosa doctrinal`) en `appendices/03-article-census.tex`, `appendices/09-terminology-and-witnesses.tex`, `appendices/90-scope.tex` y `appendices/99-references.tex`.
- **Remediación aplicada:** Depurados íntegramente los cuatro apéndices para que se lean como un tratado católico de referencia publicado: eliminadas todas las rutas internas, nombres de macros, marcas de flujo de archivo, la mención prohibida `eBible latvuc`, la sigla `TEI` y los rótulos de cumplimiento repetitivos; sustituido «testigos textuales» por «fuentes principales / ediciones».

### B4 — Créditos y URLs obligatorios de licencias CC BY-SA 3.0 / CC BY-SA 4.0 / CC BY 4.0 en `appendices/99-references.tex`
- **Hallazgo:** Faltaban créditos de colaboradores y enlaces exigidos por los términos de licencia en cinco entradas de `Referencias`.
- **Remediación aplicada:** Añadidos todos los créditos y enlaces exactos verificados en `artifact.toml`:
  - San Clemente Romano (CC BY-SA 4.0): Open Greek and Latin / First1KGreek (`https://github.com/OpenGreekAndLatin/First1KGreek`) y URL de licencia.
  - San Hilario CSEL 22 (CC BY-SA 4.0): Sophia Scriptura (`https://sophiascriptura.com/fathers/hilary-tractatus-psalmos/`) y URL de licencia.
  - San Jerónimo PL 26 (CC BY-SA 4.0): Sophia Scriptura (`https://sophiascriptura.com/fathers/jerome-commentarii-matthaeum/`) y URL de licencia.
  - San Agustín CSEL 40 (CC BY-SA 4.0): Open Greek and Latin (`https://github.com/OpenGreekAndLatin/csel-dev`), colaboradores Jouve, Gregory Crane, Greta Franzini, Simona Stoyanova, Bruce Robertson y Uvius Fonticola, y URL de licencia.
  - San Gregorio Magno Wikisource latina (CC BY-SA 3.0): colaborador Mizardellorsa, `https://la.wikisource.org/wiki/Homiliarum_in_Evangelia` y `https://creativecommons.org/licenses/by-sa/3.0/`.
  - Santo Tomás *Super Colossenses* (CC BY 4.0): Institute for Colossians Studies, Phil Thompson, `https://colossiansinstitute.com/2026/09/06/thomas-aquinas/` y `https://creativecommons.org/licenses/by/4.0/`.

### B5 — Calificación excesiva (`verified`) en 11 artefactos OCR/web sin cotejo y desajustes de registro
- **Hallazgo:** Once artefactos de OCR sin cotejo de facsímiles o transcripciones web llevaban el estado `verified` en `research/source-bindings.toml`; `research/source-audit.md` indicaba 11 bloques de Torres Amat en lugar de 16; `web-edition.toml` contenía una cadena `inspected_by` desalineada con `generation-metadata.tex`.
- **Remediación aplicada:**
  - Rebajados exactamente los 11 artefactos OCR/web (`book-ocr-2b7b11dc`, `ia-complete-ocr-c3f4056d`, `complete-greek-json-165ed5d1`, `full-text-layer-2898b217`, `book-20-text-a30cf0a2`, `ia-djvu-text-581056f8`, `ia-djvu-text-13c0bbad`, `ii-6-historical-latin-c9094bac`, `ia-complete-ocr-da25d3f5`, `ocr-88dad1019102`, `ia-djvu-ocr-715f57fd`) a `states = ["cataloged", "acquired", "inspected"]` retirando `verified_on` y conservando sus huellas revisadas (`source_fingerprint`).
  - Corregido el conteo de Torres Amat en `research/source-audit.md` de `11` a `16`.
  - Conciliado `inspected_by` en `web-edition.toml` a `"Gemini, Antigravity Wave 2 Phase 1B verification"`.

### B6 — Errores de ordenación patrística en `appendices/01-orders-and-orderings.tex` y `research/order-inventory.md`
- **Hallazgo:** La fila de san Gregorio Magno (*Moralia* XXXII, 23, 48) repetía la secuencia de *Hom.* 34, 7 en lugar de su secuencia real en PL 76, y la fila de *Constituciones Apostólicas* VIII, 12, 27 omitía las dominaciones (`κυριοτήτων`) y traducía mal `στρατιῶν αἰωνίων` como «eones».
- **Remediación aplicada:** Verificado el texto latino de PL 76 (cols. 665–666: *angeli, archangeli, throni, dominationes, virtutes, principatus, potestates, cherubim, et seraphim*) y corregida la fila `San Gregorio Magno (B)` junto con `research/order-inventory.md` en orden descendente exacto (serafines, querubines, potestades, principados, virtudes, dominaciones, tronos, arcángeles, ángeles) y mención explícita del orden ascendente latino. Corregidas *Constituciones Apostólicas* VIII, 12, 27 incluyendo dominaciones y traduciendo `στρατιῶν αἰωνίων` como «ejércitos eternos».

### B7 — Primera aparición de `PL`, errata `consumen` → `consuman` y `articulaciones` → `artículos`
- **Hallazgo:** `PL` se desarrollaba en san Jerónimo después de haber aparecido sin desarrollar en san Ambrosio; en `sections/04-celestial-hierarchy.tex` aparecía `consumen` por `consuman`; en las Secciones 6 y 10 se empleaba el falso cognado `articulaciones` por `artículos`.
- **Remediación aplicada:** Desarrollada `(\emph{Patrologia Latina}, en adelante PL, vol.~14)` en san Ambrosio y abreviada en san Jerónimo (`PL~25`); corregido `consumen` a `consuman` en la Sección 4; sustituidas las dos ocurrencias de `articulaciones` por `Los veintitrés artículos` y `Los veinticinco artículos` en las Secciones 6 y 10.

---

## 2. Puntos de pulido editorial aplicados (1–7)

1. **Formulación positiva de calificaciones doctrinales:** Eliminadas las fórmulas negativas (`no definida de fe`, `no dogma definido`, `no definida`, `la Iglesia no ha cerrado`) en `sections/09-st-hierarchy-qq106-109.tex`, `sections/12-schools-and-byzantine.tex`, `appendices/01-orders-and-orderings.tex` y `appendices/03-article-census.tex` / `research/question-inventory.md`.
2. **Etiqueta local en `format.tex`:** Cambiado `\textbf{Summa:}` a `\textbf{Suma:}` en `\angeldossier` y `\angeldossiersettled`.
3. **Verbo de dirección en la Sección 4:** Cambiado `asciende` por `desciende` al pasar de la primera a la segunda jerarquía en `\subsection{VIII}`.
4. **Citas y grados en la cuestión 62 (`sections/07-st-will-grace-qq59-62.tex`):** Añadido `DS~801` junto a `DS~800` y `1000`, y calificado el artículo 2 con precisión como `cierto en teología` (distinto de `de fe`).
5. **Depuración de autodescripción narrativa:** Eliminadas las frases de autoobservación o cierre repetitivo en `sections/01`, `02`, `05`, `11` y `13`.
6. **Uniformidad de elipsis:** Sustituido el carácter literal `[…]` por `[\ldots{}]` en `sections/01-scripture-and-faith.tex`.
7. **Encuadre analítico en `Supplices te rogamus` (`sections/13-liturgy-devotion-saints.tex`):** Incorporado el íncipit latino `\latin{Supplices te rogamus, omnipotens Deus: iube haec perferri per manus sancti Angeli tui in sublime altare tuum}` y una aclaración explícita de que la cita del Canon de 1570 tiene carácter analítico sin sustituir los libros litúrgicos oficiales, diferenciándola claramente de los recuadros de oraciones recibidas en latín.
