# Registro verificado del formulario: Segundo Domingo de Adviento (*Dominica secunda Adventus*)

## 1. Procedencia, edición rectora y frontera de colación

- **Edición litúrgica rectora:** *Missale Romanum ex decreto SS. Concilii Tridentini restitutum, Summorum Pontificum cura recognitum, editio typica* (Ciudad del Vaticano: Typis Polyglottis Vaticanis, 1962; promulgado como edición típica por el decreto *Novo rubricarum corpore* de la Sagrada Congregación de Ritos, 23 de junio de 1962).
- **Título impreso, estación y rango (colacionado visualmente en el facsímil CMAA de 1962, p. impresa 3 / PDF p. 84):** `DOMINICA SECUNDA ADVENTUS` / `I classis` / `Statio ad S. Crucem in Ierusalem` (título corriente en la p. 3: *Dominica secunda Adventus*; `RG 11 a`, `RG 15`, Tabla de precedencia `RG 91` fila 6).
- **Lugar en el libro:** *Proprium de tempore*, *Tempus Adventus*, pp. impresas 3-4, PDF pp. 84-85, unidades marginales 11-20 (`src/sources/inventories/missal-expected-targets-v1.toml`, destino `roman-1962.temporal.advent-2`).
- **Testigo facsímil rector:** `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf` (`https://media.churchmusicassociation.org/pdf/missale62.pdf`, SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`, 82 815 941 bytes, `storage = "remote"`, `rights_status = "unresolved"` — control de colación visual únicamente; no se retienen archivos PDF ni imágenes en el repositorio). Pasajes registrados de colación visual: `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-advent-2-scriptural-propers-and-rubrics-collation-2026-11-29` y `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-advent-2-orations`.
- **Antecedentes latinos en dominio público (17 U.S.C. § 103(b)):** Todos los cuerpos latinos de los diez propios y el Prefacio de la Santísima Trinidad son textos anteriores a 1931 heredados literalmente y corroborados en el Misal de Tours Mame de 1922 (`artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`, pasaje `temporal-advent-2-ten-propers-collation-2026-11-29`, pp. impresas 4-6 / PDF pp. 118-120, incluida la lectura del Ofertorio `Deus, tu convérsus vivificábis nos`), en las ediciones de Pustet de Ratisbona de 1862 (`missale-romanum-1862-text-f34bc7cf`) y Desclée de Tournai de 1889 (`ia-djvu-ocr-715f57fd`, que testimonian la lectura pre-1920 `convertens` y las oraciones estacionales abolidas en 1960), en las proyecciones editoriales de las oraciones (`advent-2-collect`, `advent-2-secret`, `advent-2-postcommunion`) y en la Vulgata Clementina (`edition.catholic-church.vulgata-clementina.ebible-latvuc`).
- **Ocurrencia verificada:** Domingo **6 de diciembre de 2026** (segundo domingo del año litúrgico 2026-2027, Adviento I + 7; la Natividad del Señor cae en viernes 25 de diciembre de 2026). La fiesta fija de III clase *S. Nicolai Episcopi et Confessoris* (6 de diciembre, Misal de 1962 pp. 434-435 / PDF pp. 515-516, `RG 91` fila 24) queda impedida por el domingo de I clase (`RG 11 a`, `RG 15`) y, por constituir una conmemoración ordinaria (`RG 109`), se omite por completo en la Misa sin conmemoración ni traslado (`RG 95`, `RG 111 a`, `RGMR 434`). Quedan abolidas las segundas y terceras oraciones estacionales anteriores a 1955 (*Variationes* de 1960, cap. II n. 13 y cap. IV n. 18, *AAS* 52 [1960], pp. 708-709). Corroborado por los dos Ordos institucionales de 1962 para el 6 de diciembre de 2026 (`artifact.icrsp-france.ordo.2026-11-29-web.ordo-5d7cc5fb` y `artifact.fssp-france.ordo-du-mois.2026-11-29-web.ordo-84aa7cd5`).
- **Fecha de verificación en esta edición es-US:** 13 de diciembre de 2026 (re-verificación directa de todos los pasajes latinos registrados, de los versículos españoles de Torres Amat 1883-1884 en `src/sources/works/` y de las fuentes patrísticas en latín y griego).

---

## 2. Frontera de derechos y testigos en español

1. **Oraciones compuestas (Colecta, Secreta, Poscomunión) y Prefacio de la Santísima Trinidad:** En `src/sources/` no existe ningún misal manual de 1962 en español de dominio público. En cumplimiento de `guidance/liturgy/roman-1962-propers.md`, `guidance/editorial.md` y `workflows/fragments/proper-study/contract-es.md`, se imprime el texto latino verificado de dominio público y se ofrece una exposición fiel en español de lo que cada oración pide, sin componer ni reproducir ninguna traducción española para la oración vocal.
2. **Elementos bíblicos (Introito, Epístola, Gradual, Aleluya, Evangelio, Ofertorio, Comunión):** Se imprime el texto latino verificado de 1962 junto con el texto español de estudio en dominio público de la **Sagrada Biblia traducida de la Vulgata Latina al español por Félix Torres Amat** (Barcelona: Montaner y Simón, 1883-1884, transcripción CC0 de Emendatio registrada en `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/`). Se conserva intacta su ortografía de 1884 y su numeración de la Vulgata (citando ambos números en prosa, por ejemplo *Sal 49 (50)*), y se declara expresamente que es un texto bíblico de estudio en dominio público y no un misal litúrgico aprobado en español. Toda divergencia entre el centón o recensión litúrgica del Misal de 1962 y el texto bíblico de la Vulgata/Torres Amat se señala junto a cada elemento.

---

## 3. Formulario completo verificado en orden litúrgico

### 1. Introito (`introit`) — Is 30, 19. 29-30 (cita impresa: `Isai. 30, 30`); Sal 79 (80), 2a (cita impresa: `Ps. 79, 2`)
- **Lugar en 1962:** p. 3 col. izq., PDF p. 84, unidad 11.
- **Latín verificado (1962):**
  > Populus Sion, ecce Dominus veniet ad salvandas gentes: et auditam faciet Dominus gloriam vocis suae in laetitia cordis vestri.
  > *Ps.* Qui regis Israel, intende: qui deducis, velut ovem, Ioseph.
  > *V.* Gloria Patri, et Filio, et Spiritui Sancto. Sicut erat in principio, et nunc, et semper, et in saecula saeculorum. Amen. — *Repetición de la antífona.*
- **Adaptación litúrgica frente a la Vulgata:** La antífona es un centón litúrgico formado sobre Is 30, 19. 29-30: toma la interpelación *Populus Sion* del v. 19, inserta el anuncio *ecce Dominus veniet ad salvandas gentes* (ausente en la Vulgata), une v. 30a (*et auditam faciet Dominus gloriam vocis suae*) con v. 29 (*in laetitia cordis*, añadiendo *vestri*), y omite la continuación de tormenta y fuego de v. 30b. El versículo del salmo toma solo Sal 79 (80), 2a (omitiendo el título v. 1 y v. 2b *Qui sedes super cherubim, manifestare*). El *Gloria Patri* se conserva en Adviento (`RGMR 427-429`).
- **Texto bíblico de estudio en español (Torres Amat 1883-1884, versículos subyacentes):**
  - *Is 30, 19:* «El pueblo de Sion morará en Jerusalem: enjugarás tus lágrimas, oh pueblo fiel: el Señor apiadándose de tí, usará contigo de misericordia: al momento que oyere la voz de tu clamor, te responderá benigno.»
  - *Is 30, 29:* «Vosotros empero entonareis un cántico como en la noche de la santa solemnidad de la Pascua; y la alegría de vuestro corazon será como la del que sube, al son de la flauta, á presentarse sobre el monte del Señor, al templo del Dios fuerte de Israél.»
  - *Is 30, 30:* «Y hará el Señor que se oiga su majestuosa voz, y que se conozca su terrible brazo en medio de su ira amenazadora, y de su fuego devorador; lo arrasará todo con tempestades y pedriscos.»
  - *Sal 79 (80), 2a:* «Escucha, oh tú pastor de Israél, tú que apacientas el pueblo de Joseph, como á ovejas.»

### 2. Colecta (`collect`) — *Oratio*
- **Lugar en 1962:** p. 3 col. izq., PDF p. 84, unidad 12.
- **Latín verificado (1962):**
  > Excita, Domine, corda nostra ad praeparandas Unigeniti tui vias: ut, per eius adventum, purificatis tibi mentibus servire mereamur: Qui tecum vivit et regnat in unitate.
- **Exposición en español (sin traducción para oración vocal):** Oración dirigida a Dios Padre respecto a su Hijo Unigénito (conclusión en tercera persona *Qui tecum*). Pide al Señor que despierte los corazones de la asamblea para preparar los caminos de su Unigénito, a fin de que, por su venida, merezcamos servirle con mentes purificadas. Oración única en la Misa del 6 de diciembre de 2026 bajo las rúbricas universales de 1962.

### 3. Epístola (`epistle`) — Rm 15, 4-13 (cita impresa: `Rom. 15, 4-13`)
- **Lugar en 1962:** p. 3 col. izq.-der., PDF p. 84, unidad 13.
- **Latín verificado (1962):**
  > Fratres: Quaecumque scripta sunt, ad nostram doctrinam scripta sunt: ut per patientiam, et consolationem Scripturarum, spem habeamus. Deus autem patientiae, et solacii, det vobis idipsum sapere in alterutrum secundum Iesum Christum: ut unanimes, uno ore honorificetis Deum et Patrem Domini nostri Iesu Christi. Propter quod suscipite invicem, sicut et Christus suscepit vos in honorem Dei. Dico enim Christum Iesum ministrum fuisse circumcisionis propter veritatem Dei, ad confirmandas promissiones patrum: gentes autem super misericordia honorare Deum, sicut scriptum est: Propterea confitebor tibi in gentibus, Domine, et nomini tuo cantabo. Et iterum dicit: Laetamini gentes cum plebe eius. Et iterum: Laudate omnes gentes Dominum: et magnificate eum omnes populi. Et rursus Isaias ait: Erit radix Iesse, et qui exsurget regere gentes, in eum gentes sperabunt. Deus autem spei repleat vos omni gaudio et pace in credendo: ut abundetis in spe et virtute Spiritus Sancti.
- **Adaptación litúrgica frente a la Vulgata:** Antepone la fórmula *Fratres:* y omite la conjunción *enim* en el v. 4.
- **Texto bíblico de estudio en español (Torres Amat 1883-1884, Rm 15, 4-13):**
  > Porque todas las cosas que han sido escritas en los Libros Santos, para nuestra enseñanza se han escrito: á fin de que mediante la paciencia, y el consuelo que se saca de las Escrituras, mantengamos firme la esperanza. Quiera el Dios de la paciencia, y de la consolacion, haceros la gracia de estar siempre unidos mútuamente en sentimientos y afectos segun el Espíritu de Jesu-Christo: A fin de que no teniendo sino un mismo corazon, y una misma boca, glorifiqueis unánimes á Dios, el Padre de nuestro Señor Jesu-Christo. Por tanto soportaos recíprocamente, así como Christo os ha soportado y acogido con amor á vosotros para gloria de Dios. Digo pues que Jesu-Christo fué ministro ó predicador del Evangelio para con los de la circuncision, á fin de que fuese reconocida la veracidad de Dios, en el cumplimiento de las promesas que él habia hecho á los padres ó patriarcas: Mas los Gentiles deben alabar á Dios por su misericordia, segun está escrito: Por eso publicaré ¡oh Señor! entre las naciones tus alabanzas, y cantaré salmos á la gloria de tu nombre. Y en otro lugar: Alegraos, naciones, en compañía de los Judíos que son su pueblo. Y en otra parte: Alabad todas las gentes al Señor, y ensalzadle los pueblos todos. Asimismo dice Isaías: De la estirpe de Jessé nacerá aquel que ha de gobernar las naciones, y las naciones esperarán en él. El Dios de la esperanza nuestra os colme de toda suerte de gozo, y de paz en vuestra creencia: para que crezca vuestra esperanza siempre mas y mas, por la virtud del Espíritu Santo.

### 4. Gradual (`gradual`) — Sal 49 (50), 2-3a. 5 (cita impresa: `Ps. 49, 2-3 et 5`)
- **Lugar en 1962:** p. 3 col. der., PDF p. 84, unidad 14.
- **Latín verificado (1962):**
  > Ex Sion species decoris eius: Deus manifeste veniet.
  > *V.* Congregate illi sanctos eius, qui ordinaverunt testamentum eius super sacrificia.
- **Adaptación litúrgica frente a la Vulgata:** El responsorio se detiene en *Deus manifeste veniet* (omitiendo v. 3b *Deus noster, et non silebit...* y v. 4); el versículo conserva el pretérito perfecto del Salterio Romano antiguo *ordinaverunt* frente al presente galicano *ordinant*.
- **Texto bíblico de estudio en español (Torres Amat 1883-1884, Sal 49 [50], 2-3a. 5):**
  > De Sion es de donde saldrá el esplendor de su gloria. Vendrá Dios manifiestamente:
  > *V.* Congregad ante él á sus santos, los cuales hicieron con él alianza por medio de los sacrificios.

### 5. Aleluya (`alleluia`) — Sal 121 (122), 1 (cita impresa: `Ps. 121, 1`)
- **Lugar en 1962:** p. 3 col. der., PDF p. 84, unidad 15 (precedido por la rúbrica condicional de omisión ferial).
- **Latín verificado (1962):**
  > Alleluia, alleluia.
  > *V.* Laetatus sum in his, quae dicta sunt mihi: in domum Domini ibimus. Alleluia.
- **Variante condicional ferial:** Obligatorio en domingo (`chant-present`). Cuando la Misa de este domingo se reanuda en una feria de Adviento (`RGMR 299`), la rúbrica impresa entre las unidades 14 y 15 manda omitir el Aleluya y su versículo, dejando solo el Gradual (sin Tracto).
- **Texto bíblico de estudio en español (Torres Amat 1883-1884, Sal 121 [122], 1, omitido el título *Cántico gradual.*):**
  > Gran contento tuve cuando se me dijo: Iremos á la Casa del Señor.

### 6. Evangelio (`gospel`) — Mt 11, 2-10 (cita impresa: `Mt. 11, 2-10`)
- **Lugar en 1962:** p. 3 col. der. – p. 4 col. izq., PDF pp. 84-85, unidad 16 (seguido de la indicación `Credo.`).
- **Latín verificado (1962):**
  > In illo tempore: Cum audisset Ioannes in vinculis opera Christi, mittens duos de discipulis suis, ait illi: Tu es, qui venturus es, an alium exspectamus? Et respondens Iesus, ait illis: Euntes renuntiate Ioanni, quae audistis et vidistis. Caeci vident, claudi ambulant, leprosi mundantur, surdi audiunt, mortui resurgunt, pauperes evangelizantur: et beatus est, qui non fuerit scandalizatus in me. Illis autem abeuntibus, coepit Iesus dicere ad turbas de Ioanne: Quid existis in desertum videre? arundinem vento agitatam? Sed quid existis videre? hominem mollibus vestitum? Ecce qui mollibus vestiuntur, in domibus regum sunt. Sed quid existis videre? prophetam? Etiam dico vobis, et plus quam prophetam. Hic est enim, de quo scriptum est: Ecce ego mitto Angelum meum ante faciem tuam, qui praeparabit viam tuam ante te.
- **Adaptación litúrgica frente a la Vulgata:** Sustituye la apertura *Joannes autem cum audisset* por el íncipit litúrgico *In illo tempore: Cum audisset Ioannes*, omitiendo *autem*.
- **Texto bíblico de estudio en español (Torres Amat 1883-1884, Mt 11, 2-10):**
  > Pero Juan habiendo en la prision oido las obras maravillosas de Christo, envió dos de sus discípulos á preguntarle: ¿Eres tú el Mesías que ha de venir, ó debemos esperar á otro? Á lo que Jesus les respondió: Id y contad á Juan lo que habeis oido, y visto. Los ciegos ven, los cojos andan, los leprosos quedan limpios, los sordos oyen, los muertos resucitan, se anuncia el Evangelio á los pobres: Y bienaventurado aquel que no tomare de mí ocasion de escándalo. Luego que se fueron estos, empezó Jesus á hablar de Juan, y dijo al pueblo: ¿Qué es lo que salisteis á ver en el desierto? ¿alguna caña que á todo viento se mueve? Decidme sino, ¿qué salisteis á ver? ¿á un hombre vestido con lujo y afeminacion? Ya sabeis que los que visten así, en palacios de reyes están. En fin, ¿qué salisteis á ver? ¿á algun Profeta? Eso sí, yo os lo aseguro, y aun mucho mas que Profeta. Pues él es de quien está escrito: Mira que yo envio mi Ángel ante tu presencia, el cual irá delante de tí disponiéndote el camino.

### 7. Ofertorio (`offertory`) — Sal 84 (85), 7-8 (cita impresa: `Ps. 84, 7-8`)
- **Lugar en 1962:** p. 4 col. izq., PDF p. 85, unidad 17.
- **Latín verificado (1962, corroborado palabra por palabra en Tours Mame 1922 p. 6):**
  > Deus, tu conversus vivificabis nos, et plebs tua laetabitur in te: ostende nobis, Domine, misericordiam tuam, et salutare tuum da nobis.
- **Divergencia textual histórica (`convérsus` vs. `convertens`):** El Misal de 1962 (siguiendo la edición típica de 1920 y el Salterio Galicano de la Vulgata) imprime el participio **`convérsus`** («volviéndote hacia nosotros»), mientras que los misales anteriores a 1920 (Pustet 1862, Desclée 1889) imprimían el participio activo del Salterio Romano antiguo **`convertens`** («convirtiéndonos»), que san Agustín expone expresamente en *Enarr. in Ps. LXXXIV*, § 8.
- **Texto bíblico de estudio en español (Torres Amat 1883-1884, Sal 84 [85], 7-8):**
  > Oh Dios, volviendo tú el rostro hácia nosotros, nos darás vida; y tu pueblo se regocijará en tí. Muéstranos, Señor, tu misericordia, y danos tu salud.

### 8. Secreta (`secret`) — *Secreta*
- **Lugar en 1962:** p. 4 col. der., PDF p. 85, unidad 18 (seguida de la rúbrica `Præfatio de Ssm̃a Trinitate.`).
- **Latín verificado (1962):**
  > Placare, quaesumus, Domine, humilitatis nostrae precibus et hostiis: et, ubi nulla suppetunt suffragia meritorum, tuis nobis succurre praesidiis. Per Dominum.
- **Exposición en español (sin traducción para oración vocal):** Oración sobre las ofrendas rezada en silencio (*secreto*) salvo el cierre en voz alta (`RGMR 480-481`). Pide al Señor que se muestre propicio y aplacado ante las súplicas y hostias de nuestra humildad, y que, allí donde no contamos con apoyo alguno de méritos propios, venga en nuestro auxilio con su defensa y socorro.

### 9. Comunión (`communion`) — Bar 5, 5; 4, 36 (cita impresa: `Bar. 5, 5; 4, 36`)
- **Lugar en 1962:** p. 4 col. der., PDF p. 85, unidad 19.
- **Latín verificado (1962):**
  > Ierusalem, surge et sta in excelso, et vide iucunditatem, quae veniet tibi a Deo tuo.
- **Adaptación litúrgica frente a la Vulgata:** Combina dos versículos en orden inverso: abre con Bar 5, 5a (simplificando *Exsurge, Jerusalem* en *Ierusalem, surge et sta in excelso*) y enlaza con Bar 4, 36b transformando el participio *a Deo tibi venientem* en la cláusula de futuro *quae veniet tibi a Deo tuo* (añadiendo *tuo*).
- **Texto bíblico de estudio en español (Torres Amat 1883-1884, versículos subyacentes Bar 5, 5a y Bar 4, 36b):**
  - *Bar 5, 5a:* «Levántate, oh Jerusalem, y ponte en la altura,»
  - *Bar 4, 36b:* «y repara la alegría que Dios te envía;»

### 10. Poscomunión (`postcommunion`) — *Postcommunio*
- **Lugar en 1962:** p. 4 col. der., PDF p. 85, unidad 20.
- **Latín verificado (1962):**
  > Repleti cibo spiritualis alimoniae, supplices te, Domine, deprecamur: ut, huius participatione mysterii, doceas nos terrena despicere et amare caelestia. Per Dominum.
- **Exposición en español (sin traducción para oración vocal):** Oración final tras la Comunión y las abluciones. Colmados con el alimento del sustento espiritual, suplicamos humildemente al Señor que, por la participación en este misterio, nos enseñe a despreciar los bienes terrenos y a amar los celestiales.

---

## 4. Elementos variables del Ordinario regidos para el domingo 6 de diciembre de 2026

- **Color litúrgico:** Morado (*violaceus*, `RG 128 a`, Misal de 1962 p. XX; corroborado por `RG 131` y ambos Ordos de 2026).
- **Oraciones al pie del altar y *Gloria Patri* del Introito:** Se dicen íntegros (`RGMR 424-425, 427-429`).
- ***Gloria in excelsis*:** Omitido en todos los domingos y ferias de Adviento (`RGMR 431-432`).
- ***Credo*:** Obligatorio en domingo (indicación impresa `Credo.` en p. 4 col. izq.; `RGMR 475-476`; omitido si la Misa se reanuda en feria, `RGMR 299`).
- **Prefacio:** **Prefacio de la Santísima Trinidad** (*Praefatio de Sanctissima Trinitate*, rúbrica expresa en p. 4 col. der.; `RGMR 494 b`; texto en n. 1082, p. 293, corroborado en Tours Mame 1922 pp. 335-336; en feria reanudada corresponde el Prefacio común, `RGMR 482, 498`). Nota ortográfica: Tours Mame 1922 imprime `justum` y `majestate`, mientras que la edición típica de 1962 emplea la grafía consonántica con `i` (`iustum`, `maiestate`), armonizada en `sections/02-texto-liturgico.tex` con el resto de los propios de 1962. Texto latino verificado (Tours Mame 1922 / 1962 n. 1082):
  > Vere dignum et justum est, aequum et salutare, nos tibi semper et ubique gratias agere: Domine sancte, Pater omnipotens, aeterne Deus: Qui cum unigenito Filio tuo, et Spiritu Sancto, unus es Deus, unus es Dominus: non in unius singularitate personae, sed in unius Trinitate substantiae. Quod enim de tua gloria, revelante te, credimus, hoc de Filio tuo, hoc de Spiritu Sancto, sine differentia discretionis sentimus. Ut in confessione verae sempiternaeque Deitatis, et in personis proprietas, et in essentia unitas, et in majestate adoretur aequalitas. Quam laudant Angeli atque Archangeli, Cherubim quoque ac Seraphim: qui non cessant clamare quotidie, una voce dicentes:
- **Canon:** Canon Romano ordinario (*Communicantes* y *Hanc igitur* comunes, `RGMR 500-501`).
- **Dalmática y tunicela:** Se conservan (las casullas plegadas y la estola ancha fueron abolidas en 1960, `RG 137`).
- **Despedida:** *Ite, missa est* con bendición final (`RGMR 507`, *AAS* 52 pp. 680-681).
- **Último Evangelio:** Ordinario, Jn 1, 1-14 (`RGMR 509-510`).
- **Conmemoraciones:** Ninguna en el calendario universal de 1962 (san Nicolás omitido sin conmemoración, `RG 11 a, 15, 109, 111 a`; `RGMR 434`).
