# Octava de la Natividad (1 de enero) · viernes 1 de enero de 2027

## Celebración y calendario

La fila 08 de `es/library/traditional-latin-mass.md` da el título español.
El plan de producción del 16 de diciembre de 2026 autoriza a GPT la edición
`liturgy/roman-rite/1962/es-us/propers/temporal/08-octave-of-nativity`
en modalidad completa (`complete`). El estudio, la síntesis y la homilía
se dirigen a la asamblea parroquial hispana de adultos en los Estados Unidos.
Rigen el calendario romano general y el *Missale Romanum*, edición típica
vaticana de 1962, en latín. El español de los Estados Unidos es la lengua del
estudio. No se presupone suplemento diocesano, nacional ni religioso.
La Misa tiene fecha fija y las mismas lecturas todos los años.

El 17 de diciembre de 2026 comprobé la asignación en las imágenes del
[Misal de 1962, facsímil de la CMAA](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=114)
(SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`).
Las páginas del PDF se cuentan desde uno. El *Calendarium*, enero, p. [XLV]
(PDF 47, sin folio visible, seguido de XLVI en el PDF 48), señala el día
primero. En el *Proprium de tempore*, p. [33] (PDF 114), se lee *Die 1
ianuarii. In Octava Nativitatis Domini*, *I classis*, *Statio ad S. Mariam
trans Tiberim* (Santa María en el Trastévere). La clave
`octava-nativitatis-domini` de `src/sources/calendars/roman-1962/propers.yaml`
confirma la identidad 08. Su cobertura textual figura como parcial.

Contado el 25 de diciembre de 2026 como primer día, el octavo cae el viernes
1 de enero de 2027. La octava de Navidad es de segunda clase y su día octavo
es de primera, quinto puesto de la tabla de precedencia. Se usa blanco.
Véanse las *Rubricae generales* (RG) 63-67 y 72, p. XV, 91, pp. XVI-XVII,
y 119a, p. XIX. Según RG 106-111, p. XVIII, se admite a lo sumo una conmemoración
privilegiada en este día. Ninguna concurre. Tampoco se celebra ni se
conmemora la Misa votiva del Sagrado Corazón del primer viernes, reservada
a días de tercera o cuarta clase (*Rubricae generales Missalis Romani*,
RGMR 384, 385b y 386d, p. XXVIII).

Consulté también el [Ordo del Instituto de Cristo Rey Sumo Sacerdote, provincia de Francia](https://icrspfrance.fr/ordo.php?d=2027-01-01#j2027-01-01)
y su [ficha de la Misa](https://icrspfrance.fr/textes-de-la-messe.php?d=2027-01-01)
el 17 de diciembre de 2026. La entrada del viernes 1 de enero confirma la
clase, el blanco y la Misa *Puer natus est* con Gloria, Credo, Prefacio y
*Communicantes* de Navidad. Coincide con el registro
`passage.icrsp-france.ordo.2026-12-16-web.2027-01-01`, líneas 383-414 de
la entrega `html-c7c4e497`. Este calendario propio corrobora la fecha.
Su mención del *Veni Creator* por Año Nuevo no añade un canto al propio.

## Orden y límites de los textos

Son obligatorias las doce piezas siguientes. En las pp. [33]-34 (PDF 114-115)
los números del margen van del 226 al 235. El mandato que sigue al 233
remite a dos textos más. No hay Tracto, Secuencia, lecturas alternativas,
otra serie de oraciones ni elección de Prefacio. No se presupone melodía local.

Las denominaciones siguen `[[mass_parts_1962]]` y `[[books]]` de
`src/sources/inventories/liturgical-terms-es-us-v1.toml`. Se citan Isaías
(Is), los Salmos (Sal), la carta a Tito (Tit), la carta a los Hebreos (Hb)
y san Lucas (Lc). Se conserva el nombre latino del *Communicantes* del
Canon romano. La primera cifra de cada salmo sigue la Vulgata y la segunda,
entre paréntesis, la numeración hebrea. Las letras indican los cortes
efectivos de la Misa.

| Clave | Lugar | Misal de 1962, página y número | Texto y extensión |
| --- | --- | --- | --- |
| `introit` | Introito | [33], 226 | *Puer natus est nobis*. Adaptación de Is 9, 6 hasta *magni consilii Angelus*. Sal 97 (98), 1a desde *Cantate* hasta *mirabilia fecit*, sin el título ni la segunda parte. *Gloria Patri* y repetición de la antífona. |
| `collect` | Colecta después del Gloria | [33], 227 | *Deus, qui salutis aeternae*. Se lee *ipsam*. Conclusión *Qui tecum* (RG 115c). |
| `epistle` | Epístola después de la Colecta | [33], 228 | Tit 2, 11-15 según el margen. Comienza con *Carissime*, omite *enim* y toma solo el v. 15a hasta *et exhortare*. Sigue el final litúrgico *in Christo Iesu Domino nostro*. |
| `gradual` | Gradual después de la Epístola | [33]-34, 229 | Sal 97 (98), 3b. 4a. 2. *Viderunt* hasta *omnis terra*, luego *Notum fecit*. Tras *salutare suum* el versículo continúa en la columna izquierda de la p. 34 hasta *iustitiam suam*. |
| `alleluia` | Aleluya antes del Evangelio | 34, 230 | Doble Aleluya, Hb 1, 1-2a adaptado y Aleluya final. Empieza en *Multifarie*, omite *multisque modis* y termina en *in Filio*. |
| `gospel` | Evangelio | 34, 231 | *In illo tempore* y únicamente Lc 2, 21, desde *Postquam* hasta *in utero conciperetur*. El Credo se indica expresamente a continuación. |
| `offertory` | Ofertorio después del Credo | 34, 232 | *Tui sunt caeli*, Sal 88 (89), 12. 15a. Del v. 12 entero pasa al comienzo del 15 hasta *sedis tuae*. |
| `secret` | Secreta sobre las ofrendas | 34, 233 | *Muneribus nostris*. Conclusión *Per Dominum* (RG 115a). El último *Per omnia* en voz alta y su respuesta se cuentan una sola vez al comenzar el Prefacio. |
| `preface` | Prefacio de Navidad | 34 tras 233 y [284], 1073 (PDF 365) | Diálogo, *Vere dignum*, motivo propio *Quia per incarnati Verbi mysterium* y conclusión hasta *sine fine dicentes*. Sigue el *Sanctus* común. |
| `communicantes` | *Communicantes* de Navidad en el Canon | 34 tras 233 y 304, 1093 (PDF 385) | Después de la conmemoración de los vivos. Forma de día, *diem* y *quo*, hasta *Iesu Christi* ante la cruz. La parte común continúa con san José en la p. 305 (PDF 386). |
| `communion` | Antífona de la Comunión | 34, 234 | Sal 97 (98), 3b. Solo *Viderunt* hasta *Dei nostri*, sin lo que sigue en el Gradual. |
| `postcommunion` | Poscomunión | 34, 235 | *Haec nos communio*. Conclusión *Per eundem Dominum* (RG 115b). Termina aquí el propio del día 1, al pie de la columna izquierda. |

RGMR 427-431 y 434a (p. XXXI) rigen el Introito, el *Kyrie*, el Gloria
y las oraciones. El Gloria corresponde al *Te Deum* de maitines de la octava
(*Rubricae generales Breviarii Romani* 237d, *AAS* 52, 1960, p. 637,
microfilme PDF 49). RGMR 466, 469-471, 475d y 477 (p. XXXIII) rigen las
lecturas, los cantos intermedios, el Credo y el Ofertorio. En la Misa
rezada y en la cantada hay una sola Colecta, una Secreta y una Poscomunión
(RGMR 480-481 y 505, pp. XXXIV-XXXV).

RGMR 482-484 y 500-501 (p. XXXIV) y la rúbrica bajo el n. 1073 determinan
las dos fórmulas de Navidad. *Noctem* y *qua* se reservan a la primera Misa
de Navidad. Desde la segunda hasta el día octavo inclusive rige la fórmula diurna
a cualquier hora. El *Hanc igitur* es el común del n. 1098, p. 305. El
n. 1099 se reserva a Pascua y Pentecostés. Se conservan la despedida
*Ite, missa est*, la bendición y el Último Evangelio habitual, comienzo
de san Juan (RGMR 504-510, p. XXXV).

El encabezamiento de la p. 34 ya anuncia el Santísimo Nombre de Jesús.
Su Introito es el n. 236 en la columna derecha. En 2027 le corresponde el
domingo 3 de enero. La rúbrica contigua manda repetir la Misa del día 1
con Gloria y Prefacio de Navidad, sin Credo ni *Communicantes* propio,
solo en las ferias del 2 al 5 de enero. Ambas omisiones quedan fuera del
día 1.

## Escritura en español

Están disponibles los quince versículos distintos, incluidos los de los
cantos, en Félix Torres Amat, *La Sagrada Biblia*, Barcelona, Montaner y
Simón, 1883-1884. Comprobé los textos de Emendatio (USFM y tablas de
versículos) con las imágenes de las columnas del ejemplar de Sevilla,
[tomo III](https://archive.org/details/AI158) y [tomo IV](https://archive.org/details/AI159).
Los localizadores remiten a los archivos de la edición
`1883-barcelona-montaner-y-simon` de `felix-torres-amat/sagrada-biblia`
en `src/sources/works/`. Las hojas se identifican por su número de imagen.

| Pieza y pasaje disponible | Archivo y líneas | Tomo, hoja y columna |
| --- | --- | --- |
| Introito, Is 9, 6 | `ISA.usfm` 192 | III, 0176, col. 277 |
| Introito, Sal 97 (98), 1 | `PSA.usfm` 1714 | III, 0054, col. 70 |
| Epístola, Tit 2, 11-15 | `TIT.usfm` 31-35 | IV, 0305, col. 335 |
| Gradual, Sal 97 (98), 3. 4. 2 | `PSA.usfm` 1716, 1717, 1715 | III, 0055, col. 71 |
| Aleluya, Hb 1, 1-2 | `HEB.usfm` 4-5 | IV, 0309, primera columna [339], sin cifra impresa |
| Evangelio, Lc 2, 21 | `LUK.usfm` 105 | IV, 0075, col. 83 |
| Ofertorio, Sal 88 (89), 12. 15 | `PSA.usfm` 1550, 1553 | III, 0051, col. 64 |
| Comunión, Sal 97 (98), 3 | `PSA.usfm` 1716 | III, 0055, col. 71 |

La col. [339] se deduce por la continuación de Hb 2, 4 en la col. 341
(hoja 0312). Ninguno de estos versículos figura en las dos tablas
`scan-collation-*`, las dos de `scan-corrections-*` ni las de
`verse-aliases-*`. La transcripción pierde las cursivas explicativas.
En las citas se distinguirán las adiciones del traductor, entre ellas
«ó la divisa del rey» en Is 9, 6, «de sus promesas» y «pues» en Sal 97
(98), 3-4 y «Pórtate de manera que» en Tit 2, 15. En Hb 1, 2 aparecen en
cursiva «Jesu-Christo» y la frase «y cuanto ha existido en ellos».

Al comparar con la Vulgata clementina (eBible, `latVUC`, los mismos
versículos), se advierte que la enumeración de títulos de Is 9, 6 no
reproduce el final del Introito. En el Gradual el Misal repite *salutare*
donde Torres Amat emplea «salvacion» y «Salvador». La parte final de Tit
2, 15 y la mención de la herencia en Hb 1, 2 pertenecen al contexto bíblico.
Para la numeración de los salmos comprobé también *Westminster Leningrad
Codex*, Open Scriptures Hebrew Bible, `Ps.xml` de `oshb-morphhb-db6c5c9b`,
Ps.89.12, Ps.89.15 y Ps.98.1-4. En el Ofertorio las cifras 11 y 14 de las
notas de ese archivo corresponden a la King James, no al hebreo.

## Plan de cotejo y publicación

- **Latín.** La edición de 1962 determina las palabras y las rúbricas.
  Comprobé que el *Missale Romanum* de Pustet, Ratisbona, 1862, pp. 30-31
  (PDF 116-117), bajo *In Circumcisione Domini et Octava Nativitatis*,
  conserva los diez textos de los nn. 226-235. La Poscomunión cruza la
  página. Los registros `octava-nativitatis-domini-proprium-pages` de
  ambas ediciones localizan el conjunto. Para los nn. 1073 y 1093 sirve
  el *Missale Romanum* de Mame, Tours, 1922, p. 329 (PDF 443), hasta el
  punto de regreso al Canon común. Estas ediciones de dominio público
  documentan el texto anterior. Rigen los inventarios
  `missale-romanum-1962-facsimile-rights-v1.toml` y su corrección
  `holy-see-twenty-year-term-rights-v1.toml` en `src/sources/inventories/`.
  Se excluyen las imágenes y el aparato editorial del facsímil.
- **Español.** Al primer uso de la Escritura y en el apéndice de alcance se
  indicará que Torres Amat es una Biblia de estudio de dominio público.
  Rige para la Misa el latín del Misal. La transcripción de Emendatio se
  ofrece bajo CC0 1.0 según `THIRD_PARTY.md`. Las oraciones llevarán
  descripciones en español de lo que pide o celebra la Iglesia. Se excluyen
  las versiones de misales de mano protegidas y toda traducción o composición
  destinada a la oración vocal.
- **Comprobación final.** El extracto de Pustet se conserva en
  `propers/retrieved.txt`. El cotejo palabra por palabra, las oraciones a
  200 y 400 ppp, las grafías, la doxología y las conclusiones se documentan
  en `propers/verified.md`. El contexto literario y la recepción constan en
  `research/scope.md`. El registro de citas es `research/renderings.toml`.
  El expediente `workflows/handoffs/gpt-nativity-propers-2026-12-16/t08es.md`
  aporta las claves comunes de las piezas y de las interpretaciones
  (`the-name`, `a-people-for-himself`). La investigación y la redacción
  en español pertenecen a esta edición.
