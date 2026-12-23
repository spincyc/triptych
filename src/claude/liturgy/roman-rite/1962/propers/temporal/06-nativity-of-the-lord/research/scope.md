# Research scope: the Nativity of the Lord (1962)

Research record for `liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord`,
written on 16 December 2026 in the research stage (iteration 0) of proper-study run
`75d50e27fccfbbb3` by a Claude Code harness subagent (model `claude-opus-5-5`, provider
`claude`). The readings are in research/interpretations.md, the verified text in
propers/verified.md, the machine pulls in propers/retrieved.txt, the library bindings in
research/source-bindings.toml and the chronology in research/chronology.toml. Binding numbers
below count the `[[bindings]]` tables of research/source-bindings.toml from 1.

The day has three Masses, and the leaf has thirty-five elements: twelve in the night Mass
(elements 1-12, with the Preface and the *Communicantes*, which serve all three Masses), thirteen
at dawn (13-25, with the three prayers of St Anastasia) and ten in the day (26-35). Element keys
carry the form: `night-`, `dawn-`, `day-`. Every row below names its element by that key.

## 1. Publication mode and identity

Ordinary schema-2 appointed-text mode, not reference-only. All thirty-five elements are complete
in Latin and have historical English (propers/verified.md). The formulary is *In Nativitate
Domini*, I classis cum octava II classis, Missale Romanum 1962, printed pp. 17-22, marginal nos.
108-140, with the Preface of the Nativity (p. 284, no. 1073) and the *Communicantes* of the
Nativity (p. 304, no. 1093). The three stations are printed: *ad S. Mariam maiorem ad Præsepe*
(night), *ad S. Anastasiam* (dawn) and *ad S. Mariam maiorem* (day). The date is Friday 25
December 2026.

research/context.md was read whole and checked against the page images. Its identity,
occurrence, inventory, conclusions, order of the St Anastasia prayers, Preface and
*Communicantes* rubrics, and English routes were found right, with three corrections, now made in
context.md and marked there as research's:

- The night Collect (no. 109) stands wholly on p. 17, at the foot of the left column and the head
  of the right; context.md gave pp. 17-18.
- The Mame 1922 Christmas Masses stand at printed pp. 19-25 (artifact PDF pp. 133-139), not
  "about printed pp. 19-24 (PDF 133-138)".
- Lasance prints its own English of the dawn Secret, on printed pp. 142-143. context.md said that
  the only English row was project-created, and asked research to find Lasance's or give the
  Latin. Research found it (propers/verified.md, *English*); the ledger defect is in section 11.

Context.md's occurrence (the precedence row 1 of `src/sources/calendars/roman-1962/rubrics.yaml`,
`row-1-nativity`; the three Masses under RGMR 518 b; the dawn commemoration of St Anastasia after
each principal prayer) was not re-derived from the rubric pages in this stage; the precedence row
was inspected in the YAML and the printed rubrics on p. 17 (*quivis sacerdos tres Missas
celebrare potest*) and after the night Secret were read on the page image.

## 2. Text control, rights and English

- **1962 page images.** Every word, accent, citation, cue and rubric in propers/verified.md was
  read on 200-dpi renders and 400-dpi crops of PDF pp. 98-103, 365 and 385 (binding 1). The five
  locator passages of the 1962 edition for these Masses (bindings 2-6) carry no text and agree
  with the pages.
- **Publication basis.** Mame 1922 (binding 9) prints all thirty-five elements in the 1962 words;
  Pustet 1862 (binding 7) prints the thirty-three proper
  elements in the same words and only the incipit of the Preface. The publication basis is 17
  U.S.C. 103(b) as held in `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`.
  No element needs a further witness and none is deferred for rights.
- **English.** Lasance 1945 (binding 12) prints English of all thirty-three proper elements, the
  Preface and the *Communicantes*, under the rights holding in
  `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`. The day Gospel is printed by
  reference to the Last Gospel (p. 795). The Douay-Rheims (Challoner) verse texts (bindings 21-27)
  carry the appointed verses where the chant follows the Vulgate.
- **Rights of the sources read for reception.** Every reception source is bound by its registered
  ID (bindings 29-63): NPNF texts from CCEL, Migne Latin (PL 24-25 Jerome, PL 35 and 37 Augustine,
  PL 76 Gregory, PL 94 Bede, PL 170 Rupert, PL 172 Honorius, PL 213 Sicard), Hilary in CSEL 22 and
  Ambrose in CSEL 32 as registered, the 1612 Durandus, the Dominican English Aquinas, the 1868
  Guéranger, the 1924 Schuster, the 1908 *Catholic Encyclopedia* and the 1888 Breviary. Jerome on
  Titus is read in the registered Sabbatismus Latin text. Their records' rights statements were not
  re-examined in this stage; the study quotes them briefly. Nothing held only as restricted was
  opened.

## 3. Search method

`tools/commentary-work-index discover --numbering vulgate --max-results 1000 --plain`, uncapped,
from 17:35 to 17:40 UTC on 16 December 2026, for every appointed passage as the chronology wiring
encodes it, one locus at a time: Ps 2:7, Ps 2:1, Tit 2:11-15, Ps 109:3, Ps 109:1, Lk 2:1-14, Ps
95:11, Ps 95:13, Isa 9:2, Isa 9:6, Ps 92:1, Tit 3:4-7, Ps 117:26-27, Ps 117:23, Lk 2:15-20, Ps
92:1-2, Zach 9:9, Ps 97:1, Heb 1:1-12, Ps 97:2-4, Jn 1:1-14, Ps 88:12, Ps 88:15; and, because the
wiring omits it, Lk 1:33 (the dawn Introit's last clause) and Isa 9:7 (its neighbour). Every
listed work was eligible; none was excluded; two to four per passage await author review.
`tools/commentary-work-index formulary --calendar roman-1962 --mass nativitate-domini-octave`:
"40 loci compared on their elements; 0 listed, 0 structural". The liturgical commentators were
therefore found by direct reading of their Christmas chapters (section 6).

The biblical contexts were read in the Clementine and the Douay: Ps 2 whole, Ps 88:1-19, Ps 92
whole, Ps 95 whole, Ps 97 whole, Ps 109 whole, Ps 117 whole, Isa 9:1-7, Zach 9:9-10, Lk 1:26-38,
Lk 2:1-20, Jn 1:1-18, Tit 2:1-15, Tit 3:1-11 and Heb 1:1-14 (bindings 14-27). Mt 21:5 and Jn
12:15, which quote Zach 9:9, and Acts 13:33 and Heb 1:5 and 5:5, which quote Ps 2:7, were read in
the Clementine only for the joins that the Fathers below make.

### 3.1 Holdings and what was done with them

| Passage | Read | Not read, with the reason |
| --- | --- | --- |
| Ps 2:7, 2:1 (night Introit and Alleluia) | Augustine, *En. in Ps.* 2.1-6 (NPNF 1/8); Hilary, *Tract. in Ps.* 2.23-30 (CSEL 22) | Cassiodorus, Bellarmine, the *Expositiones* under Athanasius's name: held, not read within the bound. Aquinas, *Super Ps.*: held only restricted. Peter Lombard, Hugh of Saint-Cher: held only restricted. Theodoret: held; censured (section 5); not read. Jerome's *Commentarioli* and *Tractatus*, Lyra, Albert, Denis: not registered. |
| Ps 109:3, 109:1 (night Gradual and Communion) | Augustine, *En. in Ps.* 109.16-17 (PL 37, wikisource part 11) | Cassiodorus, Bellarmine, Prosper: held, not read. The rest as for Ps 2. |
| Ps 95:11, 13 (night Offertory) | Augustine, *En. in Ps.* 95.14 (PL 37, part 10) | As for Ps 2. |
| Ps 92:1-2 (dawn Introit verse, Alleluia, Offertory) | Augustine, *En. in Ps.* 92.2-3 (PL 37, part 10) | Hilary on Ps 92: held, not read. As for Ps 2. |
| Ps 117:23, 26-27 (dawn Gradual) | Augustine, *En. in Ps.* 117.17-21 (NPNF 1/8, "Psalm CXVIII") | Chrysostom's *Expositiones in Psalmos*, Prosper: held, not read. As for Ps 2. |
| Ps 97:1-4 (day Introit verse, Gradual, Communion) | Augustine, *En. in Ps.* 97.1-4 (PL 37, part 10) | As for Ps 2. |
| Ps 88:12, 15 (day Offertory) | Augustine, *En. in Ps.* 88 s. 1.12-15 (PL 37, part 9) | As for Ps 2. |
| Isa 9:2, 9:6 (dawn and day Introits) | Jerome, *In Is.* III on 9:1-2 and on 9:6-7 (PL 24, verified passages) | Cyril of Alexandria and Eusebius on Isaiah: held, not read within the bound. Aquinas, *Super Is.*: held only restricted. Theodoret, Basil, Lyra, Albert, Denis: not held. |
| Lk 1:33 (dawn Introit's last clause) | — | Bernard, *Super Missus est*, Ambrose and Bede on Lk 1, the *Catena aurea*, Cyril on Luke: held, not read. The clause is borrowed words; no claim rests on an exposition of it. Lead (section 10). |
| Zach 9:9 (dawn Communion) | Jerome, *In Zach.* II on 9:9-10 (PL 25) | Cyril on the Minor Prophets: held, not read. Theodoret: held; censured. Didymus: censured and not held. |
| Tit 2:11-15 (night Epistle) | Jerome, *In Tit.* on 2:11-15; Chrysostom, *Hom. 5 in Tit.* (NPNF 1/13) | Aquinas, *Super Tit.*: held, not read. Theophylact: held, not read. Theodoret: censured. Peter Lombard, Rabanus, Lyra, Denis: not held. |
| Tit 3:4-7 (dawn Epistle) | Jerome, *In Tit.* on 3:4-7; Chrysostom, *Hom. 5 in Tit.* | As for Tit 2. |
| Heb 1:1-12 (day Epistle) | Chrysostom, *Hom. 1-2 in Heb.* (NPNF 1/14) | Aquinas, *Super Heb.*: held (mostly restricted), not read. Theophylact: held, not read. Theodoret: censured. |
| Lk 2:1-14 (night Gospel) | Gregory, *Hom. in Ev.* 8.1-2 (PL 76 checked passages; the wikisource whole text for 8.2) | Ambrose, *Exp. in Lc.* II.36-49 (on 2:1-14): held, not read in this stage; Ambrose was read on 2:15-20. Bede, *In Lc.*; Cyril on Luke; the *Catena aurea*; Augustine, *De consensu* and *Quaestiones evangeliorum*: held, not read. Origen, *Hom. in Lc.*: censured; not read. |
| Lk 2:15-20 (dawn Gospel) | Ambrose, *Exp. in Lc.* II.50ff. (the registered passage 2.50) (CSEL 32); Bede, *Hom.* I.6, *In aurora Nativitatis Domini* (PL 94) | As for Lk 2:1-14. |
| Jn 1:1-14 (day Gospel) | Augustine, *Tract. in Io.* 2.15-16 (PL 35) | Augustine, *Tract.* 1 and 2.1-14; Chrysostom, *Hom. in Io.*; Cyril on John; Aquinas, *Lectura* and *Catena*: held, not read within the bound. Origen on John: censured; not read. |
| The day as a whole | Leo, *Sermones* 21.1-3, 22.2, 26.2 (NPNF 2/12, checked passages); Gregory Nazianzen, *Or.* 38.13 (NPNF 2/7); Aquinas, *ST* III q. 83 a. 2 ad 2 | Leo's other Christmas sermons (23-25, 27-30): not read. |

## 4. Passage-by-passage reception matrix

Roles: **D** direct exegesis of the appointed words; **J** an author who himself joins two of these
Masses' texts or sets them in the liturgy; **L** a commentator on these Masses (section 6); **C**
context. English of NPNF, the Dominican Aquinas, Guéranger and Schuster is the translator's; other
English is this stage's paraphrase of the Latin.

| Element and passage | Witness, locus | Role | What the witness says (checked) |
| --- | --- | --- | --- |
| `night-introit`, `night-alleluia`: Ps 2:7 | Augustine, *En. in Ps.* 2.6 | D | "To-day" may be heard of the day on which Christ was born according to the flesh; but because in eternity nothing is past or future, and "to-day" intimates presentness, "a divine interpretation is given to that expression … whereby the uncorrupt and Catholic faith proclaims the eternal generation". |
| same | Hilary, *Tract. in Ps.* 2.23-30 | D | *Hodie* is a difficulty, for the Only-begotten is before time (2.23). He reviews the voice at the baptism (2.29) and concludes: *id, quod nunc in psalmo est: filius meus es tu, ego hodie genui te, non ad uirginis partum neque ad lauacri generationem, sed ad primogenitum ex mortuis pertinere apostolica auctoritas est* (2.30, citing Acts 13:33). |
| same, as quoted in Heb 1:5 | Chrysostom, *Hom. 2 in Heb.* | D | "the [word] 'To-day' seems to me to be spoken here with reference to the flesh." |
| same | Aquinas, *ST* III q. 83 a. 2 ad 2 | J | The first Mass, at night, is of "His eternal birth, which is hidden in our regard", and its Introit is *Dominus dixit ad me*. |
| same | Durandus VI.13; Sicard V; Rupert III.20 | L | All three cite Augustine: *hodie, id est aeternaliter*. Durandus and Sicard report that *quidam* take the whole office of the temporal birth: *hodie, hac die; ante luciferum, stellam matutinam*. |
| same | Schuster, *Sacramentary* I, p. 365 | L | The Introit "may be applied to the several generations of the Word": the eternal, the virginal and the resurrection. |
| `night-introit` verse: Ps 2:1 | Augustine, *En. in Ps.* 2.1 | D | The raging nations and the peoples' vain plans are the Lord's persecutors (Acts 4:25-27). |
| same | Durandus VI.13 | L | The verse *Quare fremuerunt* is *de temporali* generation. |
| `night-collect` | Honorius, *Gemma* III.104 | L | *Oratio in persona pastorum dicitur, qui petunt illa luce in coelis perfrui, quae claruit in terris.* |
| same | Schuster, pp. 365-366 | L | The Lord has dispelled the night by the rays of his light; "faith here below, light in heaven above; here grace, there glory". |
| `night-epistle`: Tit 2:11-15 | Jerome, *In Tit.* on 2:11 | D | The grace is reconciliation *per gratiam Salvatoris*, or *Dei Patris vivens et subsistens gratia ipse sit Christus*, or the grace that is Christ's; *magnus Deus* is said of Jesus Christ. |
| same | Chrysostom, *Hom. 5 in Tit.* | D | "He speaks here of two appearings; for there are two; the first of grace, the second of retribution and justice." |
| same | Durandus VI.13 | L | *In aliis vero Ecclesiis dicitur Epistola: Apparuit gratia Dei*; others read Rom 1:1-6 (*ex semine David secundum carnem*). |
| `night-gradual`: Ps 109:3, 1 | Augustine, *En. in Ps.* 109.16-17 | D | Two readings. Of the Father: *ex utero* is *ex secreto … de substantia mea*, and *ante luciferum* is *ante tempora … ab aeternitate*. Or of the virgin: *ex utero virginali*, and *ante luciferum, noctu, sicut Evangelia contestantur*; he is priest *propter carnem assumptam* (17). |
| same | Honorius III.104 | L | *ante luciferum* both ways: before Lucifer, the first archangel, the Father begot him; before the morning star, at midnight, the mother bore him. (The OCR introduces Ps 109:3 with *In Oratione*; Honorius is speaking of the chant that quotes the verse.) |
| same | Durandus VI.13; Rupert III.20 | L | The Gradual is *de aeterno*; *ex utero, id est ex intima bonitate mea; ante luciferum, id est ante omnem creaturam* (Durandus). |
| `night-communion`: Ps 109:3b | Augustine, *En. in Ps.* 109.16-17 | D | As for the Gradual. |
| same | Rupert III.20 | L | The divine saying is repeated *in introitu, in graduali, in alleluia, et in communione*. |
| `night-gospel`: Lk 2:1-14 | Gregory, *Hom. in Ev.* 8.1 | D, J | *missarum solemnia ter hodie celebraturi sumus*; the world is enrolled because he came in the flesh *qui electos suos ascriberet in aeternitate*. Bethlehem, *domus panis*: he is the living bread. Born on the way, as in another's: *in natura etenim sua ante tempora natus est, in nostra venit ex tempore*. Laid in the manger to feed the faithful with the wheat of his flesh. |
| same | Gregory, *Hom. in Ev.* 8.1 (close) and 8.2 | D | The close of 8.1: the shepherds' night-watch is the pastors' watch over the flock (Lk 2:8-9). 8.2: the angels, once at odds with men, now sing peace (Lk 2:13-14). (Corrected in source registration: research placed the shepherds in 8.2.) |
| same | Rupert III.20; Sicard V; Durandus VI.13 | L | How do chants of the eternal birth fit a Gospel of the human birth? Because *primogenitum* means born before every creature (Rupert, after Bede), and because the eternal generation cannot be narrated in a lesson (*generationem eius quis enarrabit?*); Durandus adds that since the union neither nature is without the other. |
| same | Aquinas, *ST* III q. 83 a. 2 ad 2 | J | "He was literally born during the night, as a sign that He came to the darknesses of our infirmity; hence also in the midnight mass we say the gospel of Christ's nativity in the flesh." |
| `night-offertory`: Ps 95:11 + 13 | Augustine, *En. in Ps.* 95.14 | D | *quoniam venit*: *Primo venit, et postea venturus est*. He came first in his Church, in the clouds that are the preaching apostles, and will come again to judge the living and the dead: *Non resistamus primo adventui, ut non expavescamus secundum*. |
| same | Rupert III.20 | L | The Offertory *laetantibus angelis et gloria in excelsis canentibus succinit*. |
| `night-secret` | — | — | No Father or commentator read expounds it; Schuster's paraphrase was read. Its words *sacrosancta commercia* and *in illius inveniamur forma, in quo tecum est nostra substantia* are read in reading 3 beside Augustine and Nazianzen, marked editorial. |
| `night-postcommunion` | Schuster, pp. 367-368 | L | Paraphrase only: that attendance at the mysteries may obtain grace to show them forth in our lives. |
| `preface` (all three Masses) | Schuster; Guéranger | L | Neither expounds the Preface in the pages read. Its words *ut, dum visibiliter Deum cognoscimus, per hunc in invisibilium amorem rapiamur* are read beside Leo 22.2 and Augustine, *Tract.* 2.16 in reading 2, marked editorial. |
| `communicantes` (all three Masses) | 1962 rubric after no. 115 | C | *noctem* in the night Mass only, *diem* thereafter; *qua (quo) beatae Mariae intemerata virginitas huic mundo edidit Salvatorem*. |
| `dawn-introit`: Isa 9:2 adapted | Jerome, *In Is.* III on 9:1-2 | D | Matthew cites the verse after the Hebrew; the light is not small, *ut aliorum prophetarum, sed magnam, ut ejus qui in Evangelio loquitur: Ego sum lux mundi*. |
| `dawn-introit`, `day-introit`: Isa 9:6 | Jerome, *In Is.* III on 9:6-7 | D | The six names one by one; the Seventy, awed by the names (*nominum majestate perterritos*), did not dare to call a child God and put for the six *magni consilii angelum*; the government on his shoulder is the cross he bore, or his arm's strength; *pacis non erit finis*. |
| `dawn-introit`: Lk 1:33 clause | — | — | Not read (section 3.1). |
| `dawn-introit` verse, `dawn-alleluia`, `dawn-offertory`: Ps 92:1-2 | Augustine, *En. in Ps.* 92.2-3 | D | *Dominus noster cum venisset in carne*, he pleased some and displeased others: to those he pleased *decorem induit*, against those he displeased *fortitudinem induit*. *Praecinctus est*: all strength is in humility, as when, girded with a towel, he washed the disciples' feet (92.2-3). The world is made firm because he put on both. |
| same | Rupert III.21; Sicard V; Durandus VI.13 | L | *decorem* is his humanity, the crown with which his mother crowned him (Cant 3:11); the Offertory *Deus firmavit orbem* praises who and how great he is; *parata sedes* (Rupert) is the Church in which he was born. |
| `dawn-collect` | Honorius III.105 | L | *In oratione Ecclesia precatur, ut quae nova luce perfunditur, sicut fide ita opere splendere mereatur.* |
| `dawn-collect-st-anastasia`, `dawn-secret-st-anastasia`, `dawn-postcommunion-st-anastasia` | Rupert III.21; Sicard V; Schuster pp. 369-370 | L | The station at St Anastasia, whose passion fell on the birthday of the Lord (Rupert, Sicard). For Schuster (pp. 368-370), her *natalis* on this day, her cultus celebrated in Rome especially in the Byzantine period, and her basilica at the foot of the Palatine; the station was once wholly in her honour and dwindled to a commemoration; the hour of dawn "had originally no mystical meaning". |
| `dawn-epistle`: Tit 3:4-7 | Jerome, *In Tit.* on 3:4-7 | D | *inveniemus in praesenti capitulo manifestissimam Trinitatem*; *Salus credentium, mysterium Trinitatis est*. |
| same | Chrysostom, *Hom. 5 in Tit.* | D | Regeneration: "God has not repaired us, but has made us anew." |
| `dawn-gradual`: Ps 117:26, 27, 23 | Augustine, *En. in Ps.* 117.17-21 | D | *Benedictus qui venit*: "Cursed, therefore, is he that cometh in his own name" (117.20). *Deus Dominus, et illuxit nobis*: "That Lord, who came in the Lord's Name … that 'Mediator between God and man, Jesus Christ,' is God, He is equal with the Father, He hath showed us light, that we might understand what we believed" (117.21). *A Domino factum est istud*: the rejected stone made head of the corner, marvellous "in the eyes of the inner man" (117.17). |
| same | Honorius III.105 | L | *Graduale in persona pastorum cantatur, a quibus Christus inventus sic adoratur.* |
| `dawn-gospel`: Lk 2:15-20 | Ambrose, *Exp. in Lc.* II.50ff. (the registered passage 2.50) | D | *uidete ecclesiae surgentis exordium: Christus nascitur et pastores uigilare coeperunt*; *pastores sunt sacerdotes*; *festinant inquit uerbum uidere. etenim cum caro domini uidetur, uerbum uidetur, quod est filius*; Mary *conferebat in corde suo*. |
| same | Bede, *Hom.* I.6 | D, J | The angels appear with light, a privilege *hodierno tempori servatum*; the Word born of the Father could not be seen in that birth, *sed ut videri posset, Verbum caro factum est*. Bede's title places the homily at the dawn Mass. |
| same | Rupert III.21; Sicard V; Durandus VI.13 | L | The second office *totum dictis pastorum consonat dicentium: Transeamus usque Bethleem*; the shepherds are pastors of souls. |
| `dawn-secret` | — | — | Not expounded by any witness read; read in reading 3, marked editorial. |
| `dawn-communion`: Zach 9:9 adapted | Jerome, *In Zach.* II on 9:9-10 | D | *Hanc prophetiam evangelistae scribunt esse completam, quando Dominus ingressus est Jerusalem*; the king *qui omnium prophetarum vaticiniis repromissus est*; *Salvator, id est, Jesus*, as the angel said to the Virgin; *pauper*, or with the Seventy *mansuetus*, *qui cum dives esset, pro nobis pauper factus est*; and, of 9:10, there shall be no wars *Christi adventu et nativitate*. |
| same | Rupert III.21; Sicard V; Durandus VI.13 | L | The first wall is from the Hebrews, whose first-fruits the shepherds were; so the Communion speaks to the daughter of Sion, the Church from the Hebrews. |
| same | Schuster, p. 372 | L | St Matthew refers the prophecy to the entry on Palm Sunday, "but the Church finds striking analogies of humility, meekness and benignity" between that entry and "his first coming into the world". |
| `dawn-postcommunion` | — | — | Not expounded. Read in reading 3, marked editorial. |
| `day-introit`: Isa 9:6 (LXX title) | Jerome on 9:6 (above) | D | *magni consilii angelum*. |
| same | Honorius III.106 | L | The third Mass, at the third hour, the time of grace, *quando magni consilii angelus venit et diem aeternitatis attulit*. |
| same | Guéranger, vol. II p. 226 | L | "the Angel of the great Counsel; that is, he is the One Sent from heaven to fulfil the sublime Counsel … of the Most Holy Trinity". |
| `day-introit` verse, `day-gradual`, `day-communion`: Ps 97:1-4 | Augustine, *En. in Ps.* 97.1-4 | D | *Cantate Domino canticum novum*: *Novus homo novit, vetus non novit*; the whole world sings it, in peace (97.1). *Notum fecit Dominus salutare suum*: the salutare is our Lord Jesus Christ, whom Simeon held (Lk 2:30), made known not to a part but to all (97.2). *Viderunt omnes fines terrae*: therefore *Jubilate* (97.4). |
| same | Honorius III.106 | L | *Graduale ex persona prophetarum cantatur*: God made his salvation, that is his Son, known to the Jews and revealed his justice, the same Son, to the nations. |
| `day-collect` | — | — | Not expounded by any witness read. Read in reading 3. |
| `day-epistle`: Heb 1:1-12 | Chrysostom, *Hom. 1 in Heb.* | D | To the fathers God spoke by prophets, "fellow-servants", to us by the Only-begotten; "the brightness of His glory" leads to "unapproachable light", then down again to the Incarnation. |
| same, Heb 1:5 | Chrysostom, *Hom. 2 in Heb.* | D | "To-day … with reference to the flesh" (above). |
| same | Durandus VI.13 | L | The Epistle and Gospel *leguntur de aeterna generatione*: *Filius meus es tu* (Heb 1:5). |
| `day-alleluia` (not Scripture) | Schuster, p. 376 | L | "The alleluiatic verse is borrowed from the Byzantine Liturgy." As the Father begat the Word in eternity, so to-day the Virgin gives birth; "not merely a material, but also a spiritual, light". |
| `day-gospel`: Jn 1:1-14 | Augustine, *Tract. in Io.* 2.15-16 | D | *Ut autem homines nascerentur ex Deo, primo ex ipsis natus est Deus*; *ipsa nativitate collyrium fecit, unde tergerentur oculi cordis nostri, et possemus videre majestatem ejus per ejus humilitatem*. |
| same | Rupert III.22; Sicard V; Durandus VI.13 | L | The Gospel of the third Mass is *de aeterna*: *In principio*; Sicard: *Verbum caro factum est* shows the temporal; it is sung in the day because men of grace knew the divinity more fully through the temporal birth. |
| `day-offertory`: Ps 88:12, 15 | Augustine, *En. in Ps.* 88 s. 1.12-15 | D | *Tui sunt coeli, per quos praedicata est veritas … tua est terra, quae excepit veritatem* (s. 1.12). *Justitia et judicium praeparatio sedis tuae*: *Apparebit in fine justitia tua et judicium tuum: nunc occulta sunt ista* (s. 1.15). |
| same | Durandus VI.13 | L | He is the rich and mighty king to whom the Offertory says *Tui sunt caeli*. |
| `day-secret` | — | — | Not expounded. |
| `day-postcommunion` | — | — | Not expounded. Its *divinae nobis generationis est auctor* is read in reading 3 beside Augustine, *Tract.* 2.15, marked editorial. |
| The day: why three Masses | Gregory, *Hom.* 8.1; Aquinas III q. 83 a. 2 ad 2; Durandus VI.13; Honorius III.104-106; Sicard V; Guéranger II p. 185; Schuster pp. 362-377; *Catholic Encyclopedia*, "Christmas" | J, L | Section 8.2. |
| The day: the Fathers' sermons | Leo, *Sermo* 21.1-3, 22.2, 26.2 | C, J | "Our Saviour, dearly-beloved, was born to-day: let us be glad" (21.1); the Word "remaining what He was and assuming what He was not" (21.2); "Christian, acknowledge thy dignity" (21.3); "being invisible in His own nature He became visible in ours" (22.2); "the birthday of the Head is the birthday of the body" (26.2). |
| same | Gregory Nazianzen, *Or.* 38.13 | C, J | "He assumes the poverty of my flesh, that I may assume the richness of His Godhead." |
| The day: the Church's choice of readers | *Breviarium Romanum*, Christmas Matins (Pustet 1888) | C | Lessons iv-vi from Leo, *Sermo* 21; vii from Gregory, *Hom.* 8 on Lk 2:1-14; viii from Ambrose, *In Lc.* II on Lk 2:15-20; ix from Augustine, *Tract. in Io.* 1. |

## 5. Witness register (standing)

Standing is from `src/sources/inventories/author-standing-v1.toml`. Only a Father, Doctor or
saint with a row there carries a reading; ecclesiastical writers, the Blessed and the Servant of
God support. The same file was searched for censures against every author below and every lead
in section 10: Origen, Amalarius and Theodoret have recorded censures. Rupert's row records an old
suspicion of impanation in its notes and expressly no censure.

| Author | Standing | Use |
| --- | --- | --- |
| Augustine, Hilary, Jerome, Ambrose, Gregory the Great, Leo, Chrysostom, Bede, Gregory Nazianzen | Father | Carry |
| Thomas Aquinas | Doctor | Carries for the threefold birth of the three Masses (*ST* III q. 83 a. 2 ad 2) |
| Ildefonso Schuster | Blessed | Supports |
| Prosper Guéranger | Servant of God | Supports |
| Durandus, Honorius, Rupert, Sicard | Ecclesiastical writer | Support |
| Origen | Ecclesiastical writer, censured (Alexandria 231-232, 400; Constantinople under Mennas, 543) | Not read; leads only (section 10). |
| Amalarius | Ecclesiastical writer, censured (Quierzy, 838, on the parts of the divided Host) | Located on the Christmas Office and not used. |
| Theodoret of Cyrus | Ecclesiastical writer, censured (Constantinople II, 553, his writings against Cyril and Ephesus) | Held on the Psalms, Isaiah, Zechariah and Paul; not read. |

Didymus is listed by the discover sweep for Zach 9:9 and is not held.

## 6. Commentators on these Masses

Every held commentator on the Mass whose Christmas chapter could be located was read there:
Durandus, *Rationale* VI.13 (Lyon 1612, OCR, physical lines about 2340-2790); Honorius, *Gemma
animae* III.104-106 (PL 172, OCR lines 57563-57660); Rupert, *De div. off.* III.20-22 (PL 170, OCR
lines about 5380-5560); Sicard, *Mitrale* V (PL 213, OCR lines about 16440-16560); Guéranger, *The
Liturgical Year*, Christmas I (1868), pp. 184-186, 208-209, 225-226, in the registered checked
handbook text; Schuster, *The Sacramentary* I (1924), pp. 362-377. Amalarius's *Liber officialis*
and *De ordine antiphonarii* are held; he is censured (section 5) and was not read for these
Masses.

| Commentator | Shares | Differs | What he says |
| --- | --- | --- | --- |
| Honorius III.104-106 | All three Introits; the night Collect, Alleluia, Gospel; the dawn Collect, Gradual, Alleluia, Offertory, Communion; the day Gradual and Alleluia | Two lessons in each Mass (in the day *ex propheta et Apostolo*) | Telesphorus ordered three Masses because the three times of the world (before the law, under the law, under grace) are saved by this birth. The night Collect and the dawn Gradual are sung in the person of the shepherds; the day Gradual in the person of the prophets; the day Alleluia in that of the apostles. |
| Rupert III.20-22 | The night Introit, Gradual, Alleluia, Communion, Offertory, Collects, Gospel; the dawn Introit, verse, Gradual, Alleluia, Offertory, Communion, Epistle *Apparuit benignitas*; the day Gospel | The dawn Mass has a prophecy, Isa 61:1 | The night office commemorates the divine birth *pene per omnes partes suas* (Augustine's *hodie*); he asks how it fits a Gospel of the human birth and answers by *primogenitum* and by *generationem ejus quis enarrabit*. The dawn office is the shepherds'; *decorem* is the humanity; the station at St Anastasia because she died on this day. |
| Sicard V | The same as Rupert, in nearly the same words | The day Mass has a prophecy (Isa 52) and two lessons | First Mass of the eternal generation (*id est aeternaliter*, Augustine), second of the temporal, third *ad utramque*. Reports *quidam* who refer the whole first office to the temporal birth. Durandus copies him. |
| Durandus VI.13 | As Sicard | In some churches the night Epistle is Rom 1 and the dawn has the prophecy *Spiritus Domini super me* | Telesphorus; the fathers before the law, under the law and under grace; *Prima missa pertinet ad generationem aeternam, scilicet de patre sine matre; secunda ad temporalem, de matre sine patre; tertia composita est.* The night Gospel is of the humanity and the day Gospel of the divinity, because since the union *nec humanitas sine deitate, nec deitas sine humanitate fuit*. Reports *quidam*, as Sicard. |
| Guéranger, Christmas I | All three Masses | His order of the births | "this Jesus, who is born to-night, is born thrice": of the Virgin, by grace in the shepherds' hearts, and eternally from the Father. "The first Mass honours the Birth according to the Flesh"; the second "that which is accomplished in the heart of the faithful Christian"; the third "is the eternal generation". |
| Schuster I, pp. 362-377 | All three Masses, with the stations | The meaning of the dawn hour | The three Masses arose from the Roman stations: the vigil Mass *ad praesepe* at St Mary Major, the station at St Anastasia, the day Mass once at St Peter's (moved under Gregory VII). The dawn hour "had originally no mystical meaning … such as the medieval liturgists afterwards saw in it". The Introit of the night may be applied to three generations; the day Alleluia is Byzantine; a threefold parousia is "very happily shadowed forth in the Christmas liturgy" (pp. 372-373). |

**The station.** The 1962 Missal, Pustet 1862 and Mame 1922 print the three stations. Rupert and
Sicard explain the dawn station by St Anastasia's martyrdom on this day; Schuster, by the church of
the Byzantine officials on the Palatine. This is history of the formulary, not a reading of it.

## 7. Textual difficulties

### 7.1 *Hodie* in Ps 2:7

The night Introit and Alleluia sing *Filius meus es tu, ego hodie genui te*. The Fathers read do
not agree what *hodie* is: the eternal "to-day" (Augustine, followed by Rupert, Sicard, Durandus),
the flesh (Chrysostom on Heb 1:5, and Augustine as an admitted possibility), the resurrection
(Hilary 2.30, after Acts 13:33), and, reviewed and set aside by Hilary, the baptism (2.29).
Section 8.1 sets them out; reading 1 depends on it.

### 7.2 *Ex utero ante luciferum genui te* (Ps 109:3)

Augustine gives two readings in one paragraph (*En.* 109.16-17): the Father's *secretum* before
the stars, and the virgin's womb before the morning star, *noctu*. Honorius keeps both. The night
Gradual and Communion sing the verse at the night Mass, where the second reading would fit the
hour; the medieval commentators nevertheless call the Gradual *de aeterno*.

### 7.3 *Magni consilii Angelus* (Isa 9:6)

The day Introit's title is not the Vulgate's (*Admirabilis, Consiliarius, Deus, Fortis, Pater
futuri saeculi, Princeps pacis*). It is the Septuagint's title, which Jerome gives in Latin as
*magni consilii angelum* (and *nuntius* in his rendering of the LXX lemma), explaining that the
Seventy, "awed by the majesty of the names", put it in place of the six. The dawn Introit keeps four
of the Hebrew names in a different order (*Admirabilis, Deus, Princeps pacis, Pater futuri
saeculi*). The two Introits therefore sing the same verse in both its textual traditions. A study
must not call the day Introit "the Vulgate" or quote Isaiah's Vulgate as its source.

### 7.4 The dawn Introit is composite

*Lux fulgebit hodie super nos* adapts Isa 9:2; *quia natus est nobis Dominus* and the names come
from Isa 9:6; *cuius regni non erit finis* is Gabriel's word in Lk 1:33 (*et regni ejus non erit
finis*), not Isa 9:7 (*pacis non erit finis*). The Missal cites only *Isai. 9, 2 et 6*. The
chronology wiring omits Lk 1:33 (section 9).

### 7.5 Joined and adapted chants

The night Offertory joins Ps 95:11a to the end of 95:13 (*ante faciem Domini: quoniam venit*). The
dawn Offertory adds *Deus* twice to Ps 92:1c-2. The dawn Alleluia's Ps 92:1 is another Latin
psalter's (*decorem induit … praecinxit se virtute*). The dawn Communion adapts Zach 9:9 (*lauda*,
*venit*, *sanctus*, *salvator mundi*); Jerome's lemma reads *justus et salvator*. The day
Offertory has *orbem terrarum*, the day Gradual *fines terrae* and *ante conspectum*. Each joined
chant keeps both its loci (propers/verified.md; section 9).

### 7.6 The lessons' openings and closes

The night Epistle adds *Carissime* and drops *enim* (Tit 2:11), and stops in 2:15 with the close
*in Christo Iesu Domino nostro*. The dawn Epistle replaces *Cum autem* (Tit 3:4) by *Carissime*.
Both Gospels open *In illo tempore*. These are lectionary forms; no reading rests on the omitted
words.

### 7.7 Jerome's text of Tit 2:11

Jerome's lemma reads *Illuxit enim gratia Dei*; the Vulgate and the Missal read *Apparuit*.
Reading 2 does not rest on the verb.

## 8. Material disagreements

### 8.1 Of which birth does Ps 2:7 speak?

| Position | Witness | What he infers | What it changes for the Mass |
| --- | --- | --- | --- |
| The eternal generation | Augustine, *En.* 2.6; Rupert III.20; Sicard V; Durandus VI.13 | "To-day" means presentness, and in eternity all is present; the Catholic faith confesses the eternal generation. | The night Introit, sung over a Gospel of Bethlehem, names the Son's eternal birth first; the Mass begins above time. |
| The birth in the flesh | Chrysostom, *Hom. 2 in Heb.*; Augustine as a possibility; Durandus's and Sicard's *quidam* | "To-day" is said of the assumed flesh, in which he "speaks out all boldly". | The Introit and the Gospel say the same thing; *hodie* is this night. |
| The resurrection | Hilary 2.30 (Acts 13:33) | Apostolic authority applies the verse to the firstborn from the dead, not to the virgin birth or the font. | The Introit looks past the crib to Easter; Schuster joins it. |
| The baptism | Reviewed by Hilary 2.29 | The voice at the Jordan in some codices of Lk 3:22. | Hilary does not adopt it. |
| All of these | Schuster, p. 365 | The Introit "may be applied to the several generations of the Word". | Support only. |

No witness read denies the eternal generation; the disagreement is about what the verse's
*hodie* names. Reading 1 takes Augustine's sense as its own and names Chrysostom's and Hilary's.

### 8.2 Which Mass is of which birth?

| Witness | Night | Dawn | Day |
| --- | --- | --- | --- |
| Aquinas, *ST* III q. 83 a. 2 ad 2 | eternal ("hidden in our regard") | temporal and spiritual: Christ rises as the day-star in hearts | bodily, "becoming visible to us"; but he adds the converse: the eternal is "in the full light", whence the day Gospel, and the bodily birth was at night, whence the night Gospel |
| Sicard V; Durandus VI.13 | eternal (*de patre sine matre*) | temporal (*de matre sine patre*), the promise to the ancients | both (*composita*) |
| Honorius III.104-106 | the time before the law | the time of the law | the time of grace |
| Guéranger, Christmas I | the birth in the flesh | the birth in hearts | the eternal generation |
| Schuster | the hours come from the stations, not from a mystical scheme; Ps 2 applies to all three generations | | |
| Gregory, *Hom.* 8.1 | says only *missarum solemnia ter hodie celebraturi sumus* | | |

The disagreement is real and is the consequential difficulty of the day: each scheme reads the
same appointed texts, and Aquinas states both orders himself. Reading 1 adopts no scheme; it reads
each Mass's own words and reports the schemes as reception.

### 8.3 The origin of the three Masses

Honorius and Durandus ascribe the three Masses to Pope Telesphorus. Schuster derives them from
the Roman stations and the Pope's privilege; the *Catholic Encyclopedia* reports the triple Mass
and its explanations. No reading rests on the origin.

## 9. Chronology: the generated record inspected

research/chronology.toml was generated by the tool before this stage and keys its thirty-three
elements by form (`night-`, `dawn-`, `day-`). It has no rows for the Preface and
*Communicantes*, which are not in the propers wiring. It was read whole on 16 December 2026.

- **Joined chants keep both loci.** `night-introit` (Ps 2:7, 2:1), `night-gradual` (Ps 109:3,
  109:1), `night-offertory` (Ps 95:11, 95:13), `dawn-introit` (Isa 9:2, 9:6, Ps 92:1),
  `dawn-gradual` (Ps 117:26, 27, 23), `day-introit` (Isa 9:6, Ps 97:1), `day-gradual` (Ps 97:3, 4,
  2) and `day-offertory` (Ps 88:12, 15) each list every locus. No psalm title is appointed in any
  element (the Missal omits the titles of Ps 92, 97 and 109:1), so none needs a row.
- **`dawn-introit` lacks Lk 1:33.** The clause *cuius regni non erit finis* is Lk 1:33 (section
  7.4), and the wiring (`src/sources/calendars/roman-1962/propers.yaml`,
  `nativitate-domini-octave`) does not encode it, so the chronology has no row for it. Repairing
  the wiring is reserved to the driver (section 11).
- **`night-offertory`.** The Davidic traditional attribution reaches Ps 95:13 only, while the
  superscription setting (the temple raised under Zorobabel, 537 B.C.) reaches both 95:11 and
  95:13. The asymmetry comes from the corpus's verse scopes and is reported, not repaired.
- **Isaiah.** Isa 9:2 and 9:6 are attribution-only (the traditional era of Isaias, 740-701 B.C.);
  no row gives them the Nativity as prophetic referent, though Ps 95, Ps 97 and the Gospels carry
  it. This is a gap in the corpus, not an error in this record.
- **`day-alleluia`** has no row, correctly: its verse is not Scripture.
- **`day-gradual`** is encoded as Ps 97:2-4, correctly, though Mame cites *Ps. 97, 3 et 2*.
- **`night-epistle`** is encoded as Tit 2:11-15 whole, though the lesson stops in 2:15; harmless
  for dating.
- **Ps 2:1** carries the Crucifixion as prophetic referent (Acts 4:25-27), in disputed rows; this
  agrees with Augustine, *En.* 2.1.

## 10. Negative results and unresolved leads

Every negative here is bounded by the witnesses named.

- **The day Alleluia verse.** No Father read expounds *Dies sanctificatus*. Among the commentators,
  the whole held texts of Durandus (tomus secundus), Honorius (PL 172), Rupert (PL 170), Sicard
  (PL 213) and the checked Guéranger handbook text were searched on 16 December 2026 for
  *sanctificatus* and its English: none comments on the verse. Schuster comments on it (section
  4). Its source was not searched beyond propers/verified.md's observation.
- **The Secrets, the Postcommunions and the day Collect.** No Father or commentator read expounds
  any of them; Schuster paraphrases some.
- **Lk 1:33.** Lead: Bernard, *Super Missus est*; Ambrose and Bede on Lk 1; Cyril on Luke; the
  *Catena aurea* (bindings 64-80 name the held works that are leads). Not read.
- **Psalm commentators besides Augustine and Hilary.** Leads: Cassiodorus, Bellarmine, the
  *Expositiones* under Athanasius's name, Prosper on Ps 109 and 117. Held and not read; none is
  needed for a reading, and none was searched for a negative.
- **Cyril of Alexandria** on Isaiah, the Minor Prophets, Luke and John: held, not read. Lead,
  especially for Isa 9:6.
- **Aquinas** on Titus, the *Lectura* on John, the *Catena aurea* on Luke and John: held, not read.
- **Chrysostom** on John: held, not read.
- **Origen** on Luke and John and **Theodoret** on the Psalms, Isaiah, Zechariah and Paul: held;
  censured; not read.
- **Not registered:** Lyra, Albert, Denis, Bonaventure on Luke and John, Walafrid's *Glossa*,
  Jerome's *Commentarioli* and *Tractatus* on the Psalms, Peter Lombard's *Collectanea*, Rabanus on
  Titus, Basil on Isaiah, Alcuin on John.
- **Restricted only:** Aquinas, *Super Ps.* and *Super Is.*; Peter Lombard on the Psalms; Hugh of
  Saint-Cher.

## 11. Shared-record defects

These are for the owners of shared records; none was edited.

- `src/sources/inventories/roman-1962-proper-translations-v1.toml`: the dawn Secret's only row is
  `project-created`, though Lasance prints the English (printed pp. 142-143).
- `src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`: rows for
  `nativitate-domini-octave` cover only the nine principal orations, the three St Anastasia
  prayers and the day Alleluia; the twenty-one chants and lessons, the Preface and the
  *Communicantes* have no row. propers/verified.md supplies the basis.
- The Douay-Rheims verse text (binding 21) reads Ps 92:2 "My throne is prepared"; the 1962 and the
  Vulgate read *sedes tua*, and Lasance "Thy throne". The study does not print the Douay at Ps 92:2.
- `src/sources/calendars/roman-1962/propers.yaml`, `nativitate-domini-octave`: the dawn Introit
  lacks the locus Lk 1:33; the night Epistle is encoded Tit 2:11-15 entire. Repairing the wiring is
  reserved to the driver; the chronology would then need regeneration.
- research/context.md records that the calendar's rubric output does not report the three Masses or
  the commemoration of St Anastasia; that observation was not re-tested here.

## 12. Evidence bounds

- The 1962 text is settled on page images; so are Mame, Pustet and Lasance. Every quoted Latin
  phrase of a Father in this record and in research/interpretations.md was checked against the
  registered text bound in research/source-bindings.toml.
- The Fathers were read only at the loci named. No claim is made about what they say elsewhere.
- The OCR of Durandus, Honorius, Rupert, Sicard and Bede is uncorrected; the sentences quoted were
  read in context and are clear, but spellings were normalised.
- The Guéranger text is the registered checked handbook extract, not the whole volume.
- Leo, Gregory Nazianzen and Aquinas are read in English.
- No dated Ordo for 25 December 2026 was registered or cited.

## 13. Source registration

Every source read in this stage was already registered; nothing was fetched that the library does
not hold. The four page-image artifacts (1962, Mame 1922, Pustet 1862, Lasance 1945) were fetched
again for rendering, and each matched its registered hash. The receipts of those fetches, the
discover output, the renders and the extract files are in the research stage's own scratch, and
the result of this stage names their location for source registration. No new passage record is
proposed. Source registration may wish to register:

- a passage for the Pustet 1862 page images of these Masses (printed pp. 16-20, PDF pp. 102-106);
- passages for Mame 1922 pp. 19-25 (PDF 133-139) and for the Lasance pages, especially the dawn
  Secret (pp. 142-143).

### 13.1 Source registration (proper-study source-registration stage, iteration 0, 16 December 2026)

Recorded in `research/source-dispositions.toml`, one or more rows for each of the 82 bindings.

**New passage records.** All were cut from the exact lines of tracked artifacts whose hashes were
recomputed, and each is admitted with a Catena edge:

- Augustine, *Enarrationes in Psalmos*, Latin PL 37 via Wikisource:
  - 88 s. I 12 (Ps 88:12-13)
  - 88 s. I 15 (Ps 88:15)
  - 92.2 and 92.3 (Ps 92:1)
  - 95.14 (Ps 95:12-13)
  - 97.1-4 (Ps 97:1, 2, 3, 4)
  - 109.16 (Ps 109:3)
  - 109.17 (Ps 109:3-4)
- Augustine in NPNF I.8 (Coxe):
  - a new Psalm II segment
  - Psalm II section 1 (Ps 2:1-2)
  - Psalm II section 6 (Ps 2:7)
  - Psalm CXVIII section 17 (Ps 117:23). Its text date of 414 is carried from the reviewed
    edges of sections 20 and 21 of the same exposition.
- Gregory, *Hom. in Ev.* 8.2, in the Latin Wikisource whole text (Lk 2:13-14).

The Psalm and Gospel edges that are not separately dated record that no composition year was
established.

**Existing admissions.** These are named against their bound witnesses:

- Hilary on Ps 2
- Chrysostom on Hebrews 1 and 2, and on Titus 5
- Augustine, *Tract.* 2
- Gregory 8.1, in the three PL 76 passages
- Jerome on Isa 9:1 and 9:6, Tit 2:12 and 3:3, and Zach 9:5-10
- Ambrose II.50
- Augustine on Ps 117:26-27

**Bindings.**

- Two bindings were added for the Clementine verses this scope reports reading but did not bind:
  Matt 21:5 and Acts 13:33.
- John 12:15 and Heb 5:5 were added to the loci of the John and Hebrews bindings.
- The Gregory whole-text binding now names 8.1 and 8.2. The shepherds' watch stands at the close
  of 8.1 (line 87), not in 8.2.
- The note on Ps 92:2 was removed from the six Douay bindings that do not hold the Psalms.

**Deferred.** These are not cut, and the dispositions file names the missing criteria for each:

- The close of Gregory 8.1 on Lk 2:8-9. In this witness the lection and the whole of section 1
  share one line, so a natural excerpt boundary and a passage record are lacking.
- Bede, *Hom.* I.6, and the OCR commentators Durandus, Honorius, Rupert and Sicard. Each lacks a
  checked transcription, a page collation, an excerpt boundary and a passage record.
- Schuster's machine text.
- Guéranger's gloss on the Angel of the great Counsel (p. 226). It lies outside the registered
  handbook passages.
- The context sections of Augustine on Ps 2 (sections 2-5), Ps 88 (s. I, sections 13-14) and
  Ps 117 (sections 18-19). Nothing in the study rests on them.

**Not registered.** No passages were cut for the Pustet, Mame and Lasance page images (section 13
above). The page-image artifacts are bound and control the text, so a passage would add nothing
that the study uses.

**Not repaired.** The shared-record defects of section 11 belong to other stages and are reported,
not repaired.

## 14. Binding notes

- Bindings 1-6: the 1962 artifact (verified) and five locator passages, each verified against the
  page image.
- Binding 7: Pustet 1862 page images (rights-control, verified); binding 8 its text layer.
- Binding 9: Mame 1922 page images (rights-control, verified); binding 10 the Mame Preface passage;
  binding 11 the *Communicantes* projection, row `communicantes-nativitate`.
- Bindings 12-13: Lasance page images (translation-control, verified) and text layer (context).
- Bindings 14-20: Clementine verse texts (textual-control); 21-27 Douay (translation-control);
  28 the psalm-number concordance.
- Bindings 29-34, 36-37, 44-54: Fathers' exegesis (direct-witness). Bindings 35, 38-43, 55-61:
  Aquinas on the three Masses, Leo's and Nazianzen's sermons, Gregory 8.1 on the three Masses, and
  the six commentators (reception). Bindings 62-63: the *Catholic Encyclopedia* and the Breviary
  (context). Physical line numbers are given in each binding's context where the work's locus
  pattern does not admit them.
- Bindings 64-80: leads, catalog only.
- `tools/source-library validate` passed on 16 December 2026 with these bindings.
