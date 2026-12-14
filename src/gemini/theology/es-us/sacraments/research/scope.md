# Alcance: Los siete sacramentos

## Entregable registrado (2026-12-13)

Dos publicaciones de referencia teológica católica en español católico de los Estados Unidos (`es-US`), vinculadas entre sí bajo la rama `gemini` y regidas por `guidance/editorial.md`, `guidance/the-shape.md`, `guidance/document-schemas.md`, `guidance/web-editions.md` y `guidance/theology/sacramental-reference.md`:

1. **Tratado canónico:** `src/gemini/theology/es-us/sacraments/` (clase `sacraments`, tipo documental `theology-reference-v1`, `main.tex` generado), propietario único de todos los fragmentos compartidos (`format.tex`, `summary-preamble.tex`, `fragments/full-matrix.tex`, `fragments/lexicon.tex`, `sections/14-churches-initiation.tex` y las siete fichas de una sola página bajo `summaries/*.tex`).
2. **Compendio en síntesis derivado mecánicamente:** `src/gemini/theology/es-us/sacraments-at-a-glance/` (clase `sacraments-summary`, `main.tex` redactado a mano con `\input{common/language-es-us}` y `\AIInheritedGenerationMetadata{theology/es-us/sacraments}`), que importa exclusivamente la matriz comparativa, el léxico metafísico, las siete fichas canónicas de una sola página y el cuadro de iniciación de las veinticuatro Iglesias *sui iuris* en orden de consulta, sin ninguna prosa teológica independiente.

## Pregunta rectora, lector y tesis articuladora

**Pregunta rectora:** ¿Qué enseña la fe católica —arraigada en la Sagrada Escritura, desplegada por los Padres de la Iglesia, ordenada sistemáticamente por santo Tomás de Aquino, definida por los concilios ecuménicos y regulada por el derecho canónico latino y oriental— acerca de la naturaleza, la constitución, la causalidad, la gracia, los fines y la celebración litúrgica de los siete sacramentos de la Nueva Ley?

**Lector destinatario:** Fieles laicos hispanos de los Estados Unidos, catequistas, seminaristas y estudiantes de teología que buscan una referencia clara, rigurosa en sus fuentes y fiel a la tradición viva de la Iglesia, capaz de integrar la precisión escolástica occidental y el patrimonio litúrgico de las veinticuatro Iglesias católicas *sui iuris*.

**Tesis articuladora:** Todo sacramento de la Nueva Ley brota del costado traspasado de Cristo como instrumento sensible y eficaz de su humanidad glorificada: conmemora su Pasión, confiere la gracia santificante propia y una configuración eclesial en el presente, y anuncia la gloria futura. A lo largo del organismo septenario —iniciación, curación y servicio de la comunión—, el Bautismo abre la puerta y la Eucaristía se alza como centro sustancial y cumbre.

## Corpus, estructura obligatoria y reglas de completitud

- **Cuerpo continuo en orden canónico:**
  1. Sacramentos de la iniciación cristiana (`sections/10-initiation-introduction.tex`, `11-baptism.tex`, `12-confirmation.tex`, `13-eucharist.tex`).
  2. Sacramentos de curación (`sections/20-healing-introduction.tex`, `21-penance.tex`, `22-anointing.tex`).
  3. Sacramentos al servicio de la comunión (`sections/30-communion-introduction.tex`, `31-orders.tex`, `32-matrimony.tex`).
  4. Síntesis teológica conclusiva (`sections/40-synthesis.tex`).
  5. Bibliografía completa (`sections/90-references.tex`, encabezada `\section*{Referencias}`), inmediatamente anterior a los apéndices terminales.
- **Apéndices terminales (orden estricto conforme a `guidance/theology/sacramental-reference.md`):**
  1. `Alcance, términos y precisiones` (`sections/91-scope-terms-qualifications.tex`), que importa el archivo único `fragments/lexicon.tex`.
  2. Matriz comparativa de los siete sacramentos (`fragments/full-matrix.tex`).
  3. Cuadro de iniciación cristiana en las veinticuatro Iglesias católicas *sui iuris* (`sections/14-churches-initiation.tex`), que abarca la Iglesia latina y las 23 Iglesias católicas orientales de las cinco tradiciones del CCEO c. 28 §2 (`1 + 3 + 3 + 1 + 2 + 14 = 24`, conforme al censo posterior a 2015 con la Iglesia metropolitana eritrea y la Iglesia metropolitana greco-católica húngara).
  4. Siete fichas canónicas estructuralmente uniformes y **estrictamente de una página** (`summaries/{baptism,confirmation,eucharist,penance,anointing,orders,matrimony}.tex`) en orden canónico.
  5. Metadatos de generación (`generation-metadata.tex`) y colofón de derechos (`\TriptychRightsNotice`) al cierre.
- **Completitud analítica por sacramento:** Cada capítulo completo, cada fila de la matriz comparativa y cada ficha de una sola página identifica explícitamente materia o cuasi-materia, forma, sujeto capaz, ministro ordinario y extraordinario (con intención eclesial y jurisdicción cuando corresponde), realidad intermedia (*res et sacramentum*), gracia propia (*res tantum*), efectos principales, el cambio exacto formal, relacional o sustancial (manteniendo siempre una distinción estricta entre la transustanciación eucarística, las palabras determinantes y la permanencia de los accidentes sensibles), y los fines propio primario, secundario intrínseco, contingente y último.

## Jerarquía de fuentes, derechos y límites de vigencia

- **Sagrada Escritura:** Texto de dominio público en español de la *Sagrada Biblia* de Félix Torres Amat (Barcelona, Montaner y Simón, 1883–1884), rastreado localmente en `src/sources/works/felix-torres-amat/sagrada-biblia/`, conservando fielmente la ortografía de 1884 e indicando desde el inicio y en el apéndice metodológico su carácter de texto español de estudio en dominio público, con la *Vulgata Clementina* como control latino y las aclaraciones locales de numeración entre Vulgata y texto griego/hebreo (`Jn 6, 54` frente a `6, 53`; `Hch 14, 22` frente a `14, 23`; `Is 11, 2-3`; numeración doble de los Salmos).
- **Padres, escolástica y magisterio histórico:** Toda cita en bloque en español procede directamente de un original latino o griego registrado en `src/sources/works/` (nunca por mediación del inglés), rotulada explícitamente como traducción propia del latín o del griego y asentada en `research/renderings.toml` (san Ambrosio, san Agustín, san Juan Crisóstomo, san Beda, santo Tomás de Aquino, Letrán IV, Trento y León XIII). Los testigos patrísticos o medievales sin original latino/griego retenido en el archivo se exponen mediante paráfrasis doctrinal precisa con lugar exacto.
- **Magisterio moderno y derecho canónico:** El Concilio Vaticano II, el *Catecismo de la Iglesia Católica*, el CIC de 1983, el CCEO de 1990 y los documentos pontificios posteriores a León XIII tienen régimen `restricted` en `src/sources/` y se exponen con exactitud doctrinal sin reproducción masiva. Nunca se reproducen literalmente textos protegidos por derechos de autor del *Misal Romano* ni de rituales modernos en español; se dan las fórmulas latinas de la *editio typica* acompañadas de exposición en español. Las ediciones oficiales de la Santa Sede en español (`vatican-es`) ya registradas en `src/sources/works/` sirven como control terminológico preferente.
- **Vigencia y jurisdicción:** Las afirmaciones canónicas y el censo de las veinticuatro Iglesias *sui iuris* reflejan el derecho universal latino (CIC 1983) y oriental (CCEO 1990) con sus modificaciones pontificias verificadas hasta diciembre de 2026. El derecho particular diocesano, eparquial y sinodal rige la celebración concreta en cada Iglesia.

## Límite de revisión

Este tratado y su compendio en síntesis son ayudas de estudio asistidas por inteligencia artificial, verificadas mecánicamente en esquema documental, metadatos, vinculación de fuentes, registro lingüístico `es-US`, uso de referencias, conversión web y maquetación impresa (incluida la comprobación página por página de cada ficha de una página y de los cuadros apaisados). No poseen revisión teológica humana independiente, *imprimatur* eclesiástico ni autoridad canónica propia.
