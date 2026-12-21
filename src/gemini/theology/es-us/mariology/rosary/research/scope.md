# Alcance y plan editorial — El Santo Rosario (`gemini/theology/es-us/mariology/rosary`)

## Identidad del documento

- **Ruta de publicación:** `src/gemini/theology/es-us/mariology/rosary/`
- **Idioma y variedad:** español de Estados Unidos (`es-US`, tratamiento de *ustedes* en toda la prosa propia y en las traducciones propias directas del latín y del griego; se conserva el texto íntegro de 1884 en las citas de Félix Torres Amat)
- **Tipo documental:** `theology-reference-v1`
- **Clase registrada:** `marian-rosary`
- **Perfiles rectores:** `guidance/editorial.md`, `guidance/theology/mariology.md` (controles doctrinales y de fuentes compartidos, apéndice de oración mariana, apéndice del Rosario y control de vigencia), `guidance/sources.md`, `guidance/web-editions.md`
- **Fecha de verificación de la disciplina mutable:** `2026-12-14`
- **Lectores previstos:** fieles laicos, familias, catequistas, seminaristas, clero y grupos de estudio católicos de habla hispana en Estados Unidos que buscan una guía inmediata y completa para rezar el Santo Rosario junto con una exposición bíblica, patrística, tomista, histórica y magisterial de los veinte misterios.

## Cuestiones centrales y límites

1. **Oración utilizable en primer lugar:** presentar la forma completa del Santo Rosario y la secuencia exacta de cuentas de la corona de cinco decenas antes de la exposición histórica y teológica. Como no existe en `src/sources/works/` ningún manual de oraciones vocales en español en dominio público (como Ripalda o Astete), las siete unidades vocales recibidas (*Signum Crucis*, *Symbolum Apostolorum*, *Pater noster*, *Ave Maria*, *Gloria Patri*, *Salve Regina* y el versículo, respuesta y colecta final *Deus, cujus Unigenitus*) se imprimen en su texto latino colacionado a partir de libros litúrgicos y devocionarios latinos verificados (1888–1962), acompañadas de una orientación pastoral y doctrinal clara en español y de las citas bíblicas de dominio público en español de Félix Torres Amat (1884) para los pasajes estrictamente escriturísticos (Mt 6, 9–13 y Lc 1, 28. 42). Nunca se componen oraciones vocales nuevas ni traducciones vernáculas no colacionadas.
2. **Distinciones estructurales conservadas:**
   - Distinguir el Salterio mariano histórico de quince decenas (Misterios Gozosos, Dolorosos y Gloriosos), la propuesta libre de san Juan Pablo II de añadir cinco Misterios Luminosos o de Luz (*Rosarium Virginis Mariae*, 16 de octubre de 2002) y el rezo cotidiano ordinario de cinco decenas.
   - Distinguir el Rosario como ejercicio piadoso contemplativo frente a la Sagrada Liturgia y la anámnesis sacramental (*Sacrosanctum Concilium* 13; *Marialis cultus* 48).
   - Distinguir la atribución devocional y pontificia tradicional a santo Domingo (*ut pie creditur*, san Pío V, *Consueverunt Romani Pontifices*, 1569) de los testimonios históricos documentales de consolidación gradual medieval (sustitutos del Salterio, *clausulae* cartujas, cofradías dominicas promovidas por Alano de la Roca y Jacobo Sprenger, y fijación de Pío V).
   - Distinguir la recomendación de Fátima en 1917 y su jaculatoria opcional entre decenas del origen histórico y del núcleo obligatorio del Rosario.
   - Distinguir la disciplina universal vigente sobre las indulgencias (*Enchiridion Indulgentiarum*, 4.ª ed., 16 de julio de 1999, concesión 17 § 1 y normas generales 20 y 22, verificada al 14 de diciembre de 2026) de las concesiones numéricas en días, años y cuarentenas anteriores a 1967.
3. **Límites doctrinales:**
   - Jesucristo es el único Redentor y el único Mediador entre Dios y los hombres (1 Tim 2, 5–6; *Lumen gentium* 60–62; *Catecismo de la Iglesia Católica* 970; Dicasterio para la Doctrina de la Fe, *Mater Populi Fidelis*, aprobada el 7 de octubre de 2025 y publicada el 4 de noviembre de 2025). La cooperación e intercesión materna de María es creada, agraciada, subordinada, participada y enteramente ordenada a su Hijo.
   - La Revelación pública quedó clausurada con la muerte del último Apóstol (*Dei Verbum* 4; *Catecismo de la Iglesia Católica* 65–67); la revelación privada aprobada (como Fátima) nunca completa, corrige ni sustituye el depósito de la fe ni obliga con fe divina y católica.
   - Los frutos espirituales asociados a cada misterio son invitaciones a la conversión sostenida por la gracia, nunca efectos mecánicos ni garantías automáticas.
   - No se incorporan promesas privadas no verificadas (como las «quince promesas»), conteos legendarios de llagas, discursos extracanónicos ni cronologías apocalípticas como Revelación o historia comprobada.

## Exclusiones materiales

- Edición crítica de manuscritos medievales de *Rosaria* o de *clausulae* cartujas.
- Otras coronillas (Siete Dolores, santa Brígida, Corona de las Doce Estrellas, Divina Misericordia), salvo mención breve para distinguirlas del Rosario mariano.
- Reproducción literal extensa de documentos magisteriales modernos protegidos por derechos de autor (resumidos con exactitud por acto oficial, fecha y número de párrafo o concesión).
- Traducciones vernáculas inventadas o no verificadas de las oraciones vocales del Rosario.

## Equivalencia visual y web

La edición impresa reutiliza sin duplicación binaria las cinco láminas monocromas en grafito sin texto incrustado de Gemini (`src/gemini/theology/mariology/rosary/artwork/*.png`), declaradas en `render_inputs` y acompañadas de treinta y un rótulos TikZ vivos en español (once en la Lámina I y cinco en cada una de las Láminas II a V). Cada lámina y su superposición TikZ quedan dentro de `\ifdefined\TriptychPrintEdition ... \else ... \fi`, emparejadas con un cuadro `studybox` descriptivo completo en español para que la edición web no pierda ningún dato estructural ni contemplativo.
