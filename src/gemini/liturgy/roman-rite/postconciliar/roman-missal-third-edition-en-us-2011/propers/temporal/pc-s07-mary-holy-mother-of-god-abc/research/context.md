# Context Resolution — Solemnity of Mary, the Holy Mother of God (`PC-S07-ABC`)

## 1. Publication Mode and Identity

- **Publication mode:** Standard postconciliar three-document mode with **`appointed_text_completeness = "rights-limited"`** (derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Liturgical-family and provider independence:** Independent Gemini postconciliar production under `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/`. Borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family.
- **Target homily audience:** `adult parish assembly`.
- **Permanent parent / formula key:** `PC-S07` / `PC-S07-ABC` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Full publication slug:** `pc-s07-mary-holy-mother-of-god-abc`.
- **Canonical leaf directory:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s07-mary-holy-mother-of-god-abc`.
- **Edition-locale key & territory:** `roman-missal-third-edition-en-us-2011` — Dioceses of the United States of America (`en-US`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md` (established prior to this leaf). It alone owns Missal edition verification, collation locators, witness checksums, 2008 *Notitiae* bounds, rights audit, uncollated Communion Antiphon disclosure, withheld-body bounds for Prayer over the Offerings and Prayer after Communion, and collated public-domain Latin bodies for both Entrance Antiphons and the Collect.

---

## 2. Governing Liturgical Books, Civil Date, Cycle, and Occurrence Resolution (`2027-01-01`)

- **Governing liturgical books:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; U.S. Collect conclusion emendation effective 17 February 2021).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 18** (*In Octava Nativitatis Domini — Sollemnitas Sanctae Dei Genetricis Mariae*, artifact p. 68 / printed p. 14); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 18**.
  4. *Institutio Generalis Missalis Romani* (2002) / *General Instruction of the Roman Missal* (U.S., 2011, emended 2021); *Normae universales de anno liturgico et de calendario* (NUALC); *Codex Iuris Canonici* (1983), cc. 1246–1247, with the 1991 USCCB complementary norm to c. 1246 §2 (confirmed 4 July 1992, effective 1 January 1993).
- **Requested civil date:** Friday, **1 January 2027** (`2027-01-01`) — Octave Day of the Nativity of the Lord.
- **Liturgical year and cycle resolution:**
  - Liturgical year 2026–2027 opens at Evening Prayer I of the First Sunday of Advent (`2026-11-29`) and runs through Saturday, `2027-11-27` (ending civil year `Y = 2027`; Sunday Cycle **B**, Weekday Cycle **I**).
  - **Celebration reading cycle (`PC-S07-ABC`):** **`not applicable`**. `ABC` is an invariant coverage marker confirming that Lectionary No. 18 applies identically across Years A, B, and C.
  - **Holy Day of Obligation:** Under the 1991 USCCB complementary norm to Canon 1246 §2 (confirmed 4 July 1992, effective 1 January 1993), 1 January, the Solemnity of Mary, Mother of God, is a Holy Day of Obligation in the United States, abrogated only when falling on Saturday or Monday. Because 1 January 2027 falls on a **Friday**, the precept of obligation stands (1983 CIC c. 1247).
- **Verbatim computed calendar finding aid (`tools/tpt calendar-days day --calendar postconciliar --date 2027-01-01 --format json`):**
  ```json
  {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-01","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"mary-mother-of-god","name":"Solemnity of Mary, the Holy Mother of God","origin":"temporal","rule":"1 January","section":"seasonal"},{"key":"mary-holy-mother-god","name":"Mary, the Holy Mother of God","origin":"fixed-date","rank":"Solemnity","rule":"the calendar's own index pins this mass to this month and day","section":"marian"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
  ```
- **Precedence outcome:** Under NUALC nn. 35(f), 59, **Solemnity of Mary, the Holy Mother of God** stands in **Table of Liturgical Days, Part I, place 3**, fixed on 1 January without competing General or U.S. Proper Calendar celebrations. Corroborated offline by `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17) and `passage.united-states-conference-of-catholic-bishops.complementary-norm-canon-1246.english-usccb-web-2026-12-09.christmas-handbook-pc-decree-1991`.

---

## 3. Complete Ordered Text-Bearing Element Inventory (`PC-S07-ABC`)

| Order | Planned Key | Liturgical Place | Textual Unit | Exact Locus / Identifier | Owner | Status & Branches |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon-salve` | Introductory Rites | Entrance Antiphon (Option 1) | *Salve, sancta Parens* (Sedulius) | Shared Missal owner | `appointed alternative` (*Vel* with Option 2) unless replaced by permitted U.S. sung option (`pc-s07-entrance-antiphon-choice`, GIRM 48); collation and rights owned by shared owner. |
| 2 | `entrance-antiphon-lux-fulgebit` | Introductory Rites | Entrance Antiphon (Option 2, *Vel*) | *Lux fulgebit hodie super nos* (`Isa 9:1, 5 [Vg. 9:2, 6]; Lk 1:33`) | Shared Missal owner | `appointed alternative` (*Vel* with Option 1) unless replaced by permitted U.S. sung option (`pc-s07-entrance-antiphon-choice`, GIRM 48); collation and rights owned by shared owner. |
| — | *(Order of Mass)* | Introductory Rites | Penitential Act & *Gloria* | *Ordo Missae* nn. 3–6; IGMR 51, 53 | Order of Mass | Penitential Act Forms A/B/C (`pc-s07-penitential-act`, weekday Friday); *Gloria* **`required`** (`pc-s07-gloria`). |
| 3 | `collect` | Introductory Rites | Collect | *Deus, qui salutis aeternae* (long conclusion IGMR 54) | Shared Missal owner | `required`; Latin collation and rights owned by shared owner (supplementary historical witness: *Hadrianum* p. 16); Feb. 2021 U.S. conclusion emendation. |
| 4 | `first-reading` | Liturgy of the Word | First Reading | `Numbers 6:22-27` | Lectionary No. 18 | `required` (continuous 6 verses). |
| 5 | `responsorial-psalm` | Liturgy of the Word | Responsorial Psalm | `Psalm 67:2-3, 5, 6, 8` (Hebrew MT / U.S. Lectionary; Vulgate `Psalm 66:2-3, 5, 6, 8`; English RV `Psalm 67:1-2, 4, 5, 7`) | Lectionary No. 18 | `required` primary psalm (`pc-s07-responsorial-psalm-options`, GIRM 61). |
| 6 | `second-reading` | Liturgy of the Word | Second Reading | `Galatians 4:4-7` | Lectionary No. 18 | `required` (continuous 4 verses). |
| — | *(Order of Mass)* | Liturgy of the Word | Sequence | GIRM 64 | Order of Mass | `not applicable` (`pc-s07-sequence`). |
| 7 | `gospel-acclamation` | Liturgy of the Word | Gospel Acclamation | **Alleluia** — `Hebrews 1:1-2` | Lectionary No. 18 | `required` (OLM n. 18; GIRM 62); modern U.S. Lectionary English withheld. |
| 8 | `gospel` | Liturgy of the Word | Gospel | `Luke 2:16-21` | Lectionary No. 18 | `required` (continuous 6 verses). |
| — | *(Order of Mass)* | Liturgy of the Word | Homily, Creed, Universal Prayer | GIRM 68; *Ordo Missae* | Order of Mass | Homily and Creed **`required`** (`pc-s07-creed-form`, Nicene or Apostles'). |
| 9 | `prayer-over-the-offerings` | Liturgy of the Eucharist | Prayer over the Offerings | *Deus, qui bona cuncta inchoas* (short conclusion IGMR 77) | Shared Missal owner | `required`; withheld modern Latin and ICEL status owned by shared owner (never reconstructed or substituted). |
| 10 | `preface-bvm-1` | Liturgy of the Eucharist | Preface I of the Blessed Virgin Mary | *Et te in sollemnitate* (locators owned by shared owner) | Shared Missal owner | `required` coupled choice with EP I (proper Christmas Octave *Communicantes*), EP II, or EP III; EP IV excluded (`pc-s07-preface-and-ep`, GIRM 365). |
| 11 | `communion-antiphon` | Communion Rite | Communion Antiphon | Uncollated lead *Iesus Christus heri et hodie* (`Heb 13:8`) | Shared Missal owner | `required` unless replaced by permitted U.S. sung option (`pc-s07-communion-chant`, GIRM 87); uncollated lead disclosure and rights owned by shared owner. |
| 12 | `prayer-after-communion` | Communion Rite | Prayer after Communion | *Sumpsimus, Domine, laeti* (short conclusion IGMR 89) | Shared Missal owner | `required`; withheld modern Latin and ICEL status owned by shared owner (never reconstructed or substituted). |
| 13 | `solemn-blessing-new-year` | Concluding Rites | Optional Solemn Blessing at the Beginning of the Year | *Initio anni*, Solemn Blessing n. 3 (locators owned by shared owner) | Shared Missal owner | `permitted` optional enrichment (`pc-s07-solemn-blessing`, GIRM 90); withheld status owned by shared owner. |
