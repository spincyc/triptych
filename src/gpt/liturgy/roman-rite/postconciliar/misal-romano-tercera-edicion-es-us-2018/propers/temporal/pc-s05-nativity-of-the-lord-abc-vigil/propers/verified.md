# Natividad del Señor · Cotejo de la Misa vespertina de la vigilia

Al 17 de diciembre de 2026, el [inventario ordenado](../instance/manifest.md) comprende los elementos de `PC-S05-ABC-VIGIL` y sus alternativas. Para las oraciones, las antífonas del Misal, el Ordinario y las rúbricas propias rige el único [formulario común de la Natividad](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md). Los estados de la colecta, la oración sobre las ofrendas y la oración después de la Comunión, así como los actos del Ordinario, se precisan en el [orden de celebración](../research/context.md#inventario-en-orden-de-celebración) por referencia a ese formulario. El cotejo del Misal de altar estadounidense se limita a dos muestras editoriales. El cotejo de las lecturas y de los cantos se detalla a continuación.

## El Leccionario y el orden del salmo

La [USCCB, Misa vespertina de la vigilia](https://bible.usccb.org/es/bible/lecturas/122526-Vigil.cfm), da el n. 13 en la página del **25** de diciembre. Para la hora de la celebración rige la víspera. Se cotejó el testigo de 58 774 bytes, SHA-256 `43f01549414c17548512f1ffbd39126b663370fd6fa6ecd3b593d44d28379a9c`. Los números de línea se refieren a ese HTML.

| Parte | Líneas | Observaciones |
| --- | --- | --- |
| Identificación | 663–668 y 832 | La nota de la USCCB remite a los *Leccionarios* I–III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia Episcopal Mexicana (CEM), © 1987, 5.ª edición, septiembre de 2004. Por razones de permisos, en la página figura la versión mexicana del salmo. La redacción que se oiga en una parroquia puede variar. |
| Primera lectura | 683–708 | Is 62, 1-5. El nombre nuevo se anuncia a Jerusalén en el v. 2. En el v. 4 se distingue la ciudad de su tierra y el v. 5 termina con la alegría de Dios. |
| Salmo responsorial | 710–730 | Sal 88 (89). El encabezado enumera 4-5. 16-17. 27 y 29. En el cuerpo, el juramento a David (4-5) precede a la invocación al Padre y a la fidelidad de la alianza (27 y 29). La dicha del pueblo (16-17) cierra el salmo. La respuesta, 2a, abre el canto y sigue a cada estrofa. Se excluye el v. 28. |
| Segunda lectura | 734–737 | Hch 13, 16-17. 22-25. La introducción sitúa a Pablo en la sinagoga de Antioquía de Pisidia. Tras el éxodo se pasa a David. Quedan fuera los vv. 18-21, incluido Saúl. El testimonio del Bautista cierra la lectura antes de la nueva interpelación del v. 26. |
| Aclamación | 739–747 | El versículo anuncia el reinado del Salvador. No lleva cita bíblica. |
| Evangelio | 751–768 y 771–779 | Mt 1, 1-25 o 1, 18-25. Solo en la forma larga se proclaman la genealogía y la cuenta de las generaciones. Las dos formas incluyen el anuncio a José, la profecía de Emmanuel, la acogida de María y la imposición del nombre. |

El [*Ordo lectionum Missae* de 1981](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=65), n. 13, PDF 65, da las citas del encabezado en el mismo orden numérico. La ordenación de las estrofas consignada en [las referencias bíblicas](../research/chronology-inputs.toml) sigue el cuerpo de la página española. El v. 28 pertenece al contexto del salmo aun cuando hable del primogénito, palabra que también se encuentra en Mt 1, 25 de Torres Amat.

## Opciones y autoridad

Se han consultado los capítulos [II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2), [IV](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-4) y [VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7) de la *Instrucción General del Misal Romano* (IGMR), edición estadounidense en español. Los cantos de los graduales son opciones. No consta ninguna elección local.

| Clave | Estado | Autoridad y alcance |
| --- | --- | --- |
| `vigil-set` | `required` | OLM 13, IGMR 357. Se estudia el conjunto de la vigilia con las tres lecturas. |
| `gospel-long`, `gospel-short` | `appointed alternative` | OLM 13, IGMR 360. Se elige una de las dos formas según el bien de la asamblea. |
| `entrance`, `communion` | `conditional` | IGMR 48 y 87. Las antífonas del Misal se pueden cantar. Si no hay canto se siguen las disposiciones para su recitación. |
| `gradual-entrance`, `simple-entrance`, `gradual-offertory`, `simple-offertory`, `gradual-communion`, `simple-communion` | `permitted` | IGMR 48, 74 y 86–87. Para el ofertorio se aplican las normas del canto de entrada. Otras colecciones y cantos requieren la aprobación correspondiente. |
| `gradual-responsory`, `simple-responsory` | `permitted` | IGMR 61. Después de Isaías cabe el responsorio del Gradual Romano o el salmo del Gradual Simple. También se prevén las opciones comunes cantadas y las de colecciones aprobadas. No se sustituye el salmo por un himno. |
| `acclamation`, `gradual-alleluia`, `simple-alleluia`, `simple-alleluiatic-psalm` | `appointed alternative` | IGMR 61–62 y Gradual Simple, prenotandos 20.1. Con dos lecturas antes del Evangelio, en este tiempo el salmo aleluyático del Gradual Simple alterna con el Aleluya después de los Hechos. El n. 63 de la IGMR trata el supuesto de una sola lectura antes del Evangelio. |
| `nativity-intercession` | `permitted` | IGMR 69–71. El modelo navideño del apéndice V del Misal latino, n. 4 se ofrece como ejemplo para la oración universal. Las peticiones concretas quedan abiertas. |
| `preface-light`, `preface-restoration`, `preface-exchange` | `appointed alternative` | Se elige uno de los tres prefacios de Navidad. IGMR 365. Las plegarias I y III son adecuadas para la solemnidad. La II admite otro prefacio. La IV lleva prefacio fijo y no se combina con estas opciones. |
| `communicantes` | `conditional` | Solo con la plegaria eucarística I, en la forma nocturna indicada en el formulario. |
| `nativity-blessing` | `permitted` | La bendición solemne queda a elección del celebrante. |

La elección de una serie distinta (`christmas-day-use`) queda bajo condición. Se distingue el empleo del n.º 13 el día de Navidad de la sustitución de esta serie por la de medianoche, la aurora o el día en la vigilia. Véanse [las tres series y los límites de la facultad](../research/context.md#alcance-de-la-elección-de-lecturas). La rúbrica del OLM sigue a las dos formas de Mateo. La edición estadounidense en inglés coloca sus rúbricas antes de Isaías. El Directorio homilético, n.º 110, y la práctica documentada en Davenport apoyan una lectura amplia. Para aplicar esta última a toda la edición estadounidense en español falta comprobar el alcance de la adaptación y la rúbrica del Leccionario mexicano. La IGMR 361–363 presupone una facultad concedida. No queda acreditada una autorización para combinar libremente lecturas de series distintas.

Los [textos comunes para el canto en Navidad](../research/context.md#condiciones-de-las-opciones), OLM 173–174, tampoco modifican la identidad de la Misa. La numeración latina de la respuesta del Sal 97 (98) en el n.º 174 es 3c. La tabla de la edición estadounidense en inglés señala 3cd. Se ha verificado la distinción sin deducir la forma mexicana.

## Cantos de la solemnidad

En el [*Graduale Romanum*](https://archive.ccwatershed.org/media/pdfs/14/03/03/10-57-11_0.pdf#page=38), Solesmes, 1979, pp. 38–41, se cotejó la sección de la vigilia hasta la rúbrica que introduce la Misa de la noche. En el [*Graduale simplex*](https://media.churchmusicassociation.org/books/graduale_simplex.pdf#page=77), segunda edición típica, reimpresión de 2007, pp. 64–69 (PDF 77–82), hay un conjunto para la solemnidad. Sus números de estrofa se distinguen de los versículos bíblicos. La división en letras expresa los cortes según el sentido del pasaje.

| Lugar | Gradual Romano | Gradual Simple |
| --- | --- | --- |
| Entrada | P. 38. *Hodie scietis*. El epígrafe agrega Is 35, 4 a Ex 16, 6-7. El versículo corresponde a Sal 23 (24), 1. | P. 64. *Dominus dixit*, Sal 2, 7. En los seis versos se reconocen 1. 6a. 8-11. 13b. En el v. 6 habla quien instituye al rey. La última línea une el servicio con temor y la dicha del que confía. |
| Después de la primera lectura | Pp. 38–39. El responsorio retoma la doble referencia de la entrada. La indicación Sal 79 (80), 2. 3 termina en el canto al nombrar a Manasés (3a). | P. 65. Sal 109 (110). La respuesta toma parte de 3b. Los ocho versos reúnen 3a. 1a. 2. 4-5. 7. Los vv. 2 y 4 se dividen en dos cada uno. Del v. 1 se canta hasta la invitación a sentarse a la derecha. |
| Después de la segunda lectura | Pp. 39–40. Aleluya con *Crastina die*, sin atribución bíblica. | Pp. 66–67. Aleluya con Sal 97 (98), 1ab. 2, o salmo aleluyático con 1-4 en seis versos. Solo el segundo incluye el brazo victorioso y la fidelidad a Israel. |
| Ofertorio | P. 40. *Tollite portas*, Sal 23 (24), 7. | P. 67. *Laetentur caeli*, Sal 95 (96), 11a. 13a. Cinco versos con 1-3. 8b-9a. 13b. |
| Comunión | Pp. 40–41. *Revelabitur*, cf. Is 40, 5. La lista de Sal 23 (24), 1-8, aún pertenece a la vigilia. | Pp. 68–69. *Viderunt omnes*, Sal 97 (98), 3cd. Siete versos con 1ab. 4-9. El sexto une el v. 8 al comienzo del v. 9. |

Según los [prenotandos del Gradual Simple](https://media.churchmusicassociation.org/books/graduale_simplex.pdf#page=12), nn. 19–21, para los cantos procesionales cabe elegir uno o más versos que conserven un sentido completo. La doxología breve puede añadirse a la entrada y la Comunión. Cuando el salmo entre lecturas tiene más de cinco versos se cantan por lo menos cinco. El n. 21 permite además en la Comunión el Sal 33 (34) con las respuestas previstas y otros cantos adecuados. Es una facultad general. No consta que se haya elegido para esta celebración.

## Texto de estudio y límites

El [registro de derechos](../../../../../../../../../sources/inventories/liturgical-spanish-us-rights-v1.toml) distingue las referencias del texto protegido. La autorización de la CEM para la página de la USCCB no se extiende a este estudio. Se remite al Leccionario y al Misal sin reproducir textos litúrgicos ni partituras. No se prepara ninguna traducción para la oración vocal.

En la primera cita bíblica y en el apéndice de alcance debe constar que *La Sagrada Biblia* de Félix Torres Amat, Barcelona, Montaner y Simón, 1883–1884, es un texto de dominio público para el estudio, en transcripción de Emendatio (CC0). La proclamación en la Misa se rige por el Leccionario. [Las fichas de los pasajes](../research/renderings.toml) identifican los cortes y el testigo. Se conservan la ortografía y los pronombres de la edición. La transcripción tabular no distingue las cursivas del impreso.

- En Ex 16, 6-7 se recuerda la salida de Egipto ya realizada. Para la referencia doble del Gradual Romano, Is 35, 4 ofrece la promesa de salvación. En Is 40, 5, Torres Amat termina con la palabra pronunciada por Dios. La antífona se reconoce como adaptación.
- En Is 62, 4-5 Torres Amat acentúa la repoblación de la tierra y menciona a los hijos que la habitarán. En la página de la USCCB el que se desposa es el hacedor. Se mantiene la diferencia incluso al explicar la alegría del esposo.
- En Hch 13, 22 el demostrativo inicial de Torres Amat alude a Saúl, del v. 21. Conviene explicar su antecedente fuera del texto y marcar la interrupción entre los vv. 17 y 22.
- En Mt 1, 7-8 la página de la USCCB da Asaf donde Torres Amat da Asá. En 1, 25 solo este último testigo, entre los dos aquí comparados, llama primogénito al niño. Ambos distinguen el singular del mandato a José en 1, 21 y el plural de 1, 23.
