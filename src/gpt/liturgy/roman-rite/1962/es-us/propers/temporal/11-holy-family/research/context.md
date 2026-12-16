# Sagrada Familia (Primer Domingo después de Epifanía)

## Domingo 10 de enero de 2027

La fila 11 de `es/library/traditional-latin-mass.md` da el título español.
La autorización del 15 de diciembre de 2026 en
`guidance/liturgy/propers-production-plan.md` comprende al proveedor GPT y la identidad
`liturgy/roman-rite/1962/es-us/propers/temporal/11-holy-family`.
Corresponde la modalidad `complete`. El estudio, la síntesis y la homilía se
dirigen en español de los Estados Unidos a una asamblea parroquial hispana de
adultos. Rige el calendario romano general de 1962. No se presupone un propio
diocesano, religioso ni parroquial. Las lecturas pertenecen a la Misa y se
repiten cada año.

El [*Missale Romanum*, edición típica vaticana de 1962](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=120),
*Proprium de tempore*, p. 39, lleva el título *Dominica I post Epiphaniam.
Sanctae Familiae Iesu, Mariae, Ioseph. II classis*. Fiesta del Señor de
segunda clase, de blanco (*Rubricae generales*, nn. 119a y 120a, p. XIX,
PDF 17). El *Calendarium*, enero (PDF 47), fija la Epifanía el 6 y deja
libre el 10. San Higinio se conmemora el 11. Al pie del mes figura la
Sagrada Familia el primer domingo después de la Epifanía.

En 2027, el 6 de enero cae en miércoles y el primer domingo siguiente es el
10. El cálculo de `tools/tpt calendar-days day --calendar roman-1962 --date 2027-01-10`
devuelve dos candidatos sin dirimir la precedencia. Las rúbricas generales,
nn. 12, 16a y 17b (PDF 10), y la indicación antes del n. 261 resuelven el caso.
La fiesta `holy-family` ocupa el lugar del domingo con todos sus derechos y
privilegios. No hay conmemoración dominical en la Colecta, la Secreta ni la
Poscomunión (rúbricas después de los nn. 262, 270 y 272), ni otra
conmemoración del calendario general. La *Missa Dominicae primae post
Epiphaniam*, `mass-of-the-first-sunday-after-epiphany`, comienza en la p. 40
con *In excelso throno* (n. 273). El Misal la reserva a las ferias de esa
semana. La norma sobre la coincidencia con el Bautismo del Señor, después del
n. 272, solo se aplica cuando la fiesta cae el 13 de enero.

Consulté el 15 de diciembre de 2026 el [Ordo de la provincia francesa del
Instituto de Cristo Rey Sumo Sacerdote](https://icrspfrance.fr/ordo.php?d=2027-01-10),
entrada `j2027-01-10`, encabezado, *Notes et rubriques*, *Office* y *Messe*.
Confirma la fiesta, clase, color, Misa *Exsultat*, Gloria, Credo y Prefacio
de Epifanía. La solemnidad externa de Epifanía figura aparte y la oración
*pro Papa* pertenece al uso que describe el Ordo. Ninguna se incorpora aquí.
Este testimonio fechado de la provincia corrobora la celebración general y
no determina el uso de una iglesia estadounidense. La respuesta completa
(125 183 bytes, SHA-256
`a499f5a60b5e9e2d440a431f28682d9378e82a1643ac797fe3f79efb6bbe52d6`)
concuerda en estos puntos con la ficha
`passage.icrsp-france.ordo.2026-12-14-web.2027-01-10`. La huella de la
entrega del 14 es distinta. La entrega del 15 figura con su propia huella en
`passage.icrsp-france.ordo.2026-12-15-web.2027-01-10`.

## Textos obligatorios, en el orden de la Misa

Examiné el 15 de diciembre de 2026 las imágenes del facsímil de la CMAA,
`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`,
SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`.
Las pp. 39, 40 y 285 corresponden a las páginas 120, 121 y 366 del PDF
contadas desde uno. Los once elementos tienen una sola forma para este día.
En las referencias a los Salmos va primero la numeración de la Vulgata del
Misal y entre paréntesis la hebrea. El Sal 83 (84) cuenta el título como
versículo 1. Las letras delimitan las porciones cantadas. Para distinguir
los cambios del texto litúrgico comprobé los pasajes en los capítulos de la
Vulgata Clementina de `src/sources/bibles/clementine-vulgate/chapters/`.

| Clave y lugar | Misal, página y número | Texto y límites |
| --- | --- | --- |
| `introit` · Introito, entrada | 39, 261 | Prov 23, 24a. 25. *Exsultat gaudio pater Iusti* omite la segunda parte del v. 24 y termina en *exsultet quae genuit te*. Sigue *Quam dilecta*, Sal 83 (84), 2-3a, hasta *in atria Domini*. Gloria al Padre y repetición de la antífona. |
| `collect` · Colecta, después del Gloria | 39, 262 | *Domine Iesu Christe, qui, Mariae et Ioseph subditus* hasta *consortium consequi sempiternum*. Dirigida al Hijo, con la conclusión *Qui vivis* impresa hasta *in unitate*. |
| `epistle` · Epístola, tras la Colecta | 39, 263, ambas columnas | Col 3, 12-17. Comienza con *Fratres*, omite *ergo* después de *Induite vos* y termina en *Deo et Patri per ipsum*. |
| `gradual` · Gradual, después de la Epístola | 39, 264 | Sal 26 (27), 4a, *Unam petii* hasta *omnibus diebus vitae meae*. Versículo del Sal 83 (84), 5, *Beati* hasta *laudabunt te*. |
| `alleluia` · Aleluya, antes del Evangelio | 39, 265 | Dos aclamaciones, Is 45, 15 adaptado y otra aclamación. El canto sustituye el primer *Deus* de la Clementina por *Rex* y conserva *Deus Israel Salvator*. |
| `gospel` · Evangelio | 40, 268 | Lc 2, 42-52. *Cum factus esset Iesus annorum duodecim* hasta *apud Deum et homines*. El comienzo nombra a Jesús. El v. 41 pertenece al contexto. |
| `offertory` · Antífona del Ofertorio, después del Credo | 40, 269 | Lc 2, 22b adaptado. *Tulerunt Iesum parentes eius* hasta *ut sisterent eum Domino*. Omite la cláusula de la purificación, explicita a Jesús y a sus padres y conserva Jerusalén. |
| `secret` · Secreta, sobre las ofrendas | 40, 270, ambas columnas | *Placationis hostiam* hasta *firmiter constituas*, con *suppliciter deprecantes*. Conclusión *Per eundem Dominum* y *Qui tecum vivit et regnat in unitate*. |
| `preface` · Prefacio, entre la Secreta y el Santo | 40, después de 270, y 285, 1074 | *Praefatio de Epiphania Domini*, por razón del tiempo. El n. 1074 abre con el final audible de la Secreta y el diálogo. *Vere dignum* incluye *Quia, cum Unigenitus tuus* y termina en *sine fine dicentes*. Sigue el *Sanctus*. |
| `communion` · Antífona de Comunión | 40, 271 | Lc 2, 51a adaptado. *Descendit Iesus* hasta *et erat subditus illis*. Nombra a Jesús y deja fuera la frase siguiente sobre su madre. |
| `postcommunion` · Poscomunión | 40, 272 | *Quos caelestibus reficis sacramentis* hasta *recipi mereamur*. Misma conclusión al Hijo que en el n. 262. |

Las *Rubricae generales Missalis romani*, nn. 427-431a (p. XXXI, PDF 29),
rigen el Introito, el Kyrie y el Gloria. Para el *Te Deum* de la fiesta véase
*Rubricae generales Breviarii* 237c, AAS 52 (1960), p. 637, transcripción
registrada en `christmas-handbook-1962-rgbr-237`, líneas 55-56.
Se dice el Credo tras el Evangelio o la homilía (p. 40 y nn. 474-475a,
p. XXXIII, PDF 31). Para las conclusiones véanse las rúbricas generales
115-116 (p. XIX) y las del Misal 480-481 (p. XXXIV, PDF 32). El *Per omnia*
audible al final de la Secreta se cuenta una sola vez. El Prefacio se
prescribe del 7 al 13 de enero. El *Communicantes* especial corresponde
solo al día de la Epifanía. Sigue el canon romano ordinario (nn. 482, 485b
y 500-501, p. XXXIV, y n. 1074).

No se eligen cantos locales, lecturas abreviadas ni otras oraciones.
No hay Secuencia. El n. 266 reserva el Tracto a las Misas votivas después
de Septuagésima en lugar del Aleluya y su versículo (Hb 10, 5, Sal 39
(40), 7-8 y Hb 10, 7). En tiempo pascual el n. 267 dispone los dos
versículos del Aleluya (Prov 8, 34 y Col 3, 3) en lugar de los cantos
habituales. Ninguna de estas sustituciones corresponde al 10 de enero.

## Fuentes para el cotejo y la edición española

Las denominaciones de las partes de la Misa y las siglas siguen
`src/sources/inventories/liturgical-terms-es-us-v1.toml`, tablas
`mass_parts_1962` y `books`. Los libros citados son Proverbios (Prov),
Salmos (Sal), Isaías (Is), Carta a los Colosenses (Col), Evangelio según
san Lucas (Lc) y, solo para el Tracto excluido, Carta a los Hebreos (Hb).
Los nombres tradicionales no presuponen que se posea una traducción española
del misal de mano.

**Latín.** La base para publicar el texto preexistente se encuentra en
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`.
Examiné el [Misal de Tours, Mame, 1922, cuarta edición conforme a la
típica](https://archive.org/details/missaleromanum0000unse/page/n613/mode/1up),
SHA-256 `9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005`.
En *Festa Januarii*, p. 500 (PDF 614) se encuentran el Introito, la Colecta
y el comienzo de la Epístola. La p. 501 (PDF 615) contiene el resto de la
Epístola, los cantos y el comienzo del Evangelio. La p. 502 (PDF 616) recoge
el final del Evangelio, el Ofertorio, la Secreta, la Comunión y la
Poscomunión. El Prefacio figura en la p. 330 (PDF 444). Las conmemoraciones
del domingo y de la octava y el *Communicantes* de la octava de ese libro
no gobiernan la Misa de 1962. Para las tres oraciones, los localizadores
de `holy-family` en `roman-1962-proper-latin-provenance-v1.toml` y el
pasaje de Mame `holy-family-orations` identifican el testimonio de 1922.
La mención genérica de Pustet 1862 en la ficha no acredita esta fiesta.

Se realizó el cotejo íntegro palabra por palabra a 200 y 400 ppp en
`propers/verified.md`, incluidas las abreviaturas, conclusiones, doxología
y variantes. Se conserva en `propers/retrieved.txt` el recorte sin corregir
de las líneas 23872-24077 del [OCR de Benziger de 1962](https://archive.org/download/MissaleRomanum1962RomanMissalColorLatin/Missale-Romanum-1962-Roman-Missal-color-latin_djvu.txt),
cuyos límites y huella comprobé. Las imágenes vaticanas controlan el texto,
sin redistribuirlas. Describir en español lo que piden las oraciones
latinas. No reproducir traducciones protegidas del misal de mano ni redactar
versiones para el rezo.

**Escritura.** Comprobé los 25 versículos distintos en los archivos TSV de
`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`.
No falta ninguno. Se conserva el recorte indicado en cada canto, sin
atribuir a la Biblia las adaptaciones del Misal.

| Archivo y líneas, incluida la cabecera al contar | Versículos disponibles |
| --- | --- |
| `22-proverbios.tsv`, 669-670 | Prov 23, 24-25 |
| `21-salmos.tsv`, 367, 1381-1382 y 1384 | Sal 26 (27), 4 y Sal 83 (84), 2-3. 5 |
| `58-colosenses.tsv`, 65-70 | Col 3, 12-17 |
| `27-isaias.tsv`, 923 | Is 45, 15. La divergencia de numeración de este capítulo en `verse-aliases` comienza en el v. 23. |
| `49-lucas.tsv`, 103 y 123-133 | Lc 2, 22. 42-52, incluido el v. 51 que se vuelve a usar en la Comunión. |

Félix Torres Amat, *La Sagrada Biblia*, Barcelona, Montaner y Simón,
1883-1884, transcripción de Emendatio, CC0. En la primera cita y en el
apéndice de alcance se identificará como texto de dominio público para el
estudio, distinto del texto litúrgico proclamado. Las tablas registradas
`scan-collation-*` y `scan-corrections-*` no documentan el cotejo de estos
versículos. Se cotejaron las citas en las imágenes de la edición y se distinguieron
las adiciones explicativas en cursiva que el TSV no señala, en particular
al interpretar Lc 2, 49. Conservar la ortografía y las formas de tratamiento
del testimonio, con cada cita y su voz en `research/renderings.toml`.

El expediente `workflows/handoffs/gpt-sunday-propers-2027-01-17/t11.md`
fija el orden de los componentes y las claves de las dos interpretaciones,
`fathers-business` y `bond-of-peace`. Los argumentos y loci propuestos
se examinaron en las fuentes indicadas en [el alcance](scope.md). Las dos
lecturas se justifican en [el análisis](interpretations.md).
