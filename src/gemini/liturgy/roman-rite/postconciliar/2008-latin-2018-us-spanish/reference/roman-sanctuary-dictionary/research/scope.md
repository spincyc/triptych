# Alcance — Diccionario ilustrado del presbiterio romano posconciliar (es-US)

- **Raíz propietaria de la familia:** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary`
- **Perfil normativo:** `guidance/liturgy/postconciliar-pictorial-dictionaries.md` (junto con `guidance/editorial.md`, `guidance/the-shape.md`, `guidance/document-schemas.md`, `guidance/web-editions.md` y `guidance/liturgical-text-publication-policy.md`)
- **Clase y tipo de documento:** `pictorial-dictionary-postconciliar` / `liturgy-reference-v1`
- **Idioma de publicación:** `es-US` (español para las diócesis de los Estados Unidos de América; tratamiento de `ustedes`)
- **Fecha de vigencia:** `2026-12-26`

## Edición normativa, territorio y jurisdicción

1. **Edición típica latina universal:** *Missale Romanum*, *editio typica tertia* (decreto *Missale Romanum* de la Congregación para el Culto Divino y la Disciplina de los Sacramentos, 20 de abril de 2000; publicado en 2002, Typis Vaticanis) y su *reimpressio emendata* (2008, anunciada en *Notitiae* 44 [2008], nn. 503–504, pp. 367–388), incluida la *Institutio Generalis Missalis Romani* (IGMR).
2. **Edición territorial aprobada en español para los Estados Unidos y adaptaciones:** *Misal Romano, tercera edición*, para las diócesis de los Estados Unidos de América (confirmado por la Congregación para el Culto Divino y la Disciplina de los Sacramentos el 1 de julio de 2016, Prot. n. 170/14; texto base conjunto de la Conferencia de Obispos Católicos de los Estados Unidos [USCCB] y la Conferencia del Episcopado Mexicano, © 2014; textos propios y adaptaciones para los Estados Unidos, © 2017 USCCB; uso facultativo desde Pentecostés de 2018 y obligatorio desde el Primer Domingo de Adviento, 2 de diciembre de 2018), junto con la traducción estadounidense de la *Instrucción General del Misal Romano* (IGMR, © 2019 USCCB, con las adaptaciones estadounidenses confirmadas en 2010/2011 y las enmiendas incorporadas en 2021, Prot. n. 228/20 sobre el n. 54 y Prot. n. 394/21 / *Postquam Summus Pontifex* del 22 de octubre de 2021) y el motu proprio *Spiritus Domini* del papa Francisco (10 de enero de 2021, que reforma el c. 230 §1 del *Código de Derecho Canónico*).
3. **Derecho universal y particular posconciliar conexo:** *Codex Iuris Canonici* (1983), *Ordo lectionum Missae* (*editio typica altera*, 1981) y el *Leccionario* mexicano (Conferencia del Episcopado Mexicano) aprobado para su uso en las diócesis de los Estados Unidos, *Caeremoniale Episcoporum* (*editio typica*, 1984), *De sacra communione et de cultu mysterii eucharistici extra Missam* (1973), *Ordo benedicendi oleum* (1970), *Redemptionis Sacramentum* (25 de marzo de 2004), las *Normas para la distribución y recepción de la Sagrada Comunión bajo las dos especies en las diócesis de los Estados Unidos de América* de la USCCB (2002; revisadas en 2011; con la no renovación de octubre de 2006 del indulto sobre purificación de vasos) y la edición complementaria en **inglés** de la USCCB *Excerpts from the Roman Missal* (confirmado el 1 de marzo de 2017, Prot. n. 103/16; publicado en 2018; en español para los Estados Unidos no existe un volumen oficial paralelo bajo ese título, por lo que las parroquias emplean el *Misal Romano* completo de 2018 o ediciones de sede debidamente aprobadas conforme a IGMR 118a).
4. **Horizonte de comparación de 1962:** *Missale Romanum*, *editio typica* (1962) con las *Rubricae Generales Missalis Romani* (1960/1962), el *Ritus Servandus* y el *Caeremoniale Episcoporum* (1948), consultados estrictamente para el cotejo directo entre ediciones —nunca importados como derecho posconciliar vigente.

## Arquitectura de la familia de publicaciones

Un único inventario estructurado canónico en español (`shared/objects/**/*.toml`, 43 registros) y las diez láminas de grafito monocromo compartidas sin duplicación binaria desde `2008-latin-2011-us-english/reference/roman-sanctuary-dictionary/shared/artwork/graphite/*.png` alimentan mediante el validador y motor determinista `shared/generate_editions.py` la familia coordinada de hojas:

1. **`comprehensive/`** *(activa en esta entrega)* — Edición de referencia completa para adultos (40 objetos vigentes del presbiterio en 7 áreas funcionales + 3 formas posconciliares históricamente superadas en sección cronológica separada + aparato terminal completo).
2. **`altar-server/`** *(planificada en entrega siguiente)* — Diccionario visual para monaguillos.
3. **`sacristan/`** *(planificada en entrega siguiente)* — Diccionario visual para sacristanes.
4. **`general-reader/`** *(planificada en entrega siguiente)* — Diccionario visual para el lector general.

## Límites del corpus acotado

Este corpus inicial cubre cuarenta objetos nucleares de la Misa y ritos parroquiales estrechamente unidos a ella, junto con tres transiciones posconciliares históricamente superadas (1967–2011). Las categorías diferidas —insignias episcopales y pontificias, aparato propio del Triduo Pascual, mobiliario exequial y ritos especializados de ordenación y dedicación— constan explícitamente en `research/remaining-gaps.md` y se declaran en el Apéndice E de cada edición.

## Derechos, texto bíblico de estudio y carácter no oficial

Los libros litúrgicos posconciliares modernos (*Missale Romanum* de Libreria Editrice Vaticana, *Misal Romano, tercera edición* de la USCCB y la Conferencia del Episcopado Mexicano 2014/2017, *Leccionario* mexicano de la Conferencia del Episcopado Mexicano y la traducción estadounidense de la IGMR © 2019 USCCB) están protegidos por derechos de autor conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`. Toda la prosa de lectura es descripción analítica original en español sin reproducir textos litúrgicos protegidos, respetando las *Guidelines for the Publication of Liturgical Books* de la USCCB (2025). Todas las citas bíblicas literales en español siguen el texto de dominio público de Félix Torres Amat (*La Sagrada Biblia*, Barcelona: Montaner y Simón, 1883–1884) cotejado con la *Vulgata Clementina* como control textual latino, nunca presentadas como texto oficial del *Leccionario*. Las diez láminas de grafito monocromo son activos originales del proyecto bajo licencia CC BY 4.0. Esta obra es un instrumento de estudio y preparación, no un libro litúrgico oficial ni un acto eclesiástico.

## Estado de revisión y verificación (`2026-12-26`)

- **Revisiones frías independientes y remediación:** El `2026-12-26` se completaron dos revisiones frías ciegas independientes (auditoría de fuentes primarias, derecho litúrgico, derechos, Escritura y vínculos; y auditoría editorial en español, claridad de lectura, terminología `es-US` y accesibilidad) junto con la remediación íntegra de todos los hallazgos bloqueantes y de mejora (`B1`–`B6`, `A1`–`A8`, `E-B1`–`E-B9`, `E-A1`–`E-A5`), cuya trazabilidad completa consta en `research/cold-review.md` (`## Registro de disposición`).
- **Compilaciones visuales diferidas:** Las compilaciones consolidadas de PDF, edición web y verificación visual del sitio completo quedan diferidas a la pasada final consolidada del repositorio.
