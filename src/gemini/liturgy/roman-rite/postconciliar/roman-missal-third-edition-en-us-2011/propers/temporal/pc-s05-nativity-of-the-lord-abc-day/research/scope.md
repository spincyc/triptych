# Research Scope and Evidence Audit — The Nativity of the Lord: Mass during the Day (`PC-S05-ABC-DAY`)

## 1. Publication Mode, Context Verification, and Ownership Boundaries

- **Target identity:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-day` (`PC-S05` / `PC-S05-ABC-DAY`, *In Nativitate Domini: Ad Missam in die*, U.S. Lectionary No. 16; civil date **Friday, 25 December 2026**; target homily audience `adult parish assembly`).
- **Publication mode:** Standard postconciliar three-document mode (`appointed_text_completeness = "rights-limited"`, derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Context and calendar verification:** Verified against `src/sources/calendars/postconciliar/{propers.yaml, rubrics.yaml}`, `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json`, verified NUALC/IGMR/GIRM/CIC/OLM passage records, USCCB *Liturgical Calendar 2027* (`christmas-handbook-pc-christmas-time-2026-2027`, artifact pp. 15–17), and the canonical shared Missal formulary owner (`shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`). All 13 ordered text-bearing variable element keys (including both `gospel-long` and `gospel-short`) are synchronized across `context.md`, `instance/manifest.md`, `propers/verified.md`, `chronology-inputs.toml`, and `proper-components.toml`.
- **Rights restraint:** No ICEL 2010/2011 *Roman Missal* English, no CCD/USCCB *Lectionary for Mass* (NAB/NABRE) English, no GIA/Conception Abbey Revised Grail psalmody, and no withheld modern Latin prayer bodies (*Deus, qui humanae substantiae dignitatem*, *Oblatio tibi sit, Domine*, Prefaces of the Nativity I–III, EP I proper *Communicantes*, Solemn Blessing n. 2) are reproduced, reconstructed, or closely paraphrased. Collated public-domain Latin is printed strictly for the four `permitted` units (*Puer natus est nobis*, *Dies sanctificatus*, *Viderunt omnes fines terrae*, and *Praesta, misericors Deus*), whose Missal edition collation and witness page locators are owned exclusively by `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`. Study English for Scripture is drawn strictly from **Douay–Rheims (Challoner)** with the standing non-proclaimed notice; historical English antecedents from Lasance 1945 (pp. 144–146) are explicitly labeled historical antecedents and never ICEL.

---

## 2. Scriptural Textual, Versification, and Boundary Controls

All appointed biblical passages (`Is 9:5 [Vg. 6]`, `Is 52:7–10`, `Ps 98 [Vg. 97]:1–6`, `Heb 1:1–6`, `Jn 1:1–18` and `Jn 1:1–5, 9–14`, `Ps 98 [Vg. 97]:3`) were read directly in tracked Douay–Rheims (Challoner) and Clementine Vulgate JSON/TSV witnesses, cross-checked against Brenton's English Septuagint (`Is 9:5`, `Is 52:7–10`, `Ps 97:1–6`), the Revised Version of 1895 (MT/critical-Greek comparative witness across all four books), Robinson–Pierpont Byzantine Greek (`JOH.csv`, including inline critical markers), and the verified Psalter numbering concordance (`psalm-numbering-ee3c7757`).

| Element & Appointed Locus | Versification / Structural Cut | Verified Textual & Translational Findings (Checked Artifacts) |
| :--- | :--- | :--- |
| **Entrance Antiphon** (`Is 9:5` [Vg./DR `9:6`]) | One-verse offset between Heb./Missal `9:5` and Vg./DR/RV `9:6`. | Collated Latin (*Puer natus est nobis ... magni consilii Angelus*) draws its final title from LXX (`μεγάλης βουλῆς ἄγγελος`, Brenton `Is 9:5`: *"Messenger of great counsel"*) and Old Latin, whereas MT/Vulgate/DR `9:6` enumerates six royal titles (*Wonderful, Counsellor, God the Mighty, Father of the world to come, Prince of Peace*). |
| **First Reading** (`Is 52:7–10`) | 1:1 Vg./DR/MT/RV alignment; continuous 4 verses. | Brenton LXX v. `7` reads *"as a season of beauty upon the mountains"* (Greek `ὥρα`, *"springtime/season"*), whereas MT/Vulgate/DR reads *"How beautiful upon the mountains are the feet of him that bringeth good tidings."* V. `10` (*"prepared his holy arm in the sight of all the Gentiles: and all the ends of the earth shall see the salvation of our God"*) matches `Ps 98 [Vg. 97]:1, 3` word for word. |
| **Responsorial Psalm** (`Ps 98 [Vg. 97]:1, 2–3ab, 3cd–4, 5–6`) | Verified in `psalm-numbering-ee3c7757`: Heb. `Ps 98` = Vg. `Ps 97`, **zero verse offset** (1:1 alignment across vv. `1–6`; Vulgate v. `1` prefixes `Psalmus ipsi David.`). | Vulgate/DR v. `3` reads `omnes termini terrae`, while the Roman Psalter and liturgical Communion Antiphon (*Viderunt omnes fines terrae*) agree with Vulgate `Is 52:10` (`omnes fines terrae`). V. `6` pairs hammered metal trumpets (`tubis ductilibus`) and the voice of the horn (`voce tubae corneae`). |
| **Second Reading** (`Heb 1:1–6`) | 1:1 Vg./DR/RV alignment; continuous 6-verse opening period. | Greek `πολυμερῶς καὶ πολυτρόπως` (*multifariam multisque modis*, v. 1); `ἀπαύγασμα τῆς δόξης καὶ χαρακτὴρ τῆς ὑποστάσεως αὐτοῦ` (*splendor gloriae, et figura substantiae ejus*, v. 3); and the royal/angelic catena (`Ps 2:7`, `2 Sam 7:14`, `Deut 32:43 LXX / Ps 96 [97]:7`, vv. 5–6). |
| **Gospel: Longer (`Jn 1:1–18`) & Shorter (`Jn 1:1–5, 9–14`)** | 1:1 Vg./DR/RP/RV alignment. Shorter form (*brevior*) omits `vv. 6–8` and `vv. 15–18`. | **(a) vv. 3–4 punctuation:** Vulgate/DR `sine ipso factum est nihil, quod factum est. In ipso vita erat` vs. patristic `quod factum est, in ipso vita erat` (Augustine *Tract.* 1.16–17). **(b) v. 13:** plural `ex sanguinibus` (`ἐξ αἱμάτων`). **(c) v. 14:** `ἐσκήνωσεν` (*"tabernacled"*, Vulgate *habitavit in nobis*). **(d) v. 16:** Byzantine `Καὶ ἐκ` / Vulgate `Et de` vs. critical `Ὅτι ἐκ`. **(e) v. 18:** Byzantine/Vulgate/DR `ὁ μονογενὴς υἱός` (*unigenitus Filius*) vs. Alexandrian/critical `μονογενὴς θεός` (*"only-begotten God"*, attested and expounded by St. Cyril of Alexandria). |

---

## 3. Bounded Formulary and Fragment Discovery Audit

### 3.1 Formulary Sweep (`commentary-work-index formulary`) and Liturgical Commentator Scope
- Executed `tools/tpt commentary-work-index formulary --calendar postconciliar --mass nativity --json`.
- **Result:** **40 loci compared on elements; 0 listed matches, 0 structural matches.** No indexed liturgical commentary matches the post-1969 *In Nativitate Domini* formulary as a whole.
- **Liturgical commentator element boundary — Bl. Alfredo Ildefonso Schuster (*The Sacramentary*, Vol. 1, trans. Levelis-Marke, 1924):** Exact heading inspected in tracked artifact `isidore-machine-text-e78f3515`: **"The Third Mass—in Daylight. Station at St Mary Major (at St Peter's)"** (**pp. 373–377** overall; proper commentary **pp. 375–377**; **p. 378 begins St. Stephen the Protomartyr**). Schuster is cited strictly on elements genuinely shared with `PC-S05-ABC-DAY`:

| Schuster Element (*Sacramentary* Vol. 1, pp. 375–377) | Relation to `PC-S05-ABC-DAY` | Treatment in This Study |
| :--- | :--- | :--- |
| **Introit** (`Is 9:6`, *Puer natus*, p. 375) | **Matched** (`entrance-antiphon`) | Cited strictly on shared *Puer natus* (Babe as eternal Creator, divine monarchy on his shoulder, envoy of the Trinity). |
| **Collect** (*Concede, quaesumus, omnipotens Deus*, p. 375) | **Differs** (postconciliar appoints *Deus, qui humanae substantiae dignitatem*) | Excluded (never imported). |
| **First Reading** (absent in 1924 Missal) | **Differs** (postconciliar adds `Is 52:7–10`) | Not in Schuster. |
| **Lesson / Epistle** (`Heb 1:1–12`, p. 376) | **Partial / differs** (`PC-S05-ABC-DAY` stops at `Heb 1:1–6`) | Excluded to avoid importing `vv. 7–12`. |
| **Gradual** (`Ps 97`, p. 376) | **Differs in form** (postconciliar appoints Responsorial Psalm `Ps 98:1, 2–3ab, 3cd–4, 5–6`) | Excluded as Gradual; `Ps 98` expounded via Augustine and Bellarmine. |
| **Alleluia** (*Dies sanctificatus*, p. 376) | **Matched** (`gospel-acclamation`) | Cited strictly on shared *Dies sanctificatus* (Eastern "Festival of the Holy Lights"). |
| **Gospel** (`Jn 1:1–14`, pp. 376–377) | **Partial / shorter** (`PC-S05-ABC-DAY` appoints `Jn 1:1–18` long and `Jn 1:1–5, 9–14` short) | Expounded via Fathers (Chrysostom, Cyril, Augustine, Leo) covering both forms. |
| **Offertory & Secret** (`Ps 88`, *Oblata, Domine, munera*, p. 377) | **Differs** (postconciliar appoints *Oblatio tibi sit, Domine*) | Excluded (never imported). |
| **Communion** (`Ps 97:3`, *Viderunt omnes*, p. 377) | **Matched** (`communion-antiphon`) | Cited strictly on shared *Viderunt omnes* (Redemption wrought upon Calvary in sight of the whole world). |
| **Post-Communion** (*Praesta, quaesumus, omnipotens Deus*, p. 377) | **Closely parallel petition** (postconciliar restores Verona *Praesta, misericors Deus* with the same author-of-divine-birth / giver-of-immortality petition) | Cited with explicit note of the opening invocation shift (*quaesumus, omnipotens* vs. *misericors*). |
| **Last Gospel** (not in postconciliar Mass) | **Differs** | Excluded (never imported). |

### 3.2 Already-Admitted Overlapping Catena Fragments & Inspected Primary Witnesses
Direct primary-extent scans of `src/sources/commentary/fragment-loci/{Is,Ps,Heb,John}.yaml` and tracked works in `src/sources/works/` verified the following primary corpus (zero AI-translated `2026-sophia-scriptura-claude` editions cited; only human public-domain translations and original Greek/Latin editions):
- **St. Jerome** (*Father*): *Commentarii in Isaiam* III on `Is 9:6` (`passage.jerome.commentarii-in-isaiam.2026-sophia-scriptura-pl24-latin.3-9-6`) and XIV on `Is 52:7–10` (`14-52-7`, `14-52-9`) — explicitly linking `Is 9:6`, `Is 52:7–10`, `Ps 97:1`, `Heb 1:1`, and `Jn 1:1, 14`!
- **St. Cyril of Alexandria** (*Father*): *Commentarius in Isaiam* I.5 (`Is 9:6`) & V.1 (`Is 52:7–10`, PG 70 Greek — explicitly linking `Is 52:7–10` to `Heb 1:1–2` and `Ps 97:1`); *Commentary on John* Book I (`2026-sophia-scriptura-pg73-74-greek` passages `book-01-john-01-01a`, `book-01-john-01-14-15`, `book-01-john-01-18` — linking `Jn 1:1` to `Heb 1:3` and expounding `Μονογενῆ Θεόν` at `Jn 1:18`); *Second Letter to Nestorius* (NPNF II.14 checked passage).
- **St. John Chrysostom** (*Father*): *Homilies on Hebrews* 1–3 (`1889-gardiner-ccel` passages `homily-1`, `homily-2`, `homily-3`); *Homilies on the Gospel of John* 2, 3, 6, 7, 11, 12, 13, 15 (NPNF I.14 `ccel-text-e26f55f8` + PG 59 Greek passages `homily-02`..`homily-15`).
- **St. Augustine of Hippo** (*Father*): *Tractates on the Gospel of John* 1, 2, 3 (NPNF I.7 `ccel-text-266502c9`, trans. John Gibb + checked passage `christmas-handbooks-augustine-tractate-2.16`); *Expositions on the Psalms*, Psalm 97 [Heb. 98], §§1–6 (`1888-oxford-coxe` passages `psalm-97-coxe-1`, `-2`, `-3` + NPNF I.8 artifact `ccel-npnf108-text-d6841950` for §§4–6).
- **St. Leo the Great** (*Father*): *Sermons on the Nativity* 21, 22, 23, 24, 26 & *Epistula 28 (Tome to Flavian)* (NPNF II.12 `ccel-text-7bb1db6e`, trans. Charles Lett Feltoe + checked passages `leo-sermo-21.3`, `christmas-handbooks-leo-sermo-26.1..2`, `christmas-handbooks-leo-epistula-28.4`).
- **St. Athanasius of Alexandria** (*Father*): *De Incarnatione Verbi* 8.1–3, 54.2–3 (NPNF II.4, trans. Archibald Robertson, checked passages).
- **St. Gregory of Nazianzus** (*Father*): *Oration 38 (On the Theophany)* §13 (Browne & Swallow 1894 + NPNF II.7 checked passage).
- **St. Robert Bellarmine** (*Doctor*): *Commentary on the Book of Psalms*, Psalm 97 [Heb. 98], Explanations 1–3, 5–6, 7–9 (`2026-09-05-osullivan-ecatholic2000` passages `psalm-97-explanation-1`, `-2`, `-3` + tracked artifact `historical-text-357551e1` for Explanations 4–9).
- **St. Bernard of Clairvaux** (*Doctor*): *Homiliae super "Missus est"* III.14 (Luddy 1921, pp. 110–111, `3.14`).
- **St. Gregory the Great** (*Father*): *Homiliae in Evangelia* VIII.1 (Bute 1908 checked passage on the three Christmas Masses).
- **Supporting non-carrying liturgical witness:** **Bl. Alfredo Ildefonso Schuster** (`blessed`; *The Sacramentary* Vol. 1, pp. 375–377 — cited strictly on genuinely shared elements *Puer natus*, *Dies sanctificatus*, *Viderunt omnes*, and the parallel Post-Communion petition).

---

## 4. Standing, Authority, and Censure Safeguards (`author-standing-v1.toml`)

- **Eligible carrying authors (all `father` or `doctor`, uncensured):** **John Chrysostom**, **Cyril of Alexandria**, **Augustine of Hippo**, **Leo the Great**, **Athanasius of Alexandria**, **Gregory of Nazianzus**, **Jerome**, **Robert Bellarmine**, **Bernard of Clairvaux**, **Gregory the Great**.
- **Supporting non-carrying witness:** **Alfredo Ildefonso Schuster** (`blessed`, strictly paired with Fathers/Doctors on genuinely shared liturgical elements).
- **Censured writers:** Neither Origen nor Theodoret of Cyrus is cited in this study; all exegetical and textual claims rest strictly on uncensured Fathers, Doctors, and orthodox liturgical witnesses.
