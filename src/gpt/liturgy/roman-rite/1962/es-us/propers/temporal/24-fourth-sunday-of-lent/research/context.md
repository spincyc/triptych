# Cuarto Domingo de Cuaresma · 7 de marzo de 2027

El plan de producción (`guidance/liturgy/propers-production-plan.md`, autorización
del 27 de diciembre de 2026) incluye a GPT y la identidad
`liturgy/roman-rite/1962/es-us/propers/temporal/24-fourth-sunday-of-lent`.
Se prevén los textos propios completos (`complete`). El título español es el del
n.º 24 de `es/library/traditional-latin-mass.md`. El estudio, la síntesis y la
homilía se dirigen a los fieles hispanos de Estados Unidos, con tratamiento de
ustedes. La homilía se dirige a una asamblea parroquial de adultos.

## La Misa del día

Rigen el *Missale Romanum*, edición típica vaticana de 1962 (M), en latín, y
su calendario romano general. El propio del tiempo tiene las mismas lecturas
cada año. La lengua de la edición no determina un calendario particular. No
se ha especificado diócesis, instituto, iglesia ni celebración ritual.

La Pascua de 2027 cae el 28 de marzo según el cómputo gregoriano
(`guidance/liturgy/calendar-computation.md`, tabla de fechas móviles).
El Miércoles de Ceniza cae el 10 de febrero y el Primer Domingo de Cuaresma
el 14. Tres semanas después, el 7 de marzo, corresponde el cuarto domingo,
a veintiún días de Pascua. Comprobé las cuatro fechas con
`tools/tpt calendar-rubrics day --calendar roman-1962`. La consulta del 7
devuelve el domingo y señala la fiesta impedida de santo Tomás de Aquino.
En `src/sources/calendars/roman-1962/propers.yaml` corresponde a `lent-4`,
n.º 24 del registro temporal.

M, *Proprium de tempore*, p. 104, **Dominica IV in Quadragesima**, *I classis*.
Estación romana *ad S. Crucem in Ierusalem*. El *Calendarium*, p. XLVI (PDF 48),
inscribe el 7 de marzo a santo Tomás de Aquino, confesor y doctor de la Iglesia,
de III clase. Prevalece el domingo de I clase (*Rubricae generales*, RG 11b,
15 y 91, puestos 6 y 24). La fiesta impedida carece de derecho a traslado y
su conmemoración ordinaria queda excluida en día de I clase. Se omite este año
en el calendario general (RG 92-96, 106-109 y 111a, pp. XVII-XVIII, PDF 15-16).
El color es morado. Se permite el rosado para el Oficio y la Misa de este
domingo sin cambio de textos (RG 128b y 131, p. XX, PDF 18).

Consulté el 27 de diciembre de 2026 el *Ordo liturgique* del Institut du
Christ Roi Souverain Prêtre, provincia de Francia, edición registrada
`edition.icrsp-france.ordo.2026-12-27-web`. Las entradas del
[10 y 14 de febrero](https://icrspfrance.fr/ordo.php?d=2027-02-07#j2027-02-10)
(`html-6bba9864`, líneas 665-678 y 810-822) confirman las dos primeras
fechas de Cuaresma. Las del
[7 y 28 de marzo](https://icrspfrance.fr/ordo.php?d=2027-03-07#j2027-03-07)
(`html-af6a59af`, líneas 573-606 y 1299-1312) confirman el domingo
*Laetare* y la Pascua. El 7 concuerdan la clase, ambos colores, el Introito,
la omisión del Gloria, el Credo y el Prefacio de Cuaresma.

El propio Instituto advierte el alcance de su calendario (marzo, líneas
1441-1443). Allí santo Tomás tiene I clase y se traslada al lunes 8
(líneas 598-645, cf. RG 95-96). Su conmemoración en las segundas Vísperas
del domingo pertenece al Oficio. El *Ordo* indica además una oración
*pro Papa* en la Misa. Ninguna de estas particularidades se incorpora
al propio general. Para esta Misa no consta circunstancia que exija otra
oración bajo una misma conclusión. Hay una Colecta, una Secreta y una
Poscomunión (*Rubricae generales Missalis romani*, RGMR 434a, 480 y 505).

## Textos en el orden de la Misa

Revisé las imágenes de M, [pp. 104-106](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=185),
entre la oración sobre el pueblo del sábado, n.º 676, y el Introito del
lunes, n.º 687. Las once entradas son obligatorias. No hay lecturas,
cantos ni oraciones alternativos. Se dan el número marginal, la página impresa
y la página del PDF contada desde 1. En las citas latinas se omiten los acentos
de intensidad. Las citas de los salmos llevan primero la numeración de la
Vulgata y entre paréntesis la hebrea.

| Parte | M, n.º · página / PDF | Límites y uso |
| --- | --- | --- |
| Introito | 677 · 104 / 185 | *Laetare, Ierusalem* adapta Is 66, 10-11a. Se dirige a Jerusalén y termina en *consolationis vestrae*. Versículo *Laetatus sum* hasta *ibimus*, Sal 121 (122), 1. Siguen el *Gloria Patri* y la repetición de la antífona. |
| Colecta después del *Kyrie* | 678 · 104 / 185 | *Concede, quaesumus, omnipotens Deus* hasta *respiremus*. Pide alivio por el consuelo de la gracia. Conclusión impresa *Per Dominum*. |
| Epístola | 679 · 104-105 / 185-186 | Carta de san Pablo a los Gálatas, Gál 4, 22-31. *Fratres, Scriptum est* omite el primer *enim* bíblico. La página cambia en *qui de / ancilla*. Incluye *qua libertate Christus nos liberavit*. |
| Gradual después de la Epístola | 680 · 105 / 186 | Sal 121 (122), 1. 7. Se repite *Laetatus sum* hasta *ibimus*. El versículo va de *Fiat pax* a *in turribus tuis*. |
| Tracto | 681 · 105 / 186 | Sal 124 (125), 1-2. *Qui confidunt* hasta *qui habitat in Ierusalem*. El versículo empieza en *Montes in circuitu eius* y termina en *usque in saeculum*. |
| Evangelio | 682 · 105 / 186, ambas columnas | Según san Juan, Jn 6, 1-15. *In illo tempore, Abiit Iesus* sustituye el enlace inicial *Post haec*. Termina en *in montem ipse solus*, antes de la bajada de los discípulos al mar. |
| Ofertorio después del Credo | 683 · 105 / 186 | Sal 134 (135), 3. 6a. *Laudate Dominum*, con *benignus est* y *suavis est*. Se interrumpe en *in caelo et in terra*, antes de la mención del mar y los abismos. |
| Secreta sobre las ofrendas | 684 · 106 / 187 | *Sacrificiis praesentibus* hasta *et saluti*. Conservar *ut et devotioni*. Pide que los sacrificios aprovechen a la devoción y a la salvación. Conclusión impresa *Per Dominum nostrum*. |
| Prefacio de Cuaresma | Indicación tras 684 · 106 / 187. Texto 1075 · [286 / 367](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=367) | *Praefatio de Quadragesima*. Diálogo y acción de gracias desde *Vere dignum*, con *Qui corporali ieiunio*, hasta *dicentes*. El mismo texto en tono solemne para la Misa cantada del domingo figura en 1045 · [228-229 / 309-310](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=309). |
| Comunión | 685 · 106 / 187 | Antífona *Ierusalem, quae aedificatur*, Sal 121 (122), 3-4. Omite *testimonium Israel* y termina con la invocación *nomini tuo, Domine*. |
| Poscomunión | 686 · 106 / 187 | *Da nobis, quaesumus, misericors Deus* hasta *fideli semper mente sumamus*. Pide sinceridad en el trato de los dones santos y fidelidad al recibirlos. Conclusión impresa *Per Dominum*. |

Se conservan el salmo preparatorio y la doxología del Introito. Se omite el
*Gloria in excelsis* aun con ornamentos rosados (M, p. 50 tras 346, PDF 131,
RGMR 425, 427-432). Se dicen Gradual y Tracto, sin Aleluya ni Secuencia.
*Sequentia* en 682 introduce el Evangelio. El Credo sigue al Evangelio o
a la homilía (RGMR 466, 469-475, 477).

RG 115a (p. XIX, PDF 17) rige las tres conclusiones abreviadas. El *Per
omnia* en voz alta y su respuesta, impresos al comienzo de 1075, completan
una sola vez la Secreta. El Prefacio es propio de las Misas del tiempo en
este tramo de Cuaresma. Siguen el *Sanctus* y el Canon habitual, sin
inserción propia. No se añade la oración sobre el pueblo de las ferias.
En la Misa del día sin ceremonia añadida corresponden la despedida,
la bendición y el Último Evangelio habituales (RGMR 480-482, 486a, 500-501,
504-510 y 515a, pp. XXXIV-XXXVI, PDF 32-34).

## Testigos y cotejo

Los nombres de las partes proceden de `[[mass_parts_1962]]` y las abreviaturas
de Isaías (Is), Salmos (Sal), Gálatas (Gál) y Juan (Jn) de `[[books]]` en
`src/sources/inventories/liturgical-terms-es-us-v1.toml`. Algunas formas
tradicionales constan allí como convenciones. Se conservan como tales.

**Latín.** Verifiqué los límites y las indicaciones en el facsímil CMAA
`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`
y leí las tres oraciones a 200 y 400 ppp. Los resúmenes SHA-256 completos
de M, de las dos respuestas del *Ordo* y del impreso anterior de Pustet
coinciden con los registrados. Conservé en `propers/retrieved.txt` un
extracto de búsqueda sin corregir que incluya ambos límites. En
`propers/verified.md` consigné el cotejo palabra por palabra y distinguí
las abreviaturas de su desarrollo.

La base para publicar el latín preexistente es la documentada en
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`.
Para las cinco piezas cantadas y las tres oraciones comprobé las ocho
entradas de `lent-4` en `roman-1962-proper-latin-provenance-v1.toml` del
mismo directorio. Revisé las imágenes de [Pustet, Ratisbona, 1862](https://archive.org/details/bub_gb_E7sPAAAAIAAJ),
`ia-facsimile-pdf-363d6fc3`, pp. 101-103 (PDF 187-189), incluidas ambas
lecturas, y pp. 247-248 (PDF 333-334) para el Prefacio. La Colecta de
p. 101 lleva *Per Dominum nostrum* y la Secreta de p. 102 conserva *ut*.
Excluí las oraciones adicionales de aquella edición. El registro de
textos documenta el antecedente de dominio público de cada pieza. No reproducir el facsímil
ni su aparato. Para las oraciones y el Prefacio se dará una descripción
en español. No se ha establecido aquí una versión española de misal manual
de libre uso. Se excluye toda traducción nueva para la oración vocal.

**Escritura en español.** Leí en `src/sources/bibles/torres-amat/chapters/`
los 35 versículos distintos indicados en la tabla, cotejados con los de
`clementine-vulgate`. No falta ninguno en la transcripción. La *Sagrada
Biblia* de Félix Torres Amat (Barcelona, Montaner y Simón, 1883-1884,
transcripción de Emendatio, CC0) es texto de estudio de dominio público,
sin carácter de versión litúrgica oficial. Dar este aviso al primer uso
y en el apéndice de alcance. Mantener las formas de la edición citada.

- En ambas Biblias Gál 4, 31 incluye la libertad adquirida por Cristo.
  Gál 5, 1 empieza con la exhortación a mantenerse firmes, fuera de la
  Epístola. En Sal 124 (125), 2, «De Jerusalem» completa la primera
  frase. El Tracto coloca la división después de esas palabras.
- En Is 66, 10-11 la Biblia invita a alegrarse con Jerusalén y continúa
  más allá de la imagen de los pechos. Distinguir la adaptación del Introito.
  Los títulos de los salmos en Sal 121 (122), 1 y Sal 124 (125), 1
  quedan fuera del canto. Conservar las diferencias señaladas en el
  Ofertorio y la Comunión.
- En Jn 6, 11 Torres Amat añade «por medio de sus discípulos» donde M y
  la Clementina dicen *distribuit discumbentibus*. En Gál 4, 26 añade
  «figurada en Sara». Confirmé la cursiva de ambas explicaciones en la
  impresión y las distinguí del texto latino.

Las dos tablas `scan-collation-*` y las dos `scan-corrections-*` registradas
para esta Biblia no contienen filas de estos pasajes. Consulté el mapa
de Emendatio `emendatio-bible-pages-3eac55e2` tras verificar su suma.
Verifiqué las siete hojas impresas en el ejemplar de Sevilla. El mapa remite a AI158,
hoja 0217 para Is 66, 10-11, 0067 para Sal 121 (122), 1. 3-4, 0068 para Sal 121 (122), 7
y Sal 124 (125), 1-2, y 0070 para Sal 134 (135), 3. 6. En AI159 remite a 0253 y 0256
para Gál 4, 22-31 (el v. 24 cruza ambas hojas) y 0117 para Jn 6, 1-15.
El [cotejo](../propers/verified.md) conserva las cursivas recuperadas
en las imágenes. La [investigación](scope.md) registra la procedencia,
los límites de uso y la recepción de cada pieza.
