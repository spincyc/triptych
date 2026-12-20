# Reception Scope and Corpus Survey: The Nativity of the Lord (*In Nativitate Domini*)

## 1. Survey Summary and Negative Index Result

- **Target Formulary:** *In Nativitate Domini* (1962 *Missale Romanum*, *Proprium de tempore*, pp. 17–22, unifying *Ad primam Missam in nocte*, *Ad secundam Missam in aurora* with Commemoration of St. Anastasia, and *Ad tertiam Missam in die*).
- **Liturgical Commentary Index Check:** `tools/commentary-work-index formulary --calendar roman-1962 --mass nativitate-domini-octave` returned `40 loci compared on their elements; 0 listed, 0 structural`. No indexed liturgical-commentary fragment is yet registered in the Catena edges table for these 33 elements; direct whole-feast liturgical commentaries (**Bl. Alfredo Ildefonso Schuster**, *The Sacramentary*, Vol. 1, pp. 361–377; **Dom Prosper Guéranger**, *The Liturgical Year*, Vol. 2: *Christmas I*, checked text; and **William Durandus**, *Rationale divinorum officiorum*, Book VI) were therefore inspected directly in `src/sources/works/` and bound with exact fingerprints in `research/source-bindings.toml`.
- **Patristic, Scholastic, and Biblical Corpora Searched Directly in `src/sources/`:**
  - *Gospel of Luke (2:1–20):* St. Gregory the Great (*Homiliae in Evangelia*, Hom. VIII, PL 76 Latin), St. Ambrose of Milan (*Expositio Evangelii secundum Lucam*, Book II, CSEL 32.4 Latin), St. Cyril of Alexandria (*Commentary on Luke*, Sermons I–II, Payne Smith 1859), St. Bede (*In Lucae Evangelium Expositio*, Book I on Luke 2:7, PL 92 checked Latin).
  - *Gospel of John (1:1–14):* St. Augustine of Hippo (*Tractatus in Ioannis Evangelium*, Tractates I–II, PL 35 Latin & NPNF1 Vol. 7), St. John Chrysostom (*Homilies on John*, Homilies II & XI, NPNF1 Vol. 14).
  - *Epistles to Titus (2:11–15; 3:4–7) and Hebrews (1:1–12):* St. John Chrysostom (*Homilies on Titus*, Hom. V, NPNF1 Vol. 13; *Homilies on Hebrews*, Homilies I–III, NPNF1 Vol. 14).
  - *Isaias (9:2, 6) and Zacharias (9:9):* St. Jerome (*Commentarii in Isaiam*, Book III, PL 24, cols. 125–127, 129–131 Latin; *Commentarii in Zachariam*, Book II, PL 25, cols. 1553–1556 Latin).
  - *Psalms (2, 88 [89], 92 [93], 95 [96], 97 [98], 109 [110], 117 [118]):* St. Augustine (*Enarrationes in Psalmos*, NPNF1 Vol. 8), St. Robert Bellarmine (*Explanatio in Psalmos*, O'Sullivan 1866, tracked `historical-text-357551e1`).
  - *Nativity Sermons and Systematic Theology:* St. Leo the Great (*Sermons* 21, 22, 23, 27 on the Nativity, NPNF2 Vol. 12, Feltoe), St. Augustine (*Sermones* 185.1 & 191.1, PL 38 checked Latin), St. Thomas Aquinas (*Summa Theologiae* III, q. 83, a. 2, ad 2 on the three Masses and threefold nativity; III, q. 1, arts. 1–2 on the fittingness of the Incarnation).

## 2. Passage-by-Passage Reception Matrix (All 33 Appointed Elements)

| Element Key | Text / Citation | Inspected Authorities & Exact Loci |
|---|---|---|
| `night-introit` | Ps. 2:7, 1 | Augustine (*Enarr. in Ps.* 2, §§ 1–6); Bellarmine (*Explanatio*, Ps. 2, vv. 1, 7); Chrysostom (*Hom. in Heb.* III on Heb. 1:5); Schuster (Vol. 1, pp. 363–364). |
| `night-collect` | *Deus, qui hanc sacratissimam noctem* | Schuster (Vol. 1, p. 364); Guéranger (*Christmas I*); Leo (*Sermo* 21, 22 on darkness dispelled). |
| `night-epistle` | Tit. 2:11–15 | Chrysostom (*Hom. on Titus* V, NPNF1 Vol. 13); Schuster (Vol. 1, pp. 364–365). |
| `night-gradual` | Ps. 109 (110):3, 1 | Augustine (*Enarr. in Ps.* 109, § 10); Bellarmine (*Explanatio*, Ps. 109, vv. 1, 3); Schuster (Vol. 1, p. 365). |
| `night-alleluia` | Ps. 2:7 | Augustine (*Enarr. in Ps.* 2, § 6); Bellarmine (*Explanatio*, Ps. 2, v. 7); Schuster (Vol. 1, p. 365). |
| `night-gospel` | Luke 2:1–14 | Gregory (*Hom. VIII in Evang.*, PL 76); Ambrose (*Exp. in Luc.* II, CSEL 32.4); Cyril (*Comm. on Luke* Serm. I–II); Bede (*In Lucam* I, Luke 2:7); Leo (*Serm.* 21, 22, 27). |
| `night-offertory` | Ps. 95 (96):11, 13 | Augustine (*Enarr. in Ps.* 95, §§ 11–15); Bellarmine (*Explanatio*, Ps. 95, vv. 11–13); Schuster (Vol. 1, p. 366). |
| `night-secret` | *Accepta tibi sit* (*sacrosancta commercia*) | Leo (*Serm.* 21, 22, 23 on sacred exchange); Schuster (Vol. 1, pp. 366–367); Guéranger (*Christmas I*). |
| `night-communion` | Ps. 109 (110):3 | Augustine (*Enarr. in Ps.* 109, § 10); Bellarmine (*Explanatio*, Ps. 109, v. 3); Schuster (Vol. 1, p. 367). |
| `night-postcommunion` | *Da nobis, quaesumus* (*consortium*) | Schuster (Vol. 1, p. 367); Leo (*Serm.* 21.3, 27.2 on consortship in divine nature). |
| `dawn-introit` | Is. 9:2, 6 + Luke 1:33; Ps. 92 (93):1 | Jerome (*In Isaiam* III, PL 24 on Is. 9:2, 6); Augustine (*Enarr. in Ps.* 92); Bellarmine (Ps. 92); Schuster (Vol. 1, pp. 369–370). |
| `dawn-collect` | *Da nobis, quaesumus* (light in mind & deed) | Schuster (Vol. 1, p. 370); Guéranger (*Christmas I*). |
| `dawn-collect-st-anastasia` | *Da, quaesumus* (St. Anastasia) | Schuster (Vol. 1, pp. 367–370 on Palatine basilica & Byzantine court); Guéranger (*Christmas I*). |
| `dawn-epistle` | Tit. 3:4–7 | Chrysostom (*Hom. on Titus* V, NPNF1 Vol. 13); Schuster (Vol. 1, pp. 370–371). |
| `dawn-gradual` | Ps. 117 (118):26, 27, 23 | Augustine (*Enarr. in Ps.* 117, §§ 17, 20–21); Bellarmine (*Explanatio*, Ps. 117, vv. 22–23, 26–27); Schuster (Vol. 1, p. 371). |
| `dawn-alleluia` | Ps. 92 (93):1 (Roman Psalter) | Augustine (*Enarr. in Ps.* 92, §§ 1–3); Bellarmine (*Explanatio*, Ps. 92, v. 1). |
| `dawn-gospel` | Luke 2:15–20 | Ambrose (*Exp. in Luc.* II, CSEL 32.4 on shepherds & Mary pondering); Cyril (*Comm. on Luke* Serm. II); Schuster (Vol. 1, p. 371). |
| `dawn-offertory` | Ps. 92 (93):1–2 | Augustine (*Enarr. in Ps.* 92, §§ 3–4); Bellarmine (*Explanatio*, Ps. 92, vv. 1–2). |
| `dawn-secret` | *Munera nostra* (*terrena substantia*) | Schuster (Vol. 1, pp. 371–372); Leo (*Serm.* 22, 23 on two natures); Cummiskey 1861 p. 76. |
| `dawn-secret-st-anastasia` | *Accipe, quaesumus* (St. Anastasia) | Schuster (Vol. 1, pp. 368–369, 372); Guéranger (*Christmas I*). |
| `dawn-communion` | Zach. 9:9 (adapted) | Jerome (*In Zachariam* II, PL 25 on Zach. 9:9); Schuster (Vol. 1, p. 372). |
| `dawn-postcommunion` | *Hujus nos, Domine* (*vetustas* repelled) | Schuster (Vol. 1, p. 372); Cummiskey 1861 p. 76 vs. Lasance 1945 p. 143. |
| `dawn-postcommunion-st-anastasia` | *Satiasti, Domine* (St. Anastasia) | Schuster (Vol. 1, pp. 368–369, 372). |
| `day-introit` | Is. 9:6 (Old Latin/LXX); Ps. 97 (98):1 | Jerome (*In Isaiam* III, PL 24 explaining LXX *Magni consilii Angelus* vs. Hebrew); Augustine (*Enarr. in Ps.* 97, § 1); Bellarmine (Ps. 97); Schuster (Vol. 1, p. 374). |
| `day-collect` | *Concede, quaesumus* (*vetusta servitus*) | Schuster (Vol. 1, p. 374); Leo (*Serm.* 22.3–4 on breaking Satan's yoke); Aquinas (ST III, q. 1, a. 2). |
| `day-epistle` | Heb. 1:1–12 | Chrysostom (*Hom. on Hebrews* I–III, NPNF1 Vol. 14); Schuster (Vol. 1, pp. 374–375). |
| `day-gradual` | Ps. 97 (98):3–4, 2 | Augustine (*Enarr. in Ps.* 97, §§ 2–4); Bellarmine (*Explanatio*, Ps. 97, vv. 2–4). |
| `day-alleluia` | *Dies sanctificatus* (composed) | Schuster (Vol. 1, p. 376, noting Byzantine origin); Guéranger (*Christmas I*, pp. 127, 141, 143–144). |
| `day-gospel` | John 1:1–14 | Augustine (*Tract. in Io.* I–II, PL 35 & NPNF1 Vol. 7; *Serm.* 185.1, 191.1); Chrysostom (*Hom. in Io.* II, XI, NPNF1 Vol. 14); Aquinas (ST III, q. 1, aa. 1–2; III, q. 83, a. 2, ad 2). |
| `day-offertory` | Ps. 88 (89):12, 15 | Augustine (*Enarr. in Ps.* 88, §§ 12–15); Bellarmine (*Explanatio*, Ps. 88, vv. 12, 15); Schuster (Vol. 1, p. 376). |
| `day-secret` | *Oblata, Domine, munera* | Schuster (Vol. 1, p. 376); Guéranger (*Christmas I*). |
| `day-communion` | Ps. 97 (98):3 | Augustine (*Enarr. in Ps.* 97, § 3); Bellarmine (*Explanatio*, Ps. 97, v. 3); Schuster (Vol. 1, p. 376). |
| `day-postcommunion` | *Praesta, quaesumus* (*auctor* / *largitor*) | Schuster (Vol. 1, p. 377); Aquinas (ST III, q. 83, a. 2, ad 2); Leo (*Serm.* 21, 27). |

## 3. Source-Handling and Witness Boundaries

1. **Human Public-Domain Translations vs. Direct Latin/Greek Translation:** Public-domain human English translations are quoted verbatim wherever held (`NPNF1` Vols. 7, 8, 13, 14; `NPNF2` Vol. 12; Payne Smith 1859; English Dominicans; O'Sullivan 1866; Burns Oates 1924; Duffy 1868). Where only Latin originals are held or checked (St. Gregory *Hom. VIII*, St. Ambrose *Exp. in Luc.* II, St. Bede *In Luc.* I, St. Augustine *Serm.* 185.1 & 191.1, St. Jerome *In Isaiam* III & *In Zachariam* II), English renderings are this study's own translation from the verified Latin. No AI-generated English translation (`sophia-scriptura-claude`) is quoted or relied upon.
2. **English Hand-Missal Witnesses:** Lasance/Walsh 1945 (pp. 137–146) supplies 10 orations plus the Day Alleluia; Cummiskey 1861 (pp. xxviii–xxx, 76) supplies the Dawn Secret (avoiding a project-created draft), the Dawn Postcommunion (avoiding Lasance's antecedent error on *"Whose miraculous birth"*), and the Nativity Preface (preserving *"with the thrones and dominations"* where Lasance omits *Thrones*); Lefebvre 1925 (pp. 59–60) supplies the proper *Communicantes* (preserving both *night* and *day* clauses).
3. **Author Standing (`author-standing-v1.toml`):** Every interpretive lane is carried by Fathers, Doctors, and/or Blessed (`Augustine of Hippo`, `John Chrysostom`, `Thomas Aquinas`, `Gregory the Great`, `Leo the Great`, `Cyril of Alexandria`, `Bede`, `Ambrose of Milan`, `Jerome`, `Robert Bellarmine`, `Alfredo Ildefonso Schuster`). Dom Prosper Guéranger (`servant-of-god`) and William Durandus (`ecclesiastical-writer`) serve strictly as supplemental historical-liturgical witnesses in Lane IV.
