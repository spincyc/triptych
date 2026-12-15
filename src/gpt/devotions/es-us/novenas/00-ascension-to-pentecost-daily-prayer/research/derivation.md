# Devocionario diario de La primera novena

Única guía rectora y titular del orden, las meditaciones, las fuentes y los textos propios en ../00-ascension-to-pentecost/. Véanse allí research/scope.md, research/prayer-inventory.md y research/source-audit.md. Las referencias de source-bindings.toml de esta edición identifican solo las dependencias textuales de las catorce oraciones, sin añadir un segundo aparato de fuentes.

## Dependencias de la edición corta

| Archivo de sections/ | Lugar correspondiente de la guía | Contenido |
| --- | --- | --- |
| 00-the-vocal-order | sections/40-common-order y glosas breves de sections/90-hymns | Elección de lengua, intención en silencio, lectura en la Biblia, pausa para meditación y examen en la guía, salmo, himno, secuencia solo el último día y cierre. Se aclaran dos voces antiguas al elegir la lengua. |
| 10-opening-prayers | sections/40-common-order | NovenaSignOfCross. |
| 20-the-daily-psalms | days/01 a days/09 y prayers/day-01-psalm.tex a prayers/day-09-psalm.tex | Cada título remite al día correspondiente y llama el archivo de ese día. En orden se rezan los salmos 120, 132, 130, 129, 121, 122, 125, 126 y 133. |
| 30-the-daily-hymn | sections/90-hymns y prayers/veni-creator.tex | Un himno después del salmo los nueve días. |
| 40-day-9-the-pentecost-sequence | days/09, sections/90-hymns y prayers/veni-sancte.tex | Se añade la secuencia después del himno el día 9. |
| 50-closing-prayers | sections/40-common-order | NovenaPaterNoster y NovenaGloria. |
| 60-scope-and-status | sections/00-identity-calendar | Remisión a los pasajes indicados por la guía, uso en casa, distinción de la liturgia y límites de la aprobación. |

Ambas ediciones usan ../shared/common-prayers.tex, que incorpora senal-de-la-cruz.tex, padre-nuestro.tex y gloria.tex. Cada una llama una sola vez a cada oración común y a cada uno de los once archivos propios de la guía. Las rúbricas remiten a esos textos íntegros. El devocionario no compone plegarias ni altera los testimonios. Su portada y aviso proceden de ../shared/recitation-companion-format.tex. La declaración única de procedencia heredada remite a la guía. La revisión de esta edición se fecha por sus propias dependencias.

## Lectura independiente

Otro agente leyó completa la primera salida web el 14 de diciembre de 2026, también los textos latinos y castellanos, sin consultar las notas de composición. La revisión editorial no supone aprobación o dictamen humano. Las líneas se refieren a la primera salida.

1. Lenguaje de trabajo. Las líneas 11–19 procedentes de la plantilla web estaban en inglés y daban un orden contradictorio. Se corrigió la plantilla compartida. El orden empieza con la señal de la cruz y remite a la guía para la lectura y la meditación.
2. Tono defensivo. Sin reparos en el devocionario. Se conservó la breve aclaración final sobre su uso.
3. Voz católica. La continuidad de las oraciones se mantiene al remitir al texto común en su momento y al reservar la secuencia para el último día.
4. Claridad y oído. En la línea 21 se incorporó el aviso breve sobre la ortografía y las voces antiguas del himno y la secuencia. En la 311 se aclaró que la guía proporciona las citas y que la lectura se busca en la Biblia.

## Comprobación de salida

Se generaron las dos ediciones de lectura y los dos impresos. Al comparar los bloques de oración por su título en ambas salidas web coincidieron exactamente los catorce pares, con sus rótulos, textos y atribuciones. En el impreso se comprobó la sucesión de días, los dos cantos, las oraciones comunes de cierre y la presencia del aviso final. La lectura seguida de los bloques bilingües conserva cada texto íntegro. El formato de dos columnas en papel y la presentación consecutiva en pantalla no alteran su contenido.

Se extrajo además el texto íntegro de los PDF con pdftotext en orden de composición. Se normalizaron espacios, ligaduras y particiones tipográficas a final de línea. Cada una de las veintiocho oraciones de la edición web, catorce latinas y catorce españolas, apareció completa una sola vez en cada impreso. Se comprobaron las veintiuna páginas de la guía y las nueve del devocionario. Ambos pasaron la validación de esquema de contenido.
