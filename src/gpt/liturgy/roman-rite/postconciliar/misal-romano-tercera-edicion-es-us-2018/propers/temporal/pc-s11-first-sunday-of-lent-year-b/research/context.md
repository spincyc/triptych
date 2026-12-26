# I Domingo de Cuaresma · Año B

## Celebración del 14 de febrero de 2027

El plan de producción del 21 de diciembre de 2026 autoriza a GPT a preparar
en español de los Estados Unidos el estudio, la síntesis y la homilía para
`pc-s11-first-sunday-of-lent-year-b`. La modalidad es `rights-limited`.
La homilía se dirige a una asamblea parroquial hispana de adultos.

El registro posconciliar (`guidance/liturgy/postconciliar-propers-registry.md`)
asigna al domingo la identidad `PC-S11`. El [registro de la edición](../../../registry/README.md)
adopta la [clave `PC-S11-B`](../../../registry/formula-dispositions.md)
y la [fecha del calendario estadounidense](../../../registry/occurrences-2027.md).
Rigen el calendario romano general y el propio de los Estados Unidos.
El domingo de Cuaresma, de color morado, ocupa el lugar I.2 de la tabla de
precedencia de las Normas universales. Cede la memoria de los santos Cirilo
y Metodio (III.10).

El 26 de diciembre de 2026 se comprobaron de nuevo las huellas SHA-256
del calendario íntegro y de la extracción de la página española (líneas
0–85) contra las [adquisiciones](acquisitions.md). Se leyó la capa de
texto del [calendario de la USCCB para 2027](https://www.usccb.org/resources/2027cal.pdf#page=20)
(`usccb-pdf-d7997b57`), pp. 5, 18 y 54 (PDF 7, 20 y 56). El año litúrgico
va del 29 de noviembre de 2026 al 27 de noviembre de 2027. El último
domingo del ciclo es el 21 de noviembre. El resto de dividir 2027 entre tres
es dos. Corresponde el año B, tanto el solicitado como el prescrito.
El ciclo ferial I del Tiempo Ordinario no interviene en este domingo.
La Pascua del 28 de marzo fija el Miércoles de Ceniza el 10 de febrero
y este domingo 42 días antes de Pascua. Véase
`guidance/liturgy/calendar-computation.md`. La primera cifra de la serie
de domingos de Cuaresma en *Títulos litúrgicos*, p. 54, da el nombre
«I Domingo de Cuaresma» (pasaje
`titulos-liturgicos-domingos-de-cuaresma-y-del-tiempo-ordinario`).
Coincide con el encabezado de la [página española de la USCCB](https://bible.usccb.org/es/bible/lecturas/021427.cfm).

## Libros y partes de la Misa

Rigen el *Misal Romano*, tercera edición para las diócesis de los Estados
Unidos, obligatorio desde el 2 de diciembre de 2018, y el *Leccionario*
mexicano empleado en español en los Estados Unidos. La USCCB identifica
los volúmenes I–III de la Comisión Episcopal de Pastoral Litúrgica de la
Conferencia Episcopal Mexicana, quinta edición de septiembre de 2004.
El n.º 23 identifica la serie del día en la USCCB. Falta cotejar el
impreso mexicano y el propio en el libro de altar estadounidense en español.

Las referencias al Misal remiten a las filas correspondientes del
[único formulario común de los tres ciclos](../../shared/formularies/pc-s11-first-sunday-of-lent/propers/verified.md),
que conserva el cotejo de las oraciones y antífonas. Este archivo y los
tres registros de la edición constan en [las dependencias](review-dependencies.toml).
La regla `REGISTER_FORMULARY` del Makefile resuelve ese mismo formulario
para los tres documentos. Para las lecturas se volvió a leer la extracción
registrada de la página del día (`lectionary-23-web-text-95c0110c`, líneas
13–70). Se cotejaron las citas de la página española con la imagen del
*Ordo lectionum Missae* (OLM), segunda edición típica de 1981, p. 19
(PDF 73 de `internet-archive-scan-pdf-ed4bc14e`), n.º 23, año B.
En la misma página figuran el n.º 22 para el año A y el n.º 24 para
el año C. Del n.º 22 se toma solo el versículo antes del Evangelio.
El n.º 23 no ofrece forma breve ni otra serie de lecturas.

Los nombres siguen `src/sources/inventories/liturgical-terms-es-us-v1.toml`.
Se emplean Gn (Génesis), Sal (Salmos), Is (Isaías), Ez (Ezequiel),
Mt (Mateo), Mc (Marcos), Lc (Lucas) y 1 Pe (primera carta de san Pedro).
Los salmos llevan primero el número de la Vulgata y entre paréntesis
el hebreo. «Antífona de la Comunión» es la convención del inventario.
«Oración sobre el pueblo» identifica la última oración del formulario.

El [inventario completo](../instance/manifest.md#inventario) distingue
las alternativas de cada lugar. El cuadro siguiente recoge la Misa según
el Misal y el Leccionario. Para el canto, las filas 1a–1b, 4a–4c, 6a–6d,
8–8a y 11b–11c del inventario precisan los pasajes, páginas y versículos
del *Graduale Romanum* (Solesmes, 1979, pp. 71–77) y del *Graduale simplex*
(reimpresión de 2007, pp. 60 y 90–96). Las [rúbricas de los cantos](../propers/verified.md#cantos-propios)
distinguen la selección de versos procesionales, los salmos entre lecturas
y los tractos. No se presume que una parroquia haya elegido alguno.

| Lugar | Locus y condición |
| --- | --- |
| Antífona de entrada | Misal, entrada, cf. Sal 90 (91), 15-16. Su uso depende del canto. |
| Ritos iniciales | Acto penitencial o aspersión dominical. Se omite el Gloria. |
| Oración colecta | Misal, colecta del domingo, obligatoria. |
| Primera lectura | N.º 23, Gn 9, 8-15, obligatoria (líneas 23–27). |
| Salmo responsorial | N.º 23, Sal 24 (25), 4bc-5ab. 6-7bc. 8-9, respuesta cf. 10 (líneas 28–46). Obligatorio, con las opciones de canto indicadas abajo. |
| Segunda lectura | N.º 23, 1 Pe 3, 18-22, obligatoria (líneas 47–51). |
| Aclamación antes del Evangelio | N.º 23, Mt 4, 4 (líneas 52–60). Versículo cantado entre las aclamaciones de Cuaresma. El OLM remite al n.º 22 para Mt 4, 4b. Se omite el Aleluya. Sin secuencia. |
| Evangelio | N.º 23, Mc 1, 12-15, obligatorio (líneas 61–66). Incluye el comienzo de la predicación en Galilea. |
| Después del Evangelio | Homilía, Credo niceno-constantinopolitano o de los Apóstoles y oración universal (IGMR 65–71, Ordinario 18–19). Si se celebra la elección, véase la variante ritual. |
| Preparación de los dones | Canto permitido. El formulario no asigna antífona de ofertorio. |
| Oración sobre las ofrendas | Misal, oración del domingo, obligatoria. |
| Prefacio | Misal, *De tentatione Domini*, propio y obligatorio. Plegaria eucarística compatible, sin inserción propia del domingo. |
| Antífona de la Comunión | Misal, una de dos si se usa esta fuente. Primera opción, Mt 4, 4. Segunda opción, cf. Sal 90 (91), 4. |
| Oración después de la Comunión | Misal, oración del domingo, obligatoria. |
| Oración sobre el pueblo | Misal, oración propia obligatoria antes de la bendición. Despedida sin fórmula exclusiva del día. |

La referencia de la respuesta en la página española coincide con el
«cf. 10» del OLM. Sin embargo, la petición de que el Señor muestre sus
caminos corresponde por el sentido al v. 4. El v. 10 habla de la
misericordia y la verdad de sus caminos, como la respuesta latina.
Conservar la referencia impresa y esta diferencia. La USCCB advierte en
la línea 70 que publica el salterio mexicano y que una parroquia puede
usar otra versión. No consta qué respuesta se cantará.

## Variantes sin elección local documentada

El 26 de diciembre se volvieron a consultar los capítulos II y VII de la
*Instrucción General del Misal Romano* (IGMR) en español para los Estados Unidos
(`2019-spanish-us-usccb-web`), las imágenes del OLM (pp. 19 y 97) y
la capa de texto del *Missale Romanum*, tercera edición típica de 2002.
El [registro de variantes](../propers/verified.md#opciones-y-condiciones)
indica qué opciones dependen del rito elegido.

- `station-procession` (conditional, *Tempus Quadragesimae* 1). Para
  la procesión estacional, la rúbrica latina (PDF 122) remite a las
  oraciones de la Cruz (pp. 1161–1162 del impreso), por el perdón de
  los pecados (pp. 1139–1140), por la Iglesia, en especial la local
  (pp. 1079–1080), o a una oración sobre el pueblo. Durante la procesión
  se cantan las letanías de los santos. Al llegar al altar se omiten
  los ritos iniciales y, si conviene, el Señor, ten
  piedad. Se conserva la colecta del domingo.
- `entrance-chant-choice` y `communion-chant-choice` (conditional,
  IGMR 48 y 87). Se puede cantar la antífona del Misal o la del Gradual
  Romano con su salmo, la antífona y el salmo del Gradual Simple, un canto
  de otra colección de salmos y antífonas aprobada u otro canto litúrgico
  adecuado con la debida aprobación. Sin canto se recita la antífona del
  Misal. El sacerdote puede adaptar la de entrada como monición.
  `communion-antiphon` (appointed alternative) distingue las dos opciones
  del Misal. Terminada la distribución, cabe el canto de alabanza (IGMR 88).
- `preparation-chant-choice` (permitted, IGMR 74). El canto de
  ofertorio sigue las normas de la entrada. Cabe aun sin procesión de dones.
- `sprinkling` (ritual substitution, IGMR 51 y nota 56). La nota remite
  al apéndice III de la edición estadounidense. Para las opciones se
  consultó el apéndice II latino, nn. 1–6. Después del saludo,
  se invita a orar y se elige una de las dos bendiciones del agua para
  fuera del Tiempo Pascual. Se puede bendecir y añadir sal según
  la costumbre o las circunstancias. Durante la aspersión, Sal 50 (51), 9,
  Ez 36, 25-26, himno inspirado en 1 Pe 1, 3-5 u otro canto adecuado.
  Sigue la oración en la sede.
- `psalm-sung-choice` (conditional, IGMR 61). Salmo responsorial o seguido,
  recitado si no se puede cantar. Para el canto caben el gradual romano,
  el Gradual Simple según sus rúbricas de Cuaresma o antífona y salmo de
  una colección aprobada. El OLM, nn. 173–174, p. 97 (PDF 151), ofrece
  para Cuaresma una respuesta común (n.º 173, *Tempore Quadragesimae*)
  y tres salmos cantados (n.º 174). Son Sal 50
  (51), 3-4. 5-6a. 12-13. 14. 17 (R. cf. 3a), Sal 90 (91), 1-2. 10-11.
  12-13. 14-15 (R. cf. 15b) y Sal 129 (130), 1-2. 3-4ab. 4c-6. 7-8
  (R. 7). Verificar la presentación en los libros territoriales.
- `acclamation-chant-choice` (conditional, IGMR 62b–63). En lugar del
  versículo cabe otro salmo o tracto del Gradual. Hay dos lecturas antes
  del Evangelio. No se aplica la reducción prevista para una sola.
- `election` (conditional). El apartado «Elección o inscripción del nombre»
  del formulario común y la disposición de la edición conservan la Misa
  dominical. De celebrarse el rito después de la homilía, comprobar en
  el *Ritual de la iniciación cristiana de adultos* estadounidense la
  presentación de los catecúmenos, el testimonio de los padrinos, la
  manifestación de la voluntad, la inscripción, la elección, las
  intercesiones y la oración por los elegidos, su despedida o permanencia
  y la continuación de la Misa. Falta el cotejo directo de esos textos y
  de sus opciones en español. Quedan fuera la Misa ritual para otro día
  y los escrutinios de los domingos III a V con sus lecturas del año A.
- `preface-eucharistic-prayer` (required, IGMR 365). Se mantiene el
  prefacio propio con el Canon romano o las plegarias II o III. La IV
  tiene prefacio fijo y queda excluida. Para las dos de la Reconciliación,
  la rúbrica latina (PDF 390) admite en Cuaresma otros prefacios
  relativos a la penitencia y la conversión. Falta confirmar en la
  edición estadounidense la aplicación de esa rúbrica al prefacio de
  este domingo. El índice de Catholic Book Publishing (p. 6*) remite
  a las pp. 607 y 615 para esas plegarias.

## Textos de estudio y comprobaciones pendientes

Conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`,
incluido el apartado `celebration_titles`, se emplea el nombre de la
celebración y se remite al número, las citas y la página española del
día. Las oraciones se identifican por su inicio latino y una descripción
en español. Se excluyen la reproducción y la paráfrasis cercana del Misal
y del Leccionario en español y toda traducción sustitutiva para rezar.

La *Sagrada Biblia* de Félix Torres Amat, Barcelona, Montaner y Simón,
1883–1884, transcripción de Emendatio (CC0), es un texto de estudio de
dominio público. Advertirlo donde aparezca por primera vez y en el
apéndice de alcance, indicando que el *Leccionario* rige la proclamación.

Se localizaron en `src/sources/bibles/torres-amat/chapters/` todos los
versículos de Gn 9, 8-15, Sal 24 (25), 4-10, 1 Pe 3, 18-22, Mt 4, 4,
Mc 1, 12-15 y Sal 90 (91), 4. 15-16. Para los cantos de los dos graduales
se comprobó también la disponibilidad de Is 58, 9, Lc 8, 10, Mt 6, 3,
Sal 5 (5), 2-9. 12-13, Sal 40 (41), 5-10. 13, Sal 50 (51), 3-5,
Sal 90 (91), 1-16 y Sal 121 (122), 1-9. También hay texto para los
pasajes de la aspersión y los tres salmos comunes. No falta ningún versículo
del día. Las referencias parciales y las adaptaciones no autorizan a
atribuir al canto el versículo entero. En Sal 24 (25), 4 y 7, distinguir
las peticiones de la segunda parte de cada versículo de las cláusulas
anteriores. En Mc 1, 13, distinguir la mención de las noches en Torres
Amat de la lectura del día.

El 26 de diciembre se comprobó la presencia de los 92 versículos distintos
en los 16 capítulos que contienen estos pasajes, incluidas las opciones
comunes. Para el cotejo con las imágenes de Sevilla, los cortes y las
cursivas, véanse el [informe](scope.md#uso-de-las-fuentes) y las
[fichas de las citas](renderings.toml). Quedan por confrontar las
variantes del ritual y las rúbricas con los libros territoriales donde
sea posible. Conservar los límites de las fuentes allí donde falte el impreso.
