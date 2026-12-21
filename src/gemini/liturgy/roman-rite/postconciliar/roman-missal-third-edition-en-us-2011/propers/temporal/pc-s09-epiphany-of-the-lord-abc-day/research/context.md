# Context Resolution — The Epiphany of the Lord: Mass during the Day (`PC-S09-ABC-DAY`)

## 1. Publication Mode and Identity

- **Publication mode:** Standard postconciliar three-document mode with **`appointed_text_completeness = "rights-limited"`** (derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Liturgical-family and provider independence:** Independent Gemini postconciliar production under `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/`. Borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family.
- **Target homily audience:** `adult parish assembly`.
- **Permanent parent / formula key:** `PC-S09` / `PC-S09-ABC-DAY` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Full publication slug:** `pc-s09-epiphany-of-the-lord-abc-day`.
- **Canonical leaf directory:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s09-epiphany-of-the-lord-abc-day`.
- **Edition-locale key & territory:** `roman-missal-third-edition-en-us-2011` — Dioceses of the United States of America (`en-US`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md` (already established prior to this leaf). It alone carries the Missal formulary collation across the Vigil and Day Masses, witness checksums, 2008 *Notitiae* bounds, rights audit, uncollated antiphon-lead disclosures, and the collated public-domain Latin bodies for all three Day orations (*Deus, qui hodierna die Unigenitum tuum*, *Ecclesiae tuae, quaesumus, Domine*, and *Caelesti lumine, quaesumus, Domine*).

---

## 2. Governing Liturgical Books, Civil Date, Cycle, and Occurrence Resolution (`2027-01-03`)

- **Governing liturgical books:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; U.S. Collect conclusion emendation effective 17 February 2021).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 20** (*In Epiphania Domini*, artifact p. 69 / printed p. 15); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 20**.
  4. *Institutio Generalis Missalis Romani* (2002) / *General Instruction of the Roman Missal* (U.S., 2011, emended 2021); *Normae universales de anno liturgico et de calendario* (NUALC); *Codex Iuris Canonici* (1983), c. 1247.
- **Requested civil date:** Sunday, **3 January 2027** (`2027-01-03`) — U.S. Sunday transfer under NUALC n. 7(a).
- **Liturgical year and cycle resolution:**
  - Liturgical year 2026–2027 opens at Evening Prayer I of the First Sunday of Advent (`2026-11-29`) and runs through Saturday, `2027-11-27` (ending civil year `Y = 2027`; Sunday Cycle **B**, Weekday Cycle **I**).
  - **Celebration reading cycle (`PC-S09-ABC-DAY`):** **`not applicable`**. `ABC` is an invariant coverage marker confirming that Lectionary No. 20 applies identically across Years A, B, and C.
  - **Sunday transfer and obligation:** Under NUALC n. 7(a), where Epiphany is not kept as a Holy Day of Obligation on 6 January (as in the dioceses of the United States), it is transferred to the Sunday occurring between 2 January and 8 January inclusive. In 2027 that Sunday is **3 January 2027**, observed with the ordinary Sunday Mass obligation (1983 CIC c. 1247).
- **Verbatim computed calendar finding aid (`tools/tpt calendar-days day --calendar postconciliar --date 2027-01-03 --format json`):**
  ```json
  {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-03","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"epiphany","name":"The Epiphany of the Lord","origin":"temporal","rule":"the Sunday falling 2-8 January","section":"seasonal","territorial":"epiphany-transferred-to-sunday"},{"key":"second-sunday-after-nativity","name":"Second Sunday after the Nativity","origin":"temporal","rule":"the Sunday falling 2-5 January","section":"seasonal","territorial":"epiphany-january-6"},{"key":"most-holy-name-jesus","name":"The Most Holy Name of Jesus","origin":"fixed-date","rank":"Optional memorial","rule":"the calendar's own index pins this mass to this month and day","section":"christological"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
  ```
- **Precedence outcome:** Under NUALC nn. 7(a), 37, 59–60, **The Epiphany of the Lord** stands in **Table of Liturgical Days, Part I, place 2**, replacing the Second Sunday after the Nativity (kept only where Epiphany stays on 6 January) and omitting the Optional Memorial of the Most Holy Name of Jesus without commemoration. Corroborated offline by `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17) and the restricted metadata lead for USCCB Daily Readings `2027-01-03` (`artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2027-01-03.lectionary-20-955a7bb3`).

---

## 3. Complete Ordered Text-Bearing Element Inventory (`PC-S09-ABC-DAY`)

| Order | Planned Key | Liturgical Place | Textual Unit | Exact Locus / Identifier | Owner | Status & Branches |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Introductory Rites | Entrance Antiphon | Uncollated lead *Ecce advenit Dominator Dominus* (`Mal 3:1; 1 Chr 29:12`) | Shared Missal owner | `required` unless replaced by permitted U.S. sung option (`pc-s09-day-entrance-chant`, GIRM 48); not read from Missal; modern Latin & ICEL English withheld. |
| — | *(Order of Mass)* | Introductory Rites | Penitential Act / Sprinkling Rite & *Gloria* | *Ordo Missae* nn. 3–6; IGMR 51, 53 | Order of Mass | Penitential Act Forms A/B/C or Sunday Sprinkling Rite (`pc-s09-day-penitential-act`); *Gloria* **`required`** (`pc-s09-day-gloria`). |
| 2 | `collect` | Introductory Rites | Collect | *Deus, qui hodierna die Unigenitum tuum* (collated public-domain Latin owned by shared owner; long conclusion IGMR 54) | Shared Missal owner | `required`; collated Latin permitted (Mame 1922 p. 47); Feb. 2021 U.S. conclusion emendation; ICEL English withheld. |
| 3 | `first-reading` | Liturgy of the Word | First Reading | `Isaiah 60:1-6` | Lectionary No. 20 | `required` (continuous 6 verses). |
| 4 | `responsorial-psalm` | Liturgy of the Word | Responsorial Psalm | `Psalm 72:1-2, 7-8, 10-11, 12-13` (Vg. `Psalm 71:2, 7-8, 10-11, 12-13`) | Lectionary No. 20 | `required` primary psalm (`pc-s09-day-responsorial-psalm-options`, GIRM 61; Vg. `71:2` fuses Heb. `72:1–2`). |
| 5 | `second-reading` | Liturgy of the Word | Second Reading | `Ephesians 3:2-3a, 5-6` | Lectionary No. 20 | `required` (omits `vv. 3b–4`). |
| — | *(Order of Mass)* | Liturgy of the Word | Sequence | GIRM 64 | Order of Mass | `not applicable` (`pc-s09-day-sequence`). |
| 6 | `gospel-acclamation` | Liturgy of the Word | Gospel Acclamation | **Alleluia** — `Matthew 2:2` | Lectionary No. 20 | `required` (OLM n. 20; GIRM 62); modern U.S. Lectionary English withheld. |
| 7 | `gospel` | Liturgy of the Word | Gospel | `Matthew 2:1-12` | Lectionary No. 20 | `required` (continuous 12 verses); optional Announcement of Easter permitted after Gospel (`pc-s09-day-announcement-of-easter`, text withheld). |
| — | *(Order of Mass)* | Liturgy of the Word | Homily, Creed, Universal Prayer | GIRM 68; *Ordo Missae* | Order of Mass | Homily and Creed **`required`** (`pc-s09-day-creed-form`, Nicene or Apostles'). |
| 8 | `prayer-over-the-offerings` | Liturgy of the Eucharist | Prayer over the Offerings | *Ecclesiae tuae, quaesumus, Domine* (collated public-domain Latin owned by shared owner; short conclusion IGMR 77) | Shared Missal owner | `required`; collated Latin permitted (Mame 1922 pp. 48–49); ICEL English withheld. |
| 9 | `preface-of-the-epiphany` | Liturgy of the Eucharist | Preface of the Epiphany | `postconciliar:preface:epiphany-1` (locators owned by shared owner) | Shared Missal owner | `required` coupled choice with EP I (proper Epiphany *Communicantes*), EP II, or EP III; EP IV excluded (`pc-s09-day-preface-and-ep`, GIRM 365). |
| 10 | `communion-antiphon` | Communion Rite | Communion Antiphon | Uncollated lead *Vidimus stellam eius in Oriente* (`Mt 2:2`) | Shared Missal owner | `required` unless replaced by permitted U.S. sung option (`pc-s09-day-communion-chant`, GIRM 87); not read from Missal; modern Latin & ICEL English withheld. |
| 11 | `prayer-after-communion` | Communion Rite | Prayer after Communion | *Caelesti lumine, quaesumus, Domine* (collated public-domain Latin owned by shared owner; short conclusion IGMR 89) | Shared Missal owner | `required`; collated Latin permitted (Mame 1922 p. 52 Octave Postcommunion); ICEL English withheld. |
| 12 | `solemn-blessing-epiphany` | Concluding Rites | Optional Solemn Blessing for the Epiphany | *In Epiphania Domini*, Solemn Blessing n. 4 (`postconciliar:2002:solemn-blessings:4`, locators owned by shared owner) | Shared Missal owner | `permitted` optional enrichment (`pc-s09-day-solemn-blessing`, GIRM 90); exact text withheld offline. |
