# Liturgical Context — Septuagesima Sunday (*Dominica in Septuagesima*)

## 1. Dated Occasion and Calendar Position

- **Civil Date:** Sunday, 24 January 2027 (Easter Sunday falls on 28 March 2027; Septuagesima stands 63 days before Easter, the ninth Sunday before Pascha)
- **Liturgical Day:** *Dominica in Septuagesima* (Septuagesima Sunday)
- **Liturgical Book:** *Missale Romanum* (editio typica, Vatican, 1962), *Proprium de tempore*, printed pp. 50–51 (CMAA facsimile PDF pp. 131–132; Collect no. 347, Secret no. 353, Postcommunion no. 355); *Praefatio de Ssma Trinitate*, p. 293 (n. 1082); common *Communicantes*, p. 302 (n. 1090)
- **Registry Key & Number:** `septuagesima`, registry `18` (`src/sources/calendars/roman-1962/propers.yaml`)
- **Calendar Scope:** Universal General Roman Calendar (no diocesan, national, or religious proper applied)
- **Rank:** Second-class Sunday (**II classis**, `RG 12`; Table of Precedence `RG 91` row 15)
- **Season:** *Tempus Septuagesimae* (pre-Lent), extending from First Vespers of Septuagesima Sunday until Ash Wednesday exclusive (`RG 73`)
- **Station:** ***Statio ad S. Laurentium extra muros*** (Basilica of St. Lawrence outside the Walls on the Via Tiburtina / Campus Veranus — attested in the papal Gregorian *Hadrianum*, H. A. Wilson, ed., 1915, p. 25, fol. 27v, *Ad Sanctum Laurentium foris murum*; Pustet 1862, p. 45; and the heading of St. Gregory the Great's *Homilia XIX in Evangelia*, delivered there on Septuagesima Sunday)
- **Vestment Color:** **Violet** (`RG 128 a–b`)

## 2. Mechanical Calendar Lookup (`tools/calendar-days`)

Executed on 2026-12-29 via `tools/calendar-days day --calendar roman-1962 --date 2027-01-24 --json`:

```json
{"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-24","days":[{"appointed":null,"calendar":"roman-1962","candidates":[{"key":"septuagesima","name":"Septuagesima Sunday","origin":"temporal","rule":"Easter -63","section":"seasonal"},{"key":"s-timothei-episcopi-martyris","name":"S. Timothei Episcopi et Martyris","origin":"fixed-date","rank":"III","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":null,"ranked":false,"season":"septuagesima","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
```

## 3. Occurrence Resolution (24 January 2027): Omission of St. Timothy, Bishop and Martyr

On Sunday, 24 January 2027, two entries occur on the Universal General Roman Calendar:
1. ***Dominica in Septuagesima*** (`septuagesima`): a Sunday of the second class (`RG 12`), standing at **row 15** of the Table of Precedence (`RG 91`, AAS 52, pp. 610–612).
2. ***S. Timothei Episcopi et Martyris*** (`s-timothei-episcopi-martyris`, fixed 24 January): a third-class feast (`III classis`), standing at **row 24** of the Table of Precedence (`RG 91`) and carrying only an ordinary commemoration (`RG 109`).

Resolution under the 1960 *Codex rubricarum* (`src/sources/calendars/roman-1962/rubrics.yaml`):
- **Winner:** *Dominica in Septuagesima* (row 15 outranks row 24).
- **Commemoration disposition:** Under **`RG 111 b`** (`RGMR 434`), on a second-class Sunday at most one commemoration is permitted, and only of a privileged commemoration (`RG 109`) or a second-class feast (`second_class_feasts_only: true`). Because St. Timothy is a third-class feast whose commemoration is ordinary, **St. Timothy is omitted altogether without commemoration** on the Universal General Roman Calendar on 24 January 2027 (both in Low Mass and in Sung/Solemn Mass). Only a particular church or diocese where St. Timothy holds a first- or second-class titular or patronal rank would handle the occurrence differently.

## 4. Adjacent January–February 2027 Calendar Sequence (Early Easter 2027)

Because Easter in 2027 falls early (**28 March 2027**), *Tempus post Epiphaniam* ends after the Second Sunday after the Epiphany (17 January 2027), and the Third through Sixth Sundays after the Epiphany are held in reserve for resumption after Pentecost:
- **Sunday, 17 January 2027:** *Dominica II post Epiphaniam* (II classis, green; final Sunday carrying *Gloria in excelsis* and *Alleluia* before Septuagesima).
- **Saturday, 23 January 2027 (First Vespers of Septuagesima):** *Alleluia* is solemnly bid farewell in the Office (*Benedicamus Domino, alleluia, alleluia*); violet vestments begin at First Vespers.
- **Sunday, 24 January 2027:** ***Dominica in Septuagesima*** (II classis, violet; *Statio ad S. Laurentium extra muros*; St. Timothy omitted per `RG 111 b`).
- **Sunday, 31 January 2027:** *Dominica in Sexagesima* (II classis, violet; *Statio ad S. Paulum*; St. John Bosco omitted per `RG 111 b`).
- **Sunday, 7 February 2027:** *Dominica in Quinquagesima* (II classis, violet; *Statio ad S. Petrum*).
- **Wednesday, 10 February 2027:** *Feria IV Cinerum* (Ash Wednesday, I classis, violet).

## 5. Variable Ordinary and Ceremonial Summary (24 January 2027) — Verified Against 1960 *Codex rubricarum*

| Element | 1962 Rule | Citation |
|---|---|---|
| *Gloria Patri* at Introit | **Retained** (omitted only from Passion Sunday onward and in Requiems) | `RGMR 427–429` |
| *Gloria in excelsis* | **Omitted** (omitted in Masses *de tempore* from Septuagesima until Easter, except Holy Thursday and Easter Vigil) | `RGMR 431–432` |
| Orations | **Single oration** (Collect, Secret, Postcommunion); no commemoration (pre-1955 second/third seasonal orations abolished) | `RG 111 b`; `RGMR 434` |
| Oration Conclusions | All three addressed to the Father: *Per Dominum nostrum Jesum Christum...* (Collect & Postcommunion print short cue *Per Dominum.*; Secret prints *Per Dominum nostrum Jesum Christum.*) | `RG 115 a` |
| *Alleluia* / Tract | ***Alleluia* omitted; replaced by Tract *De profundis*** (Ps. 129:1–4; omitted when the Sunday Mass is repeated on ferias of the week) | 1962 p. 50; `RGMR 469`, `471` |
| *Credo* | **Said** (every Sunday) | `RGMR 475 a` |
| Preface | ***Praefatio de Ssma Trinitate*** (explicit rubric at 1962 p. 51, PDF p. 132; full text p. 293, n. 1082) | 1962 p. 51; `RGMR 482–499` |
| *Communicantes* | **Common *Communicantes*** with 13 November 1962 St. Joseph insertion (1962 p. 302, n. 1090) | `RGMR 501`; AAS 54 (1962), p. 873 |
| Dismissal | ***Ite, missa est*** — **Critical 1960/1962 distinction:** under `RGMR 507` (AAS 52, pp. 680–681), *Ite, missa est* ends every non-Requiem Mass even when *Gloria in excelsis* is omitted. *Benedicamus Domino* (which pre-1960 Missals such as Tours Mame 1922 *Ordo* X prescribed for Septuagesima, Sexagesima, and Quinquagesima) is restricted in 1962 solely to Holy Thursday evening before solemn reposition and to Masses immediately followed by a liturgical procession (`RGMR 507 a`). | `RGMR 507` (AAS 52, pp. 680–681) |
| Last Gospel | John 1:1–14 (*In principio erat Verbum*) | `RGMR 509–510` |

## 6. Ten-Element Formulary Inventory

1. **Introit (`introit`):** *Circumdederunt me gemitus mortis* — Ps. 17 (18):5–7, 2–3 (adapted; 1962 p. 50, PDF p. 131)
2. **Collect (`collect`):** *Preces populi tui, quaesumus, Domine* — composed Roman oration (papal Gregorian *Hadrianum* proper, p. 25, fol. 27v; 1962 p. 50, no. 347)
3. **Epistle (`epistle`):** *Nescitis quod ii qui in stadio currunt* — 1 Cor. 9:24–27; 10:1–5 (with traditional Roman Missal termination at v. 5a, *sed non in pluribus eorum beneplacitum est Deo*, omitting *nam prostrati sunt in deserto*; 1962 p. 50)
4. **Gradual (`gradual`):** *Adjutor in opportunitatibus* — Ps. 9:10–11, 19–20 (adapted; 1962 p. 50, PDF p. 131)
5. **Tract (`tract`):** *De profundis clamavi ad te* — Ps. 129 (130):1–4 (adapted; 1962 p. 50, PDF p. 131)
6. **Gospel (`gospel`):** *Simile est regnum caelorum homini patrifamilias* — Matt. 20:1–16 (1962 pp. 50–51)
7. **Offertory (`offertory`):** *Bonum est confiteri Domino* — Ps. 91 (92):2 (1962 p. 51, PDF p. 132)
8. **Secret (`secret`):** *Muneribus nostris, quaesumus, Domine* — composed Roman oration (papal Gregorian *Hadrianum* proper, p. 25, fol. 27v, shared with the Octave of the Nativity, p. 17, fol. 19v; Old Gelasian I.xcviii, p. 150, *Secreta*; 1962 p. 51, no. 353)
9. **Communion (`communion`):** *Illumina faciem tuam super servum tuum* — Ps. 30 (31):17–18 (adapted; 1962 p. 51, PDF p. 132)
10. **Postcommunion (`postcommunion`):** *Fideles tui, Deus* — composed Roman oration (papal Gregorian *Hadrianum* proper, p. 25, fol. 27v; Old Gelasian I.xvii, p. 17, *Ad Populum*; reused as *Oratio super populum* on Saturday after Ash Wednesday; 1962 p. 51, no. 355)
