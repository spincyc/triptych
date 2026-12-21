# Context Resolution — The Holy Family of Jesus, Mary, and Joseph (`PC-S06-B`)

## 1. Publication Mode and Identity

- **Publication mode:** Standard postconciliar three-document mode with **`appointed_text_completeness = "rights-limited"`** (derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Liturgical-family and provider independence:** Independent Gemini postconciliar production under `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/`. Borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family.
- **Target homily audience:** `adult parish assembly`.
- **Permanent parent / formula key:** `PC-S06` / `PC-S06-B` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Full publication slug:** `pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`.
- **Canonical leaf directory:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`.
- **Edition-locale key & territory:** `roman-missal-third-edition-en-us-2011` — Dioceses of the United States of America (`en-US`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`. It alone owns Missal formulary collation across Years A, B, and C, Missal witness locators, rights dispositions, unextracted GIRM bounds (including vestment color), the withheld status of all Missal proper orations, Prefaces, Solemn Blessing, and antiphons, and the explicit `propers.yaml` caveat that the Entrance and Communion Antiphons were not read from the Missal and remain uncollated leads.

---

## 2. Governing Liturgical Books, Civil Date, Cycle, and Occurrence Resolution (`2026-12-27`)

- **Governing liturgical books:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — edition collation owned by the shared Missal formulary owner.
  2. *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; U.S. Collect conclusion emendation effective 17 February 2021).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 17** (*Sanctae Familiae Iesu, Mariae et Ioseph*, printed pp. 13–14 / artifact pp. 67–68); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 17** (Year B).
  4. *Institutio Generalis Missalis Romani* (2002) / *General Instruction of the Roman Missal* (U.S., 2011, emended 2021); *Normae universales de anno liturgico et de calendario* (NUALC).
- **Requested civil date:** Sunday, **27 December 2026** (`2026-12-27`).
- **Liturgical year and cycle resolution:**
  - Liturgical year 2026–2027 opens at Evening Prayer I of the First Sunday of Advent (`2026-11-29`) and runs through Saturday, `2027-11-27` (ending civil year `Y = 2027`).
  - **Sunday Lectionary cycle:** `2027 mod 3 = 2` → **Year B** (matches `PC-S06-B` exactly).
  - **Independent weekday Lectionary cycle:** `Y = 2027` (odd) → **Year I** (OLM *Praenotanda* nn. 65, 69; governs Ordinary Time weekdays alone and does not govern Sundays or Christmas Time).
- **Precedence and computed finding aid (`2026-12-27`):**
  - Verbatim output of `tools/calendar-days day --calendar postconciliar --date 2026-12-27 --format json`:
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2026-12-27","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"holy-family","name":"The Holy Family of Jesus, Mary, and Joseph","origin":"temporal","rule":"Universal Norms 6: the Sunday within the octave of the Nativity","section":"seasonal"},{"key":"saint-john-apostle-evangelist","name":"Saint John, Apostle and Evangelist","origin":"fixed-date","rank":"Feast","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
  - Under NUALC nn. 35(a), 59–60, the Feast of the Holy Family of Jesus, Mary, and Joseph stands in **Table of Liturgical Days, Part II, place 5** (Feast of the Lord), outranking **Saint John, Apostle and Evangelist** (Feast, Part II, **place 7**). Saint John is omitted without commemoration or transfer in 2026.
  - Corroborated offline by `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17), `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.christmas-handbook-pc-december-2026`, `2024` (attesting Year B optional citations `Gn 15:1-6; 21:1-3 / Heb 11:8, 11-12, 17-19 / Lk 2:22-40 or 2:22, 39-40`), `2019` and `2023` (attesting U.S. common citations `Sir 3:2-6, 12-14 / Col 3:12-21 or 3:12-17`), and restricted USCCB Daily Readings metadata `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2026-12-27.lectionary-17-02d10071` (SHA-256 `02d100716572764fbd80e27d3cbc56597384ee86771e4327c1cbdabd4a1b9e63`; restricted payload not tracked in Git).

---

## 3. Complete Ordered Text-Bearing Element Inventory (`PC-S06-B`)

| Order | Planned Key | Liturgical Place | Textual Unit | Exact Locus / Identifier | Owner | Status & Branches |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Introductory Rites | Entrance Antiphon | *Venerunt pastores festinantes* (`Luke 2:16` lead; uncollated lead & withheld status in shared owner) | Shared Missal owner | `required` unless replaced by permitted U.S. sung option (`pc-s06-b-entrance-chant`, GIRM 48); Douay–Rheims study English supplied. |
| — | *(Order of Mass)* | Introductory Rites | Penitential Act / Sprinkling & *Gloria* | U.S. GIRM 51; IGMR / GIRM 53 | Order of Mass | Penitential Act Forms A/B/C or Sunday Sprinkling (`pc-s06-b-penitential-or-sprinkling`); *Gloria* **`required`** (`pc-s06-b-gloria`). |
| 2 | `collect` | Introductory Rites | Collect | *Deus, qui praeclara nobis* (long conclusion IGMR 54 & Feb. 2021 U.S. emendation) | Shared Missal owner | `required`; withheld status governed by shared owner. |
| 3 | `first-reading-common` | Liturgy of the Word | First Reading (Common Provision) | `Sirach 3:2-6, 12-14` (U.S. / Heb.-Gk.) = `Ecclesiasticus (Sirach) 3:3-7, 14-17a` (OLM 1981 / Vg. / DR) | Lectionary No. 17 | `appointed alternative` — principal common four-role set (`pc-s06-b-reading-provision-path`). |
| 4 | `first-reading-year-b` | Liturgy of the Word | First Reading (Optional Year B Set) | `Genesis 15:1-6; 21:1-3` | Lectionary No. 17 | `appointed alternative` — optional Year B four-role set (`pc-s06-b-reading-provision-path`). |
| 5 | `responsorial-psalm-common` | Liturgy of the Word | Responsorial Psalm (Common Provision) | `Psalm 128:1-2, 3, 4-5` (Heb.; Vg. `Psalm 127:1-2, 3, 4-5`, zero verse offset) | Lectionary No. 17 | `appointed alternative` — principal common set (`pc-s06-b-reading-provision-path`); GIRM 61 *Graduale* / seasonal options open (`pc-s06-b-responsorial-psalm-options`). |
| 6 | `responsorial-psalm-year-b` | Liturgy of the Word | Responsorial Psalm (Optional Year B Set) | `Psalm 105:1b-2, 3-4, 5-6, 8-9` (Heb.; Vg. `Psalm 104:1b-2, 3-4, 5-6, 8-9`, zero verse offset) | Lectionary No. 17 | `appointed alternative` — optional Year B set (`pc-s06-b-reading-provision-path`); GIRM 61 options open. |
| 7 | `second-reading-common` | Liturgy of the Word | Second Reading (Common, Longer) | `Colossians 3:12-21` | Lectionary No. 17 | `appointed alternative` — principal common longer form (`pc-s06-b-reading-provision-path`). |
| 8 | `second-reading-common-short` | Liturgy of the Word | Second Reading (Common, Shorter) | `Colossians 3:12-17` | Lectionary No. 17 | `appointed alternative` — U.S. shorter form omitting vv. `18–21` (`pc-s06-b-second-reading-common-short`). |
| 9 | `second-reading-year-b` | Liturgy of the Word | Second Reading (Optional Year B Set) | `Hebrews 11:8, 11-12, 17-19` | Lectionary No. 17 | `appointed alternative` — optional Year B set (`pc-s06-b-reading-provision-path`). |
| — | *(Order of Mass)* | Liturgy of the Word | Sequence | GIRM 64 | Order of Mass | `not applicable` (`pc-s06-b-sequence`). |
| 10 | `acclamation-common` | Liturgy of the Word | Gospel Acclamation (Common Provision) | `Colossians 3:15a, 16a` | Lectionary No. 17 | `appointed alternative` — principal common set (`pc-s06-b-reading-provision-path`; GIRM 62). |
| 11 | `acclamation-year-b` | Liturgy of the Word | Gospel Acclamation (Optional Year B Set) | `Hebrews 1:1-2` | Lectionary No. 17 | `appointed alternative` — optional Year B set (`pc-s06-b-reading-provision-path`; GIRM 62). |
| 12 | `gospel-long` | Liturgy of the Word | Gospel (Year B, Longer) | `Luke 2:22-40` | Lectionary No. 17 | `appointed alternative` — longer Year B Gospel (`pc-s06-b-gospel-form`). |
| 13 | `gospel-short` | Liturgy of the Word | Gospel (Year B, Shorter) | `Luke 2:22, 39-40` | Lectionary No. 17 | `appointed alternative` — shorter (*brevior*) Year B Gospel omitting vv. `23–38` (`pc-s06-b-gospel-form`). |
| — | *(Order of Mass)* | Liturgy of the Word | Homily, Creed, Universal Prayer | GIRM 68 | Order of Mass | Homily and Creed **`required`** on Sunday, 27 December 2026 (`pc-s06-b-creed-form`, Nicene or Apostles'). |
| 14 | `prayer-over-the-offerings` | Liturgy of the Eucharist | Prayer over the Offerings | *Hostiam tibi placationis offerimus* (short conclusion IGMR 77) | Shared Missal owner | `required`; withheld status governed by shared owner. |
| 15 | `prefaces-of-the-nativity` | Liturgy of the Eucharist | Prefaces of the Nativity I–III | Proper Nativity Prefaces I–III (locators and withheld status in shared owner) | Shared Missal owner | `required` coupled choice with EP I (proper Nativity *Communicantes* within the Octave), EP II, or EP III; EP IV excluded (`pc-s06-b-preface-and-ep`, GIRM 365). |
| 16 | `communion-antiphon` | Communion Rite | Communion Antiphon | *Deus noster in terris visus est* (`Baruch 3:38` [LXX/RV `3:37`] lead; uncollated lead & withheld status in shared owner) | Shared Missal owner | `required` unless replaced by permitted U.S. sung option (`pc-s06-b-communion-chant`, GIRM 87); Douay–Rheims study English supplied. |
| 17 | `prayer-after-communion` | Communion Rite | Prayer after Communion | *Quos caelestibus reficis sacramentis* (short conclusion IGMR 89) | Shared Missal owner | `required`; withheld status governed by shared owner. |
| 18 | `solemn-blessing-nativity` | Concluding Rites | Optional Solemn Blessing for the Nativity | Optional Nativity Solemn Blessing n. 2 (locators and withheld status in shared owner) | Shared Missal owner | `permitted` optional enrichment (`pc-s06-b-solemn-blessing`, GIRM 90). |
