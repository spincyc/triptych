# Source audit: U.S. Spanish handbook, Christmas season, 1962 Roman Rite

Claim-to-source matrix for `liturgy/roman-rite/1962/es-us/seasons/christmas`. Each row
names a claim or quotation the handbook makes, the library records it rests on (the
`claim_keys` of `research/source-bindings.toml` point here), and the check actually
performed. Written 2026-12-16 from the author's own reading of each record between
2026-12-12 and 2026-12-16.

## How the texts were handled

- **Latin liturgical texts printed in full** (collects, antiphons, responsories, hymns,
  the Te Deum): taken from public-domain witnesses only. Collects from the registered
  Triptych editorial projections, whose words are public-domain antecedents collated with
  the 1962 Missal; Office texts from the Pustet 1888 Breviary; the Te Deum from the 1889
  Baltimore manual (the drop capital `TE` is printed `Te`; the dagger footnote line is
  not printed but its content is reported in the explanation; the versicle and response
  signs are set as V/. and R/.). Each printed block was
  compared word for word with its passage text.
- **1962 Missal** (rights unresolved): only titles, ranks, stations, incipits, citations
  and rubrical facts, all read in the collation passage; no Missal text is reproduced.
- **Acta Apostolicae Sedis 1913-1960 and the 1917 Code**: read in their passages and
  paraphrased in Spanish; no block quotation.
- **1983 Code** (restricted artifact) and **U.S. bishops' norms** (English web texts):
  read in their passage contexts and paraphrased only; no English wording is translated
  into the Spanish text as a quotation.
- **Scripture**: Torres Amat verse texts, every `spanishwitness` block compared verse by
  verse with the TSV artifact by a script (verse-initial capitals and the print's
  punctuation kept; a quotation that stops on a comma or semicolon is closed with `[…]`).
- **Fathers**: own Spanish renderings made directly from the Latin of the bound passage,
  labelled `traducción propia del latín`; omissions marked `[…]`. Luis de León is quoted
  in his own Spanish from Onís's edition.

## Claims

| key | section | claim | sources | check |
|---|---|---|---|---|
| `c05-tiempo` | 05-al-lector | The time of the Nativity runs from I Vespers of Christmas to None of 5 January; Christmastide to 13 January; Advent ends at None of the vigil. | `rg72`, `rg71` | read the AAS 52 passages |
| `c05-textos` | 05-al-lector | Office texts are cited from the 1888 Breviary; Scripture from Torres Amat 1883; Fathers in own renderings from Latin; Luis de León in his Spanish. | `br-leo-l4`, `ta-lc`, `onis-150`, `pl54-leo26` | records read; see renderings.toml |
| `c05-ley` | 05-al-lector | Law of 1962 is the 1917 Code; today's, the 1983 Code and U.S. bishops' norms. | `c1247`, `c1246` | passages read |
| `c10-leon26` | 10-el-nacimiento-de-la-cabeza | Leo, sixth sermon on the Nativity (PL 54 Sermo 26), ch. 2: the birth of the Head is the birth of the body (own rendering). | `pl54-leo26` | rendered from the column-213 artifact; misprint Fillii checked on the page image |
| `c10-agustin` | 10-el-nacimiento-de-la-cabeza | Augustine, Sermons 185, 1 and 191, 1 (own renderings). | `aug185`, `aug191` | rendered from the PL 38 passages |
| `c10-admirabile` | 10-el-nacimiento-de-la-cabeza | O admirabile commercium, first Lauds antiphon of 1 January, printed in Latin with explanation. | `br-admirabile` | Latin compared with the passage |
| `c10-concede` | 10-el-nacimiento-de-la-cabeza | Collect of the day Mass Concede, printed in Latin with explanation. | `ep-day`, `missal` | Latin compared with the projection passage; incipit in the Missal collation |
| `c10-leon21` | 10-el-nacimiento-de-la-cabeza | Leo, first Christmas sermon (lesson vi, Agnosce o Christiane), own rendering. | `br-leo-l6` | rendered from the 1888 passage |
| `c10-humanae` | 10-el-nacimiento-de-la-cabeza | Offertory prayer Deus qui humanae substantiae; already in the Hadrianum as a Christmas prayer. | `offertory`, `had-humanae` | passages read |
| `c10-escritura` | 10-el-nacimiento-de-la-cabeza | Torres Amat Gal 4, 4-5; Tit 3, 4-5; Jn 6, 51-52; 1 Jn 4, 9; Sal 2, 7; Is 9, 2.6; Heb 1, 1-3 and others quoted in the mystery chapters. | `ta-gal`, `ta-tit`, `ta-jn`, `ta-1jn`, `ta-sal`, `ta-is`, `ta-heb` | every block compared verse by verse with the TSV |
| `c12-354` | 12-historia | The Roman list of 354 places Christ's birth on 25 December (VIII kal. Ian.) and the consular fasti date it to the year 1. | `depositio`, `fasti` | passages read |
| `c12-tres-misas` | 12-historia | Three Masses with stations at St Mary Major, St Anastasia, St Peter in the Hadrianum; Gregory's homily mentions three Masses. | `had-stations`, `br-greg-l7`, `missal` | passages read |
| `c12-anastasia` | 12-historia | The Hadrianum gives the martyr's prayer in the Mass at St Anastasia; the 1962 dawn Mass commemorates her. | `had-stations`, `ep-anast`, `missal` | passages read |
| `c12-telesforo` | 12-historia | A lesson of the 1888 Roman appendix (12 February) attributed to Telesphorus the three Christmas Masses and the Gloria. | `br-telesphorus` | passage read |
| `c12-beleth` | 12-historia | Beleth explains the three Masses, the companions of Christ, and the two Masses of 1 January. | `bel-69`, `bel-70`, `bel-71` | passages read |
| `c12-octava` | 12-historia | The Hadrianum keeps the octave of the Lord at St Mary ad Martyres; Stephen 26, Innocents 28 at St Paul, Silvester 31. | `had-octave`, `had-sts` | passages read |
| `c12-1913` | 12-historia | 1913: Pius X restored the Sunday office; the Holy Name to the Sunday between 2 and 5 January. | `aas5-mp`, `aas5-src` | passages read |
| `c12-1955` | 12-historia | 1955: simplification of rubrics, octaves and vigils reduced. | `cum-nostra` | passage read |
| `c12-13ene` | 12-historia | The 1960 rubrics divide the tempus natalicium into the tempus Nativitatis, to None of 5 January, and the tempus Epiphaniae, to 13 January. | `rg72` | RG 72 passage read |
| `c12-1960` | 12-historia | 1960: octave of II class, days within II class, octave day I class renamed Octava Nativitatis Domini; Thomas and Silvester to commemorations. | `rg67`, `rg68`, `var-cal`, `var-temp`, `calendarium` | passages read |
| `c14-companeros` | 14-los-companeros | Stephen, John, Innocents II class with commemoration of the octave; other feasts kept out of the octave (RG 68 f). | `rg68`, `missal` | passages read |
| `c14-fulgencio` | 14-los-companeros | Fulgentius: yesterday the King's birth, today the soldier's triumph (own rendering). | `br-fulg-l4` | rendered from the passage |
| `c14-esteban-visperas` | 14-los-companeros | The 1888 Breviary ordered a commemoration of St Stephen at II Vespers of Christmas; the 1962 Office has none, since ordinary commemorations are made only at Lauds and Mass (RG 108) and a feast commemoration is ordinary (RG 109). | `br-hodie`, `rg108`, `rg109` | passages read; 1888 arrangement stated in the past tense |
| `c14-colectas` | 14-los-companeros | What the Collects of Stephen, John and the Innocents ask. | `ep-stephen`, `ep-john`, `ep-inn` | Latin read in the projection passages; paraphrased |
| `c14-beleth` | 14-los-companeros | Beleth on the companions of the Bridegroom. | `bel-70` | passage read |
| `c14-jeronimo` | 14-los-companeros | Jerome tells of the aged John repeating Filioli, diligite alterutrum. | `br-jer` | passage read; paraphrased |
| `c20-tabla` | 20-una-regla-para-los-doce-dias | Fixed-date table of the general calendar, 24 December to 5 January, with rank, Mass and commemorations (St Telesphorus on 5 January when it is not a Sunday). | `missal`, `rg30`, `rg67`, `rg68`, `rg69`, `rg111`, `rg17`, `rg26`, `rg78`, `var-temp`, `rg91` | tools/calendar-days runs (scope.md) checked against the rubric and Missal passages |
| `c20-otros-anos` | 20-una-regla-para-los-doce-dias | Year-variable cases: Sunday 26-31 December (RG 69; commemoration limits RG 111); Christmas on a Sunday; Holy Name on a Sunday 2-5 January or 2 January (RG 17 a); Saturday 2-5 January of St Mary (RG 26, 78); 1 January not of precept on Saturday or Monday. On Saturday 5 January the ordinary commemoration of St Telesphorus is kept with St Mary on Saturday, a IV class day (RG 91 heading and row 27; RG 109, 111 d, 108). When the Epiphany is a Sunday, 13 January is the Holy Family and the Baptism is not commemorated (RG 17 b; Missal 13 January rubric). | `rg69`, `rg111`, `rg17`, `rg26`, `rg78`, `usccb-1246`, `missal`, `rg91iv`, `rg109`, `rg108`, `rg17b`, `mr-13ian`, `cal-13` | passages read; weekday cases computed for each weekday of 25 December |
| `c20-tiempo` | 20-una-regla-para-los-doce-dias | Tempus Nativitatis to None of 5 January and tempus Epiphaniae to 13 January together make the tempus natalicium. | `rg72` | passage read |
| `c20-repite` | 20-una-regla-para-los-doce-dias | 29-31 December share one Mass and Gospel; the 2-5 January ferias repeat the Mass of 1 January. | `missal`, `var-temp` | passages read |
| `c22-gloria-credo` | 22-misa-y-oficio | Gloria every day; Creed through the octave, ratione octavae on Stephen and Innocents. | `rgmr475`, `missal` | passages read |
| `c22-prefacio` | 22-misa-y-oficio | Nativity preface through the octave and 2-5 January. | `rgmr484`, `missal` | passages read |
| `c22-communicantes` | 22-misa-y-oficio | Proper Communicantes within the octave in all Masses. | `rgmr501`, `missal` | passages read |
| `c22-rojo-inocentes` | 22-misa-y-oficio | 1960: Innocents in red, with Te Deum, Gloria and Alleluia. | `var-temp` | passage read |
| `c22-conmemoraciones` | 22-misa-y-oficio | Privileged and ordinary commemorations; limits on II class days; St Telesphorus on 5 January when it is not a Sunday. | `rg108`, `rg111`, `missal` | passages read |
| `c22-oficio` | 22-misa-y-oficio | 1962 Matins: three nocturns and nine lessons for I and II class feasts and the octave day (RGBR 161 a, c); one nocturn and three lessons for ferias, vigils, days within the octave (162 b, c, e) and Sundays (162 a); nocturn I Scripture, II life or assigned sermon, III homily on the Gospel (217-219 a); 29-31 December Scripture (175); Sunday (176). Office texts and the Fathers are cited from the 1888 Breviary; identity of each 1962 lesson not verified. Te Deum after the last lesson except at the vigil (RGBR 237, 238 a); Lauds come next in the order of the Hours (Christmas night's 1888 order is a separate, past-tense claim, c22-noche). | `rgbr161-162`, `rgbr162`, `rgbr217-219`, `rgbr175`, `rgbr176`, `br-invit`, `rgbr237`, `rgbr238` | AAS 52 passages read on the microfilm page images; 1888 structure read in the Pustet passages |
| `c22-noche` | 22-misa-y-oficio | In the 1888 Breviary, on Christmas night Matins ended with Te Deum and collect, then the first Mass, then Lauds (stated in the past tense). | `br-matins-close`, `br-tedeum-inn` | passages read on PDF pp. 48 and 242 |
| `c22-te-deum-inocentes` | 22-misa-y-oficio | Te Deum on feasts, in the octave and in the ferial Office of the tempus natalicium (RGBR 237 c-e); not at the vigil, the third responsory instead (RGBR 238 a, 239); the 1888 Breviary omitted it on the Innocents unless on Sunday; 1960 orders it. | `br-tedeum-inn`, `var-temp`, `rgbr237`, `rgbr238` | passages read |
| `c22-visperas` | 22-misa-y-oficio | Rex pacificus (I Vespers) and Hodie Christus natus est (II Vespers) printed with explanation. | `br-rex`, `br-hodie` | Latin compared with the passages |
| `c24-1917` | 24-fiesta-y-ayuno | 1917 law: Christmas vigil a day of fast and abstinence; abstinence and fast defined; ages; holydays; servile work. | `c1252-1`, `c1252-2`, `c1252-4`, `c1250-17`, `c1251-17`, `c1254-17`, `c1247`, `c1248-17` | passages read |
| `c24-1959` | 24-fiesta-y-ayuno | December 1959 decree allowing the vigil fast and abstinence to be anticipated on 23 December. | `scc-1959` | passage read |
| `c24-baltimore` | 24-fiesta-y-ayuno | The 1889 Baltimore manual lists six U.S. holydays, among them Christmas and the Circumcision. | `baltimore-holydays` | passage read |
| `c24-boda` | 24-fiesta-y-ayuno | 1917 c. 1108 §2: no solemn nuptial blessing from Advent I to Christmas inclusive. | `c1108` | passage read |
| `c24-hoy` | 24-fiesta-y-ayuno | Paenitemini and the 1983 Code: Fridays and Lent; abstinence and fast rules; U.S. norms: Friday abstinence outside Lent, fasting age; 1966 statement on vigils. | `paenitemini`, `c1250`, `c1251`, `c1252`, `usccb-1252`, `usccb-1252-amend`, `nccb-17`, `nccb-22`, `nccb-24`, `nccb-date` | passages read; paraphrased |
| `c24-precepto` | 24-fiesta-y-ayuno | Holydays today: c. 1246, U.S. 1991 decree (1 January abrogated on Saturday or Monday); c. 1248 §1 Mass anywhere in a Catholic rite, or the evening before. | `c1246`, `usccb-1246`, `c1248` | passages read |
| `c26-gregorio` | 26-comunion | Gregory's homily: three Masses on Christmas. | `br-greg-l7` | passage read |
| `c26-1917` | 26-comunion | 1917: three Masses on Christmas (c. 806 §1); Midnight Mass (c. 821); Communion and fast from midnight (cc. 857, 858 §1, 867). | `c806`, `c808`, `c821`, `c857`, `c858`, `c867` | passages read |
| `c26-1953-1957` | 26-comunion | 1953: water does not break the fast; 1957: three hours for food, one for liquids. | `christus-dominus`, `sacram-comm` | passages read |
| `c26-hoy` | 26-comunion | 1983: one hour fast (c. 919 §1), sick and elderly (§3), second Communion within a Mass (c. 917); priest Masses (c. 905). | `c919`, `c917`, `c905` | passages read; restricted text paraphrased only |
| `c28-hogares` | 28-hogares | Lc 2, 19-20 in Torres Amat; first Mass in nocte; 1 January collect; 1 January of precept except on Saturday or Monday. | `ta-lc`, `missal`, `ep-oct`, `usccb-1246` | compared with the TSV; passages read |
| `c28-sagrada-familia` | 28-hogares | In the 1962 calendar the Holy Family is kept on the first Sunday after the Epiphany (RG 17 b), not within the Christmas octave. | `rg17b` | read on the AAS 52 microfilm page image |
| `c29-enfermos` | 29-enfermos-dolientes-y-solos | Leo lesson iv (Nemo ab hujus alacritatis); c. 1248 §2 and c. 919 §3 for the sick; Simeon takes the Child in his arms in Lc 2, 28-32, before the Sunday Gospel Lc 2, 33-40. | `br-leo-l4`, `c1248`, `c919`, `ta-lc`, `missal` | passages read; Torres Amat Lc 2, 28 checked in the TSV |
| `c29-duelo` | 29-enfermos-dolientes-y-solos | Innocents sermon: life eternal before the use of this one. | `br-inn-l45` | passage read |
| `c30-vigilia-lectura` | 30-la-noche-santa | Vigil Matins have one nocturn of three lessons from the homily on the Gospel of the day (RGBR 162 c, 222 a), ending with the third responsory, not the Te Deum (RGBR 238 a, 239); the Breviary gives Jerome on Matthew, lessons i and iii in own renderings. | `rgbr161-162`, `rgbr222`, `br-vigil-jer`, `rgbr238` | rubrics read; lessons rendered from the Pustet pp. 174-175 transcription |
| `c30-noche` | 30-la-noche-santa | Vigil Mass Hodie scietis, collect Deus qui nos redemptionis; Midnight Mass; collects; O magnum mysterium; Sancta et immaculata; Communicantes noctem sacratissimam. | `missal`, `ep-vigil`, `ep-night`, `br-omagnum`, `br-sancta`, `br-l89`, `rg30`, `rgbr161-162` | Latin compared with passages |
| `c30-escritura` | 30-la-noche-santa | Torres Amat Mt 1, 20-21; Tit 2, 11-14; Lc 2; Is 9. | `ta-mt`, `ta-tit`, `ta-lc`, `ta-is` | compared with the TSV |
| `c31-padres` | 31-la-aurora-y-el-dia | Ambrose (lesson viii) and Augustine (lesson ix) in own renderings. | `br-amb-l8`, `br-aug-l9` | rendered from the passages |
| `c31-aurora` | 31-la-aurora-y-el-dia | Dawn Mass Lux fulgebit with commemoration of St Anastasia; collects; Quem vidistis; day Mass Puer natus; Gregory homily; Hodie Christus. | `missal`, `ep-dawn`, `ep-anast`, `br-matins-close`, `br-greg-l7`, `br-hodie`, `ta-heb`, `ta-jn`, `ta-lc` | Latin compared with passages |
| `c32-esteban` | 32-san-esteban | Stephen: station, Sederunt principes, collect, Fulgentius, readings. | `missal`, `ep-stephen`, `br-fulg-l4`, `br-fulg-l46`, `ta-hch`, `ta-sal`, `ta-mt`, `ta-lc` | passages read |
| `c33-juan` | 33-san-juan | John: In medio Ecclesiae, collect, Augustine tract 124, Jerome, Creed and preface ratione octavae, readings. | `missal`, `ep-john`, `br-aug124`, `br-jer`, `ta-eclo`, `ta-jn`, `ta-1jn` | passages read |
| `c34-inocentes` | 34-santos-inocentes | Innocents: station St Paul, Ex ore infantium, collect, sermon 10, Salvete flores, Te Deum change, readings. | `missal`, `ep-inn`, `br-inn-l45`, `br-inn-l46`, `br-tedeum-inn`, `var-temp`, `ta-sal`, `ta-ap`, `ta-mt` | passages read |
| `c35-domingo` | 35-domingo-infraoctava | Sunday within the octave: Dum medium silentium, collect, commemoration of a II class feast falling that day but not of the octave or of Thomas or Silvester; Leo 9 no longer read since 1960; third lesson the homily on the Gospel, Ambrose in 1888. | `missal`, `ep-sun`, `rg69`, `rg111`, `rgbr176`, `rgbr162`, `br-leo9`, `br-amb-sun`, `ta-sab`, `ta-gal`, `ta-lc` | passages read |
| `c36-paso` | 36-el-paso-del-ano | 29-31 December: commemorations of Thomas and Silvester; Vespers of 31 December are I Vespers of the octave day, in 1888 with the Lauds antiphons; evening Mass on 31 December satisfies 1 January when it is of precept; Te Deum. | `missal`, `ep-thomas`, `ep-silv`, `var-cal`, `rgbr175`, `br-admirabile`, `c1248`, `usccb-1246`, `had-sts`, `baltimore-tedeum` | passages read |
| `c36-lecturas` | 36-el-paso-del-ano | Readings for 29, 30 and 31 December: the end of Ambrose lesson viii; Leo, ninth Christmas sermon, lesson iv (own renderings); Augustine, Sermon 185. | `br-amb-l8`, `br-leo9`, `aug185` | rendered from the passages |
| `c37-octava` | 37-la-octava | 1 January: I class, renamed; of precept except on Saturday or Monday; collect Deus qui salutis aeternae, also after the Alma Redemptoris; Lc 2, 21; Leo 7; Ambrose; O admirabile and Quando natus es; Hadrianum octave. | `missal`, `missal-octave`, `ep-oct`, `rg67`, `var-temp`, `var-cal`, `br-leo7-l45`, `br-amb-circ`, `br-admirabile`, `br-quando`, `br-circ-v2`, `br-alma-xmas`, `had-octave`, `usccb-1246`, `ta-lc`, `ta-tit`, `ta-sal`, `ta-gal` | passages read |
| `c38-nombre` | 38-el-santisimo-nombre | Holy Name: RG 17 a placement (2 January when Christmas falls on Sunday, Monday or Tuesday); 1913 decree; collect; Bernard; Luis de León; readings. | `rg17`, `aas5-mp`, `aas5-src`, `missal`, `ep-name`, `br-bern-l4`, `br-bern-l6`, `onis-150`, `onis-172`, `ta-flp`, `ta-hch`, `ta-mt` | passages read |
| `c39-epifania` | 39-hacia-la-epifania | 2-5 January ferias; Holy Name; Saturday of St Mary with Mass Vultum tuum and Gospel Lc 2, 15-20; Telesphorus commemoration on 5 January when it is not a Sunday (on a Sunday left to the Ordo); 1888 octave of Innocents and vigil of Epiphany; 1955 change; Mt 2, 1-2; the tempus Epiphaniae to 13 January. | `var-temp`, `rg26`, `rg78`, `rg24`, `rgmr495`, `missal`, `missal-sab2`, `br-epiph-vigil`, `cum-nostra`, `rg72`, `rg17`, `ta-mt`, `ta-sal` | passages read; Saturday Gospel read on the Missal page image |
| `c39-lecturas` | 39-hacia-la-epifania | Readings for 2 and 5 January: Leo, first Christmas sermon, lessons v and iv (own renderings). | `br-leo-l5`, `br-leo-l4` | rendered from the passages |
| `c90-lecturas` | 90-lecturas-diarias | Daily readings by fixed date: incipits and citations of each Mass, with the Sunday and Saturday cases (Saturday 5 January with the Telesphorus commemoration; on Sunday 5 January the Ordo is referred to); the Saturday Mass Gospel Lc 2, 15-20; Torres Amat texts of the readings; a located reading of the Fathers or Luis de León for every date. | `missal`, `missal-sab2`, `rg69`, `rg111`, `rg91iv`, `rg17`, `rg78`, `usccb-1246`, `ta-mt`, `ta-lc`, `ta-jn`, `ta-hch`, `ta-gal`, `ta-tit` | blocks generated from the TSV and compared; each reading reference checked against its section |
| `c92-oraciones` | 92-oraciones | Jesu Redemptor omnium, A solis ortus cardine, Alma Redemptoris Mater with its Christmastide versicle and prayer, the invitatory, the Te Deum, and the three Gospel canticles. | `br-jesu`, `br-asolis`, `br-alma`, `br-alma-xmas`, `br-invit`, `baltimore-tedeum`, `ta-lc` | Latin printed from the artifacts line by line; canticles from the TSV |
| `c99-leon-pl` | 99-referencias | Leo's ten sermons on the Nativity are Sermons 21-30 in PL 54; the sixth, quoted in section 10, is Sermon 26, and the Breviary's first, seventh and ninth are Sermons 21, 27 and 29. | `pl54-leo26`, `br-leo-l4`, `br-leo7-l45`, `br-leo9` | PL 54 headings of Sermons 21, 26, 27, 29, 30 and 31 and the incipits of the three Breviary sermons (Salvator noster; Festivitatis hodiernae; Excedit quidem) found in the PL 54 OCR text artifact ia-djvu-text-581056f8; headings not checked on the page images |
| `c95-alcance` | 95-alcance | Scope: span and what lies outside it (Holy Family; 13 January, the Commemoration of the Baptism except when it is a Sunday, when the Holy Family is kept and the Baptism is not commemorated); what is and is not reproduced; Breviary of 1888 and what the 1962 Office shares with it; Torres Amat; law. | `missal`, `br-invit`, `ta-lc`, `c1246`, `rg72`, `rg17b`, `cal-13`, `mr-13ian`, `rgbr161-162`, `rgbr217-219`, `rg108` | records read |
| `c95-tabla` | 95-alcance | Worked table of the days of 2026-2027. | `missal`, `rg30`, `rg67`, `rg68`, `rg69`, `rg111`, `rg17`, `rg26`, `rg78`, `var-temp`, `rg91`, `usccb-1246` | tools/calendar-days runs (scope.md) checked against the rubric and Missal passages |

## Source aliases

| alias | source id |
|---|---|
| `aas5-mp` | `passage.acta-papal-archives.aas.005.1913-acta-aas-005.christmas-handbook-1962-hist-abhinc-duos-annos-n-i-holy-name` |
| `aas5-src` | `passage.acta-papal-archives.aas.005.1913-acta-aas-005.christmas-handbook-1962-hist-src-decree-1913-holy-name-sunday` |
| `aug185` | `passage.augustine.sermo-185.1845-migne-pl38.185.1` |
| `aug191` | `passage.augustine.sermo-191.1845-migne-pl38.191.1` |
| `baltimore-holydays` | `passage.third-plenary-council-of-baltimore.manual-of-prayers.new-york-catholic-publication-society-1889.christmas-handbook-1962-law-holyday-table` |
| `baltimore-tedeum` | `passage.third-plenary-council-of-baltimore.manual-of-prayers.new-york-catholic-publication-society-1889.christmas-handbooks-b-te-deum-latin` |
| `bel-69` | `passage.john-beleth.summa-de-ecclesiasticis-officiis.latin-migne-pl-202.christmas-handbook-1962-hist-lxix-three-masses` |
| `bel-70` | `passage.john-beleth.summa-de-ecclesiasticis-officiis.latin-migne-pl-202.christmas-handbook-1962-hist-lxx-stephen-john-comites` |
| `bel-71` | `passage.john-beleth.summa-de-ecclesiasticis-officiis.latin-migne-pl-202.christmas-handbook-1962-hist-lxxi-circumcision-two-masses` |
| `br-admirabile` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-circumcision-lauds-antiphon-1-o-admirabile-commercium` |
| `br-alma` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261118-alma-redemptoris-antiphon` |
| `br-alma-xmas` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261118-alma-redemptoris-christmastide-change` |
| `br-amb-circ` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-january-1-lesson-7-ambrose` |
| `br-amb-l8` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-christmas-lesson-8-ambrose` |
| `br-amb-sun` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-sunday-octave-lesson-7-ambrose` |
| `br-asolis` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-lauds-hymn-a-solis-ortus-cardine` |
| `br-aug-l9` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-christmas-lesson-9-augustine-tract-1` |
| `br-aug124` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-john-lesson-7-augustine-tract-124` |
| `br-bern-l4` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-holy-name-lesson-4-bernard` |
| `br-bern-l6` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-holy-name-lesson-6-bernard` |
| `br-circ-v2` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-circumcision-second-vespers-direction` |
| `br-epiph-vigil` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-epiphany-vigil-and-innocents-octave` |
| `br-fulg-l4` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-stephen-lesson-4-fulgentius` |
| `br-fulg-l46` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-stephen-lessons-4-6-fulgentius` |
| `br-greg-l7` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-lesson-7-gregory-homily-8` |
| `br-hodie` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-christmas-second-vespers-hodie-christus-natus-est` |
| `br-inn-l45` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-innocents-lessons-4-5` |
| `br-inn-l46` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-innocents-lessons-4-6` |
| `br-invit` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-invitatory-and-first-nocturn-incipits` |
| `br-jer` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-john-lesson-6-jerome-filioli` |
| `br-jesu` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-first-vespers-hymn-jesu-redemptor-omnium` |
| `br-l89` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-lessons-8-9-headings-incipits` |
| `br-leo-l4` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-lesson-4-leo-sermo-1` |
| `br-leo-l5` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-lesson-5-leo-sermo-1` |
| `br-leo-l6` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-lesson-6-leo-sermo-1` |
| `br-leo7-l45` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-january-1-lessons-4-5-leo-sermo-7` |
| `br-leo9` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-sunday-octave-lessons-4-6-leo-sermo-9` |
| `br-matins-close` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-matins-close-and-lauds-antiphons` |
| `br-omagnum` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-responsory-4-o-magnum-mysterium` |
| `br-quando` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-circumcision-lauds-antiphon-2-quando-natus-es` |
| `br-rex` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-pustet-christmas-first-vespers-rex-pacificus` |
| `br-sancta` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.advent-primer-20261119-christmas-matins-responsory-6-sancta-et-immaculata` |
| `br-tedeum-inn` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-te-deum-rubric-and-innocents-lauds` |
| `br-telesphorus` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-handbook-1962-hist-telesphorus-three-masses` |
| `br-vigil-jer` | `passage.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888.christmas-es-1962-vigil-lessons-1-3-jerome` |
| `c1108` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.canon-1108-paragraph-2` |
| `c1246` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.canon-1246` |
| `c1247` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-1247-paragraphs-1-3` |
| `c1248` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.christmas-handbook-1962-canon-1248` |
| `c1248-17` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-1248` |
| `c1250` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.canon-1250` |
| `c1250-17` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-1250` |
| `c1251` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.canon-1251` |
| `c1251-17` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-1251-paragraph-1` |
| `c1252` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.canon-1252` |
| `c1252-1` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.canon-1252-paragraph-1` |
| `c1252-2` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.canon-1252-paragraph-2` |
| `c1252-4` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.canon-1252-paragraph-4` |
| `c1254-17` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-1254` |
| `c806` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-806-paragraph-1` |
| `c808` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-808` |
| `c821` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-821-paragraphs-1-3` |
| `c857` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-857` |
| `c858` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-858-paragraph-1` |
| `c867` | `passage.catholic-church.codex-iuris-canonici-1917.vatican-polyglot-1918.christmas-handbook-1962-law-canon-867-paragraphs-1-4` |
| `c905` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.christmas-handbook-1962-canon-905` |
| `c917` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.christmas-handbook-1962-canon-917` |
| `c919` | `passage.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25.christmas-handbook-1962-canon-919` |
| `cal-13` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-es-1962-calendarium-13-ianuarii` |
| `calendarium` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-hist-calendarium-christmas-entries` |
| `christus-dominus` | `passage.acta-papal-archives.aas.045.1953-acta-aas-045.christmas-handbook-1962-law-christus-dominus-1953-norm-i` |
| `cum-nostra` | `passage.holy-see.acta-apostolicae-sedis.volume-47-1955.christmas-handbook-1962-hist-cum-nostra-christmas` |
| `depositio` | `passage.roman-calendar.chronography-of-354-depositio-martyrum.mommsen-1892-latin.december-25` |
| `ep-anast` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-11-24-anastasia.christmas-dawn-anastasia-collect` |
| `ep-dawn` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.christmas-dawn-collect` |
| `ep-day` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.christmas-day-collect` |
| `ep-inn` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-22.phase3-fourth-day-within-octave-ss-innocentium-collect` |
| `ep-john` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-22.phase3-third-day-within-octave-s-ioannis-collect` |
| `ep-name` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-09-03.most-holy-name-of-jesus-collect` |
| `ep-night` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.christmas-night-collect` |
| `ep-oct` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-09-03.octava-nativitatis-domini-collect` |
| `ep-silv` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-29-sanctoral-english-completion.comm-s-silvestri-i-papae-confessoris--collect--1` |
| `ep-stephen` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-22.phase3-second-day-within-octave-s-stephani-collect` |
| `ep-sun` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-09-03.sunday-within-octave-of-nativity-collect` |
| `ep-thomas` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-22.phase3-comm-s-thomae-episcopi-martyris-collect` |
| `ep-vigil` | `passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-09-03.vigil-nativity-lord-collect` |
| `fasti` | `passage.roman-calendar.chronography-of-354-fasti-consulares.mommsen-1892-latin.christmas-handbook-1962-hist-christ-born-year-1` |
| `had-humanae` | `passage.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.christmas-handbook-1962-hist-hadrianum-humanae-substantiae` |
| `had-octave` | `passage.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.christmas-handbook-1962-hist-hadrianum-octave-day` |
| `had-stations` | `passage.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.christmas-handbook-1962-hist-hadrianum-christmas-stations` |
| `had-sts` | `passage.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.christmas-handbook-1962-hist-hadrianum-stephen-innocents-silvester` |
| `missal` | `passage.catholic-church.missale-romanum.vatican-typica-1962.christmas-handbook-1962-propers-collation` |
| `missal-octave` | `passage.catholic-church.missale-romanum.vatican-typica-1962.christmas-handbook-1962-hist-octave-titles-ranks-stations` |
| `missal-sab2` | `passage.catholic-church.missale-romanum.vatican-typica-1962.christmas-es-1962-sabbato-ii-gospel` |
| `mr-13ian` | `passage.catholic-church.missale-romanum.vatican-typica-1962.christmas-es-1962-13-ianuarii-rubric` |
| `nccb-17` | `passage.united-states-conference-of-catholic-bishops.pastoral-statement-on-penance-and-abstinence.english-usccb-web-wayback-2026-09-14.paragraph-17` |
| `nccb-22` | `passage.united-states-conference-of-catholic-bishops.pastoral-statement-on-penance-and-abstinence.english-usccb-web-wayback-2026-09-14.paragraph-22-23` |
| `nccb-24` | `passage.united-states-conference-of-catholic-bishops.pastoral-statement-on-penance-and-abstinence.english-usccb-web-wayback-2026-09-14.paragraph-24-25` |
| `nccb-date` | `passage.united-states-conference-of-catholic-bishops.pastoral-statement-on-penance-and-abstinence.english-usccb-web-wayback-2026-09-14.effective-date` |
| `offertory` | `passage.catholic-church.missale-romanum.vatican-typica-1962.ordo-missae-offertorium` |
| `onis-150` | `passage.luis-de-leon.de-los-nombres-de-cristo.onis-clasicos-castellanos-1914.jesus-nombre-propio-p150` |
| `onis-172` | `passage.luis-de-leon.de-los-nombres-de-cristo.onis-clasicos-castellanos-1914.jesus-piedad-y-salud-pp172-173` |
| `paenitemini` | `passage.papal.paul-vi.hf-p-vi-apc-19660217-paenitemini.2026-10-26-vatican-la.norm-ii` |
| `pl54-leo26` | `passage.jacques-paul-migne.patrologia-latina-volume-54.1881-paris-garnier.leo-sermo-26-2-christmas-es` |
| `rg108` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-108` |
| `rg109` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-n-109` |
| `rg111` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-111-b-d` |
| `rg17` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-17` |
| `rg17b` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-es-1962-rg-17-b` |
| `rg24` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-nn-24-25` |
| `rg26` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-26` |
| `rg30` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-n-30` |
| `rg67` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-67` |
| `rg68` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-68` |
| `rg69` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-69` |
| `rg71` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-n-71` |
| `rg72` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-72` |
| `rg78` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-78` |
| `rg91` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rg-91-tabella-christmas-rows` |
| `rg91iv` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-es-1962-rg-91-iv-classis` |
| `rgbr161-162` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-es-1962-rgbr-161-162` |
| `rgbr162` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-breviarii-n-162-a` |
| `rgbr175` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgbr-175` |
| `rgbr176` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgbr-176` |
| `rgbr217-219` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-es-1962-rgbr-217-219` |
| `rgbr222` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-breviarii-n-222-a` |
| `rgbr237` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgbr-237` |
| `rgbr238` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-es-1962-rgbr-238-a-239` |
| `rgmr475` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgmr-475` |
| `rgmr484` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgmr-484` |
| `rgmr495` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgmr-495` |
| `rgmr501` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-rgmr-501` |
| `sacram-comm` | `passage.holy-see.acta-apostolicae-sedis.volume-49-1957.christmas-handbook-1962-law-sacram-communionem-1957-nn-2-3` |
| `scc-1959` | `passage.acta-papal-archives.aas.051.1959-acta-aas-051.sacra-congregatio-concilii-decretum-1959-12-03` |
| `ta-1jn` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-69-1-juan-682dcae7` |
| `ta-ap` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-73-apocalipsis-8f520747` |
| `ta-eclo` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-26-eclesiastico-76f3e51f` |
| `ta-flp` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-57-filipenses-0c281109` |
| `ta-gal` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-55-galatas-9efc7ee8` |
| `ta-hch` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-51-hechos-de-los-apostoles-0b020d02` |
| `ta-heb` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-65-hebreos-88555682` |
| `ta-is` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-27-isaias-9713dff8` |
| `ta-jn` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-50-juan-0467ac80` |
| `ta-lc` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-49-lucas-4892c304` |
| `ta-mt` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-47-mateo-ffe80191` |
| `ta-sab` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-25-sabiduria-f85a0e31` |
| `ta-sal` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-21-salmos-cf02dd5e` |
| `ta-tit` | `artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-63-tito-f049bef5` |
| `usccb-1246` | `passage.united-states-conference-of-catholic-bishops.complementary-norm-canon-1246.english-usccb-web-2026-12-09.christmas-handbook-pc-decree-1991` |
| `usccb-1252` | `passage.united-states-conference-of-catholic-bishops.complementary-norm-canons-1252-1253.english-usccb-web-wayback-2026-04-17.norm` |
| `usccb-1252-amend` | `passage.united-states-conference-of-catholic-bishops.complementary-norm-canons-1252-1253.english-usccb-web-wayback-2026-04-17.amendment` |
| `var-cal` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-hist-variationes-calendario-christmas` |
| `var-temp` | `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-hist-variationes-proprio-de-tempore-christmas` |

## Not verified, and therefore not claimed

- No 1962 Breviary is held. The Office texts quoted are those of the 1888 Breviary. RGBR
  161-162 and 217-219 were read on the AAS 52 microfilm page images: they fix the 1962
  structure (three nocturns for I and II class feasts and the octave day; Scripture,
  sermon or life, homily), which matches the 1888 arrangement on those days. Whether each
  1962 lesson has the same text as the 1888 lesson was not verified; sections 22 and 95
  say so. Readings proposed for 30 December and the Sunday within the octave come from
  1888 lessons that the 1962 Office no longer reads, and are labelled as such.
- No public-domain Spanish 1962 hand missal is held; no Spanish Mass text is printed.
- The Hadrianum entry for St John (27 December) exists in Wilson's text layer but was not
  verified or registered; the history chapter names only Stephen, Innocents and Silvester.
- Whether a Saturday between 2 and 5 January is kept as St Mary on Saturday, and what
  then becomes of the commemoration of St Telesphorus on 5 January, depends on the local
  Ordo; the handbook sends the reader to it.
