# Domingo de Quincuagésima · 7 de febrero de 2027

El plan de producción del 21 de diciembre de 2026 autoriza a GPT el estudio
completo de la identidad temporal 20,
`liturgy/roman-rite/1962/es-us/propers/temporal/20-quinquagesima`.
El título español corresponde a la fila 20 de
`es/library/traditional-latin-mass.md`. El estudio, la síntesis y la homilía
se dirigen a una asamblea parroquial hispana de adultos en los Estados Unidos
(es-US, tratamiento de ustedes). Rigen el *Missale Romanum* latino, edición
típica vaticana de 1962, su calendario romano general y las rúbricas de 1960
impresas en él. Las lecturas se repiten cada año con esta Misa. No se ha
especificado calendario particular de diócesis, iglesia ni instituto.

## Fecha y precedencia

La Pascua gregoriana cae el 28 de marzo de 2027. La *Tabula paschalis nova
reformata* del Misal (PDF 46, letra C, fila del 28 de marzo) sitúa la
Septuagésima el 24 de enero y la Ceniza el 10 de febrero, de acuerdo con
`guidance/liturgy/calendar-computation.md`. Dos semanas después del 24 de
enero, a 49 días de Pascua, corresponde la Quincuagésima. El tiempo de
Septuagésima termina después de Completas del martes 9 de febrero. La
Cuaresma comienza en Maitines del miércoles 10 (*Rubricae generales*, en
adelante RG, 73–74, p. XVI, PDF 14).

El 7 de febrero coincide con san Romualdo, abad, de III clase
(*Calendarium*, pp. XLV–XLVI, PDF 47–48). Prevalece el domingo de II clase,
de color morado (RG 12, 14, 91, puestos 15 y 24, y 128b, PDF 10, 14–15 y
18). En esta ocurrencia accidental la fiesta del abad carece de derecho
a traslado. Tampoco admite el domingo la conmemoración de un santo de III
clase, ni siquiera en la Misa rezada (RG 92–95, 106–109 y 111b, PDF 15–16).
Se omite la fiesta. El cálculo de `calendar-rubrics day` para
`roman-1962` y `2027-02-07` da el mismo resultado. Corresponden una
Colecta, una Secreta y una Poscomunión (*Rubricae generales Missalis
romani*, en adelante RGMR, 434b–435, 480 y 505, PDF 29, 32 y 33).

El [Ordo de la provincia francesa del Instituto de Cristo Rey Sumo Sacerdote](https://icrspfrance.fr/ordo.php?d=2027-02-07#j2027-02-07)
confirma para el domingo 7 de febrero la Quincuagésima, II clase, morado,
Misa *Esto mihi*, sin Gloria, con Credo y Prefacio de la Santísima Trinidad.
Consulté la entrada completa en el testimonio del 21 de diciembre de 2026,
`artifact.icrsp-france.ordo.2026-12-21-web.html-6857b86e`, líneas 567–601.
La misma entrada indica una oración *pro Papa* y contempla la solemnidad
externa de la Purificación en blanco, sin conmemoración del domingo, y la
Misa del Santísimo Sacramento en caso de adoración pública. Esas indicaciones
provinciales no determinan la celebración de una parroquia estadounidense.
En el calendario general la Purificación figura el 2 de febrero. El presente
estudio comprende únicamente la Misa dominical.

## Textos de la Misa

El [facsímil de la edición típica de 1962](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=134)
contiene el formulario en el *Proprium de tempore*, *Tempus Septuagesimae*.
La rúbrica *Dominica in Quinquagesima*, II classis, *Statio ad S. Petrum*,
aparece en la columna derecha de la p. 53 después del n. 365. La estación
en San Pedro no añade ninguna conmemoración. El formulario termina en
la p. 55, antes del encabezamiento de la Cuaresma y de la bendición de la
ceniza. Inspeccioné las imágenes de las pp. 53–55 (PDF 134–136, numeración
desde uno) y las rúbricas y fórmulas comunes citadas aquí el 21 de diciembre
de 2026. El archivo coincide por SHA-256 con
`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`.

Los diez números propios son obligatorios, sin formularios breves ni textos
optativos. Se indica también el lugar del Credo y del Prefacio prescrito.
Las citas de los salmos dan primero el número de la Vulgata y entre
paréntesis el hebreo. Los nombres de las partes de la Misa y las abreviaturas
de Salmos (Sal), primera carta de san Pablo a los Corintios (1 Cor) y
Evangelio según san Lucas (Lc) siguen las tablas `mass_parts_1962` y
`books` de `src/sources/inventories/liturgical-terms-es-us-v1.toml`.

| Lugar | Página, columna y número del Misal | Extensión y particularidades |
| --- | --- | --- |
| Introito | 53 der., 366 | Antífona de Sal 30 (31), 3-4 desde *Esto mihi* en la segunda parte del v. 3 hasta *enutries me*. Sigue Sal 30 (31), 2 desde *In te, Domine* hasta *et eripe me*. Se dice el *Gloria Patri* y se repite la antífona (RGMR 427–428 y n. 1, p. 1, PDF 82). |
| Colecta, después del Kyrie | 53 der., 367 | *Preces nostras, quaesumus, Domine* hasta *adversitate custodi*. La conclusión impresa llega a *in unitate*. |
| Epístola | 54 izq., 368 | *Fratres* y todo 1 Cor 13, 1-13. El v. 3 dice *ita ut ardeam*. Termina en *maior autem horum est caritas*. |
| Gradual | 54 izq. y der., 369 | Sal 76 (77), 15-16. *Tu es Deus* y versículo *Liberasti*, hasta *Israel, et Ioseph*. |
| Tracto | 54 der., 370 | Sal 99 (100), 2-3. *Iubilate Deo* y dos versículos, *Intrate* e *Ipse fecit nos*, hasta *oves pascuae eius*. |
| Evangelio | 54 der. a 55 izq., 371 | Lc 18, 31-43. Tras *In illo tempore*, el anuncio de la Pasión y Resurrección a los Doce y la curación del ciego al acercarse Jesús a Jericó. Concluye con *dedit laudem Deo*. |
| Credo | 55 izq., después de 371 | Obligatorio después del Evangelio o de la homilía (RGMR 474–475a, PDF 31). |
| Ofertorio | 55 izq., 372 | Antífona de Sal 118 (119), 12-13, de *Benedictus es, Domine* a *oris tui*. |
| Secreta | 55 izq. y der., 373 | *Haec hostia, Domine* hasta *mentesque sanctificet*. Conclusión abreviada en *Per Dominum nostrum*. |
| Prefacio | 55 der., después de 373 | De la Santísima Trinidad, prescrito por razón del tiempo (RGMR 482 y 494b). Diálogo y texto hasta el *Sanctus* en *Praefationes sine cantu*, n. 1082, p. 293, PDF 374. |
| Comunión | 55 der., 374 | *Manducaverunt*, Sal 77 (78), 29-30a. El Misal cita 29-30 y acaba en *a desiderio suo*. El alimento todavía en la boca y la ira de Dios quedan fuera del canto. |
| Poscomunión | 55 der., 375 | *Quaesumus, omnipotens Deus* hasta *adversa muniamur*. Conclusión abreviada en *Per Dominum*. |

Se omite el *Gloria in excelsis* (p. 50, tras el n. 346, PDF 131, y RGMR
432b). Después de la Epístola se dicen el Gradual y el Tracto, sin Aleluya
ni Secuencia (RGMR 469–470). La indicación de conservar solo el Gradual
después del n. 369 se refiere al uso ferial de la Misa dominical. En ese uso
se omite también el Credo y se toma el Prefacio común (p. 2, tras los nn.
6 y 8, PDF 83, y p. 50, tras el n. 349). No es opción para este domingo.

Para las tres conclusiones rigen RG 115a (PDF 17) y la fórmula completa
del n. 8. El *Per omnia* audible de la Secreta y su respuesta figuran una
sola vez, al comienzo del diálogo del Prefacio (RGMR 480–481). Sigue el
Canon romano sin inserción propia. No hay oración sobre el pueblo. En la
Misa sin procesión posterior corresponden la despedida *Ite, missa est*,
la bendición y el Último Evangelio habitual, comienzo de san Juan
(RGMR 500–501 y 504–510). No se presupone una ejecución musical concreta.

## Fuentes de los textos de estudio y comprobaciones realizadas

- **Latín.** Localicé los textos anteriores en el [Misal de Pustet,
  Ratisbona, 1862](https://archive.org/download/bub_gb_E7sPAAAAIAAJ/bub_gb_E7sPAAAAIAAJ.pdf#page=136),
  pp. 50–51 (PDF 136–137), la doxología y la conclusión en pp. 1–2
  (PDF 87–88) y el Prefacio en pp. 251–252 (PDF 337–338). El PDF coincide
  por SHA-256 con el registro `ia-facsimile-pdf-363d6fc3`. La imagen de
  la p. 51, arriba a la derecha, permite leer *delicta* en la Secreta,
  donde la transcripción automática pierde letras. La Colecta y la Secreta
  abrevian antes la conclusión en Pustet. Las oraciones adicionales y la
  despedida de Pustet no corresponden al domingo del Misal de 1962.
- **Cotejo y derechos.** Se conserva en `propers/retrieved.txt` la extracción
  sin corregir con sus límites. Para `propers/verified.md` cotejé palabra
  por palabra las imágenes de 1962 a 200 ppp, las oraciones también a 400, y el antecedente de
  dominio público, con especial atención a las conclusiones. Registré las
  diferencias según `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`
  y las tres entradas `quinquagesima` de
  `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`.
  La edición ofrecerá el texto latino heredado, de dominio
  público. Ni las imágenes ni el texto del Ordo se reproducen. En español
  se describirá lo que piden las oraciones. No se ha identificado aquí un
  misal de fieles español de libre reproducción. Se excluyen traducciones
  protegidas y toda nueva versión para la oración vocal.
- **Biblia de estudio.** Comprobé en los archivos de Emendatio (CC0)
  de Félix Torres Amat, *La Sagrada Biblia*, Barcelona, Montaner y Simón,
  1883–1884, los 37 versículos que contienen las lecturas y los cantos.
  No falta ninguno. Los tres archivos coinciden con sus registros
  `usfm-21-psa-62452afc`, `usfm-53-1co-ea8cb45e` y `usfm-49-luk-1f073b83`.
  En el Introito el fragmento del v. 3 empieza en «Sé para mí». En el
  Gradual el Misal dice *Israel* y Torres Amat dice «Jacob». En el Tracto
  el v. 1 es el título del salmo y el canto comienza en el v. 2. En la
  Comunión el límite español de 30a es «Y quedó cumplido su antojo».
  Mantener separadas las adaptaciones del canto y la letra de la Biblia.
- **Testimonio impreso.** Los registros `scan-collation-f5fb50f1` y
  `scan-corrections-26102476` no cubren estos pasajes. Verifiqué las
  huellas de las seis imágenes registradas. Revisé cada versículo
  y sus adiciones en cursiva en el tomo III, AI158, hojas 0023 (Sal 30),
  0045 (Sal 76 y 77), 0055 (Sal 99) y 0065 (Sal 118), y el tomo IV,
  AI159, hojas 0225 (1 Cor 13) y 0098 (Lc 18). La transcripción pierde
  las cursivas. Conservar las formas históricas de las citas y atribuir
  al traductor sus aclaraciones. En la primera cita y en el apéndice de
  alcance se identificará la Biblia de dominio público como texto de
  estudio, sin atribuirle carácter de versión litúrgica proclamada.
  Se documentan los testimonios, los pasajes en su contexto y los derechos
  en los registros de investigación, incluidas las citas de
  `research/renderings.toml`. Los textos ajenos quedan fuera de la licencia
  del proyecto.
