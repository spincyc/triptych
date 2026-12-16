# Bautismo del Señor, ciclo B, 10 de enero de 2027

## Celebración en las diócesis de los Estados Unidos

El [calendario de 2027 de la USCCB](https://www.usccb.org/resources/2027cal.pdf#page=56)
da el nombre «Bautismo del Señor» en *Títulos litúrgicos*, p. 54 del impreso,
p. 56 del PDF. Se reutiliza el pasaje registrado
`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`.
El encabezamiento de las [lecturas en español](https://bible.usccb.org/es/bible/lecturas/011027.cfm)
es «Fiesta del Bautismo del Señor».

El año litúrgico va del 29 de noviembre de 2026 al 27 de noviembre de 2027.
El resto de dividir 2027 por tres es dos. El ciclo pedido y el que corresponde
son B. El calendario (pp. 5, 14–15, PDF 7, 16–17) confirma la serie de domingos
del 29 de noviembre al 21 de noviembre, la Epifanía el 3 de enero y el Bautismo
el domingo 10, fiesta de blanco que cierra el tiempo de Navidad (NUALC, nn. 6,
33, 38 y 59, tabla II.5). No corresponde la variante de lunes con una sola
lectura antes del Evangelio ni hay formulario distinto de vigilia. El ciclo
ferial I, por ser 2027 impar, se aplica desde el lunes 11 en la primera semana
del tiempo ordinario. No consta calendario particular.

El plan de producción autoriza esta edición de GPT el 15 de diciembre de 2026.
Se adopta `PC-S10-B` de `PC-S10`, identidad
`pc-s10-baptism-of-the-lord-year-b`, en el [registro de la edición](../../../registry/README.md),
con su [disposición](../../../registry/formula-dispositions.md) y su
[fecha](../../../registry/occurrences-2027.md). El único titular de las oraciones
y antífonas del *Misal Romano*, tercera edición estadounidense en español
(2018), es el [formulario común](../../shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md).
Sus filas resuelven las referencias del Misal en la tabla. El Makefile incluye
el registro y el titular mediante `POSTCONCILIAR_ES_US_REGISTRY` y
`REGISTER_ES_US_FORMULARY`.

## Textos y alternativas en orden de celebración

Rige el *Leccionario* mexicano en uso en los Estados Unidos. El n.º 21 es el
de la página de la USCCB, que atribuye sus textos a los *Leccionarios* I–III,
quinta edición de septiembre de 2004. El [*Ordo lectionum Missae* de 1981](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=69)
(OLM, n.º 21, pp. 15–16) y el calendario distinguen la serie común
(`common-readings`) y la facultativa del ciclo B (`year-b-readings`).
La USCCB indica cada opción en su lugar. El estudio conserva esas agrupaciones
sin decidir si cabe combinar opciones. Ambas incluyen dos lecturas antes del
mismo Evangelio (IGMR, nn. 357 y 362). La elección de colecta (`collect-choice`) es independiente.

GR designa el [*Graduale Romanum* de Solesmes, 1979](https://archive.ccwatershed.org/media/pdfs/14/03/03/10-57-11_0.pdf#page=59),
pp. 59–61, y GS el [*Graduale simplex*, segunda edición típica, reimpresión de 2007](https://media.churchmusicassociation.org/books/graduale_simplex.pdf#page=94),
p. 81. El GS remite a la Epifanía con tres cambios. Las páginas son las
impresas. Los salmos llevan la numeración de la Vulgata y entre paréntesis
la hebrea. Se siguen los nombres y siglas de `liturgical-terms-es-us-v1.toml`:
Salmos (Sal), Isaías (Is), Mateo (Mt), Marcos (Mc), Juan (Jn), Hechos de los
Apóstoles (Hch), Gálatas (Gál) y primera carta de san Juan (1 Jn).

[Inventario ordenado con referencias y estados](../instance/manifest.md#inventario).

## Opciones rituales

La *Instrucción General del Misal Romano* para los Estados Unidos (IGMR,
[cap. II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2),
[cap. IV](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-4)
y [cap. VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7))
rige estas opciones. No se atribuye a la parroquia una elección de cantos,
colecta, rito o plegaria.

- `entrance-chant-choice` y `communion-chant-choice` (conditional, nn. 48 y
  87). Puede cantarse la antífona del Misal, la del GR con su salmo, la
  provisión del GS, un canto de otra colección de salmos y antífonas o un
  canto litúrgico adecuado. Las dos últimas vías requieren aprobación de
  la conferencia episcopal o del obispo diocesano. Sin canto, la antífona
  del Misal corresponde a los fieles, a algunos de ellos, a un lector o, en
  su defecto, al sacerdote. Este puede adaptar la de entrada como introducción
  y dice la de la Comunión después de comulgar y antes de distribuirla.
  En la presentación de los dones, `preparation-chant-choice` (permitted,
  n. 74), rigen las normas del canto de entrada. Para la antífona de
  Comunión de Gál 3, 27, el GR propone el Sal 28 (29). El asterisco permite
  escoger otro, por ejemplo el Sal 33 (34) (p. 61 y *Praenotanda*, p. 12,
  nn. 22–23). El GS permite también el Sal 33 (34) en la Comunión de
  cualquier día (*Praenotanda*, p. XII, n. 21).
- En la entrada, el ofertorio y la Comunión del GS se canta la antífona
  con uno o más versos. Cabe escogerlos y omitir algunos de los propuestos
  con tal de conservar el sentido completo (*Praenotanda*, p. XI, n. 19).
- `sprinkling` (ritual substitution, IGMR, n. 51). La nota 56 en español
  remite al apéndice III, pp. 1331 y siguientes. En el Misal latino de 2002
  se comprobó el apéndice II, nn. 1–6 (PDF pp. 777–781). Tras el saludo
  puede sustituirse el acto penitencial por la aspersión dominical. En el
  rito latino, a la invitación sigue una de las dos bendiciones
  del agua previstas fuera de Pascua. Puede añadirse sal bendecida donde lo
  aconsejen las circunstancias o la costumbre. Se canta Sal 50 (51), 9,
  Ezequiel (Ez 36, 25-26), el himno inspirado en la primera carta de san Pedro
  (cf. 1 Pe 1, 3-5) u otro canto apto. El sacerdote concluye en la sede.
  El Gloria es obligatorio.
- `psalm-sung-choice` (conditional, n. 61). Cabe cantar el salmo con respuesta
  o de modo directo, o recitarlo si no se puede cantar. Para el canto se permiten
  también el gradual del GR, el salmo del GS, antífona y salmo de una
  colección aprobada y las opciones comunes del tiempo. La IGMR remite a
  las normas de los propios graduales. Este domingo hay dos lecturas antes
  del Evangelio y estamos fuera de Cuaresma y del tiempo pascual. Tras la
  primera, el GS propone el salmo responsorial, Sal 71 (72) (*Praenotanda*,
  p. XI, n. 20, 1 y pp. 77–78, 81).
  El OLM, nn. 173–174, p. 97 (PDF 151), ofrece para Navidad una respuesta
  común y Sal 97 (98), 1. 2-3ab. 3cd-4. 5-6, respuesta 3c. No cabe sustituir
  el salmo por un himno.
- `acclamation-chant-choice` (conditional, nn. 62–63). Se canta el Aleluya con
  versículo del Leccionario o del Gradual. Si se sigue el GS, tras la segunda
  lectura se elige entre el Aleluya con sus dos versos y el salmo aleluyático,
  ambos del Sal 28 (29) (pp. 78–79, 81). De cada salmo entre lecturas,
  el responsorial y, si se escoge, el aleluyático, se cantan al menos cinco
  versos, a elección cuando se ofrecen más (*Praenotanda*, pp. XI–XII,
  n. 20, 1 y párrafo final). Tras el Evangelio siguen la homilía,
  el Credo (`creed-choice`, required, símbolo niceno-constantinopolitano o
  apostólico, Ordinario, nn. 18–19) y la oración universal. No consta rito
  bautismal ni renovación de las promesas.
- `preface-eucharistic-prayer` (conditional, n. 365). Se respetan las opciones
  compatibles con el prefacio propio indicadas en el formulario común.
  `concluding-blessing-choice` (permitted, n. 185). Conclusión ordinaria, con
  posibilidad de bendición solemne u oración sobre el pueblo según las rúbricas.

## Texto de estudio y comprobaciones pendientes

El cotejo del 15 de diciembre de 2026 distingue los límites proclamados y
las bases bíblicas de los cantos. El aviso de la USCCB indica que el salterio
de su página es el mexicano y puede diferir del parroquial. La respuesta de
Sal 28 lleva la indicación 11b, pero expresa alabanza. En el OLM y en Torres
Amat ese hemistiquio trata de la bendición de paz. No se debe suplir esa
cláusula en el estribillo español. Tampoco se ha de trasladar la mención del
templo en 9b a la última estrofa de la página. En Is 12, 4 se omite la
introducción al discurso.

Los trece archivos `verse-text` consultados de
`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`
concuerdan con sus huellas registradas. Hay texto para todos los loci bíblicos
de la tabla, incluidas las dos series y los cantos, para Mt 3, 16-17 y
Jn 1, 32. 34 en las antífonas y para las opciones de aspersión y Sal 97.
Los paralelos de las antífonas del GS (Sabiduría, Sb 1, 7 para la entrada,
Is 49, 6 y Hch 13, 47 para el ofertorio) también están disponibles. El GS no
imprime esas tres citas en las páginas señaladas. No se reconstruye con ellas
el texto litúrgico. En Torres Amat la voz de la Transfiguración corresponde a
Mc 9, 6, como en el OLM, y la del Jordán a Mc 1, 11. En 1 Jn 5, 6-8 difieren
el sujeto al que se atribuye la verdad y el testimonio celeste añadido en la
versión de estudio, ausente de la proclamación española.

Las tablas `scan-collation-f5fb50f1` y `scan-corrections-26102476` cubren de
estas perícopas solo Mc 1, 7-11 (AI159, hoja 0050, sin corrección). La
transcripción de Emendatio pierde las cursivas de los añadidos de Torres Amat.
La [investigación](scope.md) recoge el cotejo de los facsímiles y las
adiciones en cursiva. En el primer uso y en el apéndice se identificará
esta Biblia de dominio público (Barcelona, 1883–1884, transcripción CC0).
El Leccionario rige la proclamación.

Se aplican las restricciones de `liturgical-spanish-us-rights-v1.toml`.
Se cotejaron las capturas de los capítulos II, IV y VII de la IGMR
estadounidense en español y el texto extraído de la página española
del día. La descarga directa del HTML dio HTTP 403. Quedan pendientes el
cotejo del libro de altar indicado por el titular y el de los volúmenes
impresos del Leccionario.
