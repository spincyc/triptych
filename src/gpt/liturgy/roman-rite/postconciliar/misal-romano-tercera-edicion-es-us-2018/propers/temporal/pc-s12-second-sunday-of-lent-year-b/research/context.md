# II Domingo de Cuaresma · Año B

## Domingo 21 de febrero de 2027

El plan de producción de 27 de diciembre de 2026 autoriza la preparación
local de los tres documentos de GPT en español de los Estados Unidos,
con homilía para una asamblea parroquial hispana de adultos. Modalidad
`rights-limited`. Rito romano posconciliar, calendario general y propio
de los Estados Unidos. No se ha identificado una celebración parroquial
concreta ni se presupone elección local alguna.

El registro estable (`guidance/liturgy/postconciliar-propers-registry.md`)
asigna al domingo el número `PC-S12`. El [registro de la edición](../../../registry/README.md)
adopta la [clave PC-S12-B](../../../registry/formula-dispositions.md),
`pc-s12-second-sunday-of-lent-year-b`, y registra la
[fecha](../../../registry/occurrences-2027.md) con el n.º 26. El
[formulario común de PC-S12](../../shared/formularies/pc-s12-second-sunday-of-lent/propers/verified.md)
es el único titular de las oraciones, antífonas y rúbricas del Misal para los
tres ciclos. Cada clave del Misal en el cuadro remite a la fila homónima
de ese cotejo. La regla `REGISTER_FORMULARY` del Makefile resuelve esa
dependencia para los tres documentos. Incluirla junto con los tres
registros de la edición en las dependencias de investigación y publicación.

El año litúrgico va del 29 de noviembre de 2026 al 27 de noviembre de
2027. El resto de dividir 2027 entre tres es dos. Corresponde el año B
solicitado. El ciclo ferial I del Tiempo Ordinario no interviene. Con
Pascua el 28 de marzo, Ceniza cae el 10 de febrero y el segundo domingo
el 21, 35 días antes de Pascua (`guidance/liturgy/calendar-computation.md`).
El [calendario de la USCCB](https://www.usccb.org/resources/2027cal.pdf#page=20),
pp. 5, 18 y 54 (PDF 7, 20 y 56, `usccb-pdf-d7997b57`), confirma
el ciclo, con último domingo B el 21 de noviembre, la fecha y el color
morado. En *Títulos litúrgicos* se toma el segundo ordinal de la serie
de Cuaresma, «II Domingo de Cuaresma», del pasaje registrado
`titulos-liturgicos-domingos-de-cuaresma-y-del-tiempo-ordinario`.
Solo se emplea el nombre individual según `[celebration_titles]`.
Las Normas universales 59–60 (Misal latino, PDF 70–71) dan a este domingo
el rango I.2. La memoria libre de san Pedro Damián (III.12) no lo
sustituye, aunque aparezca un enlace a esa memoria al pie de las lecturas.

## Libros y lecturas

Rigen el *Misal Romano*, tercera edición para las diócesis de los Estados
Unidos (2018), y el *Leccionario* mexicano usado en español en este país.
La [página española de la USCCB del 21 de febrero](https://bible.usccb.org/es/bible/lecturas/022127.cfm)
lleva el mismo título y el n.º 26. El aviso de la línea 764 atribuye
los *Leccionarios* I–III a la Comisión Episcopal de Pastoral Litúrgica
de la Conferencia Episcopal Mexicana (© 1987, quinta edición de septiembre
de 2004). El salmo de la página pertenece a esa edición y puede diferir
del que se cante en la parroquia. El número corresponde a la página
y al *Ordo lectionum Missae* (OLM). Queda por comprobar la numeración
en el impreso mexicano.

El 27 de diciembre de 2026 se cotejaron las imágenes del calendario y del
[OLM, segunda edición típica, 1981](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=74),
p. 20, nn. 25–27 (PDF 74, `internet-archive-scan-pdf-ed4bc14e`), y la
página del día (`lectionary-26-html-f56154de`, 55 802 bytes, líneas
654–656, 670–703, 716 y 764 del HTML). Se comprobaron las huellas de
los tres archivos. No hay forma breve ni otra serie en el n.º 26.
El reenvío al n.º 25 se limita al versículo antes del Evangelio.
La opción del año A y las Misas rituales de los escrutinios de los
domingos III a V no se extienden a este formulario.

Los nombres de las partes de la Misa y las abreviaturas siguen
`src/sources/inventories/liturgical-terms-es-us-v1.toml`. Se emplean
Gn (Génesis), Sal (Salmos), Rm (Romanos), Mc (Marcos), Mt (Mateo),
Ez (Ezequiel) y 1 Pe (primera carta de san Pedro). Primero figura
el número del salmo en la Vulgata y entre paréntesis el hebreo.
«Antífona de la Comunión» es la convención del inventario. «Oración
sobre el pueblo» corresponde a la última oración propia.

| Lugar | Texto propio, referencia y condición |
| --- | --- |
| Antífona de entrada | `entry`. Una de las alternativas `entrance-face` o `entrance-mercy` del formulario común, salvo otra opción de canto o la procesión estacional. |
| Oración colecta | `collect`, obligatoria también tras la procesión. Se omite el Gloria. |
| Primera lectura | `first-reading`, obligatoria. N.º 26, Gn 22, 1-2. 9-13. 15-18 (670–675). |
| Salmo responsorial | `psalm-stanzas`, salmodia obligatoria. N.º 26, Sal 115 (116), 10 y 15. 16-17. 18-19. `psalm-response`, respuesta indicada en Sal 114 (116), 9 (677–682). Véase la diferencia de contenido más abajo. |
| Segunda lectura | `second-reading`, obligatoria. N.º 26, Rm 8, 31b-34 (684–689). |
| Aclamación antes del Evangelio | `acclamation`, n.º 26, cf. Mc 9, 7 (691–696), adaptación con aclamación cuaresmal antes y después del versículo. Cabe la sustitución por canto del Gradual. Sin Aleluya ni secuencia. |
| Evangelio | `gospel`, obligatorio. N.º 26, Mc 9, 2-10 (698–703). |
| Después del Evangelio | Homilía obligatoria con el pueblo salvo causa grave. Credo obligatorio con las dos formas del Ordinario. Oración universal habitual con intenciones abiertas. |
| Preparación de los dones | `offertory`, canto permitido, sin elección acreditada. |
| Oración sobre las ofrendas | `offerings`, obligatoria. |
| Plegaria eucarística | `preface`, prefacio propio obligatorio. Plegaria compatible sin inserción propia de este domingo. |
| Antífona de la Comunión | `communion`, la del formulario común u otra opción de canto. Al terminar la distribución cabe un salmo, himno u otro canto de alabanza. |
| Oración después de la Comunión | `after-communion`, obligatoria. |
| Antes de la bendición final | `prayer-over-people`, obligatoria. Sin despedida exclusiva. |

### Diferencias que afectan a la interpretación

- El calendario, p. 18, y el OLM 26 señalan Gn 22, 1-2. 9a. 10-13.
  15-18. La página española incluye en el v. 9 la atadura de Isaac y
  su colocación en el altar. No se debe tratar esa escena como ausente
  de la primera lectura española. Se omiten los vv. 3-8 y 14.
- La respuesta española expresa confianza, más próxima por el sentido
  al v. 10 que al caminar del v. 9 en el OLM. Se conserva la referencia
  impresa del estribillo sin atribuirle una correspondencia literal.
- La página atribuye el versículo a Marcos. El OLM 25 no pone referencia
  bíblica en ese lugar. La alusión al resplandor de la nube también
  merece comparación con Mt 17, 5. Se distinguen el versículo de la
  página española, la narración de Marcos y la antífona de la Comunión.

## Opciones de celebración

Se consultaron los capítulos [II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2)
y [VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7)
de la IGMR en español para los Estados Unidos, en las copias registradas
`wayback-2026-10-07-chapter-ii-4bc66e8c` y
`wayback-2026-06-13-chapter-vii-fd465f07`, con huellas comprobadas.
El vocabulario de la serie usa *Instrucción General del Misal Romano*.
El capítulo II y el índice del editor dicen *Institución*.

- `station-procession` (conditional). La reunión y la procesión estacional
  reemplazan la entrada ordinaria. Para las cuatro opciones de oración,
  letanías y llegada, véanse las rúbricas del formulario común.
- `sprinkling` (ritual substitution). En la entrada ordinaria, tras
  el saludo, la aspersión dominical puede sustituir el acto penitencial
  (IGMR 51–52). Véanse las bendiciones y cantos en el formulario común.
  En el rito ordinario sin aspersión, *Ordo Missae* 4–7 (PDF 303–305),
  cabe una de tres fórmulas penitenciales. Sigue el Señor, ten piedad
  si no se ha dicho en el acto penitencial.
- `entry` y `communion` (conditional, IGMR 48, 87–88). Para el canto,
  la antífona del Misal o la del Gradual Romano con su salmo, la antífona
  y el salmo del Gradual Simple, otra colección de salmos y antífonas
  aprobada o un canto adecuado con la aprobación debida. Sin canto se
  recita la antífona del Misal. El sacerdote puede adaptar la de entrada
  como monición. `offertory` (permitted, IGMR 74) sigue la norma del
  canto de entrada aun sin procesión de los dones.
- `psalmody` (conditional, IGMR 61). Canto con respuesta o seguido.
  Si no es posible cantar, recitación. Se admiten para el canto el
  gradual del Gradual Romano, la salmodia del Gradual Simple conforme a
  sus rúbricas o una antífona y salmo de colección aprobada. No se
  sustituye por un himno. El OLM 173–174, p. 97 (PDF 151), ofrece para
  el canto en Cuaresma una respuesta común y tres salmos. Sal 50 (51),
  3-4. 5-6a. 12-13. 14. 17 (R. cf. 3a), Sal 90 (91), 1-2. 10-11.
  12-13. 14-15 (R. cf. 15b) y Sal 129 (130), 1-2. 3-4ab. 4c-6. 7-8
  (R. 7). Comprobar su presentación territorial.
- `gospel-verse` (appointed alternative, IGMR 62b–63, 357). Cabe otro
  salmo o un tracto del Gradual. En el OLM, p. 129 (PDF 183), figuran
  ocho aclamaciones cuaresmales, nn. 1–8. Las disposiciones para una sola
  lectura antes del Evangelio no corresponden a esta Misa.
- El [índice de la CMAA](https://media.churchmusicassociation.org/pdf/propers1974.pdf#page=2)
  (PDF 2, `table-1d5f6da6`) facilita la búsqueda en el Gradual Romano.
  Indica *Tibi dixit cor meum*, gradual *Sciant gentes*, tracto
  *Commovisti*, ofertorio *Meditabor* sin Aleluya y Comunión *Visionem*.
  Son pistas secundarias. Faltan el cotejo con los dos Graduales y
  sus límites exactos. No consta uso local.
- `profession` (required, IGMR 66, 68–71). Véanse en el formulario
  común los dos símbolos y los modelos de oración universal.
- `proper-preface` (required, IGMR 365). Son compatibles el Canon
  romano y las plegarias II y III. La IV tiene prefacio fijo y queda
  excluida. Para la condición pendiente de las plegarias de la
  Reconciliación véase el formulario común.

## Biblia de estudio y cotejo del impreso

Se leyeron los miembros USFM de Félix Torres Amat, *Sagrada Biblia*,
Barcelona, Montaner y Simón, 1883–1884, transcripción de Emendatio
(CC0 1.0), edición `1883-barcelona-montaner-y-simon`. Se comprobaron
las huellas de GEN, PSA, ROM, MRK y MAT. Están todos los versículos
necesarios. Hay que respetar las siguientes divisiones.

| Uso | Texto disponible en Torres Amat |
| --- | --- |
| Entrada, primera opción | Sal 26, 8-9a. |
| Entrada, segunda opción | Sal 24, 6. 3a. 22. La cláusula sobre los enemigos se encuentra en 3a. El v. 2 sirve de contexto. Conservar el orden y la referencia del Misal al distinguir la adaptación de la cita bíblica. |
| Primera lectura | Gn 22, 1-2. 9-13. 15-18. Se conserva entero el v. 9. |
| Salmo y respuesta | Respuesta en Sal 114, 9. Estrofas en Sal 115, 10 y 15. 16-17. 18-19 del impreso barcelonés, equivalentes a 1 y 6. 7-8. 9-10 en la transcripción de Emendatio. |
| Segunda lectura | Rm 8, 31b-34, desde la segunda pregunta del v. 31. |
| Aclamación y Evangelio | Mc 9, 6 para la voz en la nube y Mc 9, 1b-9 para el episodio. La proclamación empieza al tomar Jesús a los tres discípulos, sin la indicación de seis días del comienzo del v. 1. Termina cuando discuten entre sí sobre la resurrección. El v. 10 de Torres Amat pasa a la pregunta sobre Elías. |
| Comunión | Mt 17, 5, con las palabras del Padre dentro del relato. |

La Clementina y Torres Amat coinciden en la división de Mc 9. En el
Sal 115 las imágenes AI158, hojas 0063–0064, columnas 84–85, corrigen
la descripción digital. El impreso continúa los vv. 10-19, como Challoner
en `douay-rheims`. La transcripción reinicia en 1 como la Clementina.
La [cronología](chronology-inputs.toml) conserva la numeración de la
Vulgata que emplea la página española del día (líneas 677–682).
Sal 114 (116), 9 figura por separado como respuesta, sin cambio de
versículo. Solo las estrofas de Sal 115 (116), 10. 15-19 llevan
`division = "clementine-restart"` para consultar los vv. 1. 6-10
en la Clementina digital (`guidance/scripture-chronology.md` §14.1).

También se localizaron los versos de Sal 50, 90 y 129 para el canto
común y Sal 50, 9, Ez 36, 25-26 y 1 Pe 1, 3-5 para la aspersión. La
presencia del pasaje bíblico no proporciona el canto litúrgico.

En las tablas `scan-collation-6fcf70b4` y `scan-collation-f5fb50f1`
la cobertura del conjunto propio se limita a la zona de Sal 24, 2-3
(AI158, hoja 0022). No se halló corrección para los pasajes propios en
`scan-corrections-26102476` ni en `scan-corrections-713b360d`.
Se cotejaron las nueve imágenes indicadas en el
[registro de adquisiciones](acquisitions.md). El [registro de citas](renderings.toml)
identifica las adiciones en cursiva que el USFM no distingue. No atribuir esas
glosas al texto sagrado.

Aplicar `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`.
Solo se darán inicios latinos y descripciones españolas de las oraciones.
No reproducir ni parafrasear de cerca el *Misal* ni el *Leccionario*
en español. Citar el n.º 26, los límites y la página del día. Al primer
uso de la Escritura y en el apéndice de alcance se identificará a Torres
Amat como Biblia de estudio de dominio público y al *Leccionario* como
texto de la proclamación. No se compondrá ni traducirá ninguna oración
para rezarla. Para el cotejo territorial pendiente y los límites de la
recepción estudiada, véase el [alcance](scope.md).
