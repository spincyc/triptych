# Alcance de investigación, auditoría de derechos y matriz de recepción — I Domingo de Adviento, Año B (`PC-S01-B`)

- **Hoja canónica:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-b`
- **Propietario compartido del Misal:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md`
- **Ocurrencia verificada:** Domingo `2026-11-29` (Año litúrgico 2027, Año B, Ciclo ferial I; Tabla de los días litúrgicos, Parte I, puesto 2, NUALC n. 59)
- **Idioma y audiencia:** Español estadounidense (`es-US`, tratamiento de *ustedes*), dirigido a católicos hispanos adultos de los Estados Unidos
- **Integridad de textos asignados:** `rights-limited`
- **Fecha de verificación:** 2026-12-13

---

## 1. Re-verificación de pistas del homólogo inglés: qué se verificó en original, qué cambió y qué se descartó

Partiendo del expediente de traspaso `.scratch/phase2/handoffs/pc-s01-first-sunday-of-advent-year-b.md`, cada pista del homólogo inglés de Gemini fue re-verificada directamente contra los archivos rastreados en `src/sources/` con el fin de obtener testigos en español o en el idioma original (latín y griego) para toda cita textual y eliminar toda dependencia de traducciones inglesas secundarias:

1. **Testigos mejorados a texto original latino o griego limpio (re-verificados y traducidos directamente en `research/renderings.toml`):**
   - **San Jerónimo, *Commentarii in Isaiam* lib. XVII (Is 63, 16–64, 8):** Verificado directamente en el texto latino limpio de Wikisource/Migne PL 24 (`artifact.jerome.commentarii-in-isaiam.2026-12-02-wikisource-migne.book-17-wikitext-e75c7efe`, líneas 86–99), superando el OCR bruto de PL 24. Corrección textual encontrada al leer el original latino: sobre `Is 63, 17`, Jerónimo escribe exactamente `illius patientia, nostram exspectantis salutem` («su paciencia, que aguarda nuestra salvación»), sin el adjetivo `nimia` que figuraba en la pista inglesa.
   - **San Agustín, *Enarrationes in Psalmos* sobre `Sal 79 (80)` y `Sal 84 (85)`:** Verificados directamente en latín limpio de Migne/Wikisource (`artifact.augustine.enarrationes-in-psalmos.2026-12-03-latin-migne-wikisource.wikisource-part-8-latin-text`, §§1–5, 12–14; y `artifact.augustine.enarrationes-in-psalmos.latin-migne-corpus-corporum-wikisource-web-2026-09-05.wikisource-part-9-latin-text`, §§9, 13–15), permitiendo traducciones propias directas del latín sin intermediación del inglés de NPNF.
   - **San Juan Crisóstomo, *Homilía II sobre la Primera Carta a los Corintios* (`1 Co 1, 4-9`):** Verificada directamente en el original griego de PG 61 (`artifact.john-chrysostom.homilies-on-first-corinthians.2026-sophia-scriptura-pg61-greek.complete-normalized-b0125f64`), verificando palabra por palabra su análisis de `ἀποκάλυψιν` (`1 Co 1, 7`), su economía pastoral (`οἰκονομικῶς`), la repetición medicinal del nombre de Cristo y la fidelidad no coercitiva de Dios (`Πιστὸς ὁ Θεός`, `1 Co 1, 9`) junto a la cita de `1 Co 2, 9` (`ἃ ὀφθαλμὸς οὐκ εἶδε, καὶ οὖς οὐκ ἤκουσε`).
   - **Cornelio a Lápide, *Commentarius in I ad Corinthios* (`1 Co 1, 7-9`):** Verificado directamente en latín limpio (`artifact.cornelius-a-lapide.commentarius-in-primam-epistolam-ad-corinthios.lapide-org-latin.complete-reading-text-1183bd8a`), superando el OCR inglés de 1908 y permitiendo traducción propia directa del latín.
   - **San León Magno, *Sermo 19* §§1–2:** Verificado directamente en los textos latinos cotejados de PL 54 (`leo-sermo-19.1-cavete-ne-graventur-checked-text-3c40ef78` y `leo-sermo-19.2-quatuor-jejunia-checked-text-09a1b76a`), además de consultar el texto latino OCR de PL 54 (`ia-djvu-text-581056f8`) para el contexto del sermón.
   - **San Beda el Venerable (*In Marci Evangelium Expositio* IV.13), san Gregorio Magno (*Homiliae in Evangelia* hom. 1, 9 y 13), santo Tomás de Aquino (*Expositio super Isaiam ad litteram* caps. 63–64, Parma t. 14 OCR) y san Bernardo de Claraval (*Sermones in Adventu* 3, 4 y 5, 1, PL 183 cotejado):** Todos re-verificados directamente en sus testigos latinos rastreados en `src/sources/`.
2. **Testigos bíblicos y litúrgicos sustituidos para `es-US`:**
   - La traducción inglesa Douay–Rheims (Challoner) y la World English Bible (WEB-C) se descartan por completo; en su lugar se vinculan y verifican los cuatro archivos de texto por versículos de la traducción española de dominio público de **Félix Torres Amat** (Barcelona, Montaner y Simón, 1883–1884: Salmos, Isaías, Marcos, 1 Corintios) junto con la Vulgata Clementina latina.
   - Se descartan los testigos y pistas exclusivos del Misal inglés de 2011 (ICEL Antiphonary, eMissal 2021, USCCB Newsletter 2021-02 de la conclusión inglesa, Catholic Book Publishing 2011, FDLC, tonos presidenciales de ICEL, edición inglesa de san Bernardo 1921, OLM inglés de Liturgy Office) y se incorporan los registros rectores en español (`liturgical-spanish-us-rights-v1.toml`, `liturgical-terms-es-us-v1.toml`, decreto *Postquam Summus Pontifex* n. 40, Directrices USCCB 2025, pasajes latinos de la IGMR nn. 53, 54, 68, 77, 89, 355).
3. **Testigos verificados únicamente en traducción inglesa (sin testigo en español ni en lengua original rastreado en `src/sources/` — NUNCA citados textualmente):**
   - **San Agustín, *Enarratio in Psalmum 24* §§1–3, 10** (rastreado en `src/sources/` solo en NPNF1-8 inglés; las partes latinas 1–3 de Wikisource no están rastreadas en el repositorio).
   - **San Agustín, *De gratia et libero arbitrio* cap. 45 [XXIII]** (rastreado solo en NPNF1-5 inglés).
   - **San Roberto Belarmino, *Explanatio in Psalmos* sobre `Sal 24 (25), 1-3`, `Sal 79 (80), 2-4. 15-19` y `Sal 84 (85), 8. 13`** (rastreado solo en la traducción inglesa de O'Sullivan).
   - **San Hilario de Poitiers, *De Trinitate* IX.58–68** (rastreado solo en NPNF2-9 inglés).
   - **San Cirilo de Jerusalén, *Catequesis 15* §§1, 2, 4, 26** (rastreado solo en NPNF2-7 inglés).
   - **Santo Tomás de Aquino, *Catena Aurea in Marcum* 13, 32–37** (mediando a san Agustín, *Epístola 199* §3, Teofilacto de Ohrid y Pseudo-Jerónimo; rastreado solo en la edición inglesa de Oxford 1842).
   - **Regla observada estrictamente:** Sus argumentos exegéticos y doctrinales fueron re-verificados en sus pasajes exactos, pero **no se reproduce ninguna cita textual ni bloque `spanishwitness` procedente de estos testigos ingleses**, ni figura ninguno en `research/renderings.toml`; sus enseñanzas se exponen con fidelidad en prosa analítica propia en español, dejando constancia de este límite en el apéndice de alcance.

---

## 2. Auditoría de rango canónico de autores (`src/sources/inventories/author-standing-v1.toml`)

- **Autores portadores elegibles (rango `father` o `doctor` verificado en `author-standing-v1.toml`):**
  - **Padres (`father`):** `jerome`, `john-chrysostom`, `bede`, `hilary-of-poitiers`, `augustine`, `gregory-the-great`, `cyril-of-jerusalem`, `leo-the-great`.
  - **Doctores (`doctor`):** `thomas-aquinas`, `robert-bellarmine`, `bernard-of-clairvaux` (registrado como `doctor` en `author-standing-v1.toml`, usado como testigo espiritual y litúrgico complementario en la Interpretación 1 sin alterar los autores portadores del esqueleto de reclamos).
- **Testigos complementarios no portadores (`ecclesiastical-writer`):** `cornelius-a-lapide`, `theophylact-of-ohrid` (mediado por la *Catena Aurea* de santo Tomás).

---

## 3. Matriz de recepción pasaje por pasaje y resultados negativos

### 3.1 Primera lectura — `Is 63, 16b-17. 19b; 64, 2b-7` [Vulgata y Torres Amat: `Is 63, 16b-17; 64, 1. 3b-8`]
- **Exégesis patrística directa verificada:** **San Jerónimo**, *Commentarii in Isaiam* lib. XVII (latín limpio PL 24 / Wikisource `book-17-wikitext-e75c7efe`, líneas 86–99):
  - En `63, 17`: la aparente dureza procede de la paciencia divina que aguarda nuestra salvación (`illius patientia, nostram exspectantis salutem`) al suspender el castigo inmediato (citando Os 4, 14; Hb 12).
  - En `64, 1 → 64, 3b`: el salto abrupto del deseo (*Utinam disrumperes*) al pretérito cumplido (*Descendisti*) manifiesta la respuesta ya acontecida en la Encarnación (*Verbum caro factum es, et habitasti in nobis*), derritiendo los montes soberbios.
  - En `64, 4`: defiende que san Pablo en `1 Co 2, 9` parafrasea libremente el sentido de Isaías (*non verbum ex verbo reddens... sed sensuum exprimens veritatem*), rechazando los apócrifos (*Ascensio Isaiae*, *Apocalypsis Eliae*) y a los gnósticos (citando a san Ireneo).
  - En `64, 5`: explica *Ecce tu iratus es, et peccavimus* como *ordo praeposterus* (no pecamos porque te irritaste, sino que te irritaste porque pecamos).
  - En `64, 6`: contrapone las justicias meramente legales con la justicia evangélica en Cristo (Flp 3, 8–9).
  - En `64, 7`: cita explícitamente **`Sal 79 (80), 4`** (*Ostende faciem tuam, et salvi erimus*), suministrando recepción documentada entre la Primera lectura y el estribillo del Salmo responsorial.
  - En `64, 8`: si miramos nuestros méritos, habría que desesperar; si miramos la clemencia del Padre y Alfarero, nos atrevemos a orar.
- **Exégesis medieval doctoral verificada:** **Santo Tomás de Aquino**, *Expositio super Isaiam ad litteram* caps. 63–64 (Parma t. 14, pp. 370–371, OCR líneas 90930–91220, latín):
  - En `63, 17`: Dios endurece permisivamente, no infundiendo la gracia ni corrigiendo (*permittendo, non immittens gratiam, et non corrigens*, Rm 9).
  - En `64, 1`: *dirumperes caelos* alude a la condescendencia y kénosis divina (*exinanires temetipsum, deponens majestatem, et carnem assumeres*).
  - En `64, 3a → 64, 3b`: tras evocar el terror en el Sinaí (`Ex 20`) en `64, 3a` (cláusula omitida por el Leccionario), **discrepa de Jerónimo en el sentido literal preferido** (*vel melius, secundum litteralem sensum*) leyendo `64, 3b` (*Descendisti*) literalmente como argumento de prueba histórica desde la liberación de Egipto (`Ex 4`; `Sal 17 [18], 10`) y el estremecimiento de las peñas del Arnón (`Nm 21`), reservando el Juicio final y la Encarnación (*in uterum virginis*) para lecturas místicas o alternativas.
  - En `64, 6`: distingue **cuatro modos** en que las obras humanas de justicia se manchan (pecado mortal, negligencia, intención perversa y soberbia), salvando así la autenticidad de la justicia obrada por la gracia.
- **Iluminación doctrinal verificada (sin cita textual):** **San Agustín**, *De gratia et libero arbitrio* cap. 45 [XXIII] (NPNF1-5): articula las dos venidas (primero para misericordia, después para juicio, con un juicio oculto ya activo) y sostiene conjuntamente el justo juicio de Dios y el libre albedrío humano en el endurecimiento.
- **Resultado negativo acotado:** No obran en `src/sources/` comentarios de san Cirilo de Alejandría ni de Teodoreto de Ciro sobre `Is 63–64`.

### 3.2 Salmo responsorial — `Sal 79 (80), 2ac y 3b. 15-16. 18-19`, R. `v. 4`
- **Exégesis patrística directa (latín verificado):** **San Agustín**, *Enarratio in Psalmum LXXIX* (`wikisource-part-8-latin-text`, §§1–4, 12, 14):
  - Abre declarando que el salmo canta el Adviento del Señor y de su viña (*Cantatur hic de adventu Domini et Salvatoris nostri Jesu Christi, et de vinea ejus*), es decir, Cristo y la Iglesia (*caput et corpus*).
  - Explica los *querubines* (`v. 2`) como «plenitud de ciencia», que es la caridad (`Rm 13, 10`); interpreta *Excita potentiam tuam* (`v. 3b`) como el paso de la aparente flaqueza del Crucificado al poder de la Resurrección (figura de Jacob luchando con el ángel).
  - Lee *illumina faciem tuam* (`v. 4`) como apartar la nube y el velo de la carne mortal para que Cristo sea reconocido en su majestad celestial.
  - En `vv. 15–16`: Dios no planta una viña distinta, sino que perfecciona esta misma viña sobre el **Hijo del hombre**, único fundamento (`1 Co 3, 11`).
  - En `v. 19`: *vivificabis nos, et nomen tuum invocabimus* significa amar a Dios gratuitamente por sí mismo (*gratis*), no por bienes terrenos.
- **Exégesis doctoral moderna (sin cita textual):** **San Roberto Belarmino**, *Explanatio in Psalmos* (`Sal 79 [80], 2-4. 15-19`): sitúa geográficamente a Efraín, Benjamín y Manasés en torno al arca y demuestra que `vv. 15–19` se refieren literalmente a Cristo porque el Israel posexílico jamás recobró su gloria antigua, vinculando la visita a la viña con el *Benedictus* (`Lc 1, 68`) y el llanto sobre Jerusalén (`Lc 19, 44`).

### 3.3 Segunda lectura — `1 Co 1, 3-9`
- **Exégesis patrística directa (griego original PG 61 verificado):** **San Juan Crisóstomo**, *Homilía II sobre la Primera Carta a los Corintios* (`complete-normalized-b0125f64`):
  - Plantea la dificultad aguda de `1, 4-7`: ¿cómo puede Pablo llamar enriquecidos en toda palabra y ciencia y sin carecer de ningún don a unos corintios a quienes enseguida reprenderá por carnales y divididos (`1, 10-12`; `3, 1-3`)? Responde por triple vía: fervor inicial enfriado después, alabanza de los fieles íntegros en la comunidad, y economía pastoral (*οἰκονομικῶς*) que atribuye todo a la gracia de Dios para desarmar la soberbia antes de corregir.
  - Subraya la incesante repetición del nombre de Jesucristo en `1, 1-10` como medicina para apagar la inflamación de los bandos.
  - Analiza el sustantivo exacto **`ἀποκάλυψιν` («revelación / manifestación», `1, 7`)**: indica que Cristo, aunque no se ve, existe y está presente ya ahora, y entonces se manifestará.
  - Observa que *confirmar* e *irreprensibles* (`1, 8`) revelan veladamente que los corintios aún vacilan; y sobre **`Πιστὸς ὁ Θεός`** (`1, 9`) sostiene que Dios es fiel a su promesa sin forzar la voluntad de quien salta fuera del yugo, evocando las palabras de Pablo en `1 Co 2, 9` (eco de `Is 64, 4`).
- **Recepción postridentina (latín limpio verificado):** **Cornelio a Lápide**, *Commentarius in I ad Corinthios* (`complete-reading-text-1183bd8a`, vv. 7–9; `ecclesiastical-writer`): precisa la condicionalidad de `1 Co 1, 8-9` citando el Concilio de Trento (Ses. VI, caps. 11 y 13, siguiendo a san Agustín): Dios confirma *quantum est ex parte sua* y no abandona a menos que antes sea abandonado.
- **Resultado negativo verificado:** En `src/sources/`, el tomo II de Dessain 1857 de santo Tomás (`book-ocr-2b7b11dc`) comienza en 2 Corintios y carece de comentario sobre 1 Corintios; el archivo restringido de Corpus Thomisticum sobre 1 Corintios no obra en copia local.

### 3.4 Evangelio — `Mc 13, 33-37` (con contexto de `Mc 13, 32` omitido)
- **Exégesis patrística y medieval (latín verificado):**
  - **San Beda el Venerable**, *In Marci Evangelium Expositio* IV.13 (`latin-text-b8197766`, líneas 402–405): refuta el uso arriano y eunomiano de `Mc 13, 32` (citando `Hch 1, 7` y `Col 2, 3`), subraya que Cristo dice *nescitis* (no *nescimus*) para mantenernos en la incertidumbre de una espera en vilo (*pendulae exspectationis incerto*), identifica al hombre que parte de viaje (*homo peregre profectus*) con Cristo que asciende corporalmente al cielo sin retirar nunca el amparo de su presencia divina, entiende la *potestad de cada obra* como la gracia del Espíritu Santo, asigna al *portero* el orden de los pastores y extiende el mandato final (`13, 37`) a cada fiel que vigila la puerta de su corazón, citando la triple definición gregoriana de la vigilancia.
  - **San Gregorio Magno**, *Homiliae in Evangelia* hom. 1, 9 y 13 (`gregory-whole.txt`, más PL 76 cotejado `1.1` y `1.5`): en la hom. 1 advierte contra apegarse a un mundo que envejece; en la hom. 9 enseña que la tierra es el lugar propio de la carne, llevada como a tierra extranjera al ascender Cristo al cielo; en la hom. 13 interpreta las vigilias nocturnas como las edades de la vida humana (niñez, juventud, vejez), presenta a Dios como *patiens redditor* (juez paciente que retribuye) y explica que el Señor ocultó la última hora *ut semper possit esse suspecta* (para que siempre pueda ser aguardada y nos preparemos sin tregua).
- **Testigos verificados sin cita textual (rastreados solo en inglés):** **San Hilario de Poitiers** (*De Trinitate* IX.58–68: el silencio del Hijo en `Mc 13, 32` como *dispensatio* para que la seguridad del calendario no engendre negligencia) y **santo Tomás de Aquino** (*Catena Aurea in Marcum* 13, 32–37, mediando a **san Agustín**, *Epístola 199* §3 —el día del Señor llega a cada uno en el día de su propia muerte, resolviendo el «a todos digo»—, a **Teofilacto de Ohrid** sobre las cuatro vigilias y a **Pseudo-Jerónimo** sobre el sueño como ilusión del amor mundano).

### 3.5 Antífonas bíblicas (`Sal 24 [25], 1-3`; `Sal 84 [85], 8`; `Sal 84 [85], 13`), oraciones del Misal y testigos de las dos venidas
- **San Agustín**, *Enarratio in Psalmum LXXXIV* (latín limpio `wikisource-part-9-latin-text`, §§9, 13–15): en `Sal 84 (85), 8` lee *salutare tuum da nobis* directamente como «danos a tu Cristo», humillando la soberbia; en `vv. 12–13` une el sentido cristológico (*la verdad brotó de la tierra* = Cristo nacido de María Virgen para tomar carne mortal y ofrecer el sacrificio) con el sentido moral (la confesión de los pecados que brota de la tierra humana) y explica *benignitas* / *suavitas* como el deleite interior en la justicia que Dios derrama como lluvia sobre el corazón surcado por la confesión.
- **San Agustín** (*Enarr. in Ps. 24* §§1–3, 10, sin cita textual) y **san Roberto Belarmino** (*Explanatio* sobre `Sal 24 [25], 1-3`, `Sal 84 [85], 8` y `Sal 84 [85], 13`, sin cita textual): elevación del alma desde los apegos terrenos, las «dos vías» de misericordia y verdad como las dos venidas de Cristo (Agustín en `24, 10`), y sentido mariano-encarnatorio de la tierra virgen fecundada por el Espíritu Santo en `Sal 84 (85), 13` (Belarmino).
- **Antecedentes históricos de las oraciones (propiedad del dueño compartido):** *Sacramentarium Gelasianum Vetus* II.lxxxiv (antecedente histórico de la Colecta; OCR bruto con término dañado `^^^` conservado con transparencia), *Sacramentarium Veronense* XXVIIII.372 (comparación acotada verificada para la Oración sobre las ofrendas), y resultado negativo acotado para *Prosint nobis* dentro de `corpus.catholic-church.ancient-sacramentaries-2026-08-01`.
- **Testigos patrísticos y monásticos de las dos venidas y la vigilancia de Adviento:** **San León Magno** (*Sermo 19* §§1–2 en latín cotejado PL 54: sobriedad de diciembre frente a la embriaguez y los cuidados seculares, `Lc 21, 34`), **san Bernardo de Claraval** (*Sermones in Adventu* 3, 4 y 5, 1 en latín cotejado PL 183: la venida intermedia oculta en espíritu y virtud entre la primera en carne y flaqueza y la última en gloria y majestad), y **san Cirilo de Jerusalén** (*Catequesis 15* §§1, 2, 4, 26, verificado sin cita textual: contraste entre las dos venidas de Cristo y vigilancia concreta en obras de misericordia).
- **Resultado negativo de comentaristas litúrgicos del formulario:** La consulta del índice de formularios (`formulary-loci.yaml`) arrojó 0 coincidencias estructurales porque el formulario posconciliar de *Dominica I Adventus* Año B no reproduce el conjunto medieval/pre-1970.

---

## 4. Cronología bíblica y orientación geográfica

La cronología se genera mecánicamente a partir del corpus compartido mediante `tools/proper-chronology` (`orientation-v4`), con la comparación explícita `catholic-critical-v1` para el Evangelio de Marcos (`research/chronology-profile-comparisons.toml`). Porque el corpus compartido aún no cuenta con rótulos en español, el bloque generado en la página 2 del estudio conciso y en el apéndice cronológico del estudio completo imprime sus encabezados fijos en español y advierte que las filas de la tabla y sus evidencias permanecen en inglés, usando la numeración de la Vulgata (`Is 63, 16b-17; 64, 1. 3b-8`; `Sal 24`, `79`, `84`). La prosa en español aclara con nitidez el desplazamiento de numeración respecto del *Leccionario* (`Is 63, 19b; 64, 2b-7`) sin modificar jamás las filas generadas.
