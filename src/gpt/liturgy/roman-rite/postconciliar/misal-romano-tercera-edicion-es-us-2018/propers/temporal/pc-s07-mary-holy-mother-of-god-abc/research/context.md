# Solemnidad de Santa María, Madre de Dios

Viernes 1 de enero de 2027, día octavo de la Natividad del Señor. Rito romano
posconciliar. Misa con el pueblo en español (`es-US`) para las diócesis
de los Estados Unidos. Tiempo de Navidad,
solemnidad, blanco. Resolución al 17 de diciembre de 2026 para el estudio, la
síntesis y la homilía de GPT dirigidos a una asamblea parroquial hispana de
adultos. La autorización del 16 de diciembre en
`guidance/liturgy/propers-production-plan.md` comprende esta identidad.
La reproducción de los textos está limitada por derechos (`rights-limited`).

## Fecha, título y libros

El [calendario de la USCCB para 2027](https://www.usccb.org/resources/2027cal.pdf#page=16),
p. 14, confirma fecha, rango, color, precepto y n.º 18. La nota 4 de la p. 6
exceptúa a Hawái del precepto. El título de arriba es el de
[*Títulos litúrgicos*, p. 54](https://www.usccb.org/resources/2027cal.pdf#page=56),
en el grupo de Adviento y Navidad. Se comprobó esa entrada en el PDF de la
[edición registrada](../../../../../../../../../sources/works/united-states-conference-of-catholic-bishops/liturgical-calendar-dioceses-united-states/editions/2027/passages/titulos-liturgicos-adviento-y-navidad.toml).
La [página de las lecturas del día](https://bible.usccb.org/es/bible/lecturas/010127.cfm)
lleva su propio encabezamiento, «Solemnidad de María Santísima, Madre de Dios».

Rigen el calendario romano general y el particular de los Estados Unidos.
Las *Normas universales sobre el año litúrgico y sobre el calendario*, nn. 35 f
y 59, tabla I.3, sitúan la solemnidad el 1 de enero y recuerdan la imposición
del nombre de Jesús. No hay otro formulario para la vigilia, para el nombre
o para el viernes. Las Misas por diversas necesidades, nn. 25 y 30 del
*Missale Romanum*, excluyen expresamente esta fecha. Quedan sin determinar
los calendarios diocesano, religioso o parroquial y las elecciones de una
comunidad concreta.

Según `guidance/liturgy/calendar-computation.md`, el año litúrgico que
comienza el 29 de noviembre de 2026 termina el 27 de noviembre de 2027.
Al dividir 2027 entre tres queda un resto de dos. Corresponde el ciclo dominical B.
El [calendario, p. 5](https://www.usccb.org/resources/2027cal.pdf#page=7),
señala como último domingo el 21 de noviembre y como comienzo del siguiente
Adviento el 28. Por separado, a 2027, año impar, le corresponde el ciclo
ferial I del tiempo ordinario, que comienza el 11 de enero. Para elegir
las lecturas de esta solemnidad ambos ciclos son inaplicables. La serie es
común a los años A, B y C.

El registro estable de `guidance/liturgy/postconciliar-propers-registry.md`
asigna a `PC-S07` una sola fórmula, `PC-S07-ABC`, con el nombre
`pc-s07-mary-holy-mother-of-god-abc`. El [registro de la edición](../../../registry/README.md)
`misal-romano-tercera-edicion-es-us-2018` la [adopta](../../../registry/formula-dispositions.md)
sin desdoblarla y [consigna la fecha](../../../registry/occurrences-2027.md).
El [formulario común](../../shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md)
conserva en un solo lugar el cotejo del *Misal Romano*, tercera edición
en español para las diócesis de los Estados Unidos. La [USCCB](https://www.usccb.org/resources/newsletter-2018-01-and-02.pdf),
p. 1, documenta la confirmación del 1 de julio de 2016 y el uso obligatorio
desde el 2 de diciembre de 2018. Cada indicación del Misal en la tabla
remite a la fila correspondiente de ese formulario, con sus localizadores
y enmiendas. El Makefile
declara la dependencia mediante `REGISTER_FORMULARY` y la de los registros
mediante `REGISTER_POSTCONCILIAR_EDITION`.

Se sigue el *Leccionario* mexicano en uso en los Estados Unidos. La página
ordinaria de la USCCB identifica al pie los *Leccionarios* I, II y III de la
Comisión Episcopal de Pastoral Litúrgica de la Conferencia Episcopal Mexicana,
© 1987, quinta edición de septiembre de 2004. Advierte que el salmo de una
parroquia puede diferir del mexicano publicado en línea. Se cotejaron los
cinco apartados con la [vista móvil](https://bible.usccb.org/es/bible/lecturas/010127.cfm?amp=),
que carece de ese aviso. El número 18 es el de la USCCB y del
[*Ordo lectionum Missae* (OLM), segunda edición típica, 1981, p. 14](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=68).
Queda por cotejar la numeración del impreso mexicano. El permiso de elegir
una sola lectura antes del Evangelio que precede al n.º 18 pertenece a la
Sagrada Familia el 30 de diciembre. Aquí hay dos, sin formas breves ni
lecturas alternativas.

## Orden de la Misa y opciones

La *Instrucción General del Misal Romano* (IGMR) con las adaptaciones para
los Estados Unidos rige la elección de cantos y oraciones en los capítulos
[II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2),
[IV](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-4)
y [VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7).
El [*Graduale Romanum* (GR), Solesmes, 1979, p. 53](https://archive.ccwatershed.org/media/pdfs/14/03/03/10-57-11_0.pdf#page=53),
indica los cantos del 1 de enero. El [*Graduale Simplex* (GS), segunda edición típica, reimpresión de 2007, p. 75](https://media.churchmusicassociation.org/books/graduale_simplex.pdf#page=88),
remite al Común de la Virgen María, pp. 336-338. Las referencias a ambos
libros indican páginas impresas. Los números de los salmos siguen a la
Vulgata y entre paréntesis se da la numeración hebrea.

Las denominaciones de la tabla y las abreviaturas siguen los apartados
`mass_parts` y `books` del [vocabulario litúrgico](../../../../../../../../../sources/inventories/liturgical-terms-es-us-v1.toml).
Los libros son Números (Nm), Salmos (Sal), Cantar de los Cantares (Cant),
Isaías (Is), Zacarías (Zac), Lucas (Lc), Gálatas (Gal) y Hebreos (Heb).
Las alternativas de un mismo momento se excluyen entre sí. C2 y C3 llevan
la misma antífona con distinto acompañamiento.

| Momento | Opción y estado | Elemento y lugar |
| --- | --- | --- |
| Antífona de entrada | E1, E2 · `appointed alternative` | Misal, primera opción `entrance` o segunda `entrance-light` (cf. Is 9, 1. 5 y Lc 1, 33). Sin canto se recita una de las dos. El sacerdote puede adaptarla como monición inicial (IGMR 48). |
| Entrada cantada | E3, E4 · `permitted` | `gradual-entrance-salve`, GR 403-404, *Salve, sancta Parens*, con Sal 44 (45), 2ab. 11-12, o `gradual-entrance-light`, GR 44-45, *Lux fulgebit*, cf. Is 9, 2. 6 en la Vulgata y Lc 1, 33, con Sal 92 (93), 1ab hasta la mención de ceñirse. |
| Entrada cantada | E5, E6 · `permitted` | E5 `simple-entrance`, GS 336-337, *Beata Mater* con Sal 45 (46), 2-6. 8-12. E6 otro canto aprobado. |
| Ritos iniciales | `required` | Tras el saludo, acto penitencial con una de sus tres fórmulas y *Señor, ten piedad* si no va incluido. La aspersión dominical no corresponde este viernes. Gloria y Oración colecta `collect` del Misal (IGMR 51-54). |
| Primera lectura, n.º 18 | `required` | `first-reading`, Nm 6, 22-27. Abarca la instrucción a Moisés, la bendición y la promesa final. |
| Salmo responsorial, n.º 18 | P1 · `appointed alternative` | `psalm`, Sal 66 (67), 2-3. 5. 6 y 8, respuesta 2a. Tres estrofas. La última salta del v. 6 al 8. Cabe el canto directo o con respuesta. Si no se canta, se recita el salmo del Leccionario (IGMR 61). |
| Después de la primera lectura | P2, P3, P4 · `permitted` | P2 `gradual-responsory`, GR 408-409, *Diffusa est gratia*, Sal 44 (45), 3bc. 5bc. P3 `simple-responsory`, GS 337 y 324-325, Sal 44 (45), 2ab. 3bc. 8-15, respuesta de 2b. P4 recursos comunes para el canto indicados abajo. No cabe sustituir el salmo por un himno. |
| Segunda lectura, n.º 18 | `required` | `second-reading`, Gal 4, 4-7. Desde la plenitud de los tiempos hasta la condición de heredero, antes del recuerdo de la antigua servidumbre. |
| Aclamación antes del Evangelio, n.º 18 | A1 · `appointed alternative` | `acclamation`, Aleluya, Heb 1, 1-2 según el encabezamiento. El verso español conserva la diversidad de ocasiones y de modos y termina en la mención del Hijo (2a), antes de la herencia y la creación. |
| Aclamación antes del Evangelio | A2, A3 · `permitted` | A2 `gradual-marian-alleluia`, GR 414-415, *Post partum*. A3 `gradual-prophets-alleluia`, GR 52-53, *Multifarie*, adaptación de Heb 1, 1-2a que omite la segunda expresión de diversidad. |
| Aclamación antes del Evangelio | A4, A5 · `permitted` | A4 `simple-alleluia`, GS 325, dos versos de Cant 1, 14 y 4, 12. A5 `simple-alleluiatic-psalm`, GS 326, diez unidades del Cantar, delimitadas abajo. Con dos lecturas previas se canta la aclamación. No se asigna secuencia (IGMR 62-64, 131). |
| Evangelio, n.º 18 | `required` | `gospel`, Lc 2, 16-21. Se nombra Belén al comienzo. Se incluye el día octavo con la circuncisión y la imposición del nombre de Jesús. La presentación queda fuera. |
| Homilía y profesión de fe | `required` | Homilía donde es día de precepto salvo causa grave, recomendada en Hawái. Credo en toda la solemnidad, niceno-constantinopolitano o de los Apóstoles. Inclinación profunda al recordar la Encarnación (IGMR 66, 68, 137 y fila del Misal). |
| Oración universal | I0, I1 · `permitted` | De ordinario con el pueblo (IGMR 69-71, 138). I0 intenciones preparadas para la comunidad. I1 `christmas-intercession`, ejemplo latino de Navidad del formulario común, con monición de día, noche o tiempo y variante de Navidad o manifestación en la tercera intención. Para esta fecha interesan la monición diurna o la del tiempo y la variante de la Natividad. |
| Preparación de los dones | O0, O1, O2, O3 · `permitted` | O0 sin canto. O1 `gradual-offertory`, GR 422, *Felix namque es*. O2 `simple-offertory`, GS 337 y 272-273, *Ave Maria*, cf. Lc 1, 28 en la Vulgata, con Sal 84 (85), 2. 11-13. O3 otro canto aprobado. No hay antífona del ofertorio en el propio del Misal. |
| Oración sobre las ofrendas | `required` | `offerings`, Misal, después de la presentación de los dones (IGMR 77, 363). |
| Prefacio | `required` | `preface`, Misal, Prefacio I de la Virgen María con la mención de su maternidad. Prevalece para este estudio la indicación expresa del día sobre la rúbrica general de los prefacios de Navidad, nn. 35-37. No se deducen tres alternativas más. |
| Plegaria eucarística | `required` · inciso `conditional` | R1 Canon romano, con `communicantes` propio de Navidad en su forma diurna hasta el final de la octava inclusive. R2 otra plegaria compatible, como la II o III, sin ese inciso. La IV tiene prefacio fijo y no procede aquí (IGMR 365 y fila del Canon romano). |
| Antífona de la Comunión | C1 · `appointed alternative` | `communion`, Misal, Heb 13, 8. En ausencia de canto se recita la antífona del Misal (IGMR 86-87). |
| Comunión cantada | C2, C3 · `permitted` | `gradual-communion`, GR 53 y 47, *Exsulta, filia Sion*, adaptación de Zac 9, 9 sin la cabalgadura. C2 `gradual-communion-psalm`, Sal 44 (45), 2ab. 9-14, o C3 `gradual-communion-canticle`, Lc 1, 46-55. Rige el acompañamiento del 1 de enero de la p. 53. |
| Comunión cantada | C4, C5, C6 · `permitted` | C4 `simple-communion-one`, GS 337 y 303-304, *Beata es*, o C5 `simple-communion-two`, GS 337-338, *Sanctum nomen Domini*. Ambas con Lc 1, 46-55. C6 otros cantos permitidos. |
| Después de la distribución | `permitted` | Silencio o un salmo, cántico o himno de alabanza sin texto asignado (IGMR 88). |
| Oración después de la Comunión | `required` | `after-communion`, Misal, antes del rito de conclusión (IGMR 89). |
| Bendición solemne y despedida | B0, B1, B2, B3 · `permitted` | B0 bendición ordinaria. B1 `year-blessing` al comenzar el año, remisión expresa del propio. B2 `marian-blessing` de la Virgen María por facultad general. B3 oración sobre el pueblo según las rúbricas, sin fórmula asignada aquí (IGMR 167, 185). Despedida ordinaria sin texto propio. |

### Límites de los cantos

P4 comprende, al cantar, la respuesta común de Navidad y el salmo del tiempo
del [OLM, nn. 173-174, p. 97](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=151),
Sal 97 (98), 1. 2-3ab. 3cd-4. 5-6, respuesta 3c según el OLM. Queda por
comprobar su división en el *Leccionario* impreso. También se admite una
antífona con salmo de colección aprobada, incluso en forma responsorial o
métrica (IGMR 61). E6, O3 y C6 admiten colecciones de salmos y antífonas
u otro canto litúrgico adecuado con la aprobación de la Conferencia Episcopal
o del obispo diocesano (IGMR 48, 74, 87).

El [GS, prenotandos 17 y 19-21, pp. X-XII](https://media.churchmusicassociation.org/books/graduale_simplex.pdf#page=11)
permite elegir uno o más versos para entrada, ofertorio y Comunión conservando
el sentido íntegro. En la entrada y la Comunión cabe la doxología final. En
este orden de lecturas el salmo responsorial sigue a Nm y el salmo aleluyático
o el Aleluya con sus versos sigue a Gal. De los diez versos de P3 y de los
diez de A5 se eligen al menos cinco en cada caso. GS 21 y pp. 454-462 ofrecen
también con carácter general para la Comunión Sal 33 (34) con Aleluya o
*Gustate*, Sal 22 (23) con *Ego sum panis vivus*, el cántico de María con
*Sanctum nomen Domini* o *Ubi caritas*. No consta una elección local.

A4 y A5 llevan el nombre del libro sin cifras. La comparación con el Cantar
en la numeración de la Vulgata da para A5 las siguientes correspondencias.
La unidad 1 toma Cant 1, 14 (paralelo en 4, 1). Las unidades 2-5 toman
2, 11-12. 13b. 14b. La cuarta une la tórtola del v. 12 con las viñas del
v. 13. Quedan fuera la higuera y la invitación de ese versículo. La quinta
empieza con el deseo de oír la voz. Las unidades 6-8 proceden de 4, 10c-12.
La séptima combina los vestidos de 4, 11 con la comparación final de 4, 10.
La novena recoge la llamada de 5, 2b y la décima corresponde a 6, 3.
Se trata de pasajes de procedencia, con adaptaciones y cortes internos.

## Texto de estudio y comprobaciones pendientes

El [registro de derechos](../../../../../../../../../sources/inventories/liturgical-spanish-us-rights-v1.toml)
permite usar el título individual como nombre. Se respetan los derechos de la
USCCB y la Conferencia Episcopal Mexicana sobre el *Misal Romano* (© 2014)
y de la USCCB sobre las adaptaciones y propios estadounidenses (© 2017).
Las oraciones se identificarán por su inicio latino y se explicará en español
lo que piden. Quedan excluidas la reproducción o paráfrasis cercana del
*Misal* o del *Leccionario* en español, las traducciones para la oración
vocal y la reproducción de partituras. Para las lecturas se darán las citas
y el enlace español de la fecha.

La Biblia de Félix Torres Amat (Barcelona, Montaner y Simón, 1883-1884,
transcripción de Emendatio bajo CC0) es el texto de estudio de dominio
público. Al primer uso y en el apéndice de alcance se indicará esta distinción.
El texto que se proclama en la Misa es el del *Leccionario*. Se comprobó que hay texto para todos los
pasajes indicados en las ocho tablas de versículos de
`src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/`.
La línea 1 de cada tabla es la cabecera. Para un versículo parcial se
indica la línea que lo contiene. Las adaptaciones litúrgicas se estudian
por comparación con la Biblia.

| Tabla | Pasaje y líneas disponibles |
| --- | --- |
| `04-numeros.tsv` | Nm 6, 22-27 en 242-247. |
| `21-salmos.tsv` | Sal 44 (45), 2-3. 5. 8-15 en 686-687, 689, 692-699. Sal 45 (46), 2-6. 8-12 en 704-708 y 710-714. Sal 66 (67), 2-3. 5. 6 y 8 en 1005-1006, 1008-1009 y 1011. Sal 84 (85), 2. 11-13 en 1394 y 1403-1405. Sal 92 (93), 1 en 1552. Para P4, Sal 97 (98), 1-6 en 1616-1621. Para las opciones generales, Sal 22 (23) en 314-319 y Sal 33 (34) en 469-491. |
| `24-cantar-de-los-cantares.tsv` | Cant 1, 14 en 15. Cant 2, 11-14 en 28-31. Cant 4, 1. 10-12 en 46 y 55-57. Cant 5, 2 en 63. Cant 6, 3 en 81. |
| `27-isaias.tsv` | Is 9, 2. 6 en 178 y 182, equivalentes a Is 9, 1. 5 en la referencia corregida del Misal. |
| `43-zacarias.tsv` | Zac 9, 9 en 131. |
| `49-lucas.tsv` | Lc 1, 28. 33. 42. 46-55 en 29, 34, 43 y 47-56. El v. 42 es paralelo a la salutación de O2. Lc 2, 16-21 en 97-102. |
| `55-galatas.tsv` | Gal 4, 4-7 en 79-82. |
| `65-hebreos.tsv` | Heb 1, 1-2 en 2-3 y Heb 13, 8 en 287. |

Los registros `scan-collation-*` cubren Sal 84 (85), 2. 11-13 en la hoja
AI158 0050. Las tablas `scan-corrections-*` no señalan ninguna de las
citas de la Misa. En Sal 45 (46), 10 se comprobó «Como» en el impreso
(AI158 0032, col. 33) frente a «Cómo» en la línea 712 de la transcripción.
Para las citas se cotejaron las imágenes, incluidas las cursivas de las
adiciones de Torres Amat. Conviene distinguir el sujeto del clamor en
Gal 4, 6 y lo que hacen los pastores en Lc 2, 17 en cada versión.

La consulta del Misal de altar se limita a las muestras de Catholic Book
Publishing y Liturgical Press identificadas en el formulario común. El
índice de Catholic Book Publishing distingue los textos musicalizados y
anuncios (apéndice II) de los formularios de la oración universal (VI).
El anuncio de la Natividad no se añade a esta Misa. Liturgical Press
permite comprobar la mención de la octava en el Canon romano. Falta el
cotejo íntegro del propio, las bendiciones y el ejemplo de oración universal
en el libro de altar estadounidense, así como el de la reimpresión latina
íntegra de 2008. Al examinar las peticiones hay que distinguir entre pedir a Dios
que complete su obra y pedir la alegría de verla cumplida. El latín de la
oración sobre las ofrendas pide esta alegría. La oración después de la
Comunión se dirige al Padre. No se atribuirá al libro en español una redacción
deducida del latín.

La investigación documenta los cotejos y sus límites en `propers/verified.md`,
`instance/manifest.md` y `research/scope.md`. Cada cita tiene su testimonio
en `research/renderings.toml`. Se conservan las 32 claves indicadas y las
interpretaciones `lawgiver` y `children` del expediente de correspondencias.
Los argumentos se comprobaron en fuentes españolas o en las lenguas originales.
