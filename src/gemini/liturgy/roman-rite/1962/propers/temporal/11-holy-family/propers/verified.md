# Verified Formulary Record: The Holy Family of Jesus, Mary, and Joseph (*Sanctae Familiae Iesu, Mariae, Ioseph*)

## 1. Provenance, Edition Identity, and Collation Boundary

- **Liturgical edition:** *Missale Romanum ex decreto SS. Concilii Tridentini restitutum, Summorum Pontificum cura recognitum, editio typica* (Vatican City: Typis Polyglottis Vaticanis, 1962; promulgated as typical by the Sacred Congregation of Rites decree *Novo rubricarum corpore*, 23 June 1962).
- **Printed formulary heading, rank, and station:** *Dominica I post Epiphaniam: Sanctae Familiae Iesu, Mariae, Ioseph*, *II classis* (`RG 17 b`, `RG 91` Table of Precedence row 14; `src/sources/inventories/missal-expected-targets-v1.toml`, target `roman-1962.temporal.holy-family`; temporal registry `11`). **No Roman station** is printed in the 1962 typical edition.
- **Place in controlling book:** *Proprium de tempore*, *Tempus Epiphaniae*, printed pp. 39–40, CMAA facsimile digital PDF pp. 120–121, marginal units 261–272 (immediately following the Epiphany formulary and preceding the displaced *Missa de Dominica I post Epiphaniam*, *In excelso throno*, printed pp. 40–42 for the ferias of the ensuing week). Units 266 (Septuagesima Tract `Heb 10:5–7`) and 267 (Paschal Alleluia `Prov 8:34; Col 3:3`) are votive-Mass substitutes not used on 10 January 2027.
- **Controlling facsimile witness:** `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf` (`https://media.churchmusicassociation.org/pdf/missale62.pdf`; SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`; `storage = "remote"`, `rights_status = "unresolved"` — visual collation control only; no PDF bytes tracked in Git).
- **Dated occurrence checked:** Sunday, **10 January 2027** (Epiphany of the Lord falls on Wednesday, 6 January 2027). Under `RG 17 b` (`AAS` 52 [1960], pp. 598–599), the Feast of the Holy Family is perpetually assigned to the First Sunday after the Epiphany with all the rights and privileges of the Sunday and **no commemoration of the Sunday** (*de dominica, proinde, nulla fit commemoratio*), reinforced by `RG 91` (row 14 above row 15), `RG 112 b–c` (`AAS` 52, p. 616), and the 1962 Missal p. 39 rubric. Because *Cum nostra hac aetate* (`AAS` 47 [1955], p. 220, tit. II nn. 11, 15) suppressed the Octave of the Epiphany and no universal sanctoral feast falls on 10 January, **all Masses on Sunday, 10 January 2027 carry a single Collect, Secret, and Postcommunion (zero commemorations)**.
  - **Season & Vestments:** *Tempus Epiphaniae* (`RG 72 b`, 6–13 January inclusive within *Tempus natalicium*, `RG 72`), white vestments (`RG 117–132`, *De coloribus paramentorum*, alongside `RG 72 b` and the 1962 calendar appointment).
  - **Variable Ordinary:** *Gloria Patri* retained (`RGMR 427–429`), *Gloria in excelsis* (`RGMR 431`), *Alleluia* *Vere tu es Rex absconditus*, *Credo* (`RGMR 475 a, c`), **Preface of the Epiphany** (`RGMR 485 b`, *tamquam de Tempore diebus a 7 ad 13 ianuarii*, explicitly appointed on 1962 p. 40; full text p. 285 n. 1074), **common *Communicantes*** with the 13 November 1962 St. Joseph clause (`AAS` 54 [1962], p. 873; 1962 Canon n. 1090, p. 302; `RGMR 501` — the proper Epiphany *Communicantes* is restricted *in festo tantum*, 6 January alone), common *Hanc igitur* (`RGMR 501`), *Ite, missa est* (`RGMR 507`), Last Gospel John 1:1–14 (`RGMR 509–510`).
- **Collation and public-domain antecedent basis (verified 2026-12-20):**
  1. **Three Composed Orations (units 262, 270, 272) — 1962 CMAA page-image verified:** `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-holy-family-orations` (verified 2026-09-03), paired under `17 U.S.C. § 103(b)` with the registered pre-1931 public-domain antecedent **Tours Mame 1922** (`holy-family-orations`, printed pp. 500, 502; PDF pp. 614, 616 — 1862 Pustet predates the 1893/1921 feast) and Triptych editorial projection passages (`holy-family-{collect,secret,postcommunion}`).
  2. **Epiphany Preface & Common *Communicantes*:** Epiphany Preface Latin verified word-for-word against 1962 n. 1074 (p. 285) via **Tours Mame 1922** (`coldrev-1962-ordinary-praefatio-de-epiphania`, p. 330). Common *Communicantes* body verified via **Tours Mame 1922** (`english-completion-20261030-ordinary-communicantes-common`, p. 341, printing `Genitricis` and `Per eumdem`) together with the 1962 typical edition page-image collation (`canon-communicantes`, p. 302 n. 1090, `Genetricis` and `Per eundem`, embodying the 13 November 1962 St. Joseph insertion `AAS` 54 [1962], p. 873).
  3. **Seven Scriptural Proper Bodies (units 261, 263, 264, 265, 268, 269, 271):** Verified across the Clementine Vulgate (`ebible-latvuc`), `src/sources/calendars/roman-1962/propers.yaml`, and the Latin column of tracked Lasance and Walsh 1945 (`new-roman-missal-text-80b34759`, pp. 178–181, 196–197), normalized to 1962 consonantal `i` and `ae` orthography. **Offline control boundary disclosed:** Because the remote CMAA 1962 PDF is not cached locally, fresh local page-image inspection of the seven scriptural bodies was not re-run in this session.

---

## 2. Lawful English Study-Text Witnesses

1. **Orations and Epiphany Preface:** Fr. F. X. Lasance and Fr. Francis Augustine Walsh, O.S.B., *The New Roman Missal in Latin and English* (New York: Benziger Brothers, revised 1945; U.S. public domain per `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`; printed pp. 179, 181–182, 800–801), quoted verbatim from the verified publication passages (retaining exact wording, capitalization, punctuation, and abbreviated conclusions `"Who livest."` and `"Through the same."`).
2. **Scriptural Elements:** Douay–Rheims Bible (Bishop Richard Challoner's revision, `edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`, Vulgate psalm numbering: Ps. 26, Ps. 83), quoted verbatim at the underlying biblical verses, with every liturgical adaptation disclosed beside the Latin.

---

## 3. Complete Appointed Formulary in Liturgical Order

### 1. Introit (`introit`) — Prov. 23:24–25 (adapted); Ps. 83:2–3a (Heb. 84:2–3a)
- **1962 locus:** Printed p. 39 / PDF p. 120, marginal unit 261.
- **Latin (harmonized to 1962 orthography):**
  > Exsultat gaudio pater Iusti, gaudeat pater tuus et mater tua, et exsultet quae genuit te. *Ps.* Quam dilecta tabernacula tua, Domine virtutum! concupiscit, et deficit anima mea in atria Domini. *V.* Gloria Patri, et Filio, et Spiritui Sancto. Sicut erat in principio, et nunc, et semper, et in saecula saeculorum. Amen. — *Repetition of antiphon Exsultat gaudio... genuit te.*
- **Liturgical adaptations:** Omits Vulgate `Prov. 23:24b` (*qui sapientem genuit, laetabitur in eo*), keeping *genuit* exclusively for the Virgin Mother (*quae genuit te*) rather than St. Joseph; psalm verse stops after `Ps. 83:3a` (*in atria Domini*), omitting v. 3b (*cor meum et caro mea exsultaverunt in Deum vivum*). Note Lasance 1945 (pp. 178–179) contains a typographical error printing `Ps. 82, 2, 3` for `Ps. 83, 2–3`. *Gloria Patri* retained (`RGMR 427–429`), followed by *Kyrie* and *Gloria in excelsis* (`RGMR 431`).
- **English biblical study text (Douay–Rheims, Challoner, underlying verses Prov. 23:24–25 and Ps. 83:2–3):**
  > *Prov. 23:24–25:* The father of the just rejoiceth greatly: he that hath begotten a wise son, shall have joy in him. Let thy father and thy mother be joyful, and let her rejoice that bore thee.
  > *Ps. 83:2–3 (Verse):* How lovely are thy tabernacles, O Lord of hosts! my soul longeth and fainteth for the courts of the Lord. My heart and my flesh have rejoiced in the living God.

### 2. Collect (`collect`) — Composed Roman Oration
- **1962 locus:** Printed p. 39 / PDF p. 120, marginal unit 262 (`temporal-holy-family-orations`, page-image verified 2026-09-03; corroborated in Tours Mame 1922 p. 500).
- **Latin (1962 page-image verified, harmonized to 1962 `i` orthography):**
  > Domine Iesu Christe, qui, Mariae et Ioseph subditus, domesticam vitam ineffabilibus virtutibus consecrasti: fac nos, utriusque auxilio, Familiae sanctae tuae exemplis instrui; et consortium consequi sempiternum: Qui vivis et regnas cum Deo Patre in unitate.
- **Conclusion rule:** Addresses Christ directly (`RG 115 d`: *Qui vivis et regnas cum Deo Patre in unitate*). Sole Collect on 10 January 2027 (`RG 17 b`, `112 b–c`).
- **Historical English study text (Lasance and Walsh, *The New Roman Missal*, 1945, p. 179, verbatim):**
  > O Lord Jesus Christ, Who, in the days of Thy subjection to Mary and Joseph, didst consecrate home life by ineffable acts of virtue; by the intercession of Thy holy Mother and of Thy foster-Father, make us so to profit by the example they with Thee have set us, that we may be counted members of Thy household for evermore. Who livest.

### 3. Epistle (`epistle`) — Col. 3:12–17
- **1962 locus:** Printed p. 39 / PDF p. 120, marginal unit 263 (`Lectio Epistolae beati Pauli Apostoli ad Colossenses`, shared with the Fifth Sunday after the Epiphany).
- **Latin (harmonized to 1962 orthography):**
  > Fratres: Induite vos sicut electi Dei, sancti, et dilecti, viscera misericordiae, benignitatem, humilitatem, modestiam, patientiam: supportantes invicem, et donantes vobismetipsis, si quis adversus aliquem habet querelam: sicut et Dominus donavit vobis, ita et vos. Super omnia autem haec, caritatem habete, quod est vinculum perfectionis: et pax Christi exsultet in cordibus vestris, in qua et vocati estis in uno corpore: et grati estote. Verbum Christi habitet in vobis abundanter, in omni sapientia, docentes, et commonentes vosmetipsos, psalmis, hymnis, et canticis spiritualibus, in gratia cantantes in cordibus vestris Deo. Omne, quodcumque facitis in verbo aut in opere, omnia in nomine Domini Iesu Christi, gratias agentes Deo et Patri per Iesum Christum.
- **Liturgical adaptations:** Inserts liturgical *Fratres:*, omits Vulgate *ergo* ("therefore"), and replaces the closing pronoun *per ipsum* ("by him") with the explicit name *per Iesum Christum* (rendered in Lasance 1945 p. 197 as "through Jesus Christ our Lord").
- **English biblical study text (Douay–Rheims, Challoner, Col. 3:12–17):**
  > Put ye on therefore, as the elect of God, holy and beloved, the bowels of mercy, benignity, humility, modesty, patience: Bearing with one another and forgiving one another, if any have a complaint against another. Even as the Lord hath forgiven you, so do you also. But above all these things have charity, which is the bond of perfection. And let the peace of Christ rejoice in your hearts, wherein also you are called in one body: and be ye thankful. Let the word of Christ dwell in you abundantly: in all wisdom, teaching and admonishing one another in psalms, hymns and spiritual canticles, singing in grace in your hearts to God. All whatsoever you do in word or in work, do all in the name of the Lord Jesus Christ, giving thanks to God and the Father by him.

### 4. Gradual (`gradual`) — Ps. 26:4a (Heb. 27:4a); Ps. 83:5 (Heb. 84:5)
- **1962 locus:** Printed p. 39 / PDF p. 120, marginal unit 264.
- **Latin:**
  > Unam petii a Domino, hanc requiram, ut inhabitem in domo Domini omnibus diebus vitae meae. *V.* Beati, qui habitant in domo tua, Domine: in saecula saeculorum laudabunt te.
- **Liturgical adaptations:** Truncates `Ps. 26:4` after *omnibus diebus vitae meae* (omitting *ut videam voluptatem Domini, et visitem templum eius*) and pairs it directly with `Ps. 83:5`, echoing the Introit's psalm.
- **English biblical study text (Douay–Rheims, Challoner, underlying verses Ps. 26:4 and Ps. 83:5):**
  > *Ps. 26:4 (Respond):* One thing I have asked of the Lord, this will I seek after; that I may dwell in the house of the Lord all the days of my life. That I may see the delight of the Lord, and may visit his temple.
  > *Ps. 83:5 (Verse):* Blessed are they that dwell in thy house, O Lord: they shall praise thee for ever and ever.

### 5. Alleluia (`alleluia`) — Is. 45:15 (adapted)
- **1962 locus:** Printed p. 39 / PDF p. 120, marginal unit 265 (votive units 266–267 omitted on 10 January 2027).
- **Latin:**
  > Alleluia, alleluia. *V.* Vere tu es Rex absconditus, Deus Israel Salvator. Alleluia.
- **Liturgical adaptations:** Substitutes ***Rex*** ("King") for Vulgate ***Deus*** (*Vere tu es Deus absconditus*), proclaiming the hidden King of Nazareth during Epiphanytide.
- **English biblical study text (Douay–Rheims, Challoner, underlying verse Is. 45:15):**
  > Verily thou art a hidden God, the God of Israel the saviour.

### 6. Gospel (`gospel`) — Luke 2:42–52
- **1962 locus:** Printed p. 40 / PDF p. 121, marginal unit 268 (`Sequentia sancti Evangelii secundum Lucam`, followed by *Credo*, `RGMR 475 a, c`).
- **Latin (harmonized to 1962 orthography):**
  > Cum factus esset Iesus annorum duodecim, ascendentibus illis Ierosolymam secundum consuetudinem diei festi, consummatisque diebus, cum redirent, remansit puer Iesus in Ierusalem, et non cognoverunt parentes eius. Existimantes autem illum esse in comitatu, venerunt iter diei, et requirebant eum inter cognatos et notos. Et non invenientes, regressi sunt in Ierusalem, requirentes eum. Et factum est, post triduum invenerunt illum in templo sedentem in medio doctorum, audientem illos, et interrogantem eos. Stupebant autem omnes, qui eum audiebant, super prudentia et responsis eius. Et videntes admirati sunt. Et dixit mater eius ad illum: Fili, quid fecisti nobis sic? ecce pater tuus et ego dolentes quaerebamus te. Et ait ad illos: Quid est quod me quaerebatis? nesciebatis quia in his, quae Patris mei sunt, oportet me esse? Et ipsi non intellexerunt verbum, quod locutus est ad eos. Et descendit cum eis, et venit Nazareth: et erat subditus illis. Et mater eius conservabat omnia verba haec in corde suo. Et Iesus proficiebat sapientia, et aetate, et gratia apud Deum et homines.
- **Liturgical adaptations:** Omits Vulgate opening *Et* and supplies the explicit subject *Iesus* (*Cum factus esset Iesus annorum duodecim*, without *In illo tempore:*).
- **English biblical study text (Douay–Rheims, Challoner, Luke 2:42–52):**
  > And when he was twelve years old, they going up into Jerusalem, according to the custom of the feast, And having fulfilled the days, when they returned, the child Jesus remained in Jerusalem. And his parents knew it not. And thinking that he was in the company, they came a day's journey and sought him among their kinsfolks and acquaintance. And not finding him, they returned into Jerusalem, seeking him. And it came to pass, that, after three days, they found him in the temple, sitting in the midst of the doctors, hearing them and asking them questions. And all that heard him were astonished at his wisdom and his answers. And seeing him, they wondered. And his mother said to him: Son, why hast thou done so to us? Behold thy father and I have sought thee sorrowing. And he said to them: How is it that you sought me? Did you not know that I must be about my father's business? And they understood not the word that he spoke unto them. And he went down with them and came to Nazareth and was subject to them. And his mother kept all these words in her heart. And Jesus advanced in wisdom and age and grace with God and men.

### 7. Offertory (`offertory`) — Luke 2:22b (adapted)
- **1962 locus:** Printed p. 40 / PDF p. 121, marginal unit 269.
- **Latin (harmonized to 1962 orthography):**
  > Tulerunt Iesum parentes eius in Ierusalem, ut sisterent eum Domino.
- **Liturgical adaptations:** Drops the opening purification clause (*Et postquam impleti sunt dies purgationis eius secundum legem Moysi*) and replaces Vulgate *tulerunt illum* with *Tulerunt Iesum parentes eius*, reaching back twelve years from the Temple finding to the Presentation.
- **English biblical study text (Douay–Rheims, Challoner, underlying verse Luke 2:22):**
  > And after the days of her purification, according to the law of Moses, were accomplished, they carried him to Jerusalem, to present him to the Lord:

### 8. Secret (`secret`) — Composed Roman Oration
- **1962 locus:** Printed p. 40 / PDF p. 121, marginal unit 270 (`temporal-holy-family-orations`, page-image verified 2026-09-03; corroborated in Tours Mame 1922 p. 502).
- **Latin (1962 page-image verified, harmonized to 1962 `i` orthography):**
  > Placationis hostiam offerimus tibi, Domine, suppliciter deprecantes: ut, per intercessionem Deiparae Virginis cum beato Ioseph, familias nostras in pace et gratia tua firmiter constituas. Per eundem Dominum nostrum Iesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate.
- **Conclusion rule:** Addresses the Father (`RG 115 b`). Sole Secret on 10 January 2027.
- **Historical English study text (Lasance and Walsh, *The New Roman Missal*, 1945, p. 181, verbatim):**
  > To appease Thee, O Lord, we offer the Victim of Salvation, humbly beseeching Thee that, through the prayers of the Virgin Mother of God and of St. Joseph, Thou wouldst establish our households in Thy peace and favor. Through the same.

### 9. Communion (`communion`) — Luke 2:51a (adapted)
- **1962 locus:** Printed p. 40 / PDF p. 121, marginal unit 271.
- **Latin (harmonized to 1962 orthography):**
  > Descendit Iesus cum eis, et venit Nazareth, et erat subditus illis.
- **Liturgical adaptations:** Omits Vulgate *Et*, supplies *Iesus*, and ends at *subditus illis* (omitting v. 51b on Mary keeping all these words in her heart).
- **English biblical study text (Douay–Rheims, Challoner, underlying verse Luke 2:51):**
  > And he went down with them and came to Nazareth and was subject to them. And his mother kept all these words in her heart.

### 10. Postcommunion (`postcommunion`) — Composed Roman Oration
- **1962 locus:** Printed p. 40 / PDF p. 121, marginal unit 272 (`temporal-holy-family-orations`, page-image verified 2026-09-03; corroborated in Tours Mame 1922 p. 502).
- **Latin (1962 page-image verified, harmonized to 1962 `i` orthography):**
  > Quos caelestibus reficis sacramentis, fac, Domine Iesu, sanctae Familiae tuae exempla iugiter imitari: ut, in hora mortis nostrae, occurrente gloriosa Virgine Matre tua cum beato Ioseph; per te in aeterna tabernacula recipi mereamur: Qui vivis et regnas cum Deo Patre in unitate.
- **Conclusion rule:** Addresses Christ directly (`RG 115 d`). Sole Postcommunion on 10 January 2027.
- **Historical English study text (Lasance and Walsh, *The New Roman Missal*, 1945, pp. 181–182, verbatim):**
  > Do Thou, O Lord, bring us whom Thou hast refreshed with heavenly mysteries to imitate the example of Thy holy Family, that at the hour of our death, with the Virgin Mother and blessed Joseph at hand, we may be received by Thee into our everlasting home. Who livest.

---

## 4. Variable Ordinary: Epiphany Preface and Common *Communicantes* (1962)

- **Preface of the Epiphany (1962 p. 40 appointment; `RGMR 485 b`, 7–13 January; 1962 p. 285 n. 1074; Tours Mame 1922 p. 330):**
  > Vere dignum et iustum est, aequum et salutare, nos tibi semper et ubique gratias agere: Domine sancte, Pater omnipotens, aeterne Deus: Quia, cum Unigenitus tuus in substantia nostrae mortalitatis apparuit, nova nos immortalitatis suae luce reparavit. Et ideo cum Angelis et Archangelis, cum Thronis et Dominationibus, cumque omni militia caelestis exercitus, hymnum gloriae tuae canimus, sine fine dicentes:
- **Lasance and Walsh 1945 English (printed pp. 800–801, verbatim):**
  > IT IS truly meet and just, right and salutary, that we should always, and in all places, give thanks to Thee, O holy Lord, Father almighty, eternal God: because Thine only-begotten Son appearing in our mortal nature hath restored it by the shedding upon us of that new and immortal light which is His very own. And therefore with the angels and archangels, with the thrones and dominations and with all the array of the heavenly host, we sing a hymn to Thy glory and unceasingly repeat:
- **Common *Communicantes* with St. Joseph (1962 Canon n. 1090, p. 302; `AAS` 54 [1962], p. 873; `RGMR 501`; common body corroborated in Mame 1922 p. 341):**
  > Communicantes, et memoriam venerantes, in primis gloriosae semper Virginis Mariae, Genetricis Dei et Domini nostri Iesu Christi: sed et beati Ioseph, eiusdem Virginis Sponsi, et beatorum Apostolorum ac Martyrum tuorum, Petri et Pauli, Andreae, Iacobi, Ioannis, Thomae, Iacobi, Philippi, Bartholomaei, Matthaei, Simonis et Thaddaei: Lini, Cleti, Clementis, Xysti, Cornelii, Cypriani, Laurentii, Chrysogoni, Ioannis et Pauli, Cosmae et Damiani: et omnium Sanctorum tuorum; quorum meritis precibusque concedas, ut in omnibus protectionis tuae muniamur auxilio. Per eundem Christum Dominum nostrum. Amen.
