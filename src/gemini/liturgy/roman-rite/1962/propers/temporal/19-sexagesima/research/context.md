# Liturgical Context — Sexagesima Sunday (*Dominica in Sexagesima*)

## 1. Dated Occasion and Calendar Position

- **Civil Date:** Sunday, 31 January 2027
- **Liturgical Day:** *Dominica in Sexagesima* (Sexagesima Sunday)
- **Liturgical Book:** *Missale Romanum* (editio typica, Vatican, 1962), *Proprium de tempore*, printed pp. 51–53 (CMAA facsimile artifact PDF pp. 132–134, marginal units 356–365); *Praefatio de Ssma Trinitate*, printed p. 293 (n. 1082); common *Communicantes* of the Canon, printed p. 302 (n. 1090).
- **Registry Key & Number:** `sexagesima`, registry `19` (`src/sources/calendars/roman-1962/propers.yaml`).
- **Calendar Scope:** Universal General Roman Calendar (no diocesan, national, or religious proper applied).
- **Rank:** Second-class Sunday (**II classis**, `RG 12`; Table of Precedence `RG 91` row 15).
- **Season:** *Tempus Septuagesimae* (pre-Lenten season running from First Vespers of Septuagesima Sunday to Ash Wednesday; `RG 74`), standing 56 days before Easter Sunday (28 March 2027).
- **Station:** ***Statio ad S. Paulum*** (Basilica of St. Paul outside the Walls on the Via Ostiensis), attested in the papal Gregorian *Hadrianum* (*In Sexagesima ad Sanctum Paulum*, H. A. Wilson, ed., 1915, pp. 25–26, fol. 28) and the site where St. Gregory the Great delivered *Homilia XV in Evangelia* on this day's Gospel.
- **Vestment Color:** **Violet** (`RG 128 b`).

## 2. Mechanical Calendar Lookup (`tools/calendar-days`)

Executed on 2026-12-29 via `tools/calendar-days day --calendar roman-1962 --date 2027-01-31 --json`:

```json
{"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-31","days":[{"appointed":null,"calendar":"roman-1962","candidates":[{"key":"sexagesima","name":"Sexagesima Sunday","origin":"temporal","rule":"Easter -56","section":"seasonal"},{"key":"s-ioannis-bosco-confessoris","name":"S. Ioannis Bosco Confessoris","origin":"fixed-date","rank":"III","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":null,"ranked":false,"season":"septuagesima","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
```

## 3. Occurrence Resolution (31 January 2027): Omission of St. John Bosco

On Sunday, 31 January 2027, two entries occur on the Universal General Roman Calendar:
1. ***Dominica in Sexagesima*** (`sexagesima`): a Sunday of the second class (`RG 12`), standing at **row 15** of the Table of Precedence (`RG 91`, AAS 52, pp. 610–612).
2. ***S. Ioannis Bosco Confessoris*** (`s-ioannis-bosco-confessoris`, fixed 31 January): a third-class feast (`III classis`), standing at **row 24** of the Table of Precedence (`RG 91`) and carrying only an ordinary commemoration (`RG 109–110`).

Resolution under the 1960 *Codex rubricarum* (`src/sources/calendars/roman-1962/rubrics.yaml`):
- **Winner:** *Dominica in Sexagesima* (row 15 outranks row 24).
- **Commemoration disposition:** Under **`RG 111 b`** (`RGMR 434`; AAS 52, pp. 615–616), on a second-class Sunday only one commemoration is permitted, and solely of a **second-class feast** (omitted if a privileged commemoration is due). Because St. John Bosco is a third-class feast carrying only an ordinary commemoration (`RG 109`), **St. John Bosco is omitted altogether without commemoration** in Mass on the Universal General Roman Calendar on 31 January 2027. Only a particular diocese, church, or Salesian house where St. John Bosco holds first- or second-class titular, patronal, or proper rank (`RG 91` rows 12 or 19) would follow its proper calendar.

## 4. Adjacent Pre-Lenten Sequence (Easter 28 March 2027)

Because Easter in 2027 falls on **28 March 2027**, *Tempus Septuagesimae* spans late January and early February:
- **Sunday, 17 January 2027:** *Dominica II post Epiphaniam* (II classis, green; final Sunday after Epiphany before Septuagesima).
- **Sunday, 24 January 2027:** *Dominica in Septuagesima* (II classis, violet; Easter minus 63 days; Station at St. Lawrence outside the Walls; *Gloria* and *Alleluia* cease).
- **Sunday, 31 January 2027:** ***Dominica in Sexagesima*** (II classis, violet; Easter minus 56 days; Station at St. Paul outside the Walls; St. John Bosco omitted per `RG 111 b`).
- **Tuesday, 2 February 2027:** *In Purificatione B. Mariae Virginis* (II classis, white; Candlemas).
- **Sunday, 7 February 2027:** *Dominica in Quinquagesima* (II classis, violet; Easter minus 49 days; Station at St. Peter's).
- **Wednesday, 10 February 2027:** *Feria IV Cinerum* (Ash Wednesday, I classis, violet; Lent begins).

## 5. Variable Ordinary and Ceremonial Summary (31 January 2027)

| Element | 1962 Rule | Citation |
|---|---|---|
| Prayers at the Foot of the Altar (*Judica me*) | Retained (Ps. 42:1–5 — the same psalm as today's Communion antiphon) | `RGMR 424–425` (omitted only from Passion Sunday) |
| *Gloria Patri* at Introit | Retained | `RGMR 427–429` |
| *Gloria in excelsis* | **Omitted** (*Te Deum* omitted in *Tempus Septuagesimae*) | `RGMR 431`; `RGBR 237–238` |
| Orations | Single oration (Collect, Secret, Postcommunion); no commemoration | `RG 111 b`; `RGMR 434` |
| Oration Conclusions | All three addressed to the Father: Collect and Secret print short cue *Per Dominum.*; Postcommunion visibly prints *Per Dominum nostrum.* (all expand to *Per Dominum nostrum Jesum Christum... Qui tecum*) | `RG 115 a`; 1962 pp. 51, 53 |
| *Alleluia* / Tract | ***Alleluia* omitted**; replaced by **Tract** (*Commovisti, Domine, terram*, Ps. 59:4, 6) | 1962 p. 52; `RGMR 471` |
| *Credo* | Said | `RGMR 475 a` (every Sunday) |
| Preface | ***Praefatio de Ssma Trinitate*** (explicit rubric printed at 1962 p. 53; full text p. 293, n. 1082) | 1962 p. 53; `RGMR 482–499` |
| *Communicantes* | **Common *Communicantes*** with 13 November 1962 St. Joseph insertion (1962 p. 302, n. 1090) | `RGMR 501`; AAS 54 (1962), p. 873 |
| Dismissal | ***Ite, missa est*** (Note on 1960 rubric revision: pre-1960 Missals such as Pustet 1862 p. 49 and Desclée 1889 p. 65 printed *Benedicamus Domino* whenever *Gloria* was omitted; under `RGMR 507` [AAS 52 (1960), pp. 680–681], *Ite, missa est* is said at every Mass, restricting *Benedicamus Domino* strictly to Holy Thursday evening and Masses followed by a procession!) | `RGMR 507` (AAS 52, pp. 680–681) |
| Last Gospel | John 1:1–14 (*In principio erat Verbum*) | `RGMR 509–510` |
| Ferial Repetition | This Mass formulary serves the ferias of Sexagesima week (omitting *Credo* and Tract per the ferial rubric) | `RGMR 299` (AAS 52, p. 648) |

## 6. Ten-Element Formulary Inventory

1. **Introit (`introit`):** *Exsurge, quare obdormis, Domine?* — Ps. 43 (44):23–26, v. 2 (adapted; 1962 p. 51, unit 356)
2. **Collect (`collect`):** *Deus, qui conspicis, quia ex nulla nostra actione confidimus* — composed Roman oration invoking the protection of the *Doctor gentium* (papal Gregorian *Hadrianum*, pp. 25–26, fol. 28; 1962 p. 51, unit 357)
3. **Epistle (`epistle`):** *Libenter suffertis insipientes* — 2 Cor. 11:19–33; 12:1–9 (1962 p. 52, unit 358)
4. **Gradual (`gradual`):** *Sciant gentes, quoniam nomen tibi Deus* — Ps. 82 (83):19, 14 (adapted & inverted; 1962 p. 52, unit 359)
5. **Tract (`tract`):** *Commovisti, Domine, terram* — Ps. 59 (60):4, 6 (adapted; *electi tui* for Vulgate *dilecti tui*; 1962 p. 52, unit 360)
6. **Gospel (`gospel`):** *Cum turba plurima convenirent* — Luke 8:4–15 (Parable of the Sower; 1962 p. 53, unit 361)
7. **Offertory (`offertory`):** *Perfice gressus meos in semitis tuis* — Ps. 16 (17):5, 6–7 (adapted; 1962 p. 53, unit 362)
8. **Secret (`secret`):** *Oblatum tibi, Domine, sacrificium vivificet nos semper et muniat* — composed Roman oration (papal Gregorian *Hadrianum*, p. 26, fol. 28; 1962 p. 53, unit 363; **no comma after *sacrificium***)
9. **Communion (`communion`):** *Introibo ad altare Dei* — Ps. 42 (43):4 (adapted; 1962 p. 53, unit 364)
10. **Postcommunion (`postcommunion`):** *Supplices te rogamus, omnipotens Deus* — composed Roman oration (papal Gregorian *Hadrianum*, p. 26, fol. 28; 1962 p. 53, unit 365; ends *Per Dominum nostrum.*)
