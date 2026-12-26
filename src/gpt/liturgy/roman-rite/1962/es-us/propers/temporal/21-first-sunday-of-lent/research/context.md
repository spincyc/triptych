# Primer Domingo de Cuaresma · 14 de febrero de 2027

El plan de producción (`guidance/liturgy/propers-production-plan.md`, 21 de
diciembre de 2026) autoriza la edición completa de GPT para
`liturgy/roman-rite/1962/es-us/propers/temporal/21-first-sunday-of-lent`.
El título sigue la entrada 21 de `es/library/traditional-latin-mass.md`.
La edición se dirige a una asamblea parroquial hispana de adultos en los
Estados Unidos. Rigen el *Missale Romanum* latino, edición típica vaticana de
1962 (M), y su calendario romano general. Queda sin determinar cualquier
uso propio de una diócesis, iglesia o instituto religioso.

## Fecha y precedencia

La tabla de 2027 de `guidance/liturgy/calendar-computation.md` sitúa la
Pascua el 28 de marzo y el Miércoles de Ceniza el 10 de febrero. El domingo
siguiente, 14 de febrero, cae seis semanas antes de Pascua. Le corresponde
la misa anual de *Dominica I in Quadragesima*, de primera clase, color
morado, con estación en San Juan de Letrán (*Statio ad S. Ioannem in
Laterano*). Le corresponden cada año las mismas dos lecturas.

En M, *Rubricae generales* (RG) 11b, 15, 91, puesto 6, y 128b (PDF 10, 15
y 18) establecen la clase, la precedencia y el color. El *Calendarium*,
p. XLVI (PDF 48), señala el 14 de febrero la conmemoración de san Valentín,
presbítero y mártir. Es ordinaria. En un día de primera clase solo cabe
una conmemoración privilegiada. Por tanto, se omite la de san Valentín,
incluso en la misa rezada, sin trasladarla (RG 94, 106–109, 111a y 114,
PDF 15–17). El cálculo de `calendar-rubrics day` para `roman-1962` y
`2027-02-14` coincide. La misa del día queda sin conmemoraciones.

El [Ordo de febrero de 2027 del Instituto de Cristo Rey Sumo Sacerdote, provincia de Francia](https://icrspfrance.fr/ordo.php?d=2027-02-07#j2027-02-14)
(`artifact.icrsp-france.ordo.2026-12-26-web.html-c4b2dd0a`, entradas
`j2027-02-10` y `j2027-02-14`) confirma las dos fechas de febrero, el rango
y el color del domingo, la misa *Invocabit me*, la omisión del Gloria,
el Credo y el Prefacio de Cuaresma. Esa provincia indica también una
oración por el papa y permite imponer la ceniza después de la misa.
El Ordo sirve aquí para comprobar la fecha. La indicación provincial
carece de alcance general y la imposición se sitúa fuera de la misa.
Para este estudio no consta ninguna de las circunstancias de las
*Rubricae generales Missalis romani* (RGMR) 444–446 y 449–450 (p. XXXII,
PDF 30) que justificarían añadir una oración por el papa. Tampoco cabe
una oración imperada por el ordinario en un día de primera clase
(RGMR 457d, ibíd.).

Las entradas consultadas el 26 de diciembre de 2026 coinciden en estos
datos con lo anotado el 21 de diciembre para
`artifact.icrsp-france.ordo.2026-12-21-web.html-6857b86e`. El archivo
mensual del 26 de diciembre tiene 113138 bytes y SHA-256
`c4b2dd0ab1ccbe0d969206320beb15733c1398097d8facc0e65071c5a0b107d9`.
Véanse las líneas 662–700 y 807–841 para las dos fechas y 1331–1333
para el ámbito de aplicación.

## Textos propios

Se verificaron en el [facsímil de M](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=144)
los límites de los once elementos obligatorios. En el *Proprium de tempore*,
el domingo comienza después del n.º 427 y termina antes de *Feria secunda*,
n.º 438. Las páginas se dan como página impresa / página del PDF, contando
desde uno. El salmo lleva primero la numeración de la Vulgata y entre
paréntesis la hebrea. Los nombres de las partes de la misa y las
abreviaturas de Salmos (Sal), segunda carta a los Corintios (2 Co)
y Evangelio según san Mateo (Mt) siguen `[[mass_parts_1962]]` y
`[[books]]` de `src/sources/inventories/liturgical-terms-es-us-v1.toml`.
Se emplean los nombres tradicionales aun donde el inventario deja
pendiente el cotejo con un misal de mano en español.

| Lugar | M · número · páginas | Texto y límites |
| --- | --- | --- |
| Introito | 428 · 63 / 144 | *Invocabit me*, Sal 90 (91), 15-16, selección hasta *adimplebo eum*. Sigue *Qui habitat*, v. 1 sin título, *Gloria Patri* y repetición de la antífona sola. |
| Colecta después del Kyrie | 429 · 63 / 144 | *Deus, qui Ecclesiam tuam* hasta *exsequatur*, con la conclusión *Per Dominum*. |
| Epístola | 430 · 63–64 / 144–145 | 2 Co 6, 1-10. Encabezamiento paulino *ad Corinthios*, desde *Fratres: Exhortamur vos* hasta *omnia possidentes*. |
| Gradual después de la Epístola | 431 · 64 / 145 | Sal 90 (91), 11-12. *Angelis suis Deus* y el versículo *In manibus* hasta *pedem tuum*. |
| Tracto antes del Evangelio | 432 · 64 / 145, ambas columnas | Sal 90 (91), 1-7. 11-16, desde *Qui habitat* hasta *salutare meum*. Se omiten el título y los vv. 8-10. |
| Evangelio | 433 · 64 / 145 | Mt 4, 1-11. *Sequentia sancti Evangelii secundum Matthaeum*, desde *In illo tempore: Ductus est Iesus* hasta *ministrabant ei*. |
| Ofertorio después del Credo | 434 · 65 / 146 | *Scapulis suis*, Sal 90 (91), 4-5a. Añade *Dominus* y termina en *veritas eius*. |
| Secreta sobre las ofrendas | 435 · 65 / 146 | *Sacrificium quadragesimalis initii* hasta *temperemus*, con *Per Dominum*. |
| Prefacio de Cuaresma | tras 435 · 65 / 146 → [1075 · 286 / 367](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=367) | *Praefatio de Quadragesima*. Diálogo y *Vere dignum*, con la cláusula *Qui corporali ieiunio*, hasta *dicentes*. Siguen el *Sanctus* y el *Benedictus* del Ordinario. |
| Antífona de Comunión | 436 · 65 / 146 | *Scapulis suis*, Sal 90 (91), 4-5a, hasta *veritas eius*. Repite el texto del Ofertorio en otro momento. |
| Poscomunión | 437 · 65 / 146 | *Tui nos, Domine* hasta *consortium*, con *Per Dominum*. |

El Introito deja fuera *cum ipso sum in tribulatione* del v. 15 y
*et ostendam illi salutare meum* del v. 16. Ambos pasajes figuran en el
Tracto, donde el v. 15 se reparte entre los dos últimos versículos.
En los nn. 434 y 436, M remite a los vv. 4-5. El texto termina antes de
*non timebis*, de ahí la precisión «5a» en la tabla.
El Gradual y el Tracto conservan *ut custodiant te in omnibus viis tuis*.
En Mt 4, 6 falta esa cláusula y se leen *tollent* y *ne forte* en lugar de
*portabunt* y *ne unquam*. Conviene respetar cada forma en su pasaje.

En 2 Co 6, 1 la Clementina empieza con *Adjuvantes autem exhortamur*.
M omite el participio, antepone *Fratres* y añade *vos* a *Exhortamur*.
La expresión «como cooperadores» en Torres Amat corresponde al participio
de la carta. Las palabras «del Señor» que siguen van en cursiva en el
impreso español. En Mt 4, 1, al comienzo *Tunc Jesus ductus est* de la
Clementina corresponde en M *In illo tempore: Ductus est Iesus*.
Véanse C54 y C47 en `research/scope.md` y las dos columnas del tomo IV
indicadas abajo.

No hay textos alternativos en el propio del día. Se conserva la doxología
del Introito (M, n.º 1, p. 1 / 82, RGMR 427–428) y se omite el *Gloria
in excelsis* (RGMR 432b). Hay una sola Colecta, una Secreta y una
Poscomunión (RGMR 434a–435, 480 y 505). Para desarrollar *Per Dominum*
rigen RG 115a y M, n.º 8, p. 2 / 83. El Gradual y el Tracto se suceden
sin Aleluya ni Secuencia. Tras el Evangelio o la homilía se dice el Credo
(RGMR 466, 469–471, 474–475 y 477, p. XXXIII). El *Per omnia* final de la
Secreta y su respuesta aparecen una sola vez al comenzar el Prefacio.
En las misas del temporal, desde el Miércoles de Ceniza hasta el sábado
anterior al Primer Domingo de Pasión, se dice el Prefacio de Cuaresma
como propio de la misa (RGMR 486a y rúbrica del n.º 1075). La referencia
a la sección *Praefationes sine cantu* fija el texto del Prefacio y deja
abierta la forma de celebración.
Sigue al *Sanctus* el Canon romano sin
inserción propia (RGMR 480–482, 486a y 500–501, p. XXXIV). La oración
sobre el pueblo corresponde a las ferias. La indicación de arrodillarse
en la p. 65 pertenece al Tracto del lunes, n.º 442. Se mantienen la
despedida, la bendición y el Último Evangelio ordinarios en la misa
sin ritos añadidos (RGMR 504–510, p. XXXV).

## Fuentes para el cotejo

El 21 de diciembre de 2026 se comprobaron los SHA-256 de los dos misales,
el Ordo, los tres archivos bíblicos y las cuatro imágenes bíblicas frente a
sus registros. La inspección de las páginas permite identificar los textos
y sus límites. El cotejo íntegro se conserva en `propers/verified.md`.

El 26 de diciembre se comprobó de nuevo la identidad de los dos misales
y de los tres archivos USFM por sus SHA-256. Se revisaron en las imágenes de M las
rúbricas y el calendario (PDF 10, 15–18, 29–33 y 48), las fórmulas comunes
(82–83), los límites de los nn. 428–437 (144–146) y el Prefacio (367).
En Pustet se localizaron el propio en las pp. 61–62 y el Prefacio en las
pp. 247–248, desde el título al pie de la columna derecha de la p. 247
hasta el final del *Sanctus* en la columna izquierda de la p. 248.
En los tres archivos USFM se localizaron todos los versículos de la tabla
bíblica. Se volvieron a cotejar las cursivas y el título del salmo con las
cuatro imágenes del impreso recibidas ese día. Véanse `propers/verified.md`
y las huellas de ambas entregas en `research/scope.md`.

- M corresponde a `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
  Para el latín heredado se localizó el antecedente de dominio público en
  [Pustet, Ratisbona, 1862](https://archive.org/download/bub_gb_E7sPAAAAIAAJ/bub_gb_E7sPAAAAIAAJ.pdf),
  `artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.ia-facsimile-pdf-363d6fc3`,
  pp. 61–62 (PDF 147–148, con el Tracto repartido entre ambas) y 247–248
  (PDF 333–334, *In Quadragesima*). Se cotejaron las fórmulas comunes.
  Consta la grafía *exequatur* de Pustet frente a *exsequatur* en M.
  Se excluyen las oraciones adicionales de Pustet. Véanse el extracto de localización
  en `propers/retrieved.txt` y el cotejo en `propers/verified.md`, con
  revisión de las oraciones a 200 y 400 ppp. Aplicar por texto
  `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`.
  El permiso para el latín heredado excluye la reproducción del facsímil
  y su presentación editorial.
- La *Sagrada Biblia* de Félix Torres Amat, Barcelona, Montaner y Simón,
  1883–1884, está disponible para todos los versículos de las dos lecturas
  y los cinco cantos. Se consultó la transcripción USFM de Emendatio
  (CC0) y se localizaron los pasajes en la impresión, bajo
  `edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`.

| Pasaje disponible | Archivo de la edición | Tomo, imagen y columna |
| --- | --- | --- |
| Sal 90 (91), 1-16, incluidas las porciones de los cinco cantos | `usfm-21-psa-62452afc`, líneas 1611–1626 | III, AI158/0052, col. 66 (v. 1) y AI158/0053, col. 67 (vv. 2-16) |
| 2 Co 6, 1-10 | `usfm-54-2co-545fa942`, líneas 106–115 | IV, AI159/0240, col. 269 |
| Mt 4, 1-11 | `usfm-47-mat-4dde4885`, líneas 72–82 | IV, AI159/0016, col. 5 |

Las tablas `scan-collation-*` y `scan-corrections-*` consultadas no
contienen entradas para estas cuatro imágenes. Las citas se cotejaron con la
impresión. Se conservan las cursivas de las adiciones de Torres Amat que
pierde el USFM, por ejemplo «las palmas de» en Sal 90 (91), 12 y Mt 4, 6.
El título que la transcripción incorpora a Sal 90 (91), 1 precede al
número del versículo en la impresión. En el v. 16, «el Salvador que
enviaré» es la versión de Torres Amat de *salutare meum*.

Presentar la Biblia de dominio público como texto de estudio en su primera
aparición y en el apéndice de alcance. El latín del Misal determina la
forma litúrgica. Describir las oraciones en español sin componer una versión
para rezar ni reproducir un misal de mano protegido. Los textos ajenos
quedan fuera de la licencia del proyecto. Documentar en los registros de
investigación de esta edición el contexto bíblico y la recepción, los
testigos y sus derechos, las vinculaciones y todas las citas españolas
(`research/renderings.toml`).
