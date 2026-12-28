# Target Celebration Manifest — Second Sunday in Ordinary Time (Year B) (`PC-S28-B`)

- **Document:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s28-second-sunday-in-ordinary-time-year-b`
- **Provider / Language:** `gemini` / `en-US`
- **Calendar & Edition Family:** Postconciliar Roman Rite — *Missale Romanum*, *editio typica tertia* (2002 / *reimpressio emendata* 2008); U.S. English *The Roman Missal*, Third Typical Edition (2011, with the February 17, 2021 USCCB Collect conclusion emendation); *Ordo lectionum Missae* (1981), n. 65; U.S. *Lectionary for Mass*, Vol. I, No. 65.
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/ordinary-time/weeks/02/propers/verified.md` (owns Missal-level edition bounds, collated public-domain Latin witnesses for the Entrance Antiphon, Collect, Prayer over the Offerings, and Prayer after Communion, uncollated-lead warnings for both Communion Antiphons, Preface range, and rubrical disposition; not duplicated here).
- **Registry formula & dated occurrence:** `PC-S28-B` — **Sunday, 17 January 2027** (Liturgical Year 2026–2027, Sunday Cycle **B**, Weekday Cycle **I**; Dioceses of the United States of America; adopted in `propers/registry/occurrences-2027.md`).
- **Liturgical rank & precedence:** Sunday in Ordinary Time — Table of Liturgical Days, **Part II, place 6** (NUALC nn. 4, 43–44, 59). On Sunday, 17 January 2027, it completely omits the Obligatory Memorial of St. Anthony, Abbot (17 January, Part III, place 10) without commemoration.
- **Liturgical color:** Green (Ordinary Time Sundays; offline boundary disclosed in shared owner: GIRM 346 is not extracted verbatim in `src/sources/`).
- **Appointed text completeness:** `rights-limited` (public-domain Challoner Douay–Rheims study English with mandatory non-proclaimed notice; collated public-domain Latin witnesses owned by `weeks/02` for Entrance Antiphon, Collect, Prayer over the Offerings, and Prayer after Communion; ICEL 2010/2011 English Missal and NABRE/CCD Lectionary wordings omitted without reconstruction).

---

## 1. Verbatim Calendar Computation Witness

Generated on 2026-12-28 via `tools/tpt calendar-days day --calendar postconciliar --date 2027-01-17 --format json`:

```json
{"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-17","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"ot-2","name":"Second Sunday in Ordinary Time","origin":"temporal","rule":"the Sunday of Ordinary Time week 2, counted from the Baptism","section":"seasonal"},{"key":"saint-anthony-abbot","name":"Saint Anthony, Abbot","origin":"fixed-date","rank":"Memorial","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"ordinary-time","unresolved":[],"week":2,"year":2027}],"status":"ok","v":1}
```

Dated official occurrence confirmation: USCCB *Liturgical Calendar for the Dioceses of the United States of America 2027* (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.ordinary-time-week-numbering` and `principal-celebrations-and-cycles`, confirming Sunday Cycle B / Weekday I and Ordinary Time Week 2 beginning after Sunday, 10 January 2027 Baptism of the Lord) and USCCB Daily Readings structural page record for 2027-01-17 (`artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-15-page-for-2027-01-17.lectionary-65-8188a1eb`, SHA-256 `8188a1ebb9bcf8e4a3060953bd37cc08ca621b5688c94a807c10b91552befebd`, `https://bible.usccb.org/bible/readings/011727.cfm` — restricted structure/citation control only, zero NABRE or USCCB wording quoted).

---

## 2. Ordered 12-Element Inventory

| # | Element Key | Liturgical Role | Owner & Appointment |
| :-: | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Delegated to shared Missal owner (`../shared/ordinary-time/weeks/02/propers/verified.md`) — incipit *Omnis terra adoret te* (`Ps. 66 [Vg. 65]:4`; GIRM 48; ICEL withheld). |
| 2 | `collect` | Collect | Delegated to shared Missal owner (`weeks/02`) — incipit *Omnipotens sempiterne Deus, qui caelestia* (long conclusion, IGMR 54; Feb. 17, 2021 USCCB emendation; ICEL withheld). |
| 3 | `first-reading` | First Reading | Leaf — `1 Samuel 3:3b–10, 19` (Vulgate/Douay `1 Kings 3:3b–10, 19`; omits vv. 11–18; OLM 1981 n. 65 / U.S. Lectionary No. 65; **officially correlated** with the Gospel). |
| 4 | `responsorial-psalm` | Responsorial Psalm | Leaf — `Psalm 40 [Vg. 39]:2, 4ab, 7–8a, 8b–9, 10` (Hebrew/Masoretic & Vulgate/DR verse numbers align because both number the superscription as v. 1; 1895 RV English convention `Ps. 40:1, 3ab, 6–7a, 7b–8, 9`; **responsorial** to First Reading; GIRM 61; refrain wording withheld). |
| 5 | `second-reading` | Second Reading | Leaf — `1 Corinthians 6:13c–15a, 17–20` (omits vv. 15b–16; OLM 1981 n. 65 / U.S. Lectionary No. 65; **semi-continuous** Pauline course across Ordinary Time Year B). |
| 6 | `gospel-acclamation` | Gospel Acclamation | Leaf — `John 1:41, 17b` (OLM 1981 n. 65 / U.S. Lectionary No. 65; **acclamatory** verse before Gospel; GIRM 62; Lectionary wording withheld). |
| 7 | `gospel` | Gospel | Leaf — `John 1:35–42` (OLM 1981 n. 65 / U.S. Lectionary No. 65; governing Johannine Gospel for Second Sunday in Ordinary Time, Year B). |
| 8 | `prayer-over-the-offerings` | Prayer over the Offerings | Delegated to shared Missal owner (`weeks/02`) — incipit *Concede nobis, quaesumus* (short conclusion, IGMR 77; ICEL withheld). |
| 9 | `preface-ordinary-time-sundays` | Preface | Delegated to shared Missal owner (`weeks/02`) — Prefaces of the Sundays in Ordinary Time I–VIII paired with EP I–III, or EP IV with its own invariant Preface (GIRM 365(d)); wordings withheld. |
| 10 | `communion-antiphon-psalm-23` | Communion Antiphon (Option 1) | Delegated to shared Missal owner (`weeks/02`) — incipit *Parasti in conspectu meo mensam* (`Ps. 23 [Vg. 22]:5`; Option 1 under Ordinary Time rubric 6; GIRM 87; ICEL withheld). |
| 11 | `communion-antiphon-1-john-4` | Communion Antiphon (Option 2, *Vel*) | Delegated to shared Missal owner (`weeks/02`) — incipit *Nos cognovimus et credidimus* (`1 John 4:16`; Option 2 after *Vel* under Ordinary Time rubric 6, preferring the one according with the Gospel; GIRM 87; ICEL withheld). |
| 12 | `prayer-after-communion` | Prayer after Communion | Delegated to shared Missal owner (`weeks/02`) — incipit *Spiritum nobis* (short conclusion, IGMR 89; ICEL withheld). |

---

## 3. Liturgical Branch Table (Sunday, 17 January 2027)

| Branch ID | Authority and trigger | Status | Units affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `br-entrance-communion-chants` | GIRM 48, 61, 74, 87; pastoral music options | Active (open choice) | `entrance-antiphon`, `responsorial-psalm`, Offertory chant, `communion-antiphon-psalm-23`, `communion-antiphon-1-john-4` | Sung *Graduale* chant, approved liturgical song, or recitation of Missal antiphons (*Omnis terra adoret te* at Entrance; chosen Communion Antiphon under *Vel*); seasonal Responsorial Psalm options stand under GIRM 61. |
| `br-opening-sprinkling` | GIRM 51 (Sunday Penitential Act vs. Blessing and Sprinkling of Water); IGMR/GIRM 53 (*Gloria*) | Active (open choice) | Introductory Rites | Celebrant chooses Penitential Act Forms A, B, or C, or the Sunday Blessing and Sprinkling of Water; mandatory *Gloria* follows immediately (Sunday outside Advent and Lent). |
| `br-preface-ep-coupling` | Roman Missal Ordinary Time Sundays; GIRM 364–365(a)–(d); IGMR 77, 89 | Active (open choice) | `prayer-over-the-offerings`, `preface-ordinary-time-sundays`, Eucharistic Prayer, `prayer-after-communion` | Celebrant elects one of the Prefaces of the Sundays in Ordinary Time (I–VIII) with EP I, II, or III, or elects EP IV with its own invariant Preface (GIRM 365(d)). *Concede nobis, quaesumus* (IGMR 77) and *Spiritum nobis* (IGMR 89) take short conclusions. |
| `br-communion-antiphon-vel` | Roman Missal Ordinary Time rubric 6 (2002 p. 268) & *Vel* rubric (pp. 269–270); GIRM 87 | Active (open choice, Gospel-guided preference) | `communion-antiphon-psalm-23`, `communion-antiphon-1-john-4` | Celebrant or choir elects either Option 1 (*Parasti in conspectu meo mensam*, `Ps. 23 [Vg. 22]:5`) or Option 2 (*Nos cognovimus et credidimus*, `1 John 4:16`), preferring the one that accords with the Gospel (`John 1:35–42` — Option 2 harmonizes directly with Johannine abiding and charity). |
| `br-concluding-blessing` | GIRM 90; Roman Missal Solemn Blessings / Prayers over the People for Ordinary Time | Active (open choice) | Concluding Rites | Celebrant imparts the ordinary final blessing or elects an optional Solemn Blessing or Prayer over the People for Ordinary Time. |
| `br-memorial-anthony-omitted` | NUALC nn. 4, 43–44, 59; Table of Liturgical Days Part II place 6 vs. Part III place 10; IGMR/GIRM 64, 68 | Resolved (Sunday prevails) | Calendar precedence, Profession of Faith, Sequence | On Sunday, 17 January 2027, the Second Sunday in Ordinary Time (place 6) completely omits the Obligatory Memorial of St. Anthony, Abbot (17 January, place 10) without commemoration; the Profession of Faith is required (IGMR/GIRM 68) and no Sequence is sung (GIRM 64). |
