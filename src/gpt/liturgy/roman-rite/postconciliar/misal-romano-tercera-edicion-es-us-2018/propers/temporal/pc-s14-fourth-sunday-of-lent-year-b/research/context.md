# IV Domingo de Cuaresma · 7 de marzo de 2027 · Año B

Rito romano posconciliar, calendario general y propio de las diócesis
de los Estados Unidos. Estudio, síntesis y homilía de GPT para una
asamblea parroquial hispana de adultos, en español estadounidense.
El plan `guidance/liturgy/propers-production-plan.md` autoriza su
preparación local desde el 27 de diciembre de 2026. Modalidad
`rights-limited`. Fecha del cotejo inicial, 27 de diciembre de 2026.

## Identidad y fecha

`guidance/liturgy/postconciliar-propers-registry.md` fija el domingo
`PC-S14`. El [registro de esta edición](../../../registry/README.md)
[adopta](../../../registry/formula-dispositions.md) la clave
`PC-S14-B`, `pc-s14-fourth-sunday-of-lent-year-b`, n.º 32.
La [fecha nacional](../../../registry/occurrences-2027.md) admite el
n.º 31. No consta calendario diocesano, de instituto, de parroquia ni
de iglesia particular.

Según `guidance/liturgy/calendar-computation.md`, la Pascua del 28 de
marzo da el Miércoles de Ceniza el 10 de febrero y el cuarto domingo
el 7 de marzo, tres semanas antes de Pascua. El ciclo solicitado y
el de la fecha coinciden. El año litúrgico va del 29 de noviembre de
2026 al 27 de noviembre de 2027. El resto de dividir 2027 entre tres
es dos, año B. El ciclo ferial I del Tiempo Ordinario no interviene.
El [calendario de la USCCB](https://www.usccb.org/resources/2027cal.pdf#page=7),
pp. 5 y [20](https://www.usccb.org/resources/2027cal.pdf#page=22)
(PDF 7 y 22, `usccb-pdf-d7997b57`), confirma las fechas, el último
domingo B el 21 de noviembre, el color morado o rosado y las dos series.
La nota 6 reserva el n.º 243 para un día de la semana siguiente.
El domingo de Cuaresma prevalece sobre la memoria de las santas Perpetua
y Felicidad, que se omite (Normas universales 59–60, I.2 y III.10,
y Calendario romano general, 7 de marzo, Misal latino, PDF 70–71 y 73).

«IV Domingo de Cuaresma» corresponde al cuarto ordinal en
[*Títulos litúrgicos*](https://www.usccb.org/resources/2027cal.pdf#page=56),
p. 54, pasaje
`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-domingos-de-cuaresma-y-del-tiempo-ordinario`.
Se usa solo el nombre individual conforme a `[celebration_titles]`
del inventario de derechos. Las tres páginas españolas de la fecha
llevan ese mismo título.

## Libros y casos

Rigen el *Misal Romano*, tercera edición estadounidense en español
(2018), y el *Leccionario* mexicano empleado en los Estados Unidos.
Las páginas de la USCCB atribuyen las lecturas a los *Leccionarios*
I–III de la Comisión Episcopal de Pastoral Litúrgica de la Conferencia
Episcopal Mexicana, © 1987, quinta edición de septiembre de 2004.
El salterio que publican es el mexicano. El texto o la respuesta pueden
variar en una parroquia. Los números siguientes son los de la USCCB,
el Ritual y el *Ordo lectionum Missae* (OLM), segunda edición típica
de 1981. Falta comprobar la numeración y el texto en los volúmenes
impresos mexicanos.

El [selector](https://bible.usccb.org/es/bible/lecturas/030727.cfm)
(HTML 663–678, `selector-31-32-html-cbd412b3`) enlaza el año B y
señala el uso del A para el escrutinio. El [OLM 31–32](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=76),
p. 22 (PDF 76, `internet-archive-scan-pdf-ed4bc14e`), y el
[n.º 746](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=401)
(PDF 401, pasaje `initiation-rites-744-747`) distinguen tres casos.

- **B** · `sunday-b`, serie ordinaria del n.º 32 con el
  [formulario dominical S](../../shared/formularies/pc-s14-fourth-sunday-of-lent/propers/verified.md).
- **A** · `sunday-a`, opción del final del n.º 32. Puede elegirse el
  n.º 31 entero aun sin escrutinio. Se conserva S con las piezas que
  corresponden al Evangelio elegido. No se mezclan las dos series.
- **R** · `second-scrutiny`, sustitución ritual cuando se celebra el
  segundo escrutinio de los elegidos para el Bautismo.
  `PC-S14-ABC-SECOND-SCRUTINY` remite a [Misas rituales I, 2 B](../../../ritual/shared/formularies/celebration-of-the-scrutinies/propers/verified.md).
  La letra B designa aquí el segundo rito en cualquier año. Se emplea
  morado. Rigen la norma especial de la Misa y el *Ritual de la
  Iniciación cristiana de adultos* (RICA estadounidense de 2024,
  [p. x](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PR10),
  obligatorio desde el 5 de marzo de 2025), [145–146](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PA104)
  y [164](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PA125),
  conforme a IGMR 372. El n.º 746 exige las lecturas y cantos del 31
  con la opción que se indica abajo. La fecha no prueba la celebración
  de R, ni consta traslado o dispensa. No se prepara otra publicación.

Se cotejaron las imágenes del calendario y del OLM y las respuestas
HTML completas con sus registros. La [declaración de dependencias](review-dependencies.toml)
incluye los tres registros de la edición, S como único titular del
formulario dominical y R para la sustitución condicional. El Makefile
resuelve S mediante `formulary_owner` y R por su ruta expresa mediante
`ritual_audits` en `formulary_inputs`. Conservar ambas dependencias.

## Orden de la Misa

Las abreviaturas y los nombres de las partes siguen
`src/sources/inventories/liturgical-terms-es-us-v1.toml`. Ex indica
Éxodo, 1 Sam el primer libro de Samuel, 2 Cr el segundo de las Crónicas,
Sal los Salmos, Is Isaías, Ez Ezequiel, Jn Juan, Ef la carta a los
Efesios y 1 Pe la primera carta de Pedro. Se da primero el número
del salmo según la Vulgata y entre paréntesis el hebreo. Las claves
remiten a la tabla de S y, en R, a la fila B y al apartado sobre las
plegarias eucarísticas.

| Lugar | Domingo con B o A | Segundo escrutinio |
| --- | --- | --- |
| Antífona de entrada | S, `entrance`. | R, `ritual-entrance`. |
| Oración colecta | S, `collect`, obligatoria. | R, `ritual-collect`, obligatoria. |
| Liturgia de la Palabra | B o A, según el cuadro siguiente. | A con la opción del n.º 746. |
| Homilía y profesión de fe | Homilía con el pueblo salvo causa grave. Credo obligatorio en una de las dos formas. Sigue normalmente la oración universal (IGMR 66–71). | RICA 165–170 en el orden indicado abajo. |
| Preparación de los dones | Cabe un canto sin selección documentada. | Igual. |
| Oración sobre las ofrendas | S, `offerings`, obligatoria. | R, `ritual-offerings`, obligatoria. |
| Prefacio | B requiere `lent-i` o `lent-ii`. A requiere `born-blind`. | `born-blind` obligatorio. |
| Plegaria eucarística | Compatible con el prefacio. Sin inserción propia. | Menciones obligatorias según la plegaria. |
| Antífona de la Comunión | B, `city`. A, `belief`. | R, `ritual-belief`. |
| Oración después de la Comunión | S, `after-communion`, obligatoria. | R, `ritual-after`, obligatoria. |
| Antes de la bendición | S, oración sobre el pueblo `people`, obligatoria. | R carece de oración sobre el pueblo propia. No consta el traslado de la dominical. |

Para la reunión estacional con procesión (`station`) rigen las rúbricas
comunes de S. En la entrada ordinaria, saludo, acto penitencial y
Señor, ten piedad si aún no se ha dicho. Cabe la aspersión dominical
en lugar del acto penitencial (IGMR 48–54 y S, apéndice II). Se omiten
el Gloria y el Aleluya. No hay secuencia ni despedida final propia.
No corresponde la Comunión del hijo pródigo en ninguno de los tres casos.

### Lecturas y cantos

| Lugar | [B, n.º 32](https://bible.usccb.org/es/bible/lecturas/030727-YearB.cfm) | [A, n.º 31](https://bible.usccb.org/es/bible/lecturas/030727-YearA.cfm) y R, n.º 746 |
| --- | --- | --- |
| Primera lectura | `cyrus`, 2 Cr 36, 14-16. 19-23 | `david`, 1 Sam 16, 1b. 6-7. 10-13a. Solo R permite en su lugar `scrutiny-exodus`, Ex 13, 21-22. |
| Salmo responsorial | `exile`, Sal 136 (137), 1-2. 3. 4-5. 6 | `shepherd`, Sal 22 (23), 1-3a. 3b-4. 5. 6 |
| Respuesta | `remember`, v. 6a | `trust`, v. 1 |
| Segunda lectura | `grace`, Ef 2, 4-10 | `awaken`, Ef 5, 8-14 |
| Aclamación antes del Evangelio | `world`, Jn 3, 16 | `light`, Jn 8, 12b |
| Evangelio | `gospel`, Jn 3, 14-21 | `gospel-long`, Jn 9, 1-41 o `gospel-short`, Jn 9, 1. 6-9. 13-17. 34-38 |

Se proclaman las tres lecturas. La elección entre las dos extensiones
de Jn 9 se hace por razones pastorales (IGMR 357, 360–362). Ambas
llevan el mismo prefacio y la misma referencia de Comunión, aunque la
breve omite el v. 11. La opción del Éxodo deja intacto el resto del
n.º 31, incluido el salmo. La página A da solo Samuel. No se ha comprobado
la forma litúrgica española de Ex 13, 21-22 en el impreso ritual.

- `lectionary-32-html-1017b2a2`, HTML 683–714. En la línea 686,
  primera frase del segundo párrafo, la mención del rey de los caldeos
  recoge el comienzo de 2 Cr 36, 17. La frase siguiente vuelve al v. 19
  con el incendio del templo. Se conserva la cita del encabezamiento,
  coincidente con el OLM, sin añadir el resto del v. 17 ni el 18.
  El estribillo rotulado 6a se dirige al Señor y expresa alegría.
  No equivale literalmente a la condición del salmo dirigida a Jerusalén.
  Las anomalías gramaticales de las dos primeras estrofas
  (línea 693) requieren cotejo impreso. La aclamación abrevia el v. 16
  omitiendo la cláusula sobre la perdición. El Evangelio la conserva.
  La página en español prolonga hasta el v. 21 las palabras dirigidas
  a Nicodemo. La puntuación litúrgica no decide la cuestión exegética.
- `lectionary-31-html-6756c505`, HTML 683–714. El versículo previo
  al Evangelio especifica 12b donde el OLM cita Jn 8, 12. Falta en
  la aclamación la cláusula negativa sobre caminar a oscuras. El
  Evangelio breve termina con la adoración, antes de la respuesta a
  los fariseos. En el v. 35 las dos formas españolas emplean
  el título Hijo del hombre y Torres Amat el de Hijo de Dios. Distinguir
  las variantes al tratar la profesión de fe.

### Segundo escrutinio

Se comprobaron las imágenes del RICA de LTP, pp. 104 y
[125–133](https://books.google.com/books?id=bXAlEQAAQBAJ&pg=PA125),
incluidas las páginas intermedias, y el [guion de Owensboro](https://owensborodiocese.org/wp-content/uploads/04-SECOND-SCRUTINY-SP.pdf),
pp. 1–9, como cotejo auxiliar. Las opciones se aplican solo a R.

1. RICA 165–166. El sacerdote o diácono que preside el escrutinio
   explica su sentido en la homilía. Se acercan los elegidos y sus
   padrinos y madrinas. Dos invitaciones, a los fieles y a los elegidos,
   preceden a la oración en silencio (`silence`). Los elegidos inclinan
   la cabeza o se arrodillan.
2. N.º 167, `intercessions`. Con la mano derecha de cada padrino o
   madrina sobre el hombro del elegido, se toma A o B. Pueden adaptarse
   la introducción y las súplicas. Se añaden las intenciones por la Iglesia
   y el mundo si se despide a los elegidos y se omite la oración universal.
3. N.º 168, `exorcism`. A o B, cada cual con dos oraciones. Entre ambas
   cabe imponer las manos en silencio a cada elegido. En la segunda se
   extienden sobre todos. El posible canto posterior queda abierto a las
   propuestas recogidas en R o a otro canto adecuado.
4. N.º 169, `dismissal`. El diácono o el celebrante despide a los elegidos
   con A o B. Por razones graves se emplea C si deben quedarse, sin
   comulgar. D despide a todos cuando no se celebra la Eucaristía y
   admite un canto. En ese caso termina la celebración.
5. N.º 170. Con Eucaristía siguen la oración universal, luego el Credo
   prescrito y la preparación de los dones. Por razones pastorales pueden
   omitirse la oración universal y el Credo. R remite a I, 2 A para las
   menciones propias de elegidos y padrinos. En el Canon corresponden
   `memento` y `hanc-igitur`, en la II `remembrance-ii` y en la III
   `remembrance-iii`. Se cotejó la remisión latina (PDF 594–597).

### Elecciones sin constancia local

Se consultó la *Instrucción General del Misal Romano* estadounidense
(IGMR), capítulos [II](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2),
[VII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7)
y [VIII](https://www.usccb.org/es/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-8)
en español (`4bc66e8c`, `fd465f07`, `35b6e579`).

- Números 48, 74, 86–88. Para la entrada y la Comunión se distingue entre
  la antífona del Misal o la del Gradual Romano con su salmo, el canto
  del tiempo del Gradual Simple, otra colección aprobada de salmos y
  antífonas u otro canto apropiado y aprobado. Sin canto se recita la
  antífona del Misal en el momento correspondiente. La de entrada
  admite adaptación como monición. El canto de ofertorio sigue las
  normas de entrada. Después de la distribución cabe el silencio o un
  salmo, himno u otro canto de alabanza.
- Números 61–64. El salmo es parte integral de la liturgia de la Palabra.
  Puede hacerse seguido, sin respuesta. Si se canta, caben los textos
  del tiempo, el gradual del Gradual Romano, el salmo del Gradual
  Simple o salmo y antífona de otra colección aprobada según el n.º 61.
  No se sustituye por un himno. Para la aclamación se canta el versículo
  cuaresmal o un salmo o tracto del Gradual. El n.º 63 se refiere al
  caso de una sola lectura antes del Evangelio. En R rige la disposición
  especial del n.º 746 sobre los cantos.
- El [índice de la CMAA](https://media.churchmusicassociation.org/pdf/propers1974.pdf),
  p. 2, `table-1d5f6da6`, orienta la búsqueda de *Laetare Ierusalem*,
  *Laetatus sum*, *Qui confidunt*, *Laudate Dominum* e *Ierusalem quae
  aedificatur*. Es una referencia secundaria. No fija el canto de
  ofertorio ni prueba una elección parroquial.
- N.º 365. Las plegarias I, II y III admiten los prefacios indicados.
  La IV tiene prefacio fijo incompatible con ellos. Para la Reconciliación
  véase S. No se ha comprobado en estas plegarias una inserción
  equivalente a las de R.

## Texto de estudio y límites del cotejo

La Biblia de Félix Torres Amat, Barcelona, Montaner y Simón, 1883–1884,
en la transcripción de Emendatio (CC0), es texto de estudio de dominio
público. Indicarlo en el primer uso y en el apéndice de alcance, donde
debe nombrarse el *Leccionario* como texto de proclamación en español.

Se comprobaron 99 versículos distintos, contando enteros los que
contienen cortes, en los archivos USFM, las tablas de versículos y
`src/sources/bibles/torres-amat/chapters/`. Otros seis para la aspersión
dan 105 en total. No falta ninguno. Se cotejó la numeración de los
salmos con la concordancia del proyecto.

| Uso | Correspondencia en Torres Amat |
| --- | --- |
| Entrada y Comunión | Is 66, 10-11 y Sal 121 (122), 3-4 en S. Sal 24 (25), 15-16 en R. Jn 9, 11. 38 para A y R. Distinguir la cita bíblica de la adaptación. |
| B | 2 Cr corresponde a `2Par`, libro II del Paralipómenon. Usar los cortes indicados. Sal 136 (137), 1-6 sin el título incluido en 1. Ef 2, 4-10 y Jn 3, 14-21 conservan la numeración. Jn 3, 16 se usa dos veces. En Torres Amat ya el v. 15 menciona la perdición. |
| A y R | 1 Sam corresponde a `1Kings`, libro I de los Reyes. En el v. 1 comenzar con el cuerno de aceite y en 13 detenerse antes del regreso de Samuel. Ex 13, 21-22 conserva la nube de día y el fuego de noche. En Sal 22 (23) retirar el título del v. 1 y dividir el 3 después de la restauración del alma. Ef 5, 8-14 y Jn 9 conservan sus números en ambas formas. En Jn 8, 12 distinguir el dicho de su introducción narrativa. |
| Aspersión facultativa | Sal 50 (51), 9, Ez 36, 25-26 y 1 Pe 1, 3-5. |

Se comprobó además el enlace de 2 Cr 36, 17. Ninguno de estos
versículos figura entre las correcciones. Se cotejaron quince hojas
del impreso para las piezas propias. El [registro de citas](renderings.toml)
precisa sus cortes y las cursivas de Torres Amat, especialmente en
Ef 2, 9-10. La aspersión, de uso facultativo en el Ordinario, queda
sin citas. Véanse el [alcance](scope.md) y las [fuentes](source-bindings.toml).
Se mantienen los límites del cotejo impreso señalados en S y R.

Según los inventarios `liturgical-spanish-us-rights-v1.toml` y
`postconciliar-latin-rights-v1.toml`, se emplean inicios latinos breves
y descripciones españolas de las oraciones. Se excluyen los textos
protegidos del Misal, del Leccionario y del Ritual, su paráfrasis
cercana, cualquier nueva versión para la oración y la reproducción
de los testimonios restringidos.
