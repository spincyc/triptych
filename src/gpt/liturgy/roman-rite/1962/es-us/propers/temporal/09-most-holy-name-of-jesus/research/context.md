# Santísimo Nombre de Jesús · Domingo 3 de enero de 2027

## Identidad y fecha

El plan de producción (`guidance/liturgy/propers-production-plan.md`, autorización
del 15 de diciembre de 2026) incluye la edición GPT en español de los Estados Unidos
`liturgy/roman-rite/1962/es-us/propers/temporal/09-most-holy-name-of-jesus`.
Corresponde al n.º 09 del propio del tiempo en `es/library/traditional-latin-mass.md`.
Se prevén los textos completos, el estudio, la síntesis y la homilía para una
asamblea parroquial hispana de adultos en los Estados Unidos.

Rige el *Missale Romanum*, edición típica vaticana de 1962, con las rúbricas
de 1960 y el calendario romano general. El idioma y el público no determinan un
calendario diocesano o religioso particular. Las lecturas son anuales.
La cabecera de la p. 34 y la nota de enero del calendario dan el título
*Sanctissimi Nominis Iesu*. El propio imprime *SS.MI NOMINIS IESU*, II classis.
Es fiesta del Señor de segunda clase, de blanco, en tiempo de Navidad.

- Las *Rubricae generales* 12, 16 a y 17 a, incluido el párrafo final del
  n.º 17 (PDF 10), el *Calendarium* de enero (PDF 47) y el comienzo de la
  columna derecha de la p. 34 asignan la fiesta al domingo del 2 al 5 de
  enero. Solo cuando falta tal domingo se celebra el día 2. En 2027 el día 2
  cae en sábado y el 3 en domingo. La fiesta ocupa el lugar del domingo con
  sus derechos y privilegios. Se omite la conmemoración del domingo.
- No hay celebración fija el 3. San Telesforo corresponde al 5. La indicación
  de tomar la Misa del día 1 se refiere a las ferias. Rigen las rúbricas
  generales 109 y 111 b para las conmemoraciones y 120 a para el color
  (pp. XVIII-XIX, PDF 16-17). Corresponden una Colecta, una Secreta y una
  Poscomunión (*Rubricae generales Missalis romani* 434 b, 480 y 505).
- Consulté el [Ordo de la provincia francesa del Instituto de Cristo Rey Sumo
  Sacerdote](https://icrspfrance.fr/ordo.php?d=2027-01-03) el 15 de diciembre
  de 2026, entrada `j2027-01-03`, encabezamiento y apartado *Messe*. Confirma
  fecha, fiesta, clase, color, Misa *In nomine Jesu*, Gloria, Credo y Prefacio
  de Navidad. La oración por el papa figura en ese calendario particular.
  El propio general del 3 de enero no la prescribe.
  Coinciden los datos de `passage.icrsp-france.ordo.2026-12-14-web.2027-01-03`.
  La página cambia entre descargas. La primera consulta del 15 de diciembre
  (125 183 bytes, SHA-256
  `fa18ab2d2214541b3fe40573dabea3ed72fd1bb9cb3f07398b658ddd7af049a0`)
  se descartó. El [registro de fuentes](scope.md) identifica la segunda,
  con la que comprobé los mismos datos para la fecha. La entrada corresponde
  a `passage.icrsp-france.ordo.2026-12-15-web.2027-01-03`.

## Textos prescritos, por orden de la Misa

Examiné el 15 de diciembre de 2026 las imágenes del [Misal de 1962, facsímil
de la CMAA](https://media.churchmusicassociation.org/pdf/missale62.pdf).
El SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`
coincide con `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.
Las pp. 34-36 del *Proprium de tempore* son las páginas 115-117 del PDF,
contadas desde uno. El n.º 235 cierra la Misa anterior y el n.º 248 abre
las oraciones del día 5. El Prefacio se consulta aparte.

Los once renglones son obligatorios para esta fecha. Las indicaciones sobre
las adaptaciones proceden del cotejo de los límites con los versículos de
la Vulgata Clementina (`ebible-latvuc`). En los salmos se da primero el número
de la Vulgata y entre paréntesis el hebreo cuando difiere. Los nombres de las partes de la Misa y
abreviaturas siguen `src/sources/inventories/liturgical-terms-es-us-v1.toml`,
tablas `mass_parts_1962`, `books` y `citation_style`. Se citan Filipenses
(Flp), Salmos (Sal), Hechos de los Apóstoles (Hch), Isaías (Is), Lucas (Lc)
y, en el Tracto, Cantar de los Cantares (Cant).

| Clave | Parte y lugar | Misal, número y página | Extensión |
| --- | --- | --- | --- |
| `introit` | Introito, antes del Kyrie | 236, 34 der. | Flp 2, 10-11 desde *In nomine Iesu*, sin *ut*, hasta *Dei Patris*. Sal 8, 2a hasta *in universa terra*. Gloria Patri y repetición de la antífona. |
| `collect` | Colecta, después del Gloria | 237, 34 der. | *Deus, qui unigenitum Filium tuum* hasta *perfruamur in caelis*. Conclusión abreviada *Per eundem Dominum*. |
| `lesson` | Epístola, después de la Colecta | 238, 34 der. a 35 izq. | Hch 4, 8-12. *In diebus illis* en lugar de *Tunc*. Pedro precede al participio y falta *ad eos*. Termina en *oporteat nos salvos fieri*. |
| `gradual` | Gradual, después de la Epístola | 239, 35 izq. | Sal 105 (106), 47. *Salvos fac nos* y *in gloria tua* donde la Clementina dice *Salvos nos fac* e *in laude tua*. Versículo de Is 63, 16b desde *Tu, Domine, pater noster* hasta *a saeculo nomen tuum*, con *et* ante *redemptor*. |
| `alleluia` | Aleluya, antes del Evangelio | 240, 35 izq. | Doble Aleluya, Sal 144 (145), 21 desde *Laudem Domini* hasta *nomen sanctum eius*, y Aleluya final. La Clementina tiene *Laudationem* y *nomini sancto* y prolonga la bendición por los siglos. |
| `gospel` | Evangelio | 243, 35 der. | Solo Lc 2, 21. *In illo tempore* y *Postquam consummati sunt dies octo* sin el *Et* inicial, hasta *priusquam in utero conciperetur*. El n.º 231 pertenece al día 1. |
| `offertory` | Ofertorio, después del Credo | 244, 35 der. | Sal 85 (86), 12. 5, en ese orden. De *Confitebor tibi* a *omnibus invocantibus te*. Añade *es* después de *mitis*. Se conserva el Aleluya final. |
| `secret` | Secreta, sobre las ofrendas | 245, 35 der. | *Benedictio tua, clementissime Deus* hasta *nobis proficere ad salutem*. La conclusión impresa va de *Per eundem Dominum nostrum* a *Qui tecum vivit et regnat in unitate*. |
| `preface` | Prefacio de Navidad, antes del Sanctus | Rúbrica tras 245, 35 der. y 1073, p. [284], PDF 365 | *Praefatio de Nativitate Domini*, por razón del tiempo. Diálogo y acción de gracias desde *Vere dignum* hasta *sine fine dicentes*, con *Quia per incarnati Verbi mysterium* hasta *rapiamur*. |
| `communion` | Antífona de Comunión | 246, 35 der. | Sal 85 (86), 9-10, *Omnes gentes quascumque fecisti* hasta *tu es Deus solus*, con Aleluya final. |
| `postcommunion` | Poscomunión, después de la antífona | 247, 36 izq. | *Omnipotens aeterne Deus, qui creasti et redemisti nos* hasta *nomina nostra scripta esse in caelis*. Cierra *Per eundem Dominum*. |

Las rúbricas del Misal, pp. XXXI y XXXIII-XXXV (PDF 29 y 31-33), precisan
la repetición del Introito, el Kyrie y el Gloria (427, 430, 431 a), la
Epístola y los cantos (466, 469), el Credo tras el Evangelio o la homilía
(475 a y c, también explícito en la p. 35), y el Prefacio del 2 al 5 de
enero (484 b). La indicación al pie del n.º 1073 limita el *Communicantes*
de Navidad a la octava, concluida el 1 de enero. Siguen el Canon ordinario
(500-501) y, al final de la Misa, el Último Evangelio habitual (509-510).
No se elige música local ni se añade una oración propia al Canon.

## Otras épocas del año

No hay forma breve, Tracto ni Secuencia para el 3 de enero. La p. 35 contiene
otras dos indicaciones para el uso de la Misa en otra fecha.

- Desde Septuagésima hasta Pascua, en Misa votiva, permanece el Gradual
  y el Tracto del n.º 241 sustituye al Aleluya y su versículo. Sal 79 (80), 20
  se une al final de Cant 2, 14, desde *sonet vox tua*, con *nimis* al final.
  Sigue Cant 1, 2 desde *Oleum effusum* hasta *dilexerunt te*, con *Iesu*
  después de *nomen tuum*. Se omite el Aleluya final en 244 y 246
  (rúbricas inmediatas y nn. 478 y 504).
- En tiempo pascual se omite el Gradual. El n.º 242 da los dos versículos
  del Aleluya. Primero se canta Sal 144 (145), 21 con el corte del n.º 240,
  luego Sal 144 (145), 1 desde *Exaltabo te* hasta *in saeculum saeculi*,
  con *sancto* e *Iesu* en la bendición del nombre. Rige el doble Aleluya
  del Introito (429). El Prefacio de Navidad corresponde aquí a la fecha de
  enero y no acompaña a la Misa votiva por el solo título de la fiesta.

## Fuentes para el cotejo

En *La Sagrada Biblia* de Félix Torres Amat, Barcelona, Montaner y Simón,
1883-1884, registro `edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`,
comprobé las tablas de versículos y sus sumas SHA-256. Los seis archivos
contienen los dieciséis versículos del domingo y los cuatro adicionales
para las variantes. No falta ninguno.

| Archivo de la edición | Versículos disponibles |
| --- | --- |
| `verse-text-57-filipenses-0c281109` | Flp 2, 10-11 |
| `verse-text-21-salmos-cf02dd5e` | Sal 8, 2 y Sal 85 (86), 5. 9-10. 12 y Sal 105 (106), 47 y Sal 144 (145), 21. Para las variantes, Sal 79 (80), 20 y Sal 144 (145), 1. |
| `verse-text-51-hechos-de-los-apostoles-0b020d02` | Hch 4, 8-12 |
| `verse-text-27-isaias-9713dff8` | Is 63, 16 |
| `verse-text-49-lucas-4892c304` | Lc 2, 21 |
| `verse-text-24-cantar-de-los-cantares-6803996b` | Cant 2, 14 y Cant 1, 2 para el Tracto |

La tabla vigente `scan-collation-f5fb50f1` registra coincidencia en Is 63, 16
(AI158, hoja 0215) y Sal 79 (80), 20 (AI158, hoja 0049), con pérdida de
cursivas. Ningún versículo de esta lista figura en `scan-corrections-26102476`.
Para los demás versículos acudí también a las imágenes. El [cotejo](../propers/verified.md)
señala cada hoja y restituye las cursivas de los veinte versículos. El texto
de estudio de Torres Amat es de dominio público. La transcripción de Emendatio
`es-torres-amat-1884` (CC0 1.0) conserva la ortografía y aplana la cursiva.
El texto litúrgico es el latino del Misal. Las oraciones se describen en español.

Los inventarios `missale-romanum-1962-facsimile-rights-v1.toml` y
`roman-1962-proper-latin-provenance-v1.toml` documentan el fundamento de
la publicación del latín preexistente. En [el alcance](scope.md) constan los
resultados de la comparación con Pustet y Mame, las fuentes de los comentarios
y los límites de uso. Se conserva el orden del expediente
`workflows/handoffs/gpt-sunday-propers-2027-01-17/t09.md` y sus dos claves,
`obedience` y `worship`.
