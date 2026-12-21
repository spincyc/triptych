# Natividad del Señor (25 de diciembre) · viernes 25 de diciembre de 2026

## Celebración y testigos

El [plan de producción](../../../../../../../../../../guidance/liturgy/propers-production-plan.md)
del 16 de diciembre de 2026 autoriza la edición española de GPT para la
identidad temporal 06 de 1962. Corresponde la modalidad `complete`. El título
sigue la fila 06 de `es/library/traditional-latin-mass.md`. Un solo estudio
abarca las tres Misas, cada una con sus propios textos. La edición se dirige
a una asamblea parroquial hispana de adultos en los Estados Unidos (es-US).
Se sigue el calendario romano general de 1962, sin ciclo variable ni calendario
particular. La Vigilia del 24, el domingo dentro de la octava y el día de la
octava tienen identidad propia.

Se comprobaron el 17 de diciembre de 2026 las imágenes del *Missale Romanum*,
edición típica vaticana de 1962, en latín ([T, facsímil de la CMAA](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=98),
`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`,
SHA-256 comprobado `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`).
Se cuentan las páginas de los PDF desde 1.

- El *Calendarium*, p. LIII (PDF 55), señala el 25 de diciembre y en la
  segunda Misa la conmemoración de santa Anastasia, mártir. El *Proprium
  de tempore*, *Tempus Nativitatis*, p. 17 (PDF 98), da el título
  *In Nativitate Domini*, fiesta de primera clase con octava de segunda
  clase. Ocupa el primer lugar de la tabla de precedencia y le corresponde
  el blanco (*Rubricae generales*, RG 91, núm. 1 de la tabla, p. XVI,
  y 119a, p. XIX, PDF 14 y 17). Ninguna feria la desplaza.
- El viernes del cómputo gregoriano coincide con la entrada del
  [Ordo del Instituto de Cristo Rey Sumo Sacerdote, provincia de Francia](https://icrspfrance.fr/ordo.php?d=2026-12-25#j2026-12-25)
  del 25 de diciembre de 2026, apartados de la fecha y *Messe*. Se comprobó
  la entrada de diciembre y la copia registrada del 16 de diciembre,
  `passage.icrsp-france.ordo.2026-12-16-web.2026-12-25`. Confirma rango,
  color, los tres Introitos en su orden, Gloria, Credo, Prefacio y
  *Communicantes* de Navidad y la conmemoración en la aurora. Es testimonio
  de la aplicación en esa provincia. El Misal determina la celebración
  general. Quedan fuera los horarios, permisos y usos de una parroquia.
- La ficha `nativitate-domini-octave`, registro 06, de
  `src/sources/calendars/roman-1962/propers.yaml` sirve de índice.
  El cotejo de los límites y las rúbricas se hizo sobre T. Las claves
  corresponden al expediente `workflows/handoffs/gpt-nativity-propers-2026-12-16/t06es.md`.

## Orden de los textos propios

Cada fila es obligatoria en la Misa indicada. Las 39 filas incluyen las
tres oraciones de la mártir y, en cada Misa, el Prefacio y la parte propia
del Canon. Los números remiten al margen de T y las páginas a la
paginación impresa. Las pp. 17-22 corresponden al PDF 98-103. Las letras
a, b y c junto a las oraciones identifican su conclusión según RG 115,
p. XIX. Los fragmentos latinos identifican el texto sin desarrollar aquí
sus abreviaturas.

Se siguen las denominaciones de `[[mass_parts_1962]]` y las abreviaturas
de `[[books]]` de `src/sources/inventories/liturgical-terms-es-us-v1.toml`.
Son nombres tradicionales de las partes de la Misa. Se citan los Salmos
(Sal), Isaías (Is), Zacarías (Zac), san Lucas (Lc), san Juan (Jn), la carta
a Tito (Tit) y la carta a los Hebreos (Heb). En los salmos se da primero
el número de la Vulgata y entre paréntesis el hebreo cuando difiere.
Los versículos siguen la Vulgata. Las letras de las citas distinguen las
partes del versículo que se cantan o se leen. Se indica el orden litúrgico.

### Primera Misa · *in Nocte* · Estación en Santa María la Mayor, junto al pesebre

| Clave | Parte | T, n.º y p. | Texto y límites |
| --- | --- | --- | --- |
| `night-introit` | Introito | 108, 17 | Antífona de Sal 2, 7 y versículo de Sal 2, 1. |
| `night-collect` | Colecta | 109, 17 | *Deus, qui hanc sacratissimam noctem* (c). |
| `night-epistle` | Epístola | 110, 17-18 | Tit 2, 11-15a. Añade el saludo *Carissime* y omite *enim* tras *Apparuit* en el v. 11. El pasaje termina en *et exhortare*, antes de *et argue*. Sigue la conclusión litúrgica. |
| `night-gradual` | Gradual | 111, 18 | Sal 109 (110), 3. 1. El versículo empieza por *Dixit Dominus*. |
| `night-alleluia` | Aleluya | 112, 18 | Sal 2, 7. |
| `night-gospel` | Evangelio | 113, 18 | Lc 2, 1-14. La introducción litúrgica sustituye la primera cláusula del v. 1. La narración comienza en *Exiit edictum*. Termina con el canto de los ángeles. |
| `night-offertory` | Ofertorio | 114, 18 | Sal 95 (96), 11a. 13a, adaptado. Pasa de *terra* a *ante faciem Domini* y termina en *quoniam venit*. |
| `night-secret` | Secreta | 115, 18 | *Accepta tibi sit* (c). |
| `night-preface` | Prefacio | 1073, 284 | De Navidad, por indicación de la p. 18. |
| `night-communicantes` | Canon romano | 1093, 304 | *Communicantes* con *noctem sacratissimam* y *qua*, según las pp. 18 y 284. |
| `night-communion` | Comunión | 116, 18 | Sal 109 (110), 3, desde *In splendoribus* hasta *genui te*. |
| `night-postcommunion` | Poscomunión | 117, 19 | *Da nobis, quaesumus, Domine Deus noster* (c). |

### Segunda Misa · *in Aurora* · Estación en Santa Anastasia

| Clave | Parte | T, n.º y p. | Texto y límites |
| --- | --- | --- | --- |
| `dawn-introit` | Introito | 118, 19 | Antífona adaptada de Is 9, 2. 6, seguida de Sal 92 (93), 1a hasta *praecinxit se*. El final de la antífona se puede comparar con Lc 1, 33, que T no cita. |
| `dawn-collect` | Colecta | 119, 19 | *Da nobis, quaesumus, omnipotens Deus* (b). |
| `dawn-collect-st-anastasia` | Colecta de santa Anastasia | 120, 19 | *Da, quaesumus, omnipotens Deus* (a). |
| `dawn-epistle` | Epístola | 121, 19 | Tit 3, 4-7. Añade el saludo *Carissime*, omite *Cum autem* y antepone *Apparuit* a *benignitas*. Conclusión litúrgica después de *vitae aeternae*. |
| `dawn-gradual` | Gradual | 122, 19 | Sal 117 (118), 26a. 27a. 23. Del v. 26 hasta *Domini*, del 27 hasta *nobis* y luego el v. 23 entero. |
| `dawn-alleluia` | Aleluya | 123, 19 | Sal 92 (93), 1a, adaptado. Se repite *induit* y se añade *virtute* al final. |
| `dawn-gospel` | Evangelio | 124, 19-20 | Lc 2, 15b-20. Tras *In illo tempore* comienza en *Pastores loquebantur*, sin la partida de los ángeles. Termina al regresar los pastores. |
| `dawn-offertory` | Ofertorio | 125, 20 | Sal 92 (93), 1b-2. Adapta la segunda parte del v. 1 desde *Deus firmavit* y añade el vocativo *Deus* después de *sedes tua*. |
| `dawn-secret` | Secreta | 126, 20 | *Munera nostra* (b). |
| `dawn-secret-st-anastasia` | Secreta de santa Anastasia | 127, 20 | *Accipe, quaesumus, Domine* (a). |
| `dawn-preface` | Prefacio | 1073, 284 | De Navidad, por remisión de la p. 20 a la p. 18. |
| `dawn-communicantes` | Canon romano | 1093, 304 | *Communicantes* con *diem sacratissimum* y *quo* (pp. 20, 18 y 284). |
| `dawn-communion` | Comunión | 128, 20 | Zac 9, 9, adaptado hasta *sanctus, et salvator mundi*. Se omite la mención de la cabalgadura. |
| `dawn-postcommunion` | Poscomunión | 129, 20 | *Huius nos, Domine* (b). |
| `dawn-postcommunion-st-anastasia` | Poscomunión de santa Anastasia | 130, 20 | *Satiasti, Domine* (a). |

### Tercera Misa · *in die Nativitatis Domini* · Estación en Santa María la Mayor

| Clave | Parte | T, n.º y p. | Texto y límites |
| --- | --- | --- | --- |
| `day-introit` | Introito | 131, 20 | Is 9, 6, adaptado, con *magni consilii Angelus* al final. Sigue Sal 97 (98), 1a desde *Cantate* hasta *mirabilia fecit*. |
| `day-collect` | Colecta | 132, 20 | *Concede, quaesumus, omnipotens Deus* (b). T imprime la conclusión completa y la respuesta. |
| `day-epistle` | Epístola | 133, 21 | Heb 1, 1-12, sin saludo añadido. Se detiene en *non deficient*, antes de la pregunta del v. 13. |
| `day-gradual` | Gradual | 134, 21 | Sal 97 (98), 3b-4a. 2. Desde *Viderunt* hasta *omnis terra*, seguido del v. 2. T tiene *fines* y *ante conspectum* donde la Clementina trae *termini* e *in conspectu*. |
| `day-alleluia` | Aleluya | 135, 21 | *Dies sanctificatus*. Versículo litúrgico sin cita bíblica en T. |
| `day-gospel` | Evangelio | 136, 21 | Jn 1, 1-14. Se hace genuflexión en el v. 14 al decir *Et Verbum caro factum est*. |
| `day-offertory` | Ofertorio | 137, 21 | Sal 88 (89), 12. 15a, hasta *sedis tuae*. |
| `day-secret` | Secreta | 138, 22 | *Oblata, Domine, munera* (b). |
| `day-preface` | Prefacio | 1073, 284 | De Navidad, por remisión de la p. 22 a la p. 18. |
| `day-communicantes` | Canon romano | 1093, 304 | *Communicantes* con *diem sacratissimum* y *quo* (pp. 22, 18 y 284). |
| `day-communion` | Comunión | 139, 22 | Sal 97 (98), 3b, desde *Viderunt* hasta *Dei nostri*, con *fines* como en el Gradual. |
| `day-postcommunion` | Poscomunión | 140, 22 | *Praesta, quaesumus, omnipotens Deus* (c). |

## Rúbricas y límites de la celebración

El sacerdote puede celebrar las tres Misas (T, p. 17). En coro se dicen
dos Misas conventuales, la de la noche y la del día (*Rubricae generales
Missalis romani*, RGMR 296, p. XXII, PDF 20). Si el sacerdote celebra dos
o tres, el *Ritus servandus* XIV, 1a-b y 2 (p. LXV, PDF 67), distingue la
celebración seguida en el mismo altar de la que se hace con intervalo.
Varían las abluciones y el manejo del cáliz, sin introducir otros propios.

1. Al versículo de cada Introito siguen el *Gloria Patri* y la repetición
   de la antífona. Después se dicen el *Kyrie* y el *Gloria in excelsis*
   (T, n. 1, p. 1, PDF 82, y RGMR 427-431a, p. XXXI, PDF 29). La omisión
   del Gloria en Adviento termina con la Vigilia. El n. 431a remite al
   *Te Deum* de Maitines, que corresponde en las fiestas y durante la
   octava de Navidad (*Rubricae generales Breviarii*, 237c-d,
   *Acta Apostolicae Sedis* 52, 1960, p. 637, [microfilme del n. 10,
   PDF 49](https://archive.org/download/sim_acta-apostolicae-sedis_1960-08-15_52_10/sim_acta-apostolicae-sedis_1960-08-15_52_10.pdf#page=49),
   imagen cotejada con las líneas 55-59 de la transcripción registrada).
2. La indicación después del n. 119 exige conmemorar a santa Anastasia
   aun en la Misa cantada. Cada oración de la mártir sigue a la de Navidad
   con conclusión propia (RGMR 434a, 436-437a, 480 y 505, pp. XXXI y
   XXXIV-XXXV, PDF 29 y 32-33). Solo la segunda Misa tiene esas tres
   oraciones adicionales. La conmemoración no cambia el Prefacio (483).
3. En las tres Misas, tras la Epístola se dicen el Gradual y el Aleluya
   con sus versículos. No hay Tracto, Secuencia, lecturas alternativas ni
   sustitución estacional (RGMR 466, 469-471, p. XXXIII, PDF 31). Al
   Evangelio o a la homilía sigue el Credo (T, pp. 18, 20 y 21, RGMR 475b
   y d). Todos se arrodillan al cantarse *Et incarnatus est* en las tres
   Misas de Navidad (518b, p. XXXVI, PDF 34). Sigue el Ofertorio (477).
4. El final en voz alta de la última Secreta figura al comienzo del
   diálogo del Prefacio. Solo se cuenta una vez (481). El Prefacio propio
   de las tres Misas es el de Navidad (484a), sin canto en el n. 1073,
   p. 284 (PDF 365), y en tono solemne en el n. 1043, pp. 224-225
   (PDF 305-306, RGMR 515b y e). No se presupone una ejecución musical.
   Tras el *Sanctus* comienza el Canon romano. El n. 1093, p. 304
   (PDF 385), termina en la cruz †. Solo la primera Misa dice *noctem*
   (pp. 18, 225 y 284). La continuación común, con san José, y el
   *Hanc igitur* ordinario figuran en la p. 305 (PDF 386). Las remisiones
   de Navidad no señalan variantes del *Hanc igitur* ni del *Qui pridie*
   (RGMR 500-501 y T, pp. 18, 20 y 22).
5. Tras la Comunión y las oraciones finales corresponden *Ite, missa est*
   y la bendición, sin suponer una procesión. De noche y en la aurora
   sigue el Último Evangelio ordinario, Jn 1, 1-14 (n. 1139, pp. 327-328,
   PDF 408-409). La tercera Misa lo omite por completo (RGMR 504-505,
   507-510b, p. XXXV, PDF 33, y T, p. 22, tras el n. 140). La remisión
   a una Misa votiva dentro de la octava no ofrece otra opción para el 25.
   El n. 141 da comienzo al domingo dentro de la octava.

## Testigos para la edición y resultado del cotejo

### Latín y explicaciones en español

Las imágenes de T fijan los textos y sus límites. Para publicar el latín
preexistente de dominio público se seguirá el criterio del proyecto en
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`
y la documentación por pieza de `roman-1962-proper-latin-provenance-v1.toml`
en el mismo directorio. La autorización para el texto antiguo no se extiende al
facsímil ni al material nuevo de la edición. Se describirán en español las
peticiones de las oraciones y el sentido de las piezas sin paralelo bíblico.
No se dispone de un misal manual español de dominio público verificado. Se
excluyen las versiones protegidas y toda traducción o composición para rezar.

- Para `propers/retrieved.txt` sirve la extracción sin corregir de Pustet,
  Ratisbona, 1862, OCR registrado `missale-romanum-1862-text-f34bc7cf`,
  líneas 14899-15450, desde el título de Navidad hasta el encabezamiento
  de san Esteban. El OCR mezcla las columnas.
- Para `propers/verified.md`, se cotejó palabra por palabra T con
  [Pustet](https://archive.org/download/bub_gb_E7sPAAAAIAAJ/bub_gb_E7sPAAAAIAAJ.pdf#page=102),
  pp. [16]-20 (PDF 102-106), y [Mame, Tours, 1922](https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf#page=137),
  en particular pp. 23 y 329 (PDF 137 y 443). La inspección de los
  lugares confirma que la p. 17 de Pustet manda otro Último Evangelio
  en la tercera Misa. Rige la omisión de T. En el n. 129 T divide
  *reppu-lit* entre renglones, frente a *repulit* en Pustet, p. 19, y
  Mame, p. 23. En el n. 130 *semper* consta en T y en Mame, p. 23,
  y falta en Pustet, p. 19. Mame, p. 329, permite comprobar el Prefacio
  y ambas formas de la inserción del Canon, con *Genitricis* frente a
  *Genetricis* de T. La continuación de Mame carece de la mención de
  san José que figura en T después de la cruz.
- Se completó el cotejo íntegro para publicación, incluidas las oraciones a 200
  y 400 ppp. Se identifica por separado el texto abreviado y el lugar que
  permite completarlo. Para la doxología véase T, n. 1, y para las
  conclusiones, RG 115a-c y T, n. 132. Se comprobaron los correspondientes
  antecedentes impresos, incluida la conclusión de Mame, p. 254 (PDF 368).

### Escritura

La *Sagrada Biblia* de Félix Torres Amat, Barcelona, Montaner y Simón,
1883-1884, es el texto español de estudio de dominio público. La
transcripción de Emendatio se ofrece bajo CC0 1.0 (`THIRD_PARTY.md`).
Se indicará al principio de las citas bíblicas y en el apéndice de alcance
que el texto litúrgico corresponde al Misal latino. Los versículos de
Torres Amat sirven para estudiar los pasajes también cuando el Misal
los abrevia o adapta.

Se localizaron en los siete archivos de versículos de la edición
`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`
los **75 versículos distintos** de las veinte piezas con cita bíblica.
Ninguno falta. Se comprobaron los límites con la Vulgata clementina de
eBible (latVUC) y se localizaron los pasajes en los impresos de Sevilla,
tomos [III, AI158](https://archive.org/details/AI158) y
[IV, AI159](https://archive.org/details/AI159). Las líneas cuentan la
cabecera del archivo. La hoja es el número de imagen de cada tomo.

| Pasaje disponible | Archivo de Torres Amat y líneas | Tomo, hoja y columna |
| --- | --- | --- |
| Sal 2, 1. 7 | `21-salmos.tsv` 8, 14 | III, 0015, col. 3 |
| Sal 88 (89), 12. 15 | mismo archivo, 1461, 1464 | III, 0051, col. 64 |
| Sal 92 (93), 1-2 | 1552-1553 | III, 0053, col. 68 |
| Sal 95 (96), 11. 13 | 1601, 1603 | III, 0054, col. 70 |
| Sal 97 (98), 1-4 | 1616-1619 | III, 0054-0055, cols. 70-71 |
| Sal 109 (110), 1. 3 | 1914, 1916 | III, 0062, col. 82 |
| Sal 117 (118), 23. 26-27 | 2019, 2022-2023 | III, 0064, col. 86 |
| Is 9, 2. 6 | `27-isaias.tsv` 178, 182 | III, 0176, col. 277 |
| Zac 9, 9 | `43-zacarias.tsv` 131 | III, 0387, col. 631 |
| Lc 2, 1-20 | `49-lucas.tsv` 82-101 | IV, 0075, col. 83 |
| Jn 1, 1-14 | `50-juan.tsv` 2-15 | IV, 0110, vv. 1-11 a la izquierda y 12-14 a la derecha |
| Tit 2, 11-15 y Tit 3, 4-7 | `63-tito.tsv` 28-32, 36-39 | IV, 0305, cols. 335-336 |
| Heb 1, 1-12 | `65-hebreos.tsv` 2-13 | IV, 0309, vv. 1-9 a la izquierda y 10-12 a la derecha |

Lc 1, 33 está también disponible (línea 34, IV, 0074, col. 81).
Es un paralelo del n. 118, fuera del cómputo. Las tablas registradas de
equivalencias, cotejos y correcciones de Torres Amat no ofrecen una
remisión ni una corrección para estos lugares. La inscripción de Sal 92
precede al número 1 en el impreso aunque ocupa la misma fila en el archivo.
Las inscripciones de Sal 97 y Sal 109 también se distinguen del canto.

Se comprobó la transcripción íntegra con las imágenes y se conservaron
las cursivas del traductor que los archivos de versículos no distinguen.
En Lc 2, 2, *que despues fué* es explicación del traductor. En Lc 2, 20,
la col. 83 imprime en cursiva *por el Angel*, sin la tilde que aparece en
la línea 101. En Jn 1, 13 y Heb 1, 12 se distinguen igualmente las
explicaciones *por la gracia* y *pues eres eterno*.
Los límites y las variantes constan en `propers/verified.md`. Para el contexto,
la recepción y la cronología véanse [el alcance](scope.md) y las
[dos lecturas](interpretations.md).
