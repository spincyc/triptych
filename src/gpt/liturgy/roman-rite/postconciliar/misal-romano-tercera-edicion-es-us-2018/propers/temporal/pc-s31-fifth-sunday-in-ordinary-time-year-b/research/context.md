# V Domingo del Tiempo Ordinario · Año B · 7 de febrero de 2027

La autorización de GPT del 21 de diciembre de 2026 en
`guidance/liturgy/propers-production-plan.md` comprende esta edición
`es-US` para los Estados Unidos. El estudio, la síntesis y la homilía para
la asamblea parroquial hispana de adultos comparten una sola investigación.
Corresponde la modalidad `rights-limited`.

## Celebración y libros

El [calendario de la USCCB de 2027](https://www.usccb.org/resources/2027cal.pdf#page=56),
*Títulos litúrgicos*, «Tiempo Ordinario», p. 54 (PDF 56), da la forma
**V Domingo del Tiempo Ordinario**. Se leyó la página en el archivo
`usccb-pdf-d7997b57` de
`edition.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027`.
Se cotejó también el pasaje registrado de esa edición,
`titulos-liturgicos-domingos-de-cuaresma-y-del-tiempo-ordinario`. Para
emplear el título individual rige la sección `[celebration_titles]`
de `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`.

El [7 de febrero](https://www.usccb.org/resources/2027cal.pdf#page=19),
p. 17 (PDF 19), figura como domingo V, verde, n.º 74. Rigen el calendario
general y el propio de los Estados Unidos, sin desplazamiento nacional
(NUALC, n. 59, II.6). No consta calendario particular de diócesis,
instituto, parroquia o iglesia. El ciclo dominical pedido coincide con
el vigente. Según `guidance/liturgy/calendar-computation.md`, 2027 deja
resto 2 al dividirlo por tres. El año B abarca del 29 de noviembre de 2026
al 27 de noviembre de 2027. El cuadro de ciclos, p. 5 (PDF 7), da como
último domingo el 21 de noviembre. El ciclo ferial I es independiente y
no se aplica aquí.

El Bautismo del Señor, 10 de enero, ocupa el lugar del primer domingo.
Del 17 de enero al 7 de febrero se suceden los domingos II a V. El 10 de
febrero comienza la Cuaresma. Entre Pentecostés, 16 de mayo, y Cristo Rey,
21 de noviembre, median 27 semanas. El lunes 17 de mayo se reanuda el
Tiempo Ordinario en la semana VII (34 menos 27). Se omite la VI.

El registro común `guidance/liturgy/postconciliar-propers-registry.md`
asigna al domingo V el identificador `PC-S31`. La [edición](../../../registry/README.md)
adopta [`PC-S31-B`](../../../registry/formula-dispositions.md),
`pc-s31-fifth-sunday-in-ordinary-time-year-b`, para la
[fecha solicitada](../../../registry/occurrences-2027.md). El *Misal
Romano*, tercera edición para las diócesis de los Estados Unidos (2018),
tiene un solo [formulario de la semana V](../../shared/ordinary-time/weeks/05/propers/verified.md)
para los tres ciclos (31 menos 26). Sus claves identifican abajo cada
oración y antífona. Solo ese registro conserva el cotejo del Misal.
El formulario y los tres registros de la edición deben figurar entre las
dependencias de la publicación y del Makefile.

## Inventario de la Misa dominical

La [página española de la USCCB](https://bible.usccb.org/es/bible/lecturas/020727.cfm)
lleva el encabezamiento «V Domingo Ordinario» y el n.º 74
(`lectionary-74-web-text-fb867210`, líneas 20–81). El aviso atribuye
los textos a los *Leccionarios* I–III de la Conferencia Episcopal Mexicana,
quinta edición de septiembre de 2004. Rige el *Leccionario* mexicano en
su uso estadounidense. El número corresponde a la página y al *Ordo
lectionum Missae* (OLM), segunda edición típica, 1981, n.º 74, p. 49
(PDF 103, `internet-archive-scan-pdf-ed4bc14e`). Se leyeron el extracto
español y la imagen latina. Queda pendiente cotejar los volúmenes mexicanos
impresos. Por motivos de permisos la página ofrece el salterio de México.
Puede variar el que se emplee en una parroquia.

Los nombres y siglas siguen `src/sources/inventories/liturgical-terms-es-us-v1.toml`.
Se citan el libro de Job (Job), los Salmos (Sal), la primera carta a los
Corintios (1 Cor) y los Evangelios según san Mateo (Mt), san Marcos (Mc)
y san Lucas (Lc). Los salmos llevan el número de la Vulgata y entre
paréntesis el hebreo.

| Lugar | Texto y condición |
| --- | --- |
| Antífona de entrada | `entrance`, Sal 94 (95), 6-7. Condicionada al canto de entrada. |
| Ritos iniciales | Acto penitencial o aspersión dominical en su lugar (IGMR, n. 51). Gloria obligatorio. |
| Oración colecta | `collect`, obligatoria. |
| Primera lectura | N.º 74, Job 7, 1-4. 6-7. Obligatoria, sin el v. 5. |
| Salmo responsorial | N.º 74, Sal 146 (147), 1-2. 3-4. 5-6. Respuesta indicada, cf. 3a. Salmo obligatorio. Véase la diferencia de orden abajo. |
| Segunda lectura | N.º 74, 1 Cor 9, 16-19. 22-23. Obligatoria, sin los vv. 20-21. |
| Aclamación antes del Evangelio | N.º 74, Aleluya, Mt 8, 17. El versículo toma la cita profética, sin su introducción narrativa. Se canta. No hay secuencia. |
| Evangelio | N.º 74, Mc 1, 29-39. Obligatorio. Ninguna de las tres lecturas ofrece forma breve. |
| Tras el Evangelio | Homilía y Credo obligatorios. Símbolo niceno-constantinopolitano o apostólico. Sigue la oración universal. |
| Preparación de los dones | Se permite canto de ofertorio. No se asigna antífona en el formulario del Misal. |
| Oración sobre las ofrendas | `offerings`, obligatoria. |
| Prefacio y plegaria eucarística | Prefacio obligatorio. Alternativas `sunday-i` a `sunday-viii` o el propio de la plegaria según la norma de abajo. Sin inserción propia del domingo V. |
| Antífona de la Comunión | Según la opción de canto. El Misal ofrece `communion-psalm`, cf. Sal 106 (107), 8-9, o `communion-matthew`, Mt 5, 5-6. Se elige una sola. |
| Oración después de la Comunión | `after-communion`, obligatoria. |
| Conclusión | Sin bendición ni despedida propias. Cabe la bendición ordinaria, una solemne del Tiempo Ordinario o una oración sobre el pueblo. |

**Salmo.** La referencia de la página (líneas 42–43) coincide con la del
OLM. Las estrofas españolas (líneas 44–58) siguen por contenido los vv.
1-2, 3 y 6, 4-5. La respuesta invita a alabar como al comienzo del v. 1,
aunque la rúbrica remite a 3a. El OLM vincula la respuesta a la curación
del v. 3 y admite también el Aleluya como respuesta. La página española
solo presenta una respuesta. Conservar la diferencia hasta comprobar el
impreso. Tampoco se corregirá por conjetura la anomalía «visa» de la
línea 27 de Job.

## Opciones sin elección local documentada

Se consultaron los capítulos [II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2),
[IV](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-4)
y [VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7)
de la *Instrucción General del Misal Romano* estadounidense (IGMR,
capturas `4bc66e8c`, `c86bfa00` y `fd465f07`).

- IGMR, nn. 48, 74 y 87. En la entrada y la Comunión se admite la
  antífona del Misal, la del Gradual Romano con su salmo, el canto del
  Gradual Simple del tiempo o las otras colecciones y cantos aptos
  aprobados por la conferencia episcopal o el obispo diocesano. Sin canto
  se recita la antífona del Misal. En la entrada el sacerdote puede
  adaptarla como monición. En el ofertorio se siguen las normas del
  canto de entrada.
- IGMR, nn. 61–63 y 357. El salmo puede cantarse con respuesta o seguido,
  y se recita si no puede cantarse. Para el canto se permiten los salmos
  comunes del tiempo, el gradual, las opciones del Gradual Simple y las
  colecciones de salmos aprobadas. El Aleluya lleva versículo del
  Leccionario o del Gradual. Con dos lecturas antes del Evangelio no
  corresponde la reducción del n. 63.
- IGMR, n. 365, y formulario común. Las plegarias I y III toman uno de
  los ocho prefacios dominicales. La II admite el suyo o uno dominical.
  La IV conserva siempre el suyo. No consta elección de plegaria ni de
  prefacio ni otro contexto ritual.

El *Graduale Romanum* (Solesmes, 1979, `gr1974-36b3038c`), pp. 271–274,
ofrece para la semana V la entrada *Venite*, Sal 94 (95), 6-7 y 1,
el gradual *Tollite hostias*, Sal 95 (96), 8-9 con Sal 28 (29), 9,
el Aleluya *Laudate Dominum*, Sal 116 (117), 1, y el ofertorio
*Perfice*, Sal 16 (17), 5-7. La Comunión general *Introibo*, Sal 42 (43),
4, lleva versículos de ese salmo. Para el domingo B se remite a
*Multitudo languentium*, p. 471 (PDF 469), adaptación de Lc 6, 17-19
con Sal 33 (34), 2. 6. 16. 18-21. 23. Son posibilidades de canto.
El Evangelio de la Misa sigue siendo el de Marcos.

Los *Praenotanda* del Gradual Romano (nn. 13, 17 y 22–23) dejan
elegir la salmodia de la Comunión. El asterisco señala una propuesta.
El *Graduale simplex* (reimpresión de 2007, nn. 19–21 e índice, p. 513)
permite combinar cantos de ocho formularios del tiempo, pp. 215–252.
Con dos lecturas antes del Evangelio se conservan los dos lugares de
canto entre lecturas. En la Comunión se puede emplear el Sal 33 (34).
Ninguna de las ocho series es propia de este domingo.

## Texto de estudio y cotejo

Los derechos del Misal y del Leccionario excluyen aquí reproducir el
texto litúrgico español o reconstruirlo por paráfrasis. Para las oraciones
se usarán solo el comienzo latino de la edición típica y una descripción
en español de la petición. No se redactará ni traducirá oración vocal.

Al primer uso y en el apéndice de alcance se identificará la Biblia de
Félix Torres Amat (Barcelona, Montaner y Simón, 1883–1884, transcripción
CC0 de Emendatio) como texto de estudio de dominio público. La proclamación
se rige por el Leccionario. Se comprobaron las huellas de los archivos
`verse-text` 20, 21, 47, 48 y 53 y las filas de los ocho pasajes.

| Pasaje disponible en Torres Amat | Imagen para el cotejo |
| --- | --- |
| Sal 94 (95), 6-7 | AI158, hoja 54. Respetar el límite de la entrada dentro del v. 7. |
| Job 7, 1-4. 6-7 | AI157, hoja 275 |
| Sal 146 (147), 1-6, incluido 3a | AI158, hoja 73 |
| 1 Cor 9, 16-19. 22-23 | AI159, hoja 220 |
| Mt 8, 17 | AI159, hoja 21 |
| Mc 1, 29-39 | AI159, hoja 51 |
| Sal 106 (107), 8-9 | AI158, hoja 59 |
| Mt 5, 5-6 | AI159, hoja 16. En esta edición el llanto corresponde al v. 5 y la mansedumbre al v. 4. |

No falta ningún versículo de los pasajes señalados. Hay también filas
para los salmos y para Lc 6, 17-19 del Gradual (libros 21 y 49). El
[cotejo de las ocho hojas](scope.md) detalla las cursivas y las
diferencias con la proclamación. Los demás pasajes del Gradual se tratan
por sus referencias, sin transcribirlos. Queda pendiente la consulta
directa del libro de altar estadounidense y del Leccionario impreso.
La [interpretación](interpretations.md) distingue la relación de Job
con el Evangelio de las series semicontinuas de Marcos y de la carta.
Las oraciones comunes a los tres ciclos requieren un argumento propio.
