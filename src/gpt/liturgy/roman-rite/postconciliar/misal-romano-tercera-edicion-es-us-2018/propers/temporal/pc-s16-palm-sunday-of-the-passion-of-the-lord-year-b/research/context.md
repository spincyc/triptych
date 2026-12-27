# Domingo de Ramos de la Pasión del Señor · Año B

## Identidad y calendario

El plan de producción del 27 de diciembre de 2026 autoriza los tres
documentos de GPT en español de los Estados Unidos para
`pc-s16-palm-sunday-of-the-passion-of-the-lord-year-b`. Modalidad
`rights-limited`. Homilía para una asamblea parroquial hispana de adultos.

El registro permanente de propios posconciliares asigna al domingo
`PC-S16`. El [registro de esta edición](../../../registry/README.md)
adopta [PC-S16-B](../../../registry/formula-dispositions.md) y consigna
la [celebración del 21 de marzo de 2027](../../../registry/occurrences-2027.md)
en el calendario general con el propio de los Estados Unidos. Los
identificadores P, S, E y M remiten a las filas correspondientes del
[único formulario común de PC-S16](../../shared/formularies/pc-s16-palm-sunday-of-the-passion-of-the-lord/propers/verified.md).
Rige el *Misal Romano*, tercera edición para las diócesis de los Estados
Unidos (2018), en el rito romano posconciliar. La regla
`REGISTER_FORMULARY` del Makefile resuelve el formulario para los tres
documentos. Conservar esa dependencia y los tres registros de la edición
en la investigación y la publicación.

Según el cómputo de `guidance/liturgy/calendar-computation.md`, el año
litúrgico abarca del 29 de noviembre de 2026 al 27 de noviembre de 2027.
El resto de dividir 2027 entre tres es dos. Se confirma el año B
solicitado. El ciclo ferial del Tiempo Ordinario no interviene. Pascua
cae el 28 de marzo. Siete días antes, el domingo 21, comienza la Semana
Santa. Es domingo de Cuaresma, de color rojo, precedencia I.2 según
las Normas universales 59 (Misal latino, PDF 70). Quedan abiertos el
calendario particular y las elecciones de la parroquia.

Se cotejaron las imágenes del [calendario de la USCCB de 2027](https://www.usccb.org/resources/2027cal.pdf#page=23),
pp. 5, 21 y 54 (PDF 7, 23 y 56, `usccb-pdf-d7997b57`). La p. 5 da
las fechas de Adviento y Pascua y fija el último domingo B el 21 de
noviembre. La p. 21 confirma la fecha, el color, los dos Evangelios de
entrada y las dos formas de la Pasión. La indicación del salterio II
corresponde al Oficio. El título de este estudio se toma de
[*Títulos litúrgicos*](https://www.usccb.org/resources/2027cal.pdf#page=56),
renglón posterior a los cinco domingos de Cuaresma, en la página del
pasaje registrado `titulos-liturgicos-domingos-de-cuaresma-y-del-tiempo-ordinario`.
Se usa solo el nombre individual conforme a `[celebration_titles]`.

## Fuentes de las lecturas

Se verificaron el 27 de diciembre de 2026 las huellas de los siguientes
testimonios y las del calendario.

- [*Ordo lectionum Missae*](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=80)
  (OLM), segunda edición típica de 1981, p. 26, imagen 80,
  `internet-archive-scan-pdf-ed4bc14e`. Los nn. 37 B y 38 B incluyen
  las opciones y la rúbrica final sobre la reducción de lecturas.
- [Lecturas de la USCCB en español del 21 de marzo](https://bible.usccb.org/es/bible/lecturas/032127.cfm),
  `lectionary-37-38-html-d794bd6b`, 73 411 bytes. Encabezamiento
  «Domingo de Ramos “De la pasión del Señor”», nn. 37/38 (HTML,
  líneas 654–656). En la línea 762 se acredita el *Leccionario*
  mexicano usado en los Estados Unidos, tomos I–III, Comisión Episcopal
  de Pastoral Litúrgica de la Conferencia Episcopal Mexicana, © 1987,
  quinta edición de septiembre de 2004. El salmo mexicano de la página
  puede diferir del que se cante localmente. Los números son los de
  la USCCB y el OLM. Falta cotejar la numeración del impreso mexicano.
- *Instrucción General del Misal Romano* (IGMR), adaptación para los
  Estados Unidos, en español, capítulos [II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2)
  y [VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7),
  `wayback-2026-10-07-chapter-ii-4bc66e8c` y
  `wayback-2026-06-13-chapter-vii-fd465f07`.

Para las partes de la Misa y las citas se sigue
`src/sources/inventories/liturgical-terms-es-us-v1.toml`.
Sal (Salmos) lleva el número de la Vulgata y entre paréntesis el
hebreo. Se usan Is (Isaías), Ez (Ezequiel), Mt (Mateo), Mc (Marcos),
Jn (Juan), Flp (Filipenses) y 1 Pe (primera carta de san Pedro).
«Antífona de la Comunión» es la convención del inventario.
Las referencias de líneas del cuadro remiten al HTML de la USCCB.

## Conmemoración antes de la Misa

Las tres formas son excluyentes. La elección del n.º 37 es independiente
de la del n.º 38. No se añade a la procesión de ramos la procesión
estacional de los domingos anteriores.

| Forma y momento | Unidades y condición |
| --- | --- |
| `procession` · reunión | P1 `hosanna` o canto adecuado, P2 `address` con señal de la cruz y saludo, P3 una de las dos bendiciones `blessing-jerusalem` o `blessing-faith`. |
| `entrance-gospel` · P4, también en S1 | Evangelio obligatorio en ambas formas. N.º 37 B (670–675), `entrance-mark` Mc 11, 1-10 o `entrance-john` Jn 12, 12-16. El primero termina antes de la visita al templo, el segundo con el recuerdo de los discípulos después de la glorificación. |
| `procession` · camino y llegada | P5 posible Homilía breve e invitación `invitation` o `invitation-short` con respuesta. P6a `branches`, P6b `garments`, P6c `hymn` u otros cantos permitidos. P7 `responsory` o canto adecuado. P8 y M1. |
| `solemn-entrance` | S1. Se mantienen P1–P4 con las mismas opciones. Se omiten P5 y P6. El canto de llegada admite P7 u otro adecuado. Se pasa a M1. |
| `simple-entrance` | E1, Antífona de entrada con su salmo u otro canto del mismo tema. Si no se canta, rige la recitación particular de E1. Continúan los ritos iniciales. El n.º 37 y la bendición de ramos no corresponden a esta forma. |

Para las condiciones de lugar y repetición, véase el n. 1 del
formulario común. Con `simple-entrance` rigen también las opciones
del Ordinario allí consignadas. La aspersión dominical puede sustituir
al acto penitencial (IGMR 51–52). Se distingue de la aspersión de P3.

## Misa

| Lugar | Unidad, cita y condición |
| --- | --- |
| Oración colecta | M1 `collect`, obligatoria. Se omite el Gloria (IGMR 53). |
| Primera lectura | `first-reading`, n.º 38, Is 50, 4-7 (676–682). Se detiene antes del desafío a los acusadores. |
| Salmo responsorial | `psalm`, n.º 38, Sal 21 (22), 8-9. 17-18a. 19-20. 23-24, respuesta del v. 2a (683–689). La segunda estrofa termina al contar los huesos. |
| Segunda lectura | `second-reading`, n.º 38, Flp 2, 6-11 (690–696). No incluye la exhortación del v. 5. |
| Aclamación antes del Evangelio | `acclamation`, n.º 38, Flp 2, 8-9 (697–703), con aclamación cuaresmal antes y después. La referencia visible y el texto prevalecen sobre el enlace que apunta al v. 6. Sin Aleluya ni secuencia. |
| Evangelio · Pasión | M2 y n.º 38 B (704–710). Obligatoria una de las dos formas. `passion-long`, Mc 14, 1–15, 47, desde la conspiración hasta las mujeres que observan el lugar de la sepultura. `passion-short`, Mc 15, 1-39, desde la reunión de madrugada hasta la confesión del centurión. |
| Después de la Pasión | M3. Homilía, posible silencio, Credo y oración universal. |
| Preparación de los dones | `offertory`, canto permitido, sin selección acreditada. |
| Oración sobre las ofrendas | M4 `offerings`, obligatoria. |
| Plegaria eucarística | M5 `preface`, Prefacio propio obligatorio con una plegaria compatible. |
| Antífona de la Comunión | M6 `communion`, también en el año B, salvo otra elección de canto. |
| Oración después de la Comunión | M7 `after-communion`, obligatoria. |
| Antes de la bendición final | M8 `prayer-over-people`, obligatoria. No consta despedida exclusiva. |

### Condiciones y alternativas

- **`reading-reduction`**. Se recomiendan vivamente las tres lecturas
  (IGMR 357 y rúbrica final de OLM 38). Solo en Misa con el pueblo,
  por motivos pastorales y atendiendo a la asamblea, el sacerdote
  puede conservar una sola lectura antes de la Pasión, Isaías o
  Filipenses. Si es necesario, cabe la Pasión sola, incluso breve.
  Sin lectura precedente falta la lectura a la que respondería el
  salmo. El n.º 38 no regula por separado el versículo en ese caso.
  Ninguna reducción altera el n.º 37.
- **`psalmody`**. Con una o dos lecturas previas se mantiene la
  salmodia (IGMR 61, 63). Se canta con respuesta o seguida. Si no
  puede cantarse se recita. Para el canto caben el responsorio del
  Gradual Romano, la salmodia correspondiente del Gradual Simple o una
  antífona con salmo de colección aprobada. Se excluye el himno como
  sustituto. El OLM 173–174, p. 97 (imagen 151), ofrece para Cuaresma
  una respuesta común y tres salmos cantados. Sal 50 (51), 3-4. 5-6a.
  12-13. 14 y 17 (R. cf. 3a), Sal 90 (91), 1-2. 10-11. 12-13. 14-15
  (R. cf. 15b) y Sal 129 (130), 1-2. 3-4ab. 4c-6. 7-8 (R. 7).
  Comprobar la presentación territorial de estas opciones.
- **`gospel-verse`**. Para el versículo cuaresmal cabe otro salmo
  o un tracto del Gradual (IGMR 62b). Cuando una sola lectura precede
  a la Pasión, se puede emplear el salmo con el versículo o el salmo
  solo. En ese caso, si no se canta el versículo, puede omitirse
  (IGMR 63b–c). El n.º 63 no trata de la Pasión sin lectura previa.
  El OLM, p. 129 (imagen 183), recoge ocho aclamaciones
  de Cuaresma. No se añaden los versículos feriales de esa página.
- **`passion` y `profession`**. El criterio para la extensión del
  Evangelio es pastoral (IGMR 360–362). Las dos formas españolas
  conservan Mc 15, 28 y señalan que se arrodillen todos y se guarde
  silencio después de la muerte, entre los vv. 37 y 38. Las dos
  incluyen el velo rasgado. Para la proclamación y las formas del
  Credo, véanse M2 y M3. En la Misa dominical con el pueblo solo cabe
  omitir la Homilía por causa grave (IGMR 66). Las intenciones de la
  oración universal quedan abiertas (IGMR 68–71).
- **`offertory` y `communion`**. El ofertorio, aun sin procesión,
  sigue la norma del canto de entrada (IGMR 48 y 74). La Comunión
  (87–89) admite la antífona del Misal o la del Gradual Romano con
  su salmo, la antífona y el salmo del Gradual Simple, una colección
  aprobada de salmos y antífonas u otro canto litúrgico adecuado y
  aprobado. Sin canto pueden recitar M6 los fieles o un lector. En
  último término lo hace el sacerdote después de comulgar y antes
  de distribuir la Comunión. Después de la distribución cabe silencio,
  un salmo, un himno u otro canto de alabanza.
- El [índice de la CMAA](https://media.churchmusicassociation.org/pdf/propers1974.pdf#page=3),
  PDF 3, `table-1d5f6da6`, señala *Deus, Deus meus* como tracto,
  *Christus factus est* como gradual e *Improperium exspectavit* como
  ofertorio. Es una guía secundaria. Queda por cotejar en los Graduales
  la posición de cada pieza y su extensión. No consta qué se cantará.
- **`proper-preface`**. El Canon romano y las plegarias II y III
  son compatibles con M5 (IGMR 365). La IV tiene prefacio fijo y
  queda excluida. Para las de la Reconciliación se mantiene la reserva
  del formulario común. No se determina una elección local.

## Biblia para el estudio

Félix Torres Amat, *Sagrada Biblia*, Barcelona, Montaner y Simón,
1883–1884. Se verificaron las huellas y la correspondencia del texto
por versículos con los miembros USFM de Emendatio (CC0 1.0) en la
edición `1883-barcelona-montaner-y-simon`. Se localizaron todos los
versículos de los pasajes siguientes. Las divisiones de la transcripción
se indican cuando afectan al corte.

| Unidad | Pasaje disponible y cautela |
| --- | --- |
| P1 | Mt 21, 9, aclamación dentro de la narración. Comparar el título de rey en Jn 12, 13. |
| N.º 37 | Mc 11, 1-10 y Jn 12, 12-16. En Mc 11, 1 Torres Amat menciona Betania y omite Betfagé. El v. 3 no promete expresamente la devolución del animal. El v. 8 menciona árboles donde la página española se refiere al campo. |
| P6a y P6b | Sal 23 (24), 1-10 desde el comienzo del canto tras el título, con las dos preguntas del v. 3. Sal 46 (47), 2-10. |
| E1 | Cf. Jn 12, 1. 12-13 y Sal 23 (24), 9-10. El v. 1 sitúa a Jesús en Betania. El v. 12 pasa al día siguiente. |
| N.º 38, primera lectura | Is 50, 4-7. |
| N.º 38, salmo | Sal 21 (22), 8-9. 17-18a. 19-20. 23-25a en Torres Amat. La exhortación al linaje de Israel abre el v. 25. Detenerse antes de la razón que la sigue. En 2a la versión incluye una petición de que Dios vuelva la mirada, ausente de la respuesta española. Conservar la referencia del Leccionario al distinguir la pregunta. |
| N.º 38, segunda lectura y versículo | Flp 2, 6-11 y 8-9. El versículo litúrgico incorpora la referencia a nosotros que no aparece en el v. 8 de la Biblia de estudio. |
| N.º 38, Pasión | Mc 14, 1-72 y 15, 1-47. La forma breve comprende los vv. 1-39 del capítulo 15, incluido el 28. En 14, 24 distinguir la mención de la nueva alianza y el alcance de la expresión sobre los destinatarios de la sangre en Torres Amat y la página española. En 14, 47 la identificación de Pedro entre paréntesis en Torres Amat no figura en la página del día. |
| M6 | Mt 26, 42, palabras de la oración. Distinguirlas de Mc 14, 36. |

También están disponibles los pasajes de Sal 50, 90 y 129 para la
salmodia común y Sal 50, 9, Ez 36, 25-26 y 1 Pe 1, 3-5 para la aspersión
en la entrada sencilla. La presencia del pasaje en la Biblia no da
el texto de una adaptación litúrgica.

Las tablas `scan-collation-6fcf70b4` y `scan-collation-f5fb50f1`, las
dos `scan-corrections` y las tres `verse-aliases` no resuelven las
diferencias de estos pasajes propios. Se cotejaron tres imágenes del
tomo III de Sevilla, AI158, según el índice `emendatio-bible-pages-3eac55e2`.

- Hoja 0021 (`5b39c84a`), cols. 15–16. Sal 21, 17 y 20 distinguen
  en cursiva «rabiosos» y «luego». El v. 23 destaca «santo». La col. 15
  confirma el corte en 25a. En la col. 16, Sal 23, 3 conserva tanto la
  subida al monte como la permanencia en el santuario.
- Hoja 0022 (`da42a3b8`), col. 17. Sal 23, 5-10 contiene los dos
  diálogos de las puertas. Los vv. 9-10 bastan para el salmo de E1.
- Hoja 0032 (`caf71bb9`), col. 33. En Sal 46, 4-6 van en cursiva
  «puso», «tanto» y «voces de». También se destaca el pronombre final de
  «cantadle» en el v. 8. La extraña forma «principios» del v. 10
  está en el impreso. Su nota 3 se refiere a reyes y menciona también
  la interpretación apostólica. Evitar una corrección silenciosa.

## Condiciones de uso y trabajo pendiente

Aplicar `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`.
Citar el número, la extensión y el enlace del día. Para las oraciones
solo se darán inicios latinos breves y descripciones originales en
español. No reproducir ni parafrasear de cerca el *Misal* o el
*Leccionario* en español. No componer ni traducir oraciones para rezarlas.
Al primer uso de la Escritura y de nuevo en el apéndice de alcance,
identificar a Torres Amat como Biblia de estudio de dominio público
y al *Leccionario* como texto de la proclamación.

Antes de citar, completar el cotejo de las demás páginas de Torres Amat
con el impreso y distinguir las glosas en cursiva que la transcripción
no marca. Registrar las fuentes y sus límites, incluidas las reservas
del formulario común. Para el estudio de la recepción y la cronología,
conservar las dos alternativas del n.º 37 y las dos del n.º 38, las
adaptaciones de las antífonas y la relación entre el salmo, la respuesta
y el grito de Mc 15, 34.
