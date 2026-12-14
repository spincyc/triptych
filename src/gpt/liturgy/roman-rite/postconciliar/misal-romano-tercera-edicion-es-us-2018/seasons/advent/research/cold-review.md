# Lectura independiente y actualización editorial del Adviento

## Lectura inicial de GPT (13 de diciembre de 2026)

Una segunda instancia de GPT encargada de la lectura, sin participación en
la redacción, leyó el texto en español y después sus referencias. Probó
la consulta de un domingo por la mañana y por la tarde, el 22 de diciembre,
como en 2024. En la Misa se sigue el IV Domingo, en ese año el ciclo C,
con la visita de María a Isabel. Por la tarde se vuelve al 22 para la
invocación *O Rex gentium* junto al cántico de María. Esta consulta puso
de manifiesto la ambigüedad de «hoy» en la lectura de las dos madres.

| Hallazgo | Cambio en el texto |
| --- | --- |
| El lector parecía dirigirse al ambón para escuchar. La introducción no distinguía el uso parroquial de la fuente de las citas. | El lector va a proclamar la Palabra. Se identifica el Leccionario de México en las páginas en español de los obispos de Estados Unidos. |
| La súplica de los dos primeros domingos se atribuía a las cuatro colectas. | El tercer domingo se distingue por la alegría de la Navidad y el cuarto por la gloria de la resurrección. |
| La pausa entre Gabriel y María parecía proceder de Lucas. La imagen de Cirilo añadía un detalle al pasaje sobre los pañales. | La pausa pertenece a la contemplación de Bernardo. En Cirilo queda el contraste entre los pañales y la luz. |
| En la tarde de un domingo 22, la mención de Ana y María daba a entender que se había oído el cántico de Ana en Misa. | Se precisa que la lectura de las dos madres corresponde al 22 entre semana. Se conserva la invocación de las Vísperas del domingo. |
| Las páginas dominicales no remitían directamente a los relatos espirituales. | Se añadieron enlaces a Cirilo, al sermón de Bernardo, a Teresa y a la homilía sobre Gabriel. |
| En la oración de Belén faltaba una referencia bibliográfica y se había contado la página del archivo del boletín. | El Sal 97 (98), 2-3 consta también en las referencias y en el registro de las fuentes. El boletín de noviembre de 2024 se cita por la página impresa 41. |

## Revisión en frío y actualización integral dirigida por el mantenedor (14 de diciembre de 2026)

Una revisión editorial en frío del volumen original (14 pp., ~7,824 palabras, cero oraciones impresas, cero citas directas en `spanishwitness` y 28 enlaces de fuentes en `source-bindings.toml` con 13 testigos ingleses) señaló seis defectos bloqueantes o moderados (`PCA-01` a `PCA-06`). Con autorización del mantenedor, se llevó a cabo una expansión y verificación integral preservando la voz pastoral, cálida y doméstica original de GPT y su título publicado (*Adviento. A la espera del Señor*):

| Defecto | Resolución verificada |
| --- | --- |
| **PCA-01 (Cero oraciones impresas)** | Se añadió el Apéndice B (`sections/92-oraciones-recibidas.tex`) con textos latinos de dominio público verificados en Pustet 1888 y Martirologio 1902 (*Creator alme siderum*, *En clara vox redarguit*, *Verbum supernum prodiens*, *Rorate coeli*, las siete antífonas de la O con *ERO CRAS*, *Alma Redemptoris Mater* glosada «Santa/Bondadosa Madre del Redentor» + versículo + *Gratiam tuam*, la *Kalenda* y *O admirabile commercium*) con exposiciones fieles en español, además de los cánticos (*Magníficat*, *Benedictus*, *Nunc dimittis*, Is 12, Is 45, 8) y ocho salmos de Adviento en Torres Amat (1883-1884) rotulados como texto de estudio. |
| **PCA-02 (Compresión esquelética y lagunas)** | Se amplió el volumen completo con historia documentada (incl. León Magno, Perpetuo/Gregorio de Tours, *Hadrianum* y Durando), teología de las dos etapas y tres venidas, exposición litúrgica de Prefacios I y II, antífonas, ofrendas, poscomunión y Bendición solemne, Liturgia de las Horas, Corona de Adviento y Las Posadas (distinguidas con claridad de la liturgia), comentario desarrollado de los 4 domingos en ciclos A, B y C, los 28 días feriales y festivos con lecturas patrísticas variadas y remisiones diarias al Apéndice B, y un capítulo completo sobre Belén (`60-belen.tex`). |
| **PCA-03 (Fecha de confirmación del Misal 2018 y Honolulu)** | Se incorporaron en `10-historia.tex` y `90-libros.tex` la confirmación de la Congregación para el Culto Divino del **1 de julio de 2016 (`Prot. n. 170/14`)**, el inicio opcional en Pentecostés de 2018 y obligatorio el 2 de diciembre de 2018, la aclaración del **23 de enero de 2025 (`Prot. n. 51/25`)** y el decreto del obispo de **Honolulu del 23 de marzo de 1992** (indulto del 26 de mayo de 1990; CEPAC) sobre el 8 y el 25 de diciembre. |
| **PCA-04 (Referencias sin usar, enlaces ingleses, `source-bindings` y `renderings.toml`)** | Se reconcilió el 100% de `99-referencias.tex` con el cuerpo (cero referencias o números IGMR/OGLH/CCC sin citar), se reemplazaron los enlaces ingleses por URLs oficiales en español (`/es/`), se añadieron atribuciones explícitas CC BY-SA 4.0 (Sophia Scriptura para san Jerónimo) y CC0, se creó `research/renderings.toml` con todas las traducciones directas del latín/griego y textos de estudio de Torres Amat, y se amplió `research/source-bindings.toml` con huellas verificadas. |
| **PCA-05 (Solapamiento del salmo del 8 de diciembre)** | Se corrigió `50-entre-semana.tex` a **`Sal 97 (98), 1. 2-3ab. 3cd-4`** (división sin solapamiento de las lecturas en Estados Unidos y demás apariciones del Sal 97), corrigiendo la atribución en `90-libros.tex` y `source-audit.md` para señalar con precisión que el solapamiento `3bc-4` procede del n. 689 del *Ordo lectionum Missae* de 1981. |
| **PCA-06 (Rúbrica de memorias del 17-24 y tabla perenne)** | Se precisó la norma de memorias libres del 17 al 24 de diciembre (`Normas universales 16b` e `IGMR 355a`, con san Pedro Canisio y san Juan de Kanty), se incluyó la tabla perenne de las 7 configuraciones de Adviento en `90-libros.tex`, se explicitó la declaración de numeración de los salmos en `05-comenzar.tex`, se armonizó `series-line` en `publication.toml`, se dejó `web-edition.toml` sin sello `inspected*` para inspección visual posterior al commit y se registró la contribución en `generation-metadata.tex`. |

## Pase de verificación final V3 (`AD-01`–`AD-06`, 14 de diciembre de 2026)

Una verificación independiente posterior (V3, cero defectos bloqueantes) detectó seis ajustes puntuales que quedaron resueltos antes del cierre:

- **`AD-01`:** Corregida la atribución factual en `90-libros.tex` y `research/source-audit.md` sobre `3bc-4` (impreso en el *Ordo lectionum Missae* 1981 n. 689) frente a `3cd-4` (división sin solapamiento en las lecturas estadounidenses y demás apariciones del Sal 97).
- **`AD-02`:** Eliminados `arco` (×4), `quicios` (×2), `anclen`, `contraste luminoso`, `Lejos de ser detalles pintorescos` y la frase defensiva `No se trata de una coincidencia forzada de vocabulario`.
- **`AD-03`:** Parafraseadas en estilo indirecto descriptivo todas las citas en línea en español de salmos, antífonas y Escritura (`30-misa-y-horas.tex`, `40-domingos.tex`, `50-entre-semana.tex`) para evitar cualquier coincidencia literal con textos litúrgicos protegidos.
- **`AD-04`:** Añadido el *Ritual Romano: Bendicional* (*De benedictionibus*) a `99-referencias.tex` y ligado en `research/source-bindings.toml` (116 enlaces).
- **`AD-05`:** Cambiado `role = "direct-witness"` a `role = "context"` en los cinco registros de contexto en traducción inglesa de `research/source-bindings.toml` (*Directory on Popular Piety*, Cirilo de Jerusalén XV.1/2/26 en NPNF y Teresa de Lisieux en Taylor).
- **`AD-06`:** Añadidos marcadores `[...]` en los saltos de versículos de los cuatro bloques no contiguos de Torres Amat (`05-comenzar.tex` y `92-oraciones-recibidas.tex`), conservando intacto cada vocablo citado.
