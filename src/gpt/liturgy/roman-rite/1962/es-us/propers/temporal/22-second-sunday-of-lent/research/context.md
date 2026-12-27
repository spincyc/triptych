# Segundo Domingo de Cuaresma · 21 de febrero de 2027

La entrada 22 de `es/library/traditional-latin-mass.md` da el título español.
El 27 de diciembre de 2026 el plan de producción
(`guidance/liturgy/propers-production-plan.md`) autorizó la edición completa
de GPT para `liturgy/roman-rite/1962/es-us/propers/temporal/22-second-sunday-of-lent`.
El estudio, la síntesis y la homilía se dirigen a los adultos de una
parroquia hispana de los Estados Unidos. Rigen el *Missale Romanum* latino,
edición típica vaticana de 1962 (M), y el calendario romano general.
No se ha señalado un propio nacional, diocesano, religioso o parroquial.

## Fecha, rango y uso

El cómputo gregoriano de 2027 sitúa la Pascua el 28 de marzo y el
Miércoles de Ceniza el 10 de febrero. El 21 de febrero, cinco semanas antes
de Pascua, corresponde al Segundo Domingo de Cuaresma. Se comprobó el
cálculo de las tres fechas con `calendar-days day` para `roman-1962`
(véase `guidance/liturgy/calendar-computation.md`, tabla de 2027).
La entrada `lent-2` de `src/sources/calendars/roman-1962/propers.yaml`
remite al número 22. La Misa del día coincide con el domingo solicitado.
Las lecturas son las mismas cada año.

En M, *Rubricae generales* (RG) 11b, 13-15, 74a, 91, puesto 6, y 128b
(PDF 10, 14-15 y 18), es domingo de primera clase, de color morado.
El *Calendarium*, p. XLVI (PDF 48), deja libre el 21. La Cátedra de
san Pedro figura el día 22. No hay fiesta que trasladar ni conmemoración
que añadir el día 21. Las reglas sobre el traslado de fiestas impedidas
y las conmemoraciones se leyeron en RG 92-95 (PDF 15) y en RG 96 y
106-111a (p. XVIII, PDF 16). El n. 111a admite a lo sumo una conmemoración
privilegiada en los días de primera clase. No concurre ninguna.

El [Ordo de febrero del Instituto de Cristo Rey Sumo Sacerdote, provincia de Francia](https://icrspfrance.fr/ordo.php?d=2027-02-07#j2027-02-21)
confirma las Cenizas y los dos primeros domingos de Cuaresma los días 10,
14 y 21 (líneas 665-677, 810-822 y 1050-1080 del testimonio
`artifact.icrsp-france.ordo.2026-12-27-web.html-6bba9864`). El día 21
señala *Reminiscere*, primera clase, morado, sin Gloria, con Credo y
Prefacio de Cuaresma. Es el calendario propio del Instituto (líneas
1333-1335). Su indicación *Or. pro Papa* no acredita una obligación para
toda la Iglesia. Se conserva la referencia al Ordo sin reproducir su página.

Las *Rubricae generales Missalis romani* (RM) 434a, 444-453, 457d y 461
(PDF 29-31) distinguen las oraciones añadidas bajo una misma conclusión de
las imperadas y las votivas. No consta aquí un aniversario pontificio,
episcopal o sacerdotal, una celebración ritual ni una disposición local
para las misiones. La primera clase excluye la oración imperada y la
votiva de libre elección. Se dice una sola Colecta, una Secreta y una
Poscomunión (RM 480 y 505).

## Textos en el orden de la Misa

M, *Proprium de tempore*, [pp. 79-80](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=160),
**Dominica II in Quadragesima**, *I classis*. Estación en Santa María
en Domnica (*Statio ad S. Mariam in Domnica*). El n. 530 pertenece al
sábado de Témporas. La feria del lunes comienza con el n. 541.
Los once textos de la tabla son obligatorios, sin alternativas.
Los números de página del PDF cuentan desde uno. Las citas latinas
prescinden de los acentos de intensidad y desatan las ligaduras.

Las denominaciones de las partes de la Misa y las abreviaturas bíblicas
siguen `src/sources/inventories/liturgical-terms-es-us-v1.toml`,
apartados `mass_parts_1962` y `books`. Sal corresponde al libro de los
Salmos, 1 Ts a la primera carta de san Pablo a los Tesalonicenses y Mt al
Evangelio según san Mateo. En los salmos se cita primero la numeración de
la Vulgata y entre paréntesis la hebrea cuando difiere. Los versículos
siguen al Misal. Las letras distinguen las partes de un versículo.

| Lugar | N.º de M · página impresa / PDF | Límites y particularidades |
| --- | --- | --- |
| Introito | 531 · 79 / 160 | *Reminiscere miserationum tuarum*. Adaptación de Sal 24 (25), 6. 3a. 22, en ese orden, hasta *angustiis nostris*. Versículo de Sal 24 (25), 1-2 desde *Ad te* hasta *non erubescam*. Siguen *Gloria Patri* y la repetición de la antífona. |
| Colecta después del Kyrie | 532 · 79 / 160 | *Deus, qui conspicis* hasta *mundemur in mente*. La conclusión se imprime hasta *Iesum Christum*. |
| Epístola | 533 · 79 / 160 | 1 Ts 4, 1-7. Tras el título, *Fratres, Rogamus vos*. Se omite *De cetero ergo*. La segunda columna termina la lectura con *in Christo Iesu Domino nostro*, añadido tras *in sanctificationem*. |
| Gradual después de la Epístola | 534 · 79 / 160 | Sal 24 (25), 17-18. *Tribulationes cordis mei* y versículo *Vide humilitatem meam* hasta *omnia peccata mea*. |
| Tracto antes del Evangelio | 535 · 79-80 / 160-161 | Sal 105 (106), 1-4. Comienza en *Confitemini Domino*, sin el Aleluya del salmo. Siguen *Quis loquetur*, *Beati* (el v. 3 pasa a la p. 80) y *Memento nostri* hasta *salutari tuo*. |
| Evangelio | 536 · 80 / 161 | Mt 17, 1-9. Tras el título, *In illo tempore, Assumpsit Iesus*. Se omite la mención de los seis días. Termina en *a mortuis resurgat*. |
| Ofertorio después del Credo | 537 · 80 / 161 | Sal 118 (119), 47-48a. *Meditabor* y *levabo*. El primer *dilexi* lleva *valde*. El segundo cierra la antífona. |
| Secreta sobre las ofrendas | 538 · 80 / 161 | *Sacrificiis praesentibus* hasta *et saluti*. Se lee *ut et devotioni*. La conclusión comienza al pie de la izquierda y continúa arriba a la derecha hasta *in unitate*. |
| Prefacio de Cuaresma | tras 538 · 80 / 161 → [1075 · 286 / 367](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=367) | *Praefatio de Quadragesima*. Diálogo desde *Dominus vobiscum* y *Vere dignum* con *Qui corporali ieiunio* hasta *dicentes*, antes del *Sanctus*. |
| Comunión | 539 · 80 / 161 | Sal 5, 2b-4a. Desde *Intellege clamorem meum*, incluye el v. 3 entero y termina en *orabo, Domine*, antes de *mane*. |
| Poscomunión | 540 · 80 / 161 | *Supplices te rogamus* hasta *deservire concedas*. Conclusión impresa hasta *Per Dominum nostrum*. |

Se conserva la doxología del Introito. Se omite el *Gloria in excelsis*
(M, p. 50, después de 346, PDF 131, y RM 427-432). Siguen a la Epístola
el Gradual y el Tracto, sin Aleluya ni Secuencia. Se dice el Credo después
del Evangelio o de la homilía si la hay (M, tras 536, RM 466, 469-475 y
477). RG 115a (PDF 17) da la conclusión de las tres oraciones. El *Per
omnia* en voz alta y su respuesta, impresos al comienzo de 1075, cierran
la Secreta y se cuentan una sola vez. El Prefacio de Cuaresma es propio
de esta Misa del tiempo (RM 480-482 y 486a). Se sigue el Canon ordinario.
La oración sobre el pueblo corresponde a las ferias. Al final se conservan
la despedida habitual, la bendición y el Último Evangelio ordinario
(RM 500-501, 504-510, PDF 32-33).

## Testimonios y cotejos pendientes

El 27 de diciembre de 2026 se comprobaron los resúmenes SHA-256 de M
(`648fdb8f`), del Ordo y de Pustet (`363d6fc3`) contra los registros
de la biblioteca. Se examinaron las páginas citadas de M, incluidas las
tres oraciones a 200 y 400 ppp. La investigación habrá de conservar la
extracción de búsqueda sin enmiendas en `propers/retrieved.txt` y cotejar
la transcripción íntegra en `propers/verified.md`, con las abreviaturas,
las fuentes de cada ampliación y un segundo testimonio gráfico donde
queden letras dudosas.

El latín que se publique debe estar documentado en un testimonio previo
de dominio público. M (`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`)
determina lo que se reza en 1962. Se examinaron también las imágenes de
[Pustet, Ratisbona, 1862](https://archive.org/details/bub_gb_E7sPAAAAIAAJ),
pp. 74-75 (PDF 160-161) y 247-248 (PDF 333-334). Allí se encuentran
las dos lecturas, los cinco cantos, las tres peticiones y el Prefacio.
El n. 538 conserva el *ut* de la p. 75. Pustet abrevia la conclusión de
la Colecta y de la Secreta en *Per Dominum* y señala oraciones adicionales
que quedan fuera de esta Misa. Cotejar palabra por palabra y documentar las
diferencias de grafía y los finales comunes. Consultar en
`src/sources/inventories/` el dictamen
`missale-romanum-1962-facsimile-rights-v1.toml` y los ocho registros
`lent-2` de `roman-1962-proper-latin-provenance-v1.toml`.
No se reproducen imágenes ni se atribuye al proyecto la propiedad de
los textos recibidos. En español se explica qué pide la Iglesia en las
oraciones, sin componer traducciones para rezar ni copiar un misal de mano.

La *Sagrada Biblia* de Félix Torres Amat (Barcelona, Montaner y Simón,
1883-1884, transcripción de Emendatio, CC0) ofrece los 32 versículos
bíblicos de referencia. Es texto de estudio de dominio público, sin
carácter de versión litúrgica oficial. Advertirlo en la primera cita y en
el apéndice de alcance. Se comprobaron los siguientes renglones de los
archivos de la edición `1883-barcelona-montaner-y-simon`, incluida la
cabecera en el cómputo.

| Parte | Archivo de versículos | Renglones disponibles |
| --- | --- | --- |
| Introito | `21-salmos.tsv` (`cf02dd5e`) | 335, 332, 351, luego 330-331 |
| Epístola | `59-1-tesalonicenses.tsv` (`a4cec035`) | 45-51 |
| Gradual | `21-salmos.tsv` | 346-347 |
| Tracto | `21-salmos.tsv` | 1778-1781 |
| Evangelio | `47-mateo.tsv` (`ffe80191`) | 558-566 |
| Ofertorio | `21-salmos.tsv` | 2072-2073 |
| Comunión | `21-salmos.tsv` | 41-43 |

No falta ningún versículo. La unión de versículos en 1 Ts 4 comienza
después de la Epístola. Se consultaron las tablas `verse-aliases`,
`scan-collation` y `scan-corrections`. Entre los versículos de esta Misa
solo Sal 24 (25), 1-3 figura en el cotejo registrado (AI158, hoja 0022,
renglones 19-21 de ambas tablas de cotejo). Ninguno figura en las
correcciones. Para las citas falta comprobar las cursivas de la impresión
que la transcripción no distingue. En particular, Torres Amat precisa en
Mt 17, 3 de qué hablaban Moisés y Elías. Ni M ni la Vulgata Clementina
(`ebible-latvuc`) lo precisan allí. En 1 Ts 4, 4 la versión «propio cuerpo»
ya interpreta *vas suum*.

No se debe reconstruir el canto a partir de la Biblia. En Sal 24 (25), 22
el salmista pide la libertad de Israel y la antífona dice *libera nos,
Deus Israel*. En el v. 17 el Gradual trae *dilatatae* y *eripe me, Domine*
donde la Clementina tiene *multiplicatae* y *erue me*. En el Ofertorio
los dos verbos en futuro corresponden a *meditabar* y *levavi* en el
salmo latino. Al estudiar los pasajes completos, distinguir también el
vocativo final de la Comunión del orden de palabras de Torres Amat en
Sal 5, 4. Quedan por documentar la recepción de los pasajes, las fuentes
de las citas en `research/renderings.toml` y los testimonios y dependencias
de esta edición en sus registros de investigación.
