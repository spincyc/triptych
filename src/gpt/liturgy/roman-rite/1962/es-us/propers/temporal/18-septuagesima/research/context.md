# Domingo de Septuagésima · 24 de enero de 2027

La autorización del 21 de diciembre de 2026 en
`guidance/liturgy/propers-production-plan.md` comprende la identidad de GPT
`liturgy/roman-rite/1962/es-us/propers/temporal/18-septuagesima`.
Corresponde el modo completo. El estudio, la síntesis y la homilía se dirigen
a una asamblea parroquial hispana de adultos en los Estados Unidos. El idioma
de la edición es el español de los Estados Unidos y el de la Misa es el latín.
Se estudia el calendario romano general de 1962. Quedan fuera las celebraciones
particulares de una diócesis, iglesia o comunidad. No se recibió un expediente
previo de investigación.

## Calendario y precedencia

El [*Missale Romanum*, edición típica vaticana de 1962](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=131)
abre el *Tempus Septuagesimae* del *Proprium de tempore* con la
*Dominica in Septuagesima*, de II clase. La estación se celebra en San
Lorenzo Extramuros (*Statio ad S. Laurentium extra muros*). El título español
corresponde al n.º 18 de `es/library/traditional-latin-mass.md`. La clave
`septuagesima` en `src/sources/calendars/roman-1962/propers.yaml` concuerda
con el registro del perfil de 1962. Las lecturas se repiten anualmente.

La Pascua de 2027 cae el 28 de marzo. Nueve semanas antes cae el domingo
24 de enero. El cálculo de `guidance/liturgy/calendar-computation.md`
concuerda con la *Tabula paschalis nova reformata* del Misal (hoja 46 del
PDF, letra C, fila del 28 de marzo). En esa fila constan el 24 de enero para
Septuagésima y el 10 de febrero para el Miércoles de Ceniza. El tiempo de
Septuagésima comienza con las primeras Vísperas del sábado 23 de enero y
termina después de Completas del martes 9 de febrero. El color del domingo
es morado (*Rubricae generales*, en adelante RG, nn. 12-13, 73-74, 128 b,
hojas 10, 14 y 18).

El cálculo de `calendar-days day` para el 24 de enero en `roman-1962` devuelve
dos celebraciones. El *Calendarium*, *Ianuarius*, día 24 (hoja 47), inscribe a
san Timoteo, obispo y mártir, de III clase. En la tabla de precedencia, el
domingo de II clase ocupa el puesto 15 y la fiesta de III clase del calendario
universal el 24. Prevalece el domingo y se omite la fiesta de san Timoteo, sin
traslado ni conmemoración (RG 91-95, 109 y 111 b, pp. XVI-XVIII, hojas 14-16).
En esta Misa corresponden una Colecta, una Secreta y una Poscomunión
(*Rubricae generales Missalis romani*, en adelante RGMR, nn. 434 b, 480 y 505,
hojas 29, 32 y 33).

El [*Ordo liturgique* de la provincia francesa del Instituto de Cristo Rey Sumo Sacerdote](https://icrspfrance.fr/ordo.php?d=2027-01-01#j2027-01-24)
confirma la fecha, la clase, el color y la Misa *Circumdederunt me*.
Indica que se omite el *Gloria in excelsis* y que se dicen el Credo y el
Prefacio de la Santísima Trinidad. Se
consultó el 21 de diciembre de 2026 la entrada `j2027-01-24`, incluidas las
indicaciones para la Misa, líneas 1155–1185 de
`artifact.icrsp-france.ordo.2026-12-16-web.html-c7c4e497` (captura del 16 de
diciembre, SHA-256 comprobado). La indicación adicional *Or. pro Papa* consta en ese calendario
propio. El Misal no la prescribe por ser Domingo de Septuagésima. RGMR 444-446
y 449-450 (p. XXXII, hoja 30) distinguen las oraciones que se agregan bajo
una misma conclusión por motivos específicos. Aquí no se presupone ninguno
de esos motivos ni un mandato particular para una parroquia estadounidense.

## Orden y límites de la Misa

El 21 de diciembre de 2026 se cotejaron las indicaciones y los límites en
las imágenes del ejemplar CMAA
`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`
(recuperado el 20 de julio de 2026, SHA-256 comprobado
`648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`).
Se cuentan las hojas del PDF desde uno. Las pp. [50] y 51 corresponden a las
hojas 131 y 132. El encabezado de la p. 51 anticipa la Sexagésima, cuya
Misa comienza después del n.º 355, con nuevo título y el n.º 356.

Son obligatorias las diez piezas numeradas y el Prefacio indicado. La columna
final señala los límites efectivos, aun cuando la referencia impresa abarque
más texto. Los números de los salmos y versículos siguen la Vulgata. Entre
paréntesis figura el número hebreo del salmo cuando difiere. En el Gradual,
la parte citada del Sal 9 corresponde también al Sal 9 hebreo.

| Lugar | Página, columna y número del Misal | Texto y límites |
| --- | --- | --- |
| Introito | [50] izq., 346 | *Circumdederunt me*. Sal 17 (18), 5-7, selección de las primeras frases de los vv. 5 y 6 y de la invocación y la respuesta desde el templo del v. 7 hasta *vocem meam*. El versículo *Diligam te* toma Sal 17 (18), 2-3a hasta *liberator meus*. Siguen el *Gloria Patri* y la repetición de la antífona (RGMR 427-428). |
| Colecta después del *Kyrie* | [50] izq., 347 | *Preces populi tui* hasta *misericorditer liberemur*. Conclusión abreviada *Per Dominum*. |
| Epístola | [50] izq. y der., 348 | 1 Cor 9, 24-27 y 10, 1-5a. Comienza con *Fratres* y termina en *beneplacitum est Deo*. La cita impresa llega al v. 5, pero la frase sobre los muertos en el desierto queda fuera. |
| Gradual tras la Epístola | [50] der., 349 | Sal 9, 10b-11. 19-20a. *Adiutor in opportunitatibus* hasta *quaerentes te, Domine*. El versículo *Quoniam non in finem* termina en *non praevaleat homo*, antes del juicio de las naciones. |
| Tracto antes del Evangelio | [50] der., 350 | Sal 129 (130), 1-4. *De profundis* sin el título del salmo. Conserva *in orationem servi tui* y acaba en *sustinui te, Domine*, antes de la última frase del v. 4 de Torres Amat. |
| Evangelio | [50] der. a 51 izq., 351 | Mt 20, 1-16. La introducción litúrgica hasta *parabolam hanc* precede a *Simile est regnum caelorum*. Se incluyen las dos frases del v. 16 hasta *pauci vero electi*. |
| Ofertorio después del Credo | 51 izq., 352 | Sal 91 (92), 2. Antífona *Bonum est confiteri Domino* hasta *Altissime*. |
| Secreta sobre las ofrendas | 51 der., 353 | *Muneribus nostris* hasta *clementer exaudi*. La indicación de la conclusión llega hasta *Per Dominum nostrum Iesum Christum*. |
| Prefacio antes del *Sanctus* | 51 der., tras 353 y p. 293, 1082 (hoja 374) | *Praefatio de SS. Trinitate*, con diálogo y texto desde *Vere dignum* hasta *una voce dicentes*. Corresponde por el tiempo litúrgico (RGMR 482 y 494 b). El texto sin canto permite localizar las palabras sin presuponer una melodía. |
| Comunión | 51 der., 354 | Sal 30 (31), 17-18a. *Illumina faciem tuam* hasta *quoniam invocavi te*. Se omite lo que sigue sobre los impíos. |
| Poscomunión | 51 der., 355 | *Fideles tui, Deus* hasta *sine fine percipiant*. Conclusión abreviada *Per Dominum*. |

La rúbrica que sigue al n.º 346 suprime el *Gloria in excelsis* en las Misas
del tiempo de domingos y ferias desde este domingo hasta el Miércoles Santo
inclusive (también RGMR 432 b). Después del Gradual se dice el Tracto.
No hay Aleluya ni Secuencia. *Sequentia* en el n.º 351 introduce el
Evangelio. Al final del n.º 351 se manda el Credo (RGMR 469-471, 475 a,
hoja 31). El Canon romano sigue su forma habitual, sin inserción propia
(RGMR 500-501, hoja 32). Para la Misa ordinaria sin procesión posterior
corresponden *Ite, missa est*, la bendición y el Último Evangelio habitual
(RGMR 507-510, hoja 33). No hay otra lectura, oración o canto propio a elegir.

Si se emplea la Misa dominical en una feria hasta el martes posterior a
Quincuagésima inclusive, se conserva solo el Gradual y se omite el Tracto
(rúbrica antes del n.º 350). En ese uso ferial se omite el Credo y se dice
el Prefacio común (p. 2, hoja 83, rúbricas tras los nn. 6 y 8). Estas
indicaciones no ofrecen alternativas para el domingo 24.

## Testigos y cotejo

Los nombres de las partes y las siglas proceden de
`src/sources/inventories/liturgical-terms-es-us-v1.toml`,
`[[mass_parts_1962]]` y `[[books]]`. Se emplean *Libro de los Salmos* (Sal),
*Primera carta de san Pablo a los corintios* (1 Cor) y *Evangelio según
san Mateo* (Mt).

La *Sagrada Biblia* de Félix Torres Amat, Barcelona, Montaner y Simón,
1883–1884, está en el dominio público en los Estados Unidos. Se comprobó
la presencia de los 41 versículos en la transcripción CC0 de Emendatio.
No falta ninguno. Las líneas cuentan desde uno, incluidos los encabezados.
Bajo la edición `felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`,
los archivos USFM corresponden a `usfm-21-psa-62452afc`,
`usfm-53-1co-ea8cb45e` y `usfm-47-mat-4dde4885`. La tabla de Emendatio
`emendatio-bible-pages-3eac55e2` permite localizar las siguientes hojas de
los tomos III y IV de la Universidad de Sevilla. Se comprobaron los SHA-256
del mapa, los tres textos y las nueve imágenes.

| Parte | Archivo y líneas | Tomo y hojas digitales |
| --- | --- | --- |
| Introito | PSA 214–216 y 211–212 | AI158, 0019 |
| Epístola | 1CO 212–215 y 217–221 | AI159, 0220 |
| Gradual | PSA 111–112 y 120–121 | AI158, 0016–0017 |
| Tracto | PSA 2398–2401 | AI158, 0069 |
| Evangelio | MAT 670–685 | AI159, 0034–0035, con el v. 8 asignado a las dos |
| Ofertorio | PSA 1629 | AI158, 0053 |
| Comunión | PSA 458–459 | AI158, 0024 |

Los registros `scan-collation-*` y `scan-corrections-*` consultados no
cubren estos pasajes. Se cotejaron directamente las palabras y las cursivas
con las imágenes. En 1 Cor 10, 4 el Misal dice *petra autem erat Christus*.
Torres Amat imprime «*figura de* Christo». En el Introito el canto emplea
*gemitus* y en el Tracto se habla de la oración del siervo. La primera cita
bíblica y el apéndice identificarán esta Biblia de dominio público como texto
de estudio y señalarán que en la Misa se proclama el latín del Misal.

Se localizaron los antecedentes en el [Misal de Ratisbona, Pustet, 1862](https://archive.org/download/bub_gb_E7sPAAAAIAAJ/bub_gb_E7sPAAAAIAAJ.pdf),
`artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.ia-facsimile-pdf-363d6fc3`
(SHA-256 comprobado). Las pp. 45–47, hojas 131–133, contienen el propio
desde el Introito hasta la Poscomunión y las pp. 251–252, hojas 337–338,
el Prefacio. Las oraciones adicionales y el *Benedicamus Domino* de aquel
libro no rigen esta Misa. Para publicar las palabras latinas heredadas se
aplicará `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`
con su corrección del 14 de noviembre y la prueba del antecedente de dominio
público. No se reproducirán imágenes del Misal de 1962.

El cotejo verbal con el antecedente y la revisión de las oraciones a 200
y 400 ppp se documentan en `propers/verified.md`. La Colecta, la Secreta
y la Poscomunión llevarán descripciones en español. No se incorpora una
traducción de misal de mano ni se compondrá texto para la recitación.
