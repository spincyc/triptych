# II Domingo del Tiempo Ordinario, ciclo B · 17 de enero de 2027

El [calendario de la USCCB de 2027](https://www.usccb.org/resources/2027cal.pdf#page=56)
da este nombre en *Títulos litúrgicos*, «Tiempo Ordinario», p. 54 (PDF 56).
La [página de las lecturas en español](https://bible.usccb.org/es/bible/lecturas/011727.cfm)
lleva el encabezamiento «Segundo Domingo Ordinario». Para el nombre se usa el
archivo registrado `usccb-pdf-d7997b57` de
`edition.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027`.
Los pasajes registrados de *Títulos litúrgicos* se limitan a Adviento y
Navidad. Las referencias a la fecha y al cómputo se pueden comprobar en
`principal-celebrations-and-cycles` y `ordinary-time-week-numbering` y en la
[p. 15 del calendario](https://www.usccb.org/resources/2027cal.pdf#page=17).

La autorización del 15 de diciembre de 2026 abarca el estudio, la síntesis
y la homilía de GPT en español estadounidense. El [registro de la edición](../../../registry/README.md)
adopta la [fórmula `PC-S28-B`](../../../registry/formula-dispositions.md)
para la [fecha solicitada](../../../registry/occurrences-2027.md).
El [acta de la celebración](../instance/manifest.md) documenta el ciclo B
pedido y confirmado, la precedencia del domingo de verde sobre la memoria
de san Antonio y la independencia del ciclo ferial I. El [inventario en orden
litúrgico](../instance/manifest.md#inventario) remite por clave al único
[formulario de la semana II](../../shared/ordinary-time/weeks/02/propers/verified.md)
del *Misal Romano*, tercera edición en español para las diócesis de los
Estados Unidos (2018). El Makefile incluye las dependencias
`POSTCONCILIAR_ES_US_REGISTRY` y `REGISTER_ORDINARY_TIME_WEEK` para esta edición.

## Lecturas y cortes

El 15 de diciembre de 2026 se leyeron los cinco apartados y el aviso final de
la página de la USCCB, n.º 65, archivo `lectionary-65-5b97d8b8`. El aviso
identifica los *Leccionarios* I–III mexicanos, quinta edición de septiembre
de 2004, de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia
Episcopal Mexicana. Rige ese *Leccionario* tal como lo presenta la USCCB
para la Misa en español en los Estados Unidos. El número es el de la página.
Queda pendiente cotejar los volúmenes impresos. El salterio que aparece en
línea es el de México por motivos de permisos. Puede diferir del parroquial.

Se cotejó la imagen del [*Ordo lectionum Missae* de 1981](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=99)
(OLM, n.º 65, p. 45, PDF 99). La remisión al n.º 64 afecta solo al salmo.
Las tres lecturas son obligatorias, cada una de una sola extensión.
Los nombres de las partes de la Misa y las siglas siguen
`src/sources/inventories/liturgical-terms-es-us-v1.toml`. Se emplean primer
libro de Samuel (1 Sam), Salmos (Sal), primera carta a los Corintios (1 Cor),
Evangelio según san Juan (Jn) y primera carta de san Juan (1 Jn). Los salmos
llevan el número de la Vulgata y entre paréntesis el hebreo.

- **Primera lectura, n.º 65.** 1 Sam 3, 3b-10. 19. La introducción española
  recuerda el servicio de Samuel y el descanso de Elí, datos de 3, 1-2.
  Se mantiene el inicio indicado en 3b. Se pasa de la respuesta del joven
  al v. 19, sin el juicio contra la casa de Elí ni su comunicación.
- **Salmo responsorial, n.º 65.** Sal 39 (40), 2 y 4ab. 7-8a. 8b-9. 10.
  La respuesta combina 8a y 9a. La primera estrofa termina con el cántico
  nuevo, antes de la reacción de quienes lo presencian. La mención del
  libro abre la tercera estrofa.
- **Segunda lectura, n.º 65.** 1 Cor 6, 13c-15a. 17-20. Se empieza por el
  destino del cuerpo, después de la referencia a los alimentos. Tras la
  pregunta sobre los miembros de Cristo se omiten el resto del v. 15 y el
  v. 16. Se reanuda en la unión con el Señor.
- **Aclamación antes del Evangelio, n.º 65.** Aleluya, cf. Jn 1, 41. 17.
  La página española da el v. 17 sin letra. El OLM precisa 17b. Se alude
  primero al hallazgo del Mesías y después a la gracia y la verdad, sin
  la primera cláusula del v. 17 sobre Moisés. Es una adaptación.
- **Evangelio, n.º 65.** Jn 1, 35-42. Desde el testimonio del Bautista
  ante sus dos discípulos hasta el nombre que Jesús da a Simón. La página
  expresa la hora según el cómputo de la tarde e identifica a Juan como
  padre de Simón.

El OLM, *Praenotanda*, nn. 105–107 (pp. XLIV–XLV), relaciona el Evangelio
de este domingo con la manifestación del Señor. La serie semicontinua de los
sinópticos comienza el domingo III. La primera lectura se elige en relación
con el Evangelio. La primera carta a los Corintios sigue su propia serie
semicontinua. Quien vincule la carta y las oraciones de los tres ciclos con
la vocación de los discípulos deberá explicar esa interpretación.

## Opciones rituales

Rige la *Instrucción General del Misal Romano* estadounidense (IGMR). Se
consultaron las capturas registradas de los capítulos
[II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2),
[IV](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-4)
y [VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7).
No consta selección local.

- `entrance-chant-choice`, `communion-chant-choice` (conditional, nn. 48 y 87).
  Cabe cantar la antífona del Misal o la del Gradual Romano (GR) con su salmo,
  la antífona y salmo del Gradual Simple (GS), un canto de otra colección
  de salmos y antífonas o un canto litúrgico adecuado. Las dos últimas
  opciones requieren aprobación de la conferencia episcopal o del obispo
  diocesano. Sin canto, recitan la antífona del Misal los fieles, algunos
  de ellos, un lector o el sacerdote. Este puede adaptar la de entrada como
  monición. En la Comunión, si le corresponde recitarla, lo hace después de
  comulgar y antes de distribuir la Comunión.
- `sprinkling` (ritual substitution, n. 51). La nota 56 de la IGMR en
  español remite al apéndice III, pp. 1331 ss. Se cotejó el apéndice **II**
  de la copia latina (nn. 1–6, PDF 777–781). Tras el saludo, en lugar del
  acto penitencial, se puede hacer la aspersión dominical. A la invitación
  sigue una de dos bendiciones del agua fuera de Pascua. Se puede bendecir
  y añadir sal según la costumbre o las circunstancias. Para la aspersión se
  ofrecen Sal 50 (51), 9, Ezequiel (Ez 36, 25-26), un himno basado en la
  primera carta de san Pedro (cf. 1 Pe 1, 3-5) u otro canto apto. El
  sacerdote concluye en la sede. El Gloria es obligatorio en ambos casos.
- `psalm-sung-choice` (conditional, n. 61). El salmo es parte obligatoria.
  Puede cantarse con respuesta o de modo directo. Se recita si no puede
  cantarse. Para el canto se admiten el gradual del GR, el salmo del GS
  según sus rúbricas, otra colección aprobada de antífonas y salmos, o los
  textos comunes del tiempo. Se excluye un himno en lugar del salmo. El
  OLM, nn. 173–174 (pp. 97–98), ofrece tres respuestas de alabanza y tres
  de súplica y, para este tiempo, Sal 18 (19), 8-11, Sal 26 (27), 1. 4. 13-14,
  Sal 33 (34), 2-9, Sal 62 (63), 2-6. 8-9, Sal 94 (95), 1-2. 6-7. 8-9ab,
  Sal 99 (100), 2-3. 5, Sal 102 (103), 1-4. 8. 10. 12-13 y Sal 144 (145),
  1-2. 8-11. 13cd-14. Se excluye el previsto para las últimas semanas.
- `acclamation-chant-choice` (conditional, nn. 62–63). Se canta el Aleluya
  con versículo del Leccionario o del Gradual. Hay dos lecturas antes del
  Evangelio, por lo que no se aplica la reducción del n. 63. No hay secuencia.
  El OLM, n.º 163, p. 89, ofrece los versículos dominicales 1–13 y remite
  al n.º 509, pp. 267–269, serie ferial 1–39 con remisión recíproca. Se
  excluyen los apartados finales destinados al fin del año. Estas series
  generales no prueban qué alternativas aparecen en el impreso mexicano.
- `creed-choice` (required). Tras la homilía, el símbolo niceno-constantinopolitano
  o el apostólico, seguido de la oración universal (IGMR, nn. 65–71,
  *Ordo Missae*, nn. 18–19).
- `preparation-chant-choice` (permitted, n. 74). Durante la preparación de los
  dones rigen para el canto de ofertorio las opciones del canto de entrada.
- `preface-eucharistic-prayer` (conditional, n. 365). Es obligatorio el
  prefacio. Las plegarias I y III toman uno de los ocho dominicales. La II
  tiene prefacio propio y admite también uno dominical. La IV lleva siempre
  el suyo (*Ordo Missae*, nn. 99 y 116). No se presupone una Misa por
  diversas necesidades ni una circunstancia que destaque especialmente la
  reconciliación, supuestos de las plegarias del apéndice del Ordinario.
- `concluding-blessing-choice` (permitted, n. 185). Bendición ordinaria o
  solemne del Tiempo Ordinario (nn. 9–14, I–VI), o una oración sobre el
  pueblo apropiada (nn. 1–26), según las rúbricas finales del Ordinario.

## Libros de canto

Se cotejó el [*Graduale Romanum*, Solesmes, 1979](https://archive.ccwatershed.org/media/pdfs/14/03/03/10-57-11_0.pdf#page=260),
pp. 260–263 y remisiones del inventario. La rúbrica inicial del *Proprium
de tempore* (PDF 14) permite escoger otro canto del mismo tiempo. En la
entrada, *Omnis terra* incluye como versículo Sal 65 (66), 1-2. Le siguen
como opciones *Misit Dominus* y el Aleluya *Laudate Deum*. En el ofertorio
*Iubilate Deo, universa terra* se repite la invitación, se toma solo la
primera parte de 2 y se pasa a 16. El rótulo de la p. 227 cita 1. 2. 16.

Para la Comunión del domingo B la p. 263 da *Dicit Andreas*, Jn 1, 41. 42,
hasta el momento en que Andrés lleva a Simón a Jesús (42a). El asterisco
permite otro salmo en vez del 33, sin fijar versículos (*Praenotanda*,
nn. 22–23). La entrada general de la semana en p. 262 remite a *Laetabimur*
en p. 359. La entrada del ciclo C queda fuera de esta celebración.

El [*Graduale simplex*, segunda edición típica, reimpresión de 2007](https://media.churchmusicassociation.org/books/graduale_simplex.pdf#page=228)
ofrece ocho misas para el Tiempo Ordinario en pp. 215–252 (índice p. 513,
PDF 526). Empiezan en pp. 215, 220, 225, 231, 237, 242, 245 y 248. Sus
*Praenotanda*, nn. 19–21, permiten combinar partes de distintos esquemas.
Ninguno se asigna exclusivamente al domingo II. Con dos lecturas antes del
Evangelio, al salmo responsorial que sigue a la primera corresponde, tras
la segunda, un salmo aleluyático o un Aleluya con versículos. En la Comunión
se puede cantar también Sal 33 (34).

## Texto de estudio y cotejo

Se aplican `liturgical-spanish-us-rights-v1.toml` y su criterio para el uso de
un solo nombre de celebración. Se excluyen el texto español del Misal y del
Leccionario y toda paráfrasis que permita reconstruirlos. Para las oraciones
se emplean comienzos latinos y descripciones en español, sin componer textos
de oración vocal.

En el primer uso y en el apéndice de alcance se identificará la Biblia de Félix
Torres Amat (Barcelona, Montaner y Simón, 1883–1884, transcripción CC0 de
Emendatio) como texto de estudio de dominio público. La proclamación se rige
por el Leccionario. Se comprobaron las huellas y la presencia de los versículos
en los archivos `verse-text` de los libros 09, 21, 31, 50, 53, 67 y 69.
Hay texto para todas las perícopas del n.º 65, respuesta y aclamación incluidas,
las tres antífonas del Misal (Sal 65, Sal 22 y 1 Jn), los cantos del GR del
inventario y las bases bíblicas de la aspersión. No faltan versículos de
estas asignaciones. Se cotejaron con los facsímiles los fragmentos de
Torres Amat autorizados para cita en el [registro de versiones](renderings.toml),
incluidas las adiciones en cursiva y Sal 39 (40), 3a. Los registros `scan-collation-*` y
`scan-corrections-*` consultados no cubren los pasajes propios de este domingo.

- En Torres Amat, 1 Sam corresponde a 1 Reyes (`1Kings`). En 3, 3 se menciona
  la lámpara después del lugar donde dormía Samuel. Hay que distinguir la
  disposición de la Vulgata y la introducción española del n.º 65.
- En Sal 39 (40) el final del v. 2 de la primera estrofa corresponde al
  principio del v. 3 en Torres Amat, antes del rescate del fango. En el
  v. 4 basta la primera parte. El libro aparece en 8b.
- En 1 Cor 6, 19 la Biblia de estudio pone en plural los cuerpos y los templos.
  El texto de la USCCB emplea el singular. En Jn 1, 39. 42 Torres Amat
  conserva la hora décima y ofrece dos formas del nombre del padre de Simón.
  No se deben atribuir esas variantes al Leccionario.
