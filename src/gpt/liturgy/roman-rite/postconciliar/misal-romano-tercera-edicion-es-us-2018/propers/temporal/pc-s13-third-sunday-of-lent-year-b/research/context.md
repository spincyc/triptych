# III Domingo de Cuaresma · Año B

## Domingo 28 de febrero de 2027

Rito romano posconciliar. Calendario general y propio de las diócesis de
los Estados Unidos. Preparación local de GPT en español estadounidense
para una asamblea parroquial hispana de adultos, autorizada el 27 de
diciembre de 2026 en `guidance/liturgy/propers-production-plan.md`.
Modalidad `rights-limited` para el estudio, la síntesis y la homilía.

El [registro de la edición](../../../registry/README.md) aplica
`guidance/liturgy/postconciliar-propers-registry.md`. La
[disposición](../../../registry/formula-dispositions.md) adopta para
`PC-S13` la clave `PC-S13-B`, `pc-s13-third-sunday-of-lent-year-b`,
n.º 29. La [fecha](../../../registry/occurrences-2027.md) admite también
la serie del n.º 28. No se ha identificado una diócesis, parroquia,
iglesia o comunidad religiosa determinada ni una elección local.

El cómputo de `guidance/liturgy/calendar-computation.md` da Pascua el
28 de marzo, Ceniza el 10 de febrero y el domingo III el 28 de febrero,
cuatro semanas antes de Pascua. El año litúrgico va del 29 de noviembre
de 2026 al 27 de noviembre de 2027. El resto de dividir 2027 entre tres
es dos. El año B solicitado coincide con el que corresponde a la fecha.
El ciclo ferial I del Tiempo Ordinario no interviene. El
[calendario nacional de 2027](https://www.usccb.org/resources/2027cal.pdf#page=21),
pp. 5 y 19 (PDF 7 y 21, `usccb-pdf-d7997b57`), confirma los días,
el ciclo, con último domingo B el 21 de noviembre, y el color morado.
El domingo de Cuaresma tiene precedencia I.2 (Normas universales
58–60, Misal latino, PDF 70–71). El calendario no señala sustitución.
La nota 5 sobre el n.º 236 se refiere a la semana siguiente.

Se toma el tercer ordinal de la serie cuaresmal de
[*Títulos litúrgicos*](https://www.usccb.org/resources/2027cal.pdf#page=56),
p. 54, «III Domingo de Cuaresma». Se reutiliza el pasaje
`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-domingos-de-cuaresma-y-del-tiempo-ordinario`.
La sección `[celebration_titles]` del inventario de derechos permite
el nombre individual. El [selector de la USCCB](https://bible.usccb.org/es/bible/lecturas/022827.cfm)
dice «Tercer Domingo de Cuaresma», nn. 28 y 29 (HTML 663–678,
`selector-28-29-html-de47f2f1`). Las dos páginas de lecturas dicen
«III Domingo de Cuaresma».

## Libros y alternativas

El *Misal Romano*, tercera edición para las diócesis de los Estados
Unidos (2018), rige la Misa. Rige para la proclamación en español el
*Leccionario* mexicano usado en este país. Las dos páginas españolas
de la USCCB atribuyen las lecturas a los *Leccionarios* I–III de la
Comisión Episcopal de Pastoral Litúrgica de la Conferencia Episcopal
Mexicana, © 1987, quinta edición de septiembre de 2004. El salterio
responsorial que publican es el mexicano y puede diferir del de una
parroquia. Los números indican la asignación del *Ordo lectionum
Missae* (OLM) y las remisiones de la USCCB o del Ritual. Falta comprobar
la numeración y los textos de los volúmenes impresos mexicanos.

Se cotejaron el 27 de diciembre de 2026 los tres archivos HTML con las
huellas de las respuestas registradas, las imágenes de las pp. 19 y 54
del calendario y las del [OLM de 1981](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=75),
segunda edición típica, p. 21, nn. 28–29, y
[n.º 745](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=401)
(PDF 75 y 401, `internet-archive-scan-pdf-ed4bc14e`).
Se distinguen tres casos.

- **B · `year-b`**. Corresponde el n.º 29 con el
  [formulario del domingo](../../shared/formularies/pc-s13-third-sunday-of-lent/propers/verified.md)
  (S), único titular del cotejo del Misal para este domingo en los tres ciclos.
- **A · `year-a`**. El final del n.º 29 permite escoger el n.º 28
  entero aun sin escrutinio. Se conserva S, con las piezas que dependen
  del Evangelio de la samaritana. No se mezclan las series.
- **R · `first-scrutiny`**. Si se celebra el primer escrutinio de los
  elegidos para la iniciación, corresponde `PC-S13-ABC-FIRST-SCRUTINY`,
  [Misas rituales I, 2 A](../../../ritual/shared/formularies/celebration-of-the-scrutinies/propers/verified.md).
  Es otro formulario. El *Ritual de la Iniciación cristiana de adultos*
  (RICA estadounidense de 2024, [p. x](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PR10),
  obligatorio desde el 5 de marzo de 2025), [145–146](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PA104)
  y [150](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PA107), exige en
  este caso el n.º 745, que remite al 28 con sus cantos. Se observa
  la norma especial conforme a IGMR 372. Ni el uso de A ni la fecha
  demuestran que se celebre R. No se abre una publicación ritual aparte.

Los dos cotejos y los tres registros de la edición figuran en
[las dependencias](review-dependencies.toml). En el Makefile,
`REGISTER_FORMULARY` y `formulary_inputs` resuelven S por el registro
y R mediante `ritual_audits` por su ruta explícita en esas dependencias.
Ambos deben conservarse para los tres documentos.

## Orden de la Misa

Los nombres de las partes y las abreviaturas siguen
`src/sources/inventories/liturgical-terms-es-us-v1.toml`. Ex es Éxodo,
Sal es Salmos, Is es Isaías, Ez es Ezequiel, Jn es Juan, Rm es Romanos,
1 Cor es la primera carta a los Corintios y 1 Pe la primera carta de
san Pedro. Los salmos llevan el número de la Vulgata y entre paréntesis
el hebreo. Las claves de las piezas de S remiten a sus filas en el
formulario común. Para R se cita la fila A y, en la plegaria eucarística,
el apartado de las menciones propias.

| Lugar | S con B o con A | R |
| --- | --- | --- |
| Antífona de entrada | Una de dos, `entrance-eyes` o `entrance-spirit`. | `ritual-spirit` o `ritual-thirst`. |
| Oración colecta | `collect`, obligatoria. | `ritual-collect`, obligatoria. |
| Liturgia de la Palabra | Serie B o A, completa según el cuadro siguiente. | Serie A con sus cantos. |
| Homilía y ritos siguientes | Homilía con el pueblo salvo causa grave, Credo obligatorio en una de las dos formas y oración universal habitual (IGMR 66–71). | RICA 151–156, en el orden indicado abajo. |
| Preparación de los dones | Canto permitido sin selección documentada. | Igual. |
| Oración sobre las ofrendas | `offerings`, obligatoria. | `ritual-offerings`, obligatoria. |
| Prefacio | B exige uno de los dos, `lent-i` o `lent-ii`. A exige `samaritan`. | `samaritan` obligatorio. |
| Plegaria eucarística | Elección compatible con el prefacio, sin inserción propia. | Menciones obligatorias según la plegaria elegida. |
| Antífona de la Comunión | B, `birds`. A, `spring`. | `ritual-spring`. |
| Oración después de la Comunión | `after-communion`, obligatoria. | `ritual-after`, obligatoria. |
| Antes de la bendición final | Oración sobre el pueblo `people`, obligatoria. | I, 2 A carece de oración sobre el pueblo propia. No se traslada la dominical por analogía. |

Se omiten el Gloria y el Aleluya. No hay secuencia ni despedida final
propia. Para la reunión estacional con procesión, la aspersión dominical,
las formas del Credo y los modelos de oración universal, véanse las
rúbricas comunes de S. No consta que se haya escogido ninguno de esos
ritos facultativos.

### Lecturas y cantos del Leccionario

Se indican las líneas del HTML de la [serie B, n.º 29](https://bible.usccb.org/es/bible/lecturas/022827-YearB.cfm)
(`lectionary-29-html-d2b59736`, 57 796 bytes) y la
[serie A, n.º 28](https://bible.usccb.org/es/bible/lecturas/022827-yearA.cfm)
(`lectionary-28-html-83431208`, 61 823 bytes). Son obligatorias las
tres lecturas. Para las formas larga y breve se sigue el criterio pastoral
de IGMR 357, 360–362. La elección de longitud no cambia el prefacio.

| Lugar | B · 29 | A · 28 y R · 745 → 28 |
| --- | --- | --- |
| Primera lectura | Ex 20, 1-17 (`exodus-long`) o Ex 20, 1-3. 7-8. 12-17 (`exodus-short`), 681–686. | Ex 17, 3-7 (`rock`), 681–687. |
| Salmo responsorial | Sal 18 (19), 8. 9. 10. 15 por el contenido de la página (`law`), respuesta Jn 6, 68c (`peter`), 688–693. | Sal 94 (95), 1-2. 6-7. 8-9 (`today`), respuesta indicada en el v. 8 (`voice`), 688–710; sin «hoy» en la respuesta ni en las estrofas. |
| Segunda lectura | 1 Cor 1, 22-25 (`crucified`), 695–700. | Rm 5, 1-2. 5-8 (`peace`), 711–721. |
| Aclamación antes del Evangelio | Jn 3, 16 (`world`), 702–707. | Cf. Jn 4, 42. 15, en ese orden (`saviour`), 722–731. |
| Evangelio | Jn 2, 13-25 (`gospel`), 709–714. | Jn 4, 5-42 (`gospel-long`) o Jn 4, 5-15. 19b-26. 39a. 40-42 (`gospel-short`), 732–753 y 755–770. |

Tres diferencias documentales requieren conservar la distinción entre
cita y texto.

- En B el encabezado solo identifica el Sal 18. La cuarta estrofa de
  la línea 693 habla de la boca y del corazón, v. 15. El OLM 29 indica
  el v. 11, el oro y la miel, después de los mismos vv. 8, 9 y 10.
  Son dos testimonios distintos de la última estrofa. No hay en la
  página una quinta estrofa ni una opción entre ambas.
- En A, la página española del n.º 28 (líneas 688–710) omite «hoy»
  tanto en la respuesta indicada en el v. 8 —que pide al Señor la
  docilidad para escuchar su voz— como en las tres estrofas del
  Sal 94 (95), mientras que la Vulgata (*Hodie si vocem ejus
  audieritis*) y Torres Amat («Hoy mismo, si oyereis su voz...») abren
  el versículo con ese adverbio temporal. Conservar esta diferencia y
  no atribuir «hoy» a la proclamación española.
- En A el calendario, el OLM 28 y la línea 756 de la forma breve
  indican 39a. Sin embargo, la línea 770 repite el párrafo final de
  la 753, incluida la declaración de la mujer en estilo directo
  dentro del v. 39. Conservar el corte indicado y advertir la mayor
  extensión del texto publicado. La forma breve omite el diálogo
  de los maridos y la conversación con los discípulos sobre la siega.

### El primer escrutinio

Se verificaron las imágenes del RICA, edición de estudio de LTP, pp. x,
103–104 y desde la p. 107 hasta la [115](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PA115),
y el [guion diocesano en español](https://owensborodiocese.org/wp-content/uploads/02-FIRST-SCRUTINY-SP.pdf)
de Owensboro, nn. 150–156, para contrastar las opciones intermedias.
La p. 4 del guion no marca el inicio de B. El libro distingue las
nueve peticiones de A (pp. 108–109) y las siete de B (pp. 110–111),
así como las dos formas del exorcismo (111–112 y 113–114).
El cotejo de las fórmulas pertenece al titular ritual.

1. Homilía propia de la ocasión (151). Invitaciones a los fieles y a
   los elegidos con oración en silencio (`silence`, 152).
2. Intercesiones por los elegidos (`intercessions`, 153), A o B con
   posibilidad de adaptación. Si se les despide y se omite luego la
   oración universal, se añaden aquí las intenciones por la Iglesia y
   el mundo.
3. Exorcismo (`exorcism`, 154), A o B, con sus dos oraciones y posible
   imposición de manos en silencio. El canto posterior es facultativo.
   Los once salmos sugeridos en el n.º 154 son ejemplos sin selección local.
4. Despedida de los elegidos (`dismissal`, 155), A o B. C corresponde a
   su permanencia por causas graves sin comulgar. D permite un canto
   y despide a todos cuando no hay Eucaristía, fuera de esta Misa.
5. Oración universal, luego Credo y preparación de los dones (156).
   Pueden omitirse la oración universal y el Credo por razones pastorales.
   En la plegaria I corresponden `memento` y `hanc-igitur`. En la II,
   `remembrance-ii`. En la III, `remembrance-iii`. Para su ubicación
   rige la remisión del RICA 156 a I, 2 A.

### Opciones de canto y de plegaria

Se comprobaron en español los capítulos
[II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2),
[VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7)
y [VIII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-8)
de la IGMR estadounidense en las copias de archivo registradas
(`4bc66e8c`, `fd465f07`, `35b6e579`).

- IGMR 47–48, 74, 86–88. En la entrada y la Comunión cabe la antífona
  del Misal, la del Gradual Romano con su salmo, el canto del tiempo
  del Gradual Simple, otra colección aprobada de salmos y antífonas
  u otro canto apropiado y aprobado. Sin canto se recita la antífona
  del Misal según el rito de cada momento. La de entrada admite la
  adaptación prevista para la monición. En el ofertorio rigen las
  opciones de canto de la entrada. Después de la distribución cabe
  guardar silencio o cantar un salmo, himno u otro canto de alabanza.
- IGMR 61–63. El salmo es parte integral de la liturgia de la Palabra.
  Cabe la forma seguida sin respuesta. Si se canta, hay alternativas
  del tiempo, del Gradual Romano, del Gradual Simple o de otra colección
  aprobada en los términos del n.º 61. El versículo cuaresmal con su
  aclamación puede ceder el lugar a otro salmo o tracto del Gradual.
  Se respeta en R la prescripción especial de los cantos del n.º 28.
  El n.º 63 trata de una sola lectura antes del Evangelio.
- El [índice de la CMAA](https://media.churchmusicassociation.org/pdf/propers1974.pdf),
  p. 2, `table-1d5f6da6`, remite a *Oculi mei*, *Exsurge Domine…
  non praevaleat*, *Ad te levavi*, *Iustitiae Domini* y *Qui biberit
  aquam*. Es una guía de búsqueda para el Gradual. No documenta una
  ejecución ni sustituye al Misal.
- IGMR 365. Las plegarias I, II y III admiten los prefacios indicados.
  La IV tiene prefacio fijo, incompatible con los que aquí se prescriben. Para la Reconciliación rige la rúbrica consignada
  en S. En R se mantiene la obligación de mencionar a los elegidos y
  a sus padrinos y madrinas.

## Texto de estudio y cotejo del impreso

Se empleará la Biblia de Félix Torres Amat, Barcelona, Montaner y Simón,
1883–1884, transcripción de Emendatio (CC0). Al aparecer por primera
vez la Escritura y en el apéndice de alcance se identificará como texto
de estudio de dominio público, distinto del *Leccionario* proclamado en
la Misa. Se verificó la existencia del texto en los capítulos de
`src/sources/bibles/torres-amat/chapters/` y en los ocho archivos USFM
correspondientes de la edición registrada. No faltan versículos para
las citas del cuadro ni para las antífonas. Las letras de los cortes
se han delimitado dentro de cada versículo.

| Uso | Lugar en Torres Amat y cautela |
| --- | --- |
| Entradas | Sal 24 (25), 15-16 y Ez 36, 23-26 en S. Ez 36, 23-26 e Is 55, 1 en R. Una adaptación no equivale al pasaje completo. |
| Serie B | Ex 20, 1-17 con el corte breve indicado. Sal 18 (19), 8-11 y 15 disponibles por separado. Jn 6, 68c corresponde a la última cláusula de Jn 6, 69. 1 Cor 1, 22-25, Jn 3, 16 y Jn 2, 13-25 conservan sus números. |
| Serie A y escrutinio | Ex 17, 3-7. Sal 94 (95), 1-2. 6-7. 8-9, con título al comienzo de 1 y «Hoy mismo» al comienzo de 8 (presente en la Vulgata y en Torres Amat, ausente tanto en la respuesta como en las estrofas de la página española del n.º 28). Rm 5, 1-2. 5-8 requiere llegar hasta el primer miembro de 9 en Torres Amat, donde concluye la frase sobre la muerte de Cristo por nosotros. Jn 4, 5-42 incluye el versículo de aclamación en sus dos lugares y ambos cortes del Evangelio. |
| Comunión | Sal 83 (84), 4-5 y Jn 4, 13-14. En Torres Amat el ofrecimiento del agua empieza al final del v. 13 y el manantial está en el 14. Distinguir la referencia de R, cf. Jn 4, 14. |
| Aspersión facultativa | También se hallan Sal 50 (51), 9, Ez 36, 25-26 y 1 Pe 1, 3-5. |

Se comprobaron 110 versículos distintos contando las dos estrofas en
discrepancia, las referencias de la aspersión y los versículos enteros
que contienen fracciones. Ninguno figura en las tablas de cotejo o
corrección del facsímil (`scan-collation-f5fb50f1` y
`scan-corrections-26102476`). En Jn 2, 22, el archivo `JHN.usfm`, línea
77, lee «paladras». La imagen AI159_0112,
columna 133, confirma la grafía del impreso. Conservarla en una cita
literal y explicar aparte la errata. Para los cortes y las cursivas
de las glosas véanse el [registro de citas](renderings.toml) y
[los testigos](acquisitions.md).

Conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`
y `postconciliar-latin-rights-v1.toml`, se darán localizadores, inicios
latinos breves y descripciones españolas de las oraciones. Se excluyen
la reproducción o paráfrasis cercana de los textos españoles del Misal,
Leccionario y Ritual, los textos sustitutivos para la oración y la
reproducción de los testigos restringidos. Los [vínculos de fuente](source-bindings.toml)
documentan los lugares consultados y el [informe](scope.md) delimita
el cotejo de las ediciones impresas. Ningún dato de esta fecha prueba la
elección concreta de una comunidad.
