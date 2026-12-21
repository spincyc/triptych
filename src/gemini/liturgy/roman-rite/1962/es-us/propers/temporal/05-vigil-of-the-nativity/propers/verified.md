# Registro de textos verificados: La Vigilia de la Natividad del Señor (*In vigilia Nativitatis Domini*)

## 1. Procedencia, identidad de la edición y alcance del cotejo

- **Edición litúrgica:** *Missale Romanum ex decreto SS. Concilii Tridentini restitutum, Summorum Pontificum cura recognitum, editio typica* (Ciudad del Vaticano: Typis Polyglottis Vaticanis, 1962; promulgada como típica por el decreto *Novo rubricarum corpore* de la Sagrada Congregación de Ritos, 23 de junio de 1962).
- **Encabezamiento impreso, estación y grado:** *In vigilia Nativitatis Domini*, *Die 24 decembris*, *I classis*, *Statio ad S. Mariam maiorem* (*Rubricae generales* [RG] 30, 30 a, 71; tabla de precedencia RG 91, fila 5; `src/sources/inventories/missal-expected-targets-v1.toml`, destino `roman-1962.temporal.nativity-vigil`; acta visual de estaciones de 1962 `advent-primer-20261119-advent-christmas-stations`).
- **Lugar en el libro rector:** *Proprium de tempore*, *Tempus Adventus*, pp. impresas 15–16, PDF digital del facsímil CMAA pp. 96–97, unidades marginales 98–107 (entre el cierre de *Dominica quarta Adventus* en la p. 15 / unidad 97 y el inicio de *In Nativitate Domini: Ad primam Missam in nocte* en la p. 17).
- **Facsímil de control:** `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf` (`https://media.churchmusicassociation.org/pdf/missale62.pdf`; SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`, 82 815 941 bytes; `storage = "remote"`, `rights_status = "unresolved"` — control de cotejo únicamente; no se conservan bytes del PDF en el repositorio).
- **Ocurrencia fechada verificada:** Jueves **24 de diciembre de 2026** (la Navidad cae en viernes 25 de diciembre de 2026). No ocurre fiesta santoral universal el 24 de diciembre y el Tiempo de Adviento concluye con Nona inclusive (*RG* 71, *AAS* 52 [1960], p. 607). Bajo las rúbricas universales de 1962 en esta Vigilia ferial de I clase: una sola Colecta, una sola Secreta y una sola Poscomunión (*RG* 30, 30 a; *Variationes* II.13, IV.18, *AAS* 52, pp. 708–709), ornamentos morados (*RG* 128 a), dalmática y tunicela para diácono y subdiácono en Misa solemne (*RG* 137, suprimidas las casullas plegadas), prohibición del órgano solo (*Instructio de musica sacra et sacra liturgia*, 3 de septiembre de 1958, n. 81 a, *AAS* 50, p. 654; permitido solo para sostener el canto según n. 83 c, *AAS* 50, p. 654 [y p. 655]), *Gloria Patri* conservado en el Introito (*RGMR* 427–429), sin *Gloria in excelsis* (*RGMR* 431–432), **Aleluya *Crastina die* omitido sin Tracto** (*Non dicitur Alleluia cum sequenti versu, nisi haec vigilia venerit in dominica*, p. 15 / unidad 102), **sin *Credo*** (*RGMR* 475–476), **Prefacio común** (*Praefatio communis*, p. 16 / PDF p. 97; *RGMR* 482, 498; Prefacio de la Santísima Trinidad solo cuando el 24 de diciembre cae en domingo), *Communicantes* y *Hanc igitur* comunes (*RGMR* 500–501), despedida *Ite, missa est* (*RGMR* 507) y Último Evangelio ordinario de san Juan (Jn 1, 1-14; *RGMR* 509–510).
- **Base de cotejo y antecedentes en dominio público (verificada el 2026-12-20):**
  1. **Oraciones (unidades 99, 105 y 107):** La Secreta (105) y la Poscomunión (107) están cotejadas sobre imágenes de 400 dpi de la edición típica de 1962 en `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-vigil-nativity-lord-orations` (verificado el 2026-09-03), mientras que el cotejo sobre el folio de 1962 de la Colecta (99) consta en `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml` y `src/sources/calendars/roman-1962/propers.yaml`; las tres están respaldadas bajo `17 U.S.C. § 103(b)` por el antecedente en dominio público **Pustet Ratisbona 1862** (`vigil-nativity-lord-orations`, líneas 14764–14876) y corroboradas por **Tournai Desclée 1889** (líneas 12596–12708) y **Tours Mame 1922**.
  2. **Aleluya condicional (unidad 102) — cotejado a 200 dpi sobre 1962 y Tours Mame 1922:** `coldrev-1962-vigil-nativity-alleluia-1962` (p. 15 col. der., unidad 102, PDF p. 96), atestiguado palabra por palabra en **Tours Mame 1922** (`coldrev-1962-vigil-nativity-alleluia-la`, p. 18, PDF p. 132 col. izq.), verificado el 2026-11-25.
  3. **Estación romana y rúbricas del Prefacio:** Verificadas en imagen de 1962 en `advent-primer-20261119-advent-christmas-stations` (150/250 dpi, 2026-11-19) y en `roman-1962-ordo-missae-v1.toml` / `missal-expected-targets-v1.toml`. El texto latino del Prefacio común concuerda con **Eugene Cummiskey** (Filadelfia, 1861, p. xxviii, `praefatio-communis`) y **Tournai Desclée 1889**.
  4. **Cuerpos latinos de los seis propios bíblicos (unidades 98, 100, 101, 103, 104 y 106):** Cotejados en los misales públicos anteriores a 1931 (**Pustet Ratisbona 1862**, líneas 14748–14888; **Tournai Desclée 1889**, líneas 12579–12709), la **Vulgata Clementina** y el registro de citas de 1962 (`src/sources/calendars/roman-1962/propers.yaml`). **Límite de verificación local declarado abiertamente:** al encontrarse el facsímil CMAA de 1962 en almacenamiento remoto sin copia local en esta sesión, los seis cuerpos bíblicos latinos quedan pendientes de cotejo visual directo sobre las láminas de 1962 y se apoyan en Pustet 1862, Tournai 1889 (normalizados a la grafía `ae`/`oe` e `i` consonántica de 1962) y la Vulgata Clementina.

---

## 2. Texto bíblico de estudio en español y regla de oración vocal

- **Escritura (Introito, Epístola, Gradual, Evangelio, Ofertorio, Comunión):** *Sagrada Biblia* traducida de la Vulgata por **Félix Torres Amat** (Barcelona: Montaner y Simón, 1883–1884; transcripción Emendatio bajo dedicación CC0 1.0, `src/sources/bibles/torres-amat/`), reproducida literalmente como *texto bíblico de estudio en dominio público* (nunca como traducción litúrgica oficial del Misal de 1962), señalando aparte las adaptaciones litúrgicas del Misal y las aclaraciones editoriales del traductor.
- **Oraciones presidenciales (Colecta, Secreta, Poscomunión), Aleluya condicional y Prefacio común:** Al no existir en el repositorio un misal manual español de 1962 en dominio público, se reproduce íntegro el texto latino verificado acompañado de una exposición descriptiva fiel en español, sin componer ni traducir textos para oración vocal y sin reproducir misales protegidos por derechos de autor.

---

## 3. Propio completo en orden litúrgico

### 1. Introito (`introit`) — Ex 16, 6-7 (adaptado); Sal 23 (24), 1
- **Lugar (1962):** p. 15 / PDF p. 96, unidad 98.
- **Latín:**
  > Hodie scietis, quia veniet Dominus, et salvabit nos: et mane videbitis gloriam eius. *Ps.* Domini est terra, et plenitudo eius: orbis terrarum, et universi, qui habitant in eo. *V.* Gloria Patri, et Filio, et Spiritui Sancto. Sicut erat in principio, et nunc, et semper, et in saecula saeculorum. Amen. — *Repetición de la antífona.*
- **Adaptaciones litúrgicas respecto de la Vulgata Clementina:** Sustituye *Vespere* por *Hodie*, reemplaza *quod Dominus eduxerit vos de terra Aegypti* por *quia veniet Dominus, et salvabit nos*, cambia *gloriam Domini* en *gloriam eius* y suprime la reprensión por las murmuraciones. El verso de Sal 23 (24), 1 omite el título *Prima sabbati. Psalmus David.* Conserva *Gloria Patri* (*RGMR* 427–429); sigue la rúbrica *Non dicitur Gloria in excelsis.*
- **Félix Torres Amat (1883–1884):**
  - Ex 16, 6-7: «Entonces Moysés y Aaron dijeron á todos los hijos de Israél: Esta tarde conocereis que el Señor es quien os ha sacado de la tierra de Egypto; Y mañana vereis brillar el poder del Señor, pues ha oido que os quejais de él. Por lo que hace á nosotros, ¿qué somos para que andeis murmurando contra nosotros?»
  - Sal 23 (24), 1: «Para el primer dia de la semana: Salmo de David. Del Señor es la tierra, y cuanto ella contiene: el mundo, y todos sus habitadores:»

### 2. Colecta (`collect`) — Oración romana compuesta
- **Lugar (1962):** p. 15 / PDF p. 96, unidad 99 (cotejada en imagen de 1962).
- **Latín:**
  > Deus, qui nos redemptionis nostrae annua exspectatione laetificas: praesta; ut Unigenitum tuum, quem Redemptorem laeti suscipimus, venientem quoque iudicem securi videamus, Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.
- **Linaje sacramentario:** Antiguo Gelasiano II.lxxxv (Wilson 1894, p. 220, *unigenitum Filium tuum... suscipimus*); Gregoriano *Hadrianum* (Wilson 1915, pp. 8–9, fol. 12v, *suscepimus*). Colecta única el jueves 24 de diciembre de 2026 (*RG* 30, 30 a).

### 3. Epístola (`epistle`) — Rm 1, 1-6
- **Lugar (1962):** p. 15 / PDF p. 96, unidad 100.
- **Latín:**
  > Paulus, servus Iesu Christi, vocatus Apostolus, segregatus in Evangelium Dei, quod ante promiserat per Prophetas suos in Scripturis sanctis de Filio suo, qui factus est ei ex semine David secundum carnem, qui praedestinatus est Filius Dei in virtute secundum spiritum sanctificationis ex resurrectione mortuorum Iesu Christi Domini nostri: per quem accepimus gratiam, et Apostolatum ad obediendum fidei in omnibus gentibus pro nomine eius, in quibus estis et vos vocati Iesu Christi Domini nostri.
- **Adaptaciones litúrgicas:** Omite el vocativo habitual *Fratres:* por conservar el encabezamiento epistolar de Pablo, y añade *Domini nostri.* al final del v. 6 para cerrar litúrgicamente la perícopa.
- **Félix Torres Amat (1883–1884, Rm 1, 1-6):** «Pablo, siervo de Jesu-Christo, Apóstol por vocacion divina, escogido para predicar el Evangelio de Dios, Evangelio que el mismo Dios habia prometido anteriormente por sus profetas en las santas Escrituras, Acerca de su Hijo Jesu-Christo nuestro Señor, que le nació segun la carne del linaje de David, Y que fué predestinado para ser Hijo de Dios con soberano poder, segun el espíritu de santificacion por su resurreccion de entre los muertos: Por el cual nosotros hemos recibido la gracia y el apostolado para someter á la fe por la virtud de su nombre á todas las naciones, Entre las cuales sois tambien contados vosotros, llamados á ella por Jesu-Christo:»

### 4. Gradual (`gradual`) — Ex 16, 6-7 (adaptado); Sal 79 (80), 2-3
- **Lugar (1962):** p. 15 / PDF p. 96, unidad 101.
- **Latín:**
  > Hodie scietis, quia veniet Dominus, et salvabit nos: et mane videbitis gloriam eius. *V.* Qui regis Israel, intende: qui deducis, velut ovem, Ioseph: qui sedes super Cherubim, appare coram Ephraim, Beniamin, et Manasse.
- **Adaptaciones litúrgicas:** Repite el responsorio adaptado de Ex 16, 6-7. El verso conserva la lectura del Salterio romano *appare* (frente a *manifestare* de la Vulgata Clementina) y se detiene tras *et Manasse*, omitiendo la cláusula final del v. 3 (*Excita potentiam tuam, et veni, ut salvos facias nos*).
- **Félix Torres Amat (1883–1884, Sal 79 [80], 2-3):** «Escucha, oh tú pastor de Israél, tú que apacientas el pueblo de Joseph, como á ovejas.—Tú que estás sentado sobre los querubines, manifiéstate Delante de Ephraim, de Benjamin y de Manassés.—Ostenta tu poder, y ven á salvarnos.»

### 5. Aleluya (`alleluia`) — Canto condicional de domingo (omitido el jueves 24 de diciembre de 2026)
- **Lugar (1962):** p. 15 col. der. / PDF p. 96, unidad 102 (cotejado a 200 dpi sobre 1962 y Tours Mame 1922, p. 18). Rúbrica: *Non dicitur Alleluia cum sequenti versu, nisi haec vigilia venerit in dominica.* **Omitido sin Tracto el jueves 24 de diciembre de 2026.**
- **Latín:**
  > Alleluia, alleluia. *V.* Crastina die delebitur iniquitas terrae: et regnabit super nos Salvator mundi. Alleluia.

### 6. Evangelio (`gospel`) — Mt 1, 18-21
- **Lugar (1962):** p. 16 / PDF p. 97, unidad 103. Seguido de la rúbrica *Non dicitur Credo, nisi venerit in Dominica.*
- **Latín:**
  > Cum esset desponsata mater Iesu Maria Ioseph, antequam convenirent, inventa est in utero habens de Spiritu Sancto. Ioseph autem vir eius, cum esset iustus, et nollet eam traducere, voluit occulte dimittere eam. Haec autem eo cogitante, ecce Angelus Domini apparuit in somnis ei, dicens: Ioseph, fili David, noli timere accipere Mariam coniugem tuam: quod enim in ea natum est, de Spiritu Sancto est. Pariet autem filium: et vocabis nomen eius Iesum: ipse enim salvum faciet populum suum a peccatis eorum.
- **Adaptaciones litúrgicas:** Suprime *Christi autem generatio sic erat:* (y no antepone *In illo tempore:*), reemplaza *mater eius* por *mater Iesu* para nombrar explícitamente a Cristo y cierra en el v. 21 antes de la cita de Is 7, 14 (vv. 22–23) y la obediencia de José al despertar (vv. 24–25).
- **Félix Torres Amat (1883–1884, Mt 1, 18-21):** «Pero el nacimiento de Christo fué de esta manera: Estando desposada su madre María con Joseph, sin que antes hubiesen estado juntos, se halló que habia concebido en su seno por obra del Espíritu Santo. Mas Joseph su esposo, siendo, como era, justo, y no queriendo infamarla, deliberó dejarla secretamente. Estando él en este pensamiento, hé aquí que un Ángel del Señor le apareció en sueños, diciendo: Joseph hijo de David, no tengas recelo en recibir á María tu esposa en tu casa: porque lo que se ha engendrado en su vientre, es obra del Espíritu Santo. Así que parirá un hijo á quien pondrás por nombre JESUS: pues él es el que ha de salvar á su pueblo ó librarle de sus pecados.»

### 7. Ofertorio (`offertory`) — Sal 23 (24), 7
- **Lugar (1962):** p. 16 / PDF p. 97, unidad 104.
- **Latín:**
  > Tollite portas, principes, vestras, et elevamini, portae aeternales: et introibit Rex gloriae.
- **Adaptaciones litúrgicas:** Conserva *Tollite* del Salterio romano antiguo frente al compuesto *Attollite* de la Vulgata galicana/Clementina.
- **Félix Torres Amat (1883–1884, Sal 23 [24], 7):** «Levantad, oh príncipes, vuestras puertas, y elevaos vosotras, oh puertas de la eternidad; y entrará el Rey de la gloria.»

### 8. Secreta (`secret`) — Oración romana compuesta
- **Lugar (1962):** p. 16 / PDF p. 97, unidad 105 (cotejada a 400 dpi sobre 1962). Seguida de la rúbrica *Praefatio communis; sed si venerit in Dominica, dicitur de SS. Trinitate.*
- **Latín:**
  > Da nobis, quaesumus, omnipotens Deus: ut, sicut adoranda Filii tui natalicia praevenimus, sic eius munera capiamus sempiterna gaudentes: Qui tecum vivit et regnat in unitate.
- **Linaje sacramentario:** Veronense XL, Misa V (Feltoe 1896, p. 162, sin *quaesumus*, grafía *natalicia*); Antiguo Gelasiano I.i (*Ad Nonam*, Wilson 1894, p. 1, sin *quaesumus*, grafía *natalitia*); Gregoriano *Hadrianum* (Wilson 1915, p. 9, con *quaesumus* y *natalicia*).

### 9. Comunión (`communion`) — Is 40, 5 (forma de los Setenta / Vetus Latina)
- **Lugar (1962):** p. 16 / PDF p. 97, unidad 106.
- **Latín:**
  > Revelabitur gloria Domini: et videbit omnis caro salutare Dei nostri.
- **Adaptaciones litúrgicas:** Omite *Et* inicial y adopta la segunda cláusula de los Setenta y la *Vetus Latina* (*et videbit omnis caro salutare Dei nostri*, afín a Lc 3, 6 e Is 52, 10) en lugar de la cláusula hebrea y de la Vulgata (*et videbit omnis caro pariter quod os Domini locutum est*).
- **Félix Torres Amat (1883–1884, Is 40, 5):** «Entonces se manifestará la gloria del Señor, y verán á una todos los hombres que la boca del Señor Dios es la que ha hablado por los profetas.»

### 10. Poscomunión (`postcommunion`) — Oración romana compuesta
- **Lugar (1962):** p. 16 / PDF p. 97, unidad 107 (cotejada a 400 dpi sobre 1962).
- **Latín:**
  > Da nobis, quaesumus, Domine: unigeniti Filii tui recensita nativitate respirare; cuius caelesti mysterio pascimur et potamur. Per eundem Dominum nostrum Iesum Christum.
- **Linaje sacramentario:** Veronense XL, Misa VIII (Feltoe 1896, p. 164) y Antiguo Gelasiano I.iv (Wilson 1894, p. 5) con el verbo antiguo *vegetari* (*ipsius recensita nativitate vegetari*); Gregoriano *Hadrianum* (Wilson 1915, p. 9, *Ad complendum*) ya con el verbo *respirare* (*Da nobis, Domine, quaesumus, unigeniti Filii tui recensita nativitate respirare*).

### 11. Prefacio común (*Praefatio communis*, jueves 24 de diciembre de 2026)
- **Lugar (1962):** Prescrito para la Vigilia ferial por la rúbrica de la p. 16 / PDF p. 97 (*RGMR* 482, 498). Corroborado en latín en Cummiskey 1861 (p. xxviii) y Tournai 1889.
- **Latín:**
  > Vere dignum et iustum est, aequum et salutare, nos tibi semper et ubique gratias agere: Domine sancte, Pater omnipotens, aeterne Deus: per Christum Dominum nostrum. Per quem maiestatem tuam laudant Angeli, adorant Dominationes, tremunt Potestates. Caeli, caelorumque Virtutes, ac beata Seraphim, socia exsultatione concelebrant. Cum quibus et nostras voces, ut admitti iubeas deprecamur, supplici confessione dicentes:
