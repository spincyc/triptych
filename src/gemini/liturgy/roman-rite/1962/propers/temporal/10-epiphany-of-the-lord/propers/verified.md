# Verified Formulary Record: The Epiphany of the Lord (*In Epiphania Domini*)

## 1. Provenance, Edition Identity, and Collation Boundary

- **Liturgical edition:** *Missale Romanum ex decreto SS. Concilii Tridentini restitutum, Summorum Pontificum cura recognitum, editio typica* (Vatican City: Typis Polyglottis Vaticanis, 1962; promulgated as typical by the Sacred Congregation of Rites decree *Novo rubricarum corpore*, 23 June 1962).
- **Printed formulary heading, rank, and station:** *In Epiphania Domini*, *I classis*, *Statio ad S. Petrum* (`RG 91` Table of Precedence row 3; `src/sources/inventories/missal-expected-targets-v1.toml`, target `roman-1962.temporal.epiphany`, marginal units 251–260).
- **Place in controlling book:** *Proprium de tempore*, *Tempus Epiphaniae*, printed pp. 37–38, CMAA facsimile digital PDF pp. 118–119, marginal units 251–260; *Praefatio de Epiphania Domini* at printed p. 285, n. 1074 (PDF p. 366); proper *Communicantes* (*In Epiphania Domini*) at printed p. 304, n. 1094 (PDF p. 385, followed by the shared continuation with St. Joseph on p. 305, `AAS` 54 [1962], p. 873).
- **Controlling facsimile witness:** `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf` (`https://media.churchmusicassociation.org/pdf/missale62.pdf`; SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`, 82,815,941 bytes; `storage = "remote"`, `rights_status = "unresolved"` — visual collation control only; no PDF or scan bytes tracked in Git).
- **Dated occurrence checked:** Wednesday, **6 January 2027**, Universal General Roman Calendar. Under `RG 91` (`AAS` 52 [1960], p. 610, Table of Precedence row 3), Epiphany is one of the highest first-class feasts of the Lord. Under `RG 111 a` (`AAS` 52, p. 615), no commemorations are admitted on Epiphany (and no saint occurs on 6 January in the Universal General Roman Calendar). Under `RG 72 b` (`AAS` 52, p. 607), 6 January opens *Tempus Epiphaniae* (6–13 January inclusive within *Tempus natalicium*); the pre-1955 Epiphany Octave was suppressed under `RG 64–66`, so the 1962 Preface footer (n. 1074, p. 285) restricts the proper Epiphany *Communicantes* strictly to the feast day (*Et dicitur in festo tantum*), whereas the Epiphany Preface continues on 7–13 January (`RGMR 485`).
- **Variable Ordinary & Vestments (Wednesday, 6 January 2027):** White vestments (`RG 117–132`, specifically `RG 119–122`), *Gloria Patri* retained at Introit and *Lavabo* (`RGMR 427–429`), *Gloria in excelsis* said (`RGMR 431`), *Credo* said (`RGMR 475 b`), **Preface of the Epiphany** (`RGMR 485`, 1962 p. 38 and p. 285 n. 1074), **Proper *Communicantes* of the Epiphany** (*in festo tantum*, `RGMR 501`, 1962 p. 304 n. 1094 with the 13 November 1962 St. Joseph continuation `AAS` 54 [1962], p. 873), common *Hanc igitur* (`RGMR 501`), *Ite, missa est* (`RGMR 507`), and ordinary Last Gospel John 1:1–14 (`RGMR 509–510`). During the Gospel at Matt. 2:11 (*et procidentes adoraverunt eum*), the rubric directs a genuflection (*Hic genuflectitur*).
- **Collation and public-domain antecedent basis (verified 2026-12-21):**
  1. **Epiphany Orations (units 252, 258, 260) — 1962 CMAA page-image verified:** `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-epiphania-domini-orations` (verified 2026-09-03 at 600 dpi), paired under `17 U.S.C. § 103(b)` with registered public-domain **Pustet Ratisbon 1862** (pp. 33–34, lines 16936–17069) and Triptych editorial projection passages (`epiphania-domini-{collect,secret,postcommunion}`). Note that 1962 prints the archaic Latin spelling `intellegentia` in the Postcommunion directly from the Gregorian *Hadrianum* (Wilson 1915, p. 17, fol. 20v).
  2. **Epiphany Preface & Proper Epiphany *Communicantes*:** Preface Latin page-image verified word-for-word against 1962 n. 1074 (p. 285) via **Tours Mame 1922** (`coldrev-1962-ordinary-praefatio-de-epiphania`, p. 330); proper Epiphany *Communicantes* head verified against 1962 n. 1094 (p. 304) and Mame 1922 (p. 330) via `proper-communicantes-four-heads-20261026-1e80c25b`; common Canon body verified via Mame 1922 (p. 341) and 1962 `canon-communicantes` (pp. 302–305) with St. Joseph (`AAS` 54, p. 873).
  3. **Scriptural proper bodies (units 251, 253, 254, 255, 256, 257, 259):** Verified across tracked public-domain **Pustet Ratisbon 1862** (pp. 33–34, lines 16918–17090), the Clementine Vulgate (`ebible-latvuc`), and `src/sources/calendars/roman-1962/propers.yaml`. **Offline control boundary disclosed:** Because the remote CMAA 1962 PDF (`storage = "remote"`) is not cached locally, fresh local page-image inspection of the full printed wording of the seven scriptural proper bodies was not re-run in this session; their Latin wording rests on Pustet 1862 and the Clementine Vulgate, normalized to 1962 consonantal `i` and `ae` orthography.

---

## 2. Lawful English Study-Text Witnesses

English is never composed, translated, adapted, or paraphrased for vocal prayer or Scripture:
1. **Orations, Epiphany Preface, and Proper Epiphany *Communicantes* Head:** Fr. F. X. Lasance and Fr. Francis Augustine Walsh, O.S.B., *The New Roman Missal in Latin and English* (New York: Benziger Brothers, revised 1945 [Collect p. 175, Secret p. 178, Preface pp. 800–801, *Communicantes* head p. 802] and 1946 printing [Postcommunion p. 178]; U.S. public domain per `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`), quoted verbatim from verified publication passages, retaining exact capitalization, punctuation, and abbreviated conclusions (`"Through the same."`, `"Who with Thee."`, `"Through our Lord."`) and explicitly disclosing that Lasance's Secret omits Latin *Filius tuus* and that the pre-1962 *Communicantes* head precedes the 1962 insertion of St. Joseph.
2. **Scriptural Elements (Introit, Lesson, Gradual, Alleluia, Gospel, Offertory, Communion):** Douay–Rheims Bible (Bishop Richard Challoner's revision), tracked clean witness `edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581` (Vulgate psalm numbering: Ps. 71 [Heb. 72]; 1 Paralipomenon for 1 Chronicles). Quoted verbatim at the underlying biblical verses, disclosing every liturgical adaptation beside the Latin.

---

## 3. Complete Appointed Formulary in Liturgical Order

### 1. Introit (`introit`) — Mal. 3:1; 1 Chr. (1 Par.) 29:12 (cento); Ps. 71:1 (Heb. 72:1)
- **1962 locus:** Printed p. 37 / PDF p. 118, marginal unit 251; printed citations Mal. 3:1, 1 Par. 29:12, and Ps. 71:1.
- **Latin (1862 public-domain Missal text harmonized to 1962 `eius`, `iudicium`, `iustitiam`):**
  > Ecce advenit Dominator Dominus: et regnum in manu eius, et potestas, et imperium. *Ps.* Deus, iudicium tuum regi da: et iustitiam tuam Filio regis. *V.* Gloria Patri, et Filio, et Spiritui Sancto. Sicut erat in principio, et nunc, et semper, et in saecula saeculorum. Amen. — *Repetition of antiphon Ecce advenit... imperium.*
- **Liturgical adaptations against Clementine Vulgate:** Rather than quoting a single verse verbatim, the antiphon forms a royal liturgical cento fusing two Old Testament passages. The opening *Ecce advenit Dominator Dominus* adapts Vulgate Mal. 3:1 (*et statim veniet ad templum suum Dominator, quem vos quaeritis*, "and presently the Lord, whom you seek... shall come to his temple"), introducing dramatic *Ecce*, compounding *veniet* to present *advenit* ("is come"), and adding *Dominus* beside *Dominator*. The second clause *et regnum in manu eius, et potestas, et imperium* condenses David's doxology in Vulgate 1 Par. 29:11–12 (*tuum, Domine, regnum... in manu tua virtus et potentia*) into a crisp third-person acclamation of kingdom, power, and empire in his hand. The psalm verse quotes Ps. 71 (72):1 (*Deus, iudicium tuum regi da: et iustitiam tuam filio regis*, which stands as v. 2a in the Clementine Vulgate because v. 1 is the superscription *Psalmus, in Salomonem*). *Gloria Patri* is retained (`RGMR 427–429`), followed by *Kyrie* and *Gloria in excelsis* (`RGMR 431`).
- **English biblical study text (Douay–Rheims, Challoner `challoner-gutenberg-1581`, underlying verses Mal. 3:1, 1 Par. 29:12, and Ps. 71:2a [Heb. 72:1]):**
  > *Mal. 3:1:* Behold I send my angel, and he shall prepare the way before my face. And presently the Lord, whom you seek, and the angel of the testament, whom you desire, shall come to his temple. Behold, he cometh, saith the Lord of hosts.
  > *1 Par. (1 Chr.) 29:12:* Thine are riches, and thine is glory, thou hast dominion over all, in thy hand is power and might: in thy hand greatness, and the empire of all things.
  > *Ps. 71:2a (Heb. 72:1, Verse):* Give to the king thy judgment, O God, and to the king's son thy justice:

### 2. Collect (`collect`) — Composed Roman Oration
- **1962 locus:** Printed p. 37 / PDF p. 118, marginal unit 252 (`temporal-epiphania-domini-orations`, page-image verified 2026-09-03).
- **Latin (1962 page-image verified; harmonized to 1962 `iam`):**
  > Deus, qui hodierna die Unigenitum tuum gentibus stella duce revelasti: concede propitius; ut, qui iam te ex fide cognovimus, usque ad contemplandam speciem tuae celsitudinis perducamur. Per eundem Dominum.
- **Sacramentary lineage:** Word-exact from the Gregorian *Hadrianum* (Wilson 1915, p. 17, fol. 20v, *VIII. IDUS IANUARIAS. ID EST .VI. DIE MENSIS IANUARII EPYPHANIA AD SANCTUM PETRUM.* [running head *EPIPHANIA DOMINI*], closing *per eundem*).
- **Historical English study text (Lasance and Walsh, *The New Roman Missal*, 1945, printed p. 175, verbatim):**
  > O God, Who by the guidance of a star didst this day reveal Thine only-begotten Son to the Gentiles, mercifully grant that we, who know Thee now by faith, may be so led as to behold with our eyes the beauty of Thy majesty. Through the same.

### 3. Lesson (`lesson`) — Is. 60:1–6
- **1962 locus:** Printed p. 37 / PDF p. 118, marginal unit 253 (`Lectio Isaiae Prophetae`, Is. 60:1–6; note Old Testament *Lectio* rather than apostolic *Epistola*).
- **Latin (1862 Missal & Clementine Vulgate; harmonized to 1962 `Ierusalem`, `eius`):**
  > Surge, illuminare, Ierusalem: quia venit lumen tuum, et gloria Domini super te orta est. Quia ecce tenebrae operient terram, et caligo populos: super te autem orietur Dominus, et gloria eius in te videbitur. Et ambulabunt gentes in lumine tuo, et reges in splendore ortus tui. Leva in circuitu oculos tuos, et vide: omnes isti congregati sunt, venerunt tibi: filii tui de longe venient, et filiae tuae de latere surgent. Tunc videbis, et afflues, et mirabitur et dilatabitur cor tuum, quando conversa fuerit ad te multitudo maris, fortitudo gentium venerit tibi. Inundatio camelorum operiet te, dromedarii Madian et Epha: omnes de Saba venient, aurum et thus deferentes, et laudem Domino annuntiantes.
- **Liturgical adaptation against Clementine Vulgate:** Exact Clementine Vulgate text without verbal alterations.
- **English biblical study text (Douay–Rheims, Challoner `challoner-gutenberg-1581`, Is. 60:1–6):**
  > Arise, be enlightened, O Jerusalem: for thy light is come, and the glory of the Lord is risen upon thee. For behold darkness shall cover the earth, and a mist the people: but the Lord shall arise upon thee, and his glory shall be seen upon thee. And the Gentiles shall walk in thy light, and kings in the brightness of thy rising. Lift up thy eyes round about, and see: all these are gathered together, they are come to thee: thy sons shall come from afar, and thy daughters shall rise up at thy side. Then shalt thou see, and abound, and thy heart shall wonder and be enlarged, when the multitude of the sea shall be converted to thee, the strength of the Gentiles shall come to thee. The multitude of camels shall cover thee, the dromedaries of Madian and Epha: all they from Saba shall come, bringing gold and frankincense: and shewing forth praise to the Lord.

### 4. Gradual (`gradual`) — Is. 60:6, 1
- **1962 locus:** Printed p. 37 / PDF p. 118, marginal unit 254.
- **Latin (1862 public-domain Missal text harmonized to 1962 `Ierusalem`):**
  > Omnes de Saba venient, aurum et thus deferentes, et laudem Domino annuntiantes. *V.* Surge, et illuminare, Ierusalem: quia gloria Domini super te orta est.
- **Liturgical adaptations against Clementine Vulgate:** Reverses the order of the Lesson just read, chanting the closing clause of v. 6 (*Omnes de Saba...*) as respond and returning to v. 1 as verse, where the chant inserts *et* between *Surge* and *illuminare* and omits *quia venit lumen tuum, et*.
- **English biblical study text (Douay–Rheims, Challoner `challoner-gutenberg-1581`, underlying verses Is. 60:6b and 60:1):**
  > *Is. 60:6b (Respond):* all they from Saba shall come, bringing gold and frankincense: and shewing forth praise to the Lord.
  > *Is. 60:1 (Verse):* Arise, be enlightened, O Jerusalem: for thy light is come, and the glory of the Lord is risen upon thee.

### 5. Alleluia (`alleluia`) — Matt. 2:2 (liturgically adapted)
- **1962 locus:** Printed p. 37 / PDF p. 118, marginal unit 255.
- **Latin (1862 public-domain Missal text harmonized to 1962 `eius`):**
  > Alleluia, alleluia. *V.* Vidimus stellam eius in Oriente, et venimus cum muneribus adorare Dominum. Alleluia.
- **Liturgical adaptations against Clementine Vulgate:** Adapts Matt. 2:2b (*vidimus enim stellam eius in Oriente, et venimus adorare eum*) by (1) dropping the causal particle *enim*, (2) inserting *cum muneribus* ("with gifts," imported from Matt. 2:11), and (3) replacing the pronoun *eum* ("him") with the explicit title *Dominum* ("the Lord"). This exact wording returns verbatim as the Communion antiphon.
- **English biblical study text (Douay–Rheims, Challoner `challoner-gutenberg-1581`, underlying verse Matt. 2:2):**
  > Saying: Where is he that is born king of the Jews? For we have seen his star in the East, and are come to adore him.

### 6. Gospel (`gospel`) — Matt. 2:1–12
- **1962 locus:** Printed pp. 37–38 / PDF pp. 118–119, marginal unit 256 (`Sequentia sancti Evangelii secundum Matthaeum`, Matt. 2:1–12; rubric *Hic genuflectitur* at v. 11; followed by *Credo*, `RGMR 475 b`).
- **Latin (1862 Missal & Clementine Vulgate harmonized to 1962 `Iesus`, `Iuda`, `Ierosolymam`, `Iudaeorum`, `eius`, `Iudae`):**
  > Cum natus esset Iesus in Bethlehem Iuda in diebus Herodis regis, ecce Magi ab Oriente venerunt Ierosolymam, dicentes: Ubi est, qui natus est rex Iudaeorum? vidimus enim stellam eius in Oriente, et venimus adorare eum. Audiens autem Herodes rex, turbatus est, et omnis Ierosolyma cum illo. Et congregans omnes principes sacerdotum, et scribas populi, sciscitabatur ab eis, ubi Christus nasceretur. At illi dixerunt ei: In Bethlehem Iudae: sic enim scriptum est per Prophetam: Et tu Bethlehem terra Iuda, nequaquam minima es in principibus Iuda: ex te enim exiet dux, qui regat populum meum Israel. Tunc Herodes, clam vocatis Magis, diligenter didicit ab eis tempus stellae, quae apparuit eis: et mittens illos in Bethlehem, dixit: Ite, et interrogate diligenter de puero: et cum inveneritis, renuntiate mihi, ut et ego veniens adorem eum. Qui cum audissent regem, abierunt. Et ecce stella, quam viderant in Oriente, antecedebat eos, usque dum veniens staret supra, ubi erat puer. Videntes autem stellam, gavisi sunt gaudio magno valde. Et intrantes domum, invenerunt puerum cum Maria matre eius, *(Hic genuflectitur)* et procidentes adoraverunt eum. Et apertis thesauris suis, obtulerunt ei munera, aurum, thus, et myrrham. Et responso accepto in somnis, ne redirent ad Herodem, per aliam viam reversi sunt in regionem suam.
- **Liturgical adaptations against Clementine Vulgate:** Drops the transitional conjunction *ergo* in v. 1 (*Cum ergo natus esset Iesus* -> *Cum natus esset Iesus*), adds the indirect object *ei* in v. 5 (*At illi dixerunt ei:*), and inserts the ceremonial rubric *(Hic genuflectitur)* before *et procidentes adoraverunt eum* in v. 11. Note that unlike most Gospels, it omits *In illo tempore:* because v. 1 already supplies its own historical opening (*Cum natus esset Iesus... in diebus Herodis regis*).
- **English biblical study text (Douay–Rheims, Challoner `challoner-gutenberg-1581`, Matt. 2:1–12):**
  > When Jesus therefore was born in Bethlehem of Juda, in the days of king Herod, behold, there came wise men from the East to Jerusalem, Saying: Where is he that is born king of the Jews? For we have seen his star in the East, and are come to adore him. And king Herod hearing this, was troubled, and all Jerusalem with him. And assembling together all the chief priests and the scribes of the people, he inquired of them where Christ should be born. But they said to him: In Bethlehem of Juda. For so it is written by the prophet: And thou Bethlehem the land of Juda art not the least among the princes of Juda: for out of thee shall come forth the captain that shall rule my people Israel. Then Herod, privately calling the wise men learned diligently of them the time of the star which appeared to them; And sending them into Bethlehem, said: Go and diligently inquire after the child, and when you have found him, bring me word again, that I also may come and adore him. Who having heard the king, went their way; and behold the star which they had seen in the East, went before them, until it came and stood over where the child was. And seeing the star they rejoiced with exceeding great joy. And entering into the house, they found the child with Mary his mother, and falling down they adored him: and opening their treasures, they offered him gifts; gold, frankincense, and myrrh. And having received an answer in sleep that they should not return to Herod, they went back another way into their country.

### 7. Offertory (`offertory`) — Ps. 71:10–11 (Heb. 72:10–11)
- **1962 locus:** Printed p. 38 / PDF p. 119, marginal unit 257; printed citation Ps. 71:10–11.
- **Latin (1862 public-domain Missal text & Clementine Vulgate):**
  > Reges Tharsis et insulae munera offerent: reges Arabum et Saba dona adducent: et adorabunt eum omnes reges terrae, omnes gentes servient ei.
- **Liturgical adaptation against Clementine Vulgate:** Exact Clementine Vulgate wording of Ps. 71 (72):10–11.
- **English biblical study text (Douay–Rheims, Challoner `challoner-gutenberg-1581`, Ps. 71:10–11 [Heb. 72:10–11]):**
  > The kings of Tharsis and the islands shall offer presents: the kings of the Arabians and of Saba shall bring gifts: And all kings of the earth shall adore him: all nations shall serve him.

### 8. Secret (`secret`) — Composed Roman Oration
- **1962 locus:** Printed p. 38 / PDF p. 119, marginal unit 258 (`temporal-epiphania-domini-orations`, page-image verified 2026-09-03 at 600 dpi).
- **Latin (1962 page-image verified; harmonized to 1962 `iam`, `Iesus`):**
  > Ecclesiae tuae, quaesumus, Domine, dona propitius intuere: quibus non iam aurum, thus et myrrha profertur; sed quod eisdem muneribus declaratur, immolatur et sumitur, Iesus Christus Filius tuus, Dominus noster: Qui tecum vivit et regnat in unitate.
- **Sacramentary lineage:** Present in the Gregorian *Hadrianum* (Wilson 1915, p. 17, fol. 20v, *Super oblata*) in a shorter form ending at *immolatur et sumitur. per dominum.* — leaving the neuter relative *quod* ("that which is signified by those same gifts") to point silently to Christ; the later Roman Missal explicitly names him (*Iesus Christus Filius tuus, Dominus noster*) and accordingly concludes *Qui tecum vivit et regnat in unitate* (`RG 115 c`).
- **Historical English study text (Lasance and Walsh, *The New Roman Missal*, 1945, printed p. 178, verbatim — note Lasance's omission of Latin *Filius tuus*, "Thy Son"):**
  > Favorably regard the gifts of Thy Church, O Lord, wherein no longer gold is offered, nor frankincense, nor myrrh, but He who by these gifts is signified is become our sacrifice and our food, Jesus Christ, our Lord, Who with Thee.

### 9. Communion (`communion`) — Matt. 2:2 (liturgically adapted)
- **1962 locus:** Printed p. 38 / PDF p. 119, marginal unit 259; printed citation Matt. 2:2.
- **Latin (1862 public-domain Missal text harmonized to 1962 `eius`):**
  > Vidimus stellam eius in Oriente, et venimus cum muneribus adorare Dominum.
- **Liturgical adaptations against Clementine Vulgate:** Identical to the Alleluia verse: drops *enim*, inserts *cum muneribus* ("with gifts"), and replaces *eum* with *Dominum* ("the Lord").
- **English biblical study text (Douay–Rheims, Challoner `challoner-gutenberg-1581`, underlying verse Matt. 2:2):**
  > Saying: Where is he that is born king of the Jews? For we have seen his star in the East, and are come to adore him.

### 10. Postcommunion (`postcommunion`) — Composed Roman Oration
- **1962 locus:** Printed p. 38 / PDF p. 119, marginal unit 260 (`temporal-epiphania-domini-orations`, page-image verified 2026-09-03 at 600 dpi).
- **Latin (1962 page-image verified — preserves archaic spelling `intellegentia`):**
  > Praesta, quaesumus, omnipotens Deus: ut, quae solemni celebramus officio, purificatae mentis intellegentia consequamur. Per Dominum.
- **Sacramentary lineage:** Word-exact from the Gregorian *Hadrianum* (Wilson 1915, p. 17, fol. 20v, *Ad complendum*, spelling *solemni* and *intellegentia*).
- **Historical English study text (Lasance and Walsh, *The New Roman Missal*, rev. 1945, 1946 printing, printed p. 178, verbatim):**
  > Grant, we beseech Thee O almighty God, by the understanding of hearts made pure we may comprehend that which by solemn rite we celebrate. Through our Lord.

---

## 4. Variable Ordinary Texts Appointed for Epiphany (6 January 2027)

### A. Preface of the Epiphany (*Praefatio de Epiphania Domini*)
- **1962 locus:** Appointed as proper on the Feast of the Epiphany and the Commemoration of the Baptism of the Lord, and as seasonal *de Tempore* from 7 to 13 January (`RGMR 485`; 1962 p. 38 and p. 285, n. 1074). Corroborated word-for-word in **Tours Mame 1922** (p. 330, `coldrev-1962-ordinary-praefatio-de-epiphania`, harmonized to 1962 `iustum`) and attested in the Gregorian *Hadrianum* (Wilson 1915, p. 17, where the *Hadrianum* adds `in` before `noua`: *in noua nos inmortalitatis sue luce reparauit*).
- **Latin:**
  > Vere dignum et iustum est, aequum et salutare, nos tibi semper et ubique gratias agere: Domine sancte, Pater omnipotens, aeterne Deus: Quia, cum Unigenitus tuus in substantia nostrae mortalitatis apparuit, nova nos immortalitatis suae luce reparavit. Et ideo cum Angelis et Archangelis, cum Thronis et Dominationibus, cumque omni militia caelestis exercitus, hymnum gloriae tuae canimus, sine fine dicentes:
- **Historical English study text (Lasance and Walsh, *The New Roman Missal*, 1945, pp. 800–801, `english-completion-20261029-ordinary-prefaces-complete-a-epiphania`, verbatim):**
  > IT IS truly meet and just, right and salutary, that we should always, and in all places, give thanks to Thee, O holy Lord, Father almighty, eternal God: because Thine only-begotten Son appearing in our mortal nature hath restored it by the shedding upon us of that new and immortal light which is His very own. And therefore with the angels and archangels, with the thrones and dominations and with all the array of the heavenly host, we sing a hymn to Thy glory and unceasingly repeat:

### B. Proper *Communicantes* of the Epiphany (*In Epiphania Domini*)
- **1962 locus:** Appointed on the Feast of the Epiphany alone (*Et dicitur in festo tantum*, 1962 p. 285 n. 1074 footer; full proper head at p. 304 n. 1094, PDF p. 385; `RGMR 501`). Proper head corroborated in **Tours Mame 1922** (p. 330, `proper-communicantes-four-heads-20261026-1e80c25b`, harmonized to 1962 `eiusdem`, `Iesu`) and Gregorian *Hadrianum* (p. 17); shared continuation incorporates the 13 November 1962 St. Joseph insertion (`AAS` 54 [1962], p. 873 / 1962 pp. 302–305).
- **Latin (Proper Epiphany Head + 1962 St. Joseph Continuation):**
  > Communicantes, et diem sacratissimum celebrantes, quo Unigenitus tuus, in tua tecum gloria coaeternus, in veritate carnis nostrae visibiliter corporalis apparuit: sed et memoriam venerantes, in primis gloriosae semper Virginis Mariae, Genetricis eiusdem Dei et Domini nostri Iesu Christi: sed et beati Ioseph, eiusdem Virginis Sponsi, et beatorum Apostolorum ac Martyrum tuorum, Petri et Pauli, Andreae, Iacobi, Ioannis, Thomae, Iacobi, Philippi, Bartholomaei, Matthaei, Simonis et Thaddaei: Lini, Cleti, Clementis, Xysti, Cornelii, Cypriani, Laurentii, Chrysogoni, Ioannis et Pauli, Cosmae et Damiani: et omnium Sanctorum tuorum; quorum meritis precibusque concedas, ut in omnibus protectionis tuae muniamur auxilio. Per eundem Christum Dominum nostrum. Amen.
- **Historical English study text — Proper Epiphany Head (Lasance and Walsh, *The New Roman Missal*, 1945, p. 802, `proper-communicantes-heads-en-20261026-57552729`, verbatim; pre-1962 continuation omits St. Joseph):**
  > Having communion in and celebrating the most sacred day on which Thine only-begotten Son, co-eternal with Thee in Thy glory, in very truth visibly appeared in our bodily flesh; venerating the memory in the first place of the glorious Mary, ever a virgin, mother of the same Jesus Christ our God and Lord,
