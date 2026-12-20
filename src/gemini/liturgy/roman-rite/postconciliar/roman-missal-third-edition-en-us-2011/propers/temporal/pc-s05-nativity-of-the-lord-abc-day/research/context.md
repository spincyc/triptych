# Context Resolution — The Nativity of the Lord: Mass during the Day (`PC-S05-ABC-DAY`)

## 1. Publication Mode and Identity

- **Publication mode:** Standard postconciliar three-document mode with **`appointed_text_completeness = "rights-limited"`** (derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Liturgical-family and provider independence:** Independent Gemini postconciliar production under `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/`. Borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family.
- **Target homily audience:** `adult parish assembly`.
- **Permanent parent / formula key:** `PC-S05` / `PC-S05-ABC-DAY` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Full publication slug:** `pc-s05-nativity-of-the-lord-abc-day`.
- **Canonical leaf directory:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-day`.
- **Edition-locale key & territory:** `roman-missal-third-edition-en-us-2011` — Dioceses of the United States of America (`en-US`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md` (already established prior to this leaf). It alone carries the Missal formulary collation across all four Christmas Masses, witness checksums, 2008 *Notitiae* bounds, rights audit, and the collated public-domain Latin bodies for *Puer natus est nobis*, *Dies sanctificatus*, *Viderunt omnes fines terrae*, and *Praesta, misericors Deus*.

---

## 2. Governing Liturgical Books, Civil Date, Cycle, and Occurrence Resolution (`2026-12-25`)

- **Governing liturgical books:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; U.S. Collect conclusion emendation effective 17 February 2021).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 16** (*Ad Missam in die*); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 16**.
  4. *Institutio Generalis Missalis Romani* (2002) / *General Instruction of the Roman Missal* (U.S., 2011, emended 2021); *Normae universales de anno liturgico et de calendario* (NUALC); *Codex Iuris Canonici* (1983), cc. 1246–1248, 1250–1251.
- **Requested civil date:** Friday, **25 December 2026** (`2026-12-25`).
- **Liturgical year and cycle resolution:**
  - Liturgical year 2026–2027 opens at Evening Prayer I of the First Sunday of Advent (`2026-11-29`) and runs through Saturday, `2027-11-27` (ending civil year `Y = 2027`; Sunday Cycle **B**, Weekday Cycle **I**).
  - **Celebration reading cycle (`PC-S05-ABC-DAY`):** **`not applicable`**. `ABC` is an invariant coverage marker confirming that Lectionary No. 16 applies identically across Years A, B, and C.
  - **Holy Day of Obligation and Friday abstinence:** The Nativity of the Lord is a Holy Day of Obligation in the United States (1983 CIC c. 1246; USCCB *Liturgical Calendar 2027*, artifact pp. 15–17). Because 25 December 2026 falls on a Friday and holds the rank of Solemnity, universal Friday abstinence is lifted (1983 CIC c. 1251).
- **Precedence and computed finding aid:**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` returns `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = false`, `appointed = null`, `candidates = ["nativity", "nativity-lord"]`, `commemorations = []`, `unresolved = []`. The two candidate keys are collapsed as one celebration (*The Nativity of the Lord*) under `rubrics.yaml` (`same_celebration`) and confirmed by NUALC nn. 32–35, 59–60 and USCCB *Liturgical Calendar 2027*.
  - Under NUALC nn. 32–35, 59, the Nativity of the Lord stands in **Table of Liturgical Days, Part I, place 2** (with Epiphany, Ascension, and Pentecost), admitting no competing commemoration.
  - Corroborated offline by `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17). USCCB Daily Readings HTML for `2026-12-25` is not cached locally (explicit offline boundary).

---

## 3. Complete Ordered Text-Bearing Element Inventory (`PC-S05-ABC-DAY`)

| Order | Planned Key | Liturgical Place | Textual Unit | Exact Locus / Identifier | Owner | Status & Branches |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Introductory Rites | Entrance Antiphon | *Puer natus est nobis* (`Is 9:5` [Vg. `9:6`] adaptation; collated Latin owned by shared owner) | Shared Missal owner | `required` unless replaced by permitted U.S. sung option (`pc-s05-day-entrance-chant`, GIRM 48); ICEL English withheld. |
| — | *(Order of Mass)* | Introductory Rites | Penitential Act & *Gloria in excelsis* | *Ordo Missae* nn. 3–6; IGMR 51, 53 | Order of Mass | Penitential Act Forms A/B/C (`pc-s05-day-penitential-act`); *Gloria* **`required`** (`pc-s05-day-gloria`). |
| 2 | `collect` | Introductory Rites | Collect | *Deus, qui humanae substantiae dignitatem* (withheld; long conclusion IGMR 54) | Shared Missal owner | `required`; modern Latin and ICEL English withheld (`body_status = "removed"`). |
| 3 | `first-reading` | Liturgy of the Word | First Reading | `Isaiah 52:7-10` | Lectionary No. 16 | `required` (continuous 4 verses; OLM nn. 14–16 pastoral swap branch `pc-s05-day-pastoral-readings-swap`). |
| 4 | `responsorial-psalm` | Liturgy of the Word | Responsorial Psalm | `Psalm 98:1, 2-3ab, 3cd-4, 5-6` (Vg. `Psalm 97:1, 2-3ab, 3cd-4, 5-6`) | Lectionary No. 16 | `required` primary psalm (`pc-s05-day-responsorial-psalm-options`, GIRM 61). |
| 5 | `second-reading` | Liturgy of the Word | Second Reading | `Hebrews 1:1-6` | Lectionary No. 16 | `required` (continuous 6 verses). |
| — | *(Order of Mass)* | Liturgy of the Word | Sequence | GIRM 64 | Order of Mass | `not applicable` (`pc-s05-day-sequence`). |
| 6 | `gospel-acclamation` | Liturgy of the Word | Gospel Acclamation | *Dies sanctificatus illuxit nobis* (collated Latin owned by shared owner) | Shared Missal / Lectionary No. 16 | `required` (OLM n. 16; GIRM 62); ICEL/CCD English withheld. |
| 7 | `gospel-long` | Liturgy of the Word | Gospel (Longer Form) | `John 1:1-18` | Lectionary No. 16 | `appointed alternative` (longer primary form, `pc-s05-day-gospel-form`). |
| 8 | `gospel-short` | Liturgy of the Word | Gospel (Shorter Form) | `John 1:1-5, 9-14` | Lectionary No. 16 | `appointed alternative` (*brevior*, omitting vv. `6–8` and `15–18`, `pc-s05-day-gospel-form`). |
| — | *(Order of Mass)* | Liturgy of the Word | Homily, Creed, Universal Prayer | GIRM 68; *Ordo Missae* | Order of Mass | Homily and Creed **`required`** (`pc-s05-day-creed-form`, Nicene or Apostles'). |
| 9 | `prayer-over-the-offerings` | Liturgy of the Eucharist | Prayer over the Offerings | *Oblatio tibi sit, Domine* (withheld; short conclusion IGMR 77) | Shared Missal owner | `required`; modern Latin and ICEL English withheld (`body_status = "removed"`). |
| 10 | `prefaces-of-the-nativity` | Liturgy of the Eucharist | Prefaces of the Nativity I–III | `postconciliar:preface:nativity-1..3` (locators owned by shared owner) | Shared Missal owner | `required` coupled choice with EP I (proper Christmas *Communicantes*), EP II, or EP III; EP IV excluded (`pc-s05-day-preface-and-ep`, GIRM 365). |
| 11 | `communion-antiphon` | Communion Rite | Communion Antiphon | *Viderunt omnes fines terrae* (`Ps 98 [Vg. 97]:3`; collated Latin owned by shared owner) | Shared Missal owner | `required` unless replaced by permitted U.S. sung option (`pc-s05-day-communion-chant`, GIRM 87); ICEL English withheld. |
| 12 | `prayer-after-communion` | Communion Rite | Prayer after Communion | *Praesta, misericors Deus* (collated Latin owned by shared owner) | Shared Missal owner | `required`; collated Latin permitted; ICEL English withheld. |
| 13 | `solemn-blessing-nativity` | Concluding Rites | Optional Solemn Blessing for the Nativity | *In Nativitate Domini*, Solemn Blessing n. 2 (`postconciliar:2002:solemn-blessings:2`, locators owned by shared owner) | Shared Missal owner | `permitted` optional enrichment (`pc-s05-day-solemn-blessing`, GIRM 90); exact text withheld offline. |
