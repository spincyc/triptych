# Liturgical Context — Second Sunday after the Epiphany (*Dominica II post Epiphaniam*)

## 1. Dated Occasion and Calendar Position

- **Civil Date:** Sunday, 17 January 2027
- **Liturgical Day:** *Dominica II post Epiphaniam* (Second Sunday after the Epiphany)
- **Liturgical Book:** *Missale Romanum* (editio typica, Vatican, 1962), *Proprium de tempore*, printed pp. 43–45 (CMAA facsimile PDF pp. 124–126, marginal units 296–305)
- **Registry Key & Number:** `epiphany-2`, registry `13` (`src/sources/calendars/roman-1962/propers.yaml`)
- **Calendar Scope:** Universal General Roman Calendar (no diocesan, national, or religious proper applied)
- **Rank:** Second-class Sunday (**II classis**, `RG 12`; Table of Precedence `RG 91` row 15)
- **Season:** *Tempus post Epiphaniam* within *Tempus per annum*, which began on Thursday, 14 January 2027 after *Tempus Epiphaniae* closed on 13 January inclusive (`RG 72 b`, AAS 52, p. 607)
- **Station:** None printed in the 1962 *Missale Romanum* (Bl. Alfredo Ildefonso Schuster notes in *The Sacramentary*, Vol. 1, pp. 409–410, that ancient Roman *Comes* and capitulary books occasionally associated this Sunday with the Basilica of St. Eusebius on the Esquiline, though Sundays *per annum* ordinarily carried no fixed papal station)
- **Vestment Color:** **Green** (`RG 127`), the first Sunday in green vestments after the white cycle of Christmastide and Epiphanytide.

## 2. Mechanical Calendar Lookup (`tools/calendar-days`)

Executed on 2026-12-28 via `tools/calendar-days day --calendar roman-1962 --date 2027-01-17 --json`:

```json
{"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-17","days":[{"appointed":null,"calendar":"roman-1962","candidates":[{"key":"epiphany-2","name":"Second Sunday after the Epiphany","origin":"temporal","rule":"Sunday 2 after 6 January","section":"seasonal"},{"key":"s-antonii-abbatis","name":"S. Antonii Abbatis","origin":"fixed-date","rank":"III","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":null,"ranked":false,"season":"epiphanytide","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
```

## 3. Occurrence Resolution (17 January 2027): Omission of St. Anthony, Abbot

On Sunday, 17 January 2027, two entries occur on the Universal General Roman Calendar:
1. ***Dominica II post Epiphaniam*** (`epiphany-2`): a Sunday of the second class (`RG 12`), standing at **row 15** of the Table of Precedence (`RG 91`, AAS 52, pp. 610–612).
2. ***S. Antonii Abbatis*** (`s-antonii-abbatis`, fixed 17 January): a third-class feast (`III classis`), standing at **row 24** of the Table of Precedence (`RG 91`) and carrying only an ordinary commemoration (`RG 109–110`).

Resolution under the 1960 *Codex rubricarum* (`src/sources/calendars/roman-1962/rubrics.yaml`):
- **Winner:** *Dominica II post Epiphaniam* (row 15 outranks row 24).
- **Commemoration disposition:** Under **`RG 111 b`** (`RGMR 434`), on a second-class Sunday only one commemoration is permitted, and it must be either a **privileged commemoration** (`RG 109`) or a **second-class feast** (`second_class_feasts_only: true`). Because St. Anthony, Abbot is a third-class feast whose commemoration is ordinary, **St. Anthony is omitted altogether without commemoration** in Mass on the Universal General Roman Calendar on 17 January 2027 (both in Low Mass and in Sung/Solemn Mass). Only a particular church or diocese where St. Anthony holds a first- or second-class titular, patronal, or proper rank (`RG 91` rows 12 or 19) would handle the occurrence differently.

## 4. Adjacent January 2027 Calendar Sequence (Early Easter 2027)

Because Easter in 2027 falls early (**28 March 2027**), *Tempus post Epiphaniam* in 2027 is compressed to its shortest possible span before Septuagesima:
- **Wednesday, 6 January 2027:** *In Epiphania Domini* (I classis, white; Epiphany Preface & proper *Communicantes*).
- **Sunday, 10 January 2027:** *Dominica I post Epiphaniam* — occupied by the Feast of the Holy Family (*Festum Sanctae Familiae*, II classis, white), with the Sunday's own formulary (*In excelso throno*) appointed for the ferias of the week (`RGMR 299`).
- **Wednesday, 13 January 2027:** *In Commemoratione Baptismatis Domini Nostri Iesu Christi* (II classis, white; final day of *Tempus Epiphaniae* per `RG 72 b`).
- **Thursday, 14 January 2027:** *S. Hilarii Episcopi, Confessoris et Ecclesiae Doctoris* (III classis, white, with commemoration of St. Felix of Nola) — opening day of *Tempus per annum* post Epiphaniam.
- **Sunday, 17 January 2027:** ***Dominica II post Epiphaniam*** (II classis, green; St. Anthony Abbot omitted per `RG 111 b`). This is the **final Sunday after the Epiphany** celebrated before Septuagesima in 2027.
- **Sunday, 24 January 2027:** ***Dominica in Septuagesima*** (II classis, violet; Easter minus 63 days; St. Timothy omitted per `RG 111 b`). Consequently, the Third through Sixth Sundays after the Epiphany do not occur in January–February 2027; their formularies are held in reserve for the end of the post-Pentecost cycle as needed before the Twenty-Fourth (Last) Sunday after Pentecost.

## 5. Variable Ordinary and Ceremonial Summary (17 January 2027)

| Element | 1962 Rule | Citation |
|---|---|---|
| *Gloria Patri* at Introit | Retained | `RGMR 427–429` |
| *Gloria in excelsis* | Said | `RGMR 431` (Sunday of *Tempus per annum*) |
| Orations | Single oration (Collect, Secret, Postcommunion); no commemoration | `RG 111 b`; `RGMR 434` |
| Oration Conclusions | All three addressed to the Father: *Per Dominum nostrum Jesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate* (Collect & Postcommunion printed expanded; Secret printed short cue *Per Dominum.*) | `RG 115 a` |
| *Alleluia* | Retained (*Alleluia, alleluia. V. Laudate Dominum... Alleluia.*) — the last Sunday with *Alleluia* before Septuagesima | 1962 p. 44; `RGMR 471` |
| *Credo* | Said | `RGMR 475 a` (every Sunday) |
| Preface | ***Praefatio de Ssma Trinitate*** (explicit rubric at 1962 p. 45; full text p. 293, n. 1082) | 1962 p. 45; `RGMR 482–499` |
| *Communicantes* | **Common *Communicantes*** with 13 November 1962 St. Joseph insertion (1962 p. 302, n. 1090) | `RGMR 501`; AAS 54 (1962), p. 873 |
| Dismissal | *Ite, Missa est* | `RGMR 507` |
| Last Gospel | John 1:1–14 (*In principio erat Verbum*) | `RGMR 509–510` |

## 6. Ten-Element Formulary Inventory

1. **Introit (`introit`):** *Omnis terra adoret te* — Ps. 65 (66):4, 1–2 (adapted; 1962 p. 43, unit 296)
2. **Collect (`collect`):** *Omnipotens sempiterne Deus, qui caelestia* — composed Roman oration (Hadrianum / Gelasian Appendix; 1962 p. 44, unit 297)
3. **Epistle (`epistle`):** *Habentes donationes* — Rom. 12:6–16, ending mid-verse at *humilibus consentientes* (1962 p. 44, unit 298)
4. **Gradual (`gradual`):** *Misit Dominus verbum suum* — Ps. 106 (107):20–21 (adapted; 1962 p. 44, unit 299)
5. **Alleluia (`alleluia`):** *Laudate Dominum, omnes Angeli ejus* — Ps. 148:2 (adapted; 1962 p. 44, unit 300)
6. **Gospel (`gospel`):** *Nuptiae factae sunt in Cana Galilaeae* — John 2:1–11 (1962 pp. 44–45, unit 301)
7. **Offertory (`offertory`):** *Jubilate Deo, universa terra* — Ps. 65 (66):1–2, 16 (adapted; 1962 p. 45, unit 302)
8. **Secret (`secret`):** *Oblata, Domine, munera* — composed Roman oration (Hadrianum / Gelasian Appendix; generalized twin of Christmas Day Secret; 1962 p. 45, unit 303)
9. **Communion (`communion`):** *Dicit Dominus: Implete hydrias aqua* — John 2:7–11 (condensed; 1962 p. 45, unit 304)
10. **Postcommunion (`postcommunion`):** *Augeatur in nobis* — composed Roman oration (Hadrianum / Gelasian Appendix; 1962 p. 45, unit 305)
