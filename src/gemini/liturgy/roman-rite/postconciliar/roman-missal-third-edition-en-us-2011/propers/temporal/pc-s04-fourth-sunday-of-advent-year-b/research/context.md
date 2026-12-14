# Context Resolution — Fourth Sunday of Advent, Year B (`PC-S04-B`)

## 1. Publication Mode and Production-Plan Authorization

- **Production-plan authorization:** Checked `guidance/liturgy/propers-production-plan.md` (authorized on **2026-12-14** for provider `gemini` and permanent identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b` (`PC-S04-B`) for Sunday, **20 December 2026**, under the three-document contract).
- **Publication mode:** Standard postconciliar three-document mode with **`appointed_text_completeness = "rights-limited"`** (derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Liturgical-family and provider independence:** Independent Gemini postconciliar production under `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/`. Borrows nothing from any GPT or Claude leaf or from the 1962 Roman Rite calendar family.
- **Target homily audience:** `adult parish assembly`.

---

## 2. Exact Proper Identity, Governing Books, Territory, and Shared Owner

- **Permanent parent / formula key:** `PC-S04` / `PC-S04-B` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Full publication slug:** `pc-s04-fourth-sunday-of-advent-year-b`.
- **Canonical leaf directory:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b`.
- **Edition-locale key & territory:** `roman-missal-third-edition-en-us-2011` — Dioceses of the United States of America (`en-US`).
- **Edition-locale registry adoption:** Adopted in `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/registry/formula-dispositions.md` (with dated occurrence recorded in `propers/registry/occurrences-2026.md`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md` (registry-fixed path for `PC-S04`, created before this leaf).
  - **Ownership boundary:** That shared owner alone carries the Missal formulary collation, witness checksums, 2008 *Notitiae* variation bounds, rights audit, the collated public-domain Latin body for the Collect (*Gratiam tuam*), and historical sacramentary antecedents. This leaf references that owner (`instance/manifest.md`, `propers/verified.md`, `research/review-dependencies.toml`) rather than duplicating its collation.
- **Governing liturgical books:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; U.S. Collect conclusion emendation effective 17 February 2021).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 11** (Year B); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 11** (and Common Responsorial Psalms for Advent, **No. 174**).
  4. *Institutio Generalis Missalis Romani* (2002) / *General Instruction of the Roman Missal* (U.S., 2011, emended 2021); *Normae universales de anno liturgico et de calendario* (NUALC).

---

## 3. Civil Date, Cycle, and Occurrence Resolution (`2026-12-20`)

- **Requested civil date:** Sunday, **20 December 2026** (`2026-12-20`).
- **Liturgical year and cycle calculation:**
  - Under NUALC nn. 40 and 44 and OLM *Praenotanda* n. 66.2 (fn. 102), liturgical year 2026–2027 begins at Evening Prayer I of the First Sunday of Advent (`2026-11-29`, the Sunday closest to 30 November and the fourth Sunday before Friday, 25 December 2026) and runs through Saturday, `2027-11-27` (ending civil year `Y = 2027`).
  - Sunday, `2026-12-20` is First Sunday of Advent + 21 days = **Fourth Sunday of Advent** (*Dominica IV Adventus*).
  - **Sunday Lectionary cycle:** `2027 mod 3 = 2` -> **Year B**. Exact match with requested target `PC-S04-B`.
  - **Independent weekday Lectionary cycle:** `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69). Recorded for completeness only; non-governing on Sundays and in Advent.
- **Computed finding aid:** `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-20 --format json` returns:
  - `year = 2027`, `season = "advent"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = true`, `appointed = "advent-4"`, `commemorations = []`, `unresolved = []`.
  - `candidates`: `advent-4` (`Fourth Sunday of Advent`, temporal, `First Sunday of Advent +21`).
- **Precedence and occurrence resolution:**
  - Under NUALC nn. 5, 14, 59–60 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`) and `src/sources/calendars/postconciliar/rubrics.yaml`, the Fourth Sunday of Advent occupies **Table of Liturgical Days, Part I, place 2** (Sundays of Advent, Lent, and Easter).
  - It completely displaces the privileged late-Advent weekday of **20 December** (Part II, place 9; OLM n. 196; `feriae-adventus-175-201`) with no transfer or commemoration.
  - **Sanctoral & U.S. Proper Calendar check:** No celebration on the General Roman Calendar or the U.S. Proper Calendar falls on 20 December (the nearest sanctoral celebration is St. Peter Canisius, Optional Memorial on Monday, 21 December). Even a local/diocesan proper solemnity (place 4) would yield to a Sunday of Advent (place 2) under NUALC 5, 59–60.
- **Dated official witnesses in `src/sources/`:**
  - Verified front-matter passages of USCCB *Liturgical Calendar 2026* (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.principal-celebrations-and-cycles`) and *2027* (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.principal-celebrations-and-cycles`) confirm `2026-11-29` as the First Sunday of Advent and Cycle B / Weekday Cycle I for liturgical year 2027.
  - Restricted metadata lead for USCCB Daily Readings (`artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-10-page-for-2026-12-20.lectionary-11-3f663810`, `https://bible.usccb.org/bible/readings/122026.cfm`) confirms heading "Fourth Sunday of Advent", Lectionary **11**, five appointed locators (`2 Samuel 7:1-5, 8b-12, 14a, 16`; `Psalm 89:2-3, 4-5, 27, 29` with response locator `2a`; `Romans 16:25-27`; `Alleluia Luke 1:38`; `Luke 1:26-38`), and no "Or" alternatives.
  - OLM (1981) n. 11 was verified directly from artifact p. 62 (printed p. 8) in tracked source metadata.
  - **Open offline boundary:** The individual `2026-12-20` day entry of restricted `2027cal.pdf` and the protected body text of `https://bible.usccb.org/bible/readings/122026.cfm` are not retained in Git or reproduced here.

---

## 4. Complete Ordered Text-Bearing Element Inventory

Every text-bearing variable element of `PC-S04-B` in liturgical order, synchronized with `proper-components.toml`, `chronology-inputs.toml`, and `instance/manifest.md`:

| Order | Planned Key | Liturgical Place | Textual Unit | Exact Locus / Identifier | Owner | Status & Alternative Branches |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Introductory Rites | Entrance Antiphon | *Rorate, caeli* (`Is 45:8` lead; Missal audit in shared owner) | Shared Missal owner | `required` unless replaced by a permitted U.S. sung option (`pc-s04-b-entrance-chant`, GIRM 48); modern wording withheld. |
| — | *(Order of Mass)* | Introductory Rites | Penitential Act / Sprinkling Rite | *Ordo Missae* nn. 3–6; GIRM 51 | Order of Mass | `permitted` branch (`pc-s04-b-penitential-or-sprinkling`): Penitential Act Forms A/B/C or optional Sunday Sprinkling Rite. |
| — | *(Order of Mass)* | Introductory Rites | *Gloria in excelsis* | IGMR / GIRM 53 | Order of Mass | `omitted` on Sundays of Advent (`pc-s04-b-gloria`). |
| 2 | `collect` | Introductory Rites | Collect | *Gratiam tuam* (collated public-domain Latin body and historical antecedent English owned in shared formulary) | Shared Missal owner | `required`; single appointed Collect (long conclusion, IGMR 54; Feb. 2021 U.S. English emendation); ICEL English withheld. |
| 3 | `first-reading` | Liturgy of the Word | First Reading | **2 Samuel 7:1–5, 8b–12, 14a, 16** (OLM 1981 n. 11, artifact p. 62 / printed p. 8; U.S. Lectionary No. 11) | Year B Lectionary (this leaf) | `required`; single form (omits vv. `6–8a`, `13`, `14b–15`; no shorter form). |
| 4 | `responsorial-psalm` | Liturgy of the Word | Responsorial Psalm | **Psalm 89 (Vg. 88):2–3, 4–5, 27, 29** (response locator `2a`; OLM 1981 n. 11; U.S. Lectionary No. 11) | Year B Lectionary (this leaf) | `required` primary psalm; closed `appointed alternative` (`pc-s04-b-responsorial-psalm-common`): U.S. Lectionary No. 174 Common Responsorial Psalms for Advent (Ps 25 [Vg. 24] or Ps 85 [Vg. 84]) or *Graduale*/*Graduale Simplex* when sung (GIRM 61). |
| 5 | `second-reading` | Liturgy of the Word | Second Reading | **Romans 16:25–27** (OLM 1981 n. 11; U.S. Lectionary No. 11) | Year B Lectionary (this leaf) | `required`; single form (no shorter form). |
| — | *(Order of Mass)* | Liturgy of the Word | Sequence | GIRM 64 | Order of Mass | `not applicable` in Advent (`pc-s04-b-sequence`). |
| 6 | `gospel-acclamation` | Liturgy of the Word | Gospel Acclamation | **Alleluia** — **Luke 1:38** (OLM 1981 n. 11; U.S. Lectionary No. 11) | Year B Lectionary (this leaf) | `required` (outside Lent the Alleluia is used, GIRM 62; exact U.S. Lectionary wording withheld). |
| 7 | `gospel` | Liturgy of the Word | Gospel | **Luke 1:26–38** (OLM 1981 n. 11; U.S. Lectionary No. 11) | Year B Lectionary (this leaf) | `required`; continuous 13-verse Annunciation pericope (no shorter form). |
| — | *(Order of Mass)* | Liturgy of the Word | Homily, Creed, Universal Prayer | GIRM 68; *Ordo Missae* pp. 303–308 | Order of Mass | Homily and Universal Prayer `required`; Creed `required` with `permitted` Apostles' Creed option (`pc-s04-b-creed-form`). |
| — | *(Order of Mass)* | Liturgy of the Eucharist | Offertory Chant | GIRM 74 | Order of Mass | `permitted` open U.S. chant options (`pc-s04-b-offertory-chant`); no Missal proper printed. |
| 8 | `prayer-over-the-offerings` | Liturgy of the Eucharist | Prayer over the Offerings | *Altari tuo* (Missal audit in shared owner) | Shared Missal owner | `required`; single prayer (short conclusion, IGMR 77); modern Latin and ICEL English withheld. |
| 9 | `preface-of-advent-ii` | Liturgy of the Eucharist | Preface (coupled with Eucharistic Prayer) | **Advent Preface II** (`postconciliar:preface:advent-2`; Missal audit in shared owner) | Shared Missal owner | `required` seasonal Preface slot, coupled (`pc-s04-b-preface-and-ep`) with open choice of EP I (no proper Advent inserts), EP II, or EP III; **EP IV excluded** when a proper/seasonal Preface is used (GIRM 365(d)). |
| 10 | `communion-antiphon` | Communion Rite | Communion Antiphon | *Ecce Virgo concipiet* (`Is 7:14` lead; Missal audit in shared owner) | Shared Missal owner | `required` unless replaced by a permitted U.S. sung option (`pc-s04-b-communion-chant`, GIRM 87); modern wording withheld. |
| 11 | `prayer-after-communion` | Communion Rite | Prayer after Communion | *Sumpto pignore* (Missal audit in shared owner) | Shared Missal owner | `required`; single prayer (short conclusion, IGMR 89); modern Latin and ICEL English withheld. |
| 12 | `solemn-blessing-advent` | Concluding Rites | Optional Solemn Blessing for Advent / Prayer over the People | GIRM 90; `postconciliar:2002:solemn-blessings:1` (*In Adventu*; Missal audit in shared owner) | Shared Missal owner / Order of Mass | `permitted` *ad libitum* enrichment of the required final blessing (`pc-s04-b-solemn-blessing`); modern wording withheld. |

**Complete semantic branch list (synchronized with `instance/manifest.md`):**
`pc-s04-b-occurrence-feria-dec-20`, `pc-s04-b-entrance-chant`, `pc-s04-b-penitential-or-sprinkling`, `pc-s04-b-gloria`, `pc-s04-b-lectionary-readings`, `pc-s04-b-responsorial-psalm-common`, `pc-s04-b-sequence`, `pc-s04-b-creed-form`, `pc-s04-b-offertory-chant`, `pc-s04-b-preface-and-ep`, `pc-s04-b-communion-chant`, `pc-s04-b-solemn-blessing`.

---

## 5. Lawful Study-Text Routes and Rights Boundaries

- **Prohibited reproductions:** No ICEL 2010/2011 *Roman Missal* English, no CCD/USCCB *Lectionary for Mass* (NAB/NABRE) English, no GIA/Conception Abbey Revised Grail psalmody, and no withheld modern Latin prayer bodies (*Altari tuo*, Preface II of Advent, *Sumpto pignore*, Advent Solemn Blessing) may be reproduced, reconstructed, or closely paraphrased.
- **Public-domain Collect Latin:** The collated public-domain Latin text of *Gratiam tuam* and its historical English antecedent (Cummiskey 1861) are owned by `shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`; Cummiskey 1861 is cited strictly as historical antecedent English, never as ICEL 2011.
- **Public-domain Scripture study text:** Tracked **Douay–Rheims (Challoner)** (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`) with the mandatory standing notice that it is a public-domain study translation and not the approved proclaimed English of the U.S. *Lectionary for Mass*. Tracked **Clementine Vulgate**, **Revised Version (1895)**, **Brenton Septuagint**, **SBL Greek New Testament (Luke)**, and **Robinson–Pierpont Byzantine Greek (Luke)** serve as textual and translational controls.
