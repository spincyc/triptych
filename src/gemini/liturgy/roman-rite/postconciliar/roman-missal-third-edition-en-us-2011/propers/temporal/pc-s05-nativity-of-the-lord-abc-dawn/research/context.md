# Context Resolution — The Nativity of the Lord: Mass at Dawn (`PC-S05-ABC-DAWN`)

## 1. Publication Mode and Production-Plan Authorization

- **Production-plan authorization:** Checked `guidance/liturgy/propers-production-plan.md` (authorized on **2026-12-20** for provider `gemini` and permanent identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn` (`PC-S05-ABC-DAWN`) for Friday, **25 December 2026**, under the three-document contract).
- **Publication mode:** Standard postconciliar three-document mode with **`appointed_text_completeness = "rights-limited"`** (derived canonical print label `Research PDF`, with companions `-synthesis` and `-homily`).
- **Liturgical-family and provider independence:** Independent Gemini postconciliar production under `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/`. Borrows nothing from any GPT or Claude leaf or from the 1962 Roman Rite calendar family.
- **Target homily audience:** `adult parish assembly`.

---

## 2. Exact Proper Identity, Governing Books, Territory, and Shared Owner

- **Permanent parent / formula key:** `PC-S05` / `PC-S05-ABC-DAWN` (`guidance/liturgy/postconciliar-propers-registry.md`).
- **Full publication slug:** `pc-s05-nativity-of-the-lord-abc-dawn`.
- **Canonical leaf directory:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn`.
- **Edition-locale key & territory:** `roman-missal-third-edition-en-us-2011` — Dioceses of the United States of America (`en-US`).
- **Edition-locale registry adoption:** Adopted in `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/registry/formula-dispositions.md` (with dated occurrence recorded in `propers/registry/occurrences-2026.md`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md` (registry-fixed path for `PC-S05`, created before this leaf).
  - **Ownership boundary:** That shared owner alone carries the Missal formulary collation across the four Nativity Masses, witness checksums, 2008 *Notitiae* variation bounds, rights audit, and the collated public-domain Latin body of the Dawn Entrance Antiphon (*Lux fulgebit hodie super nos*, Pustet 1862 pp. 17–18). This leaf references that owner (`instance/manifest.md`, `propers/verified.md`, `research/review-dependencies.toml`) rather than duplicating its collation.
- **Governing liturgical books:**
  1. *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008).
  2. *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; U.S. Collect conclusion emendation effective 17 February 2021).
  3. *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 15** (*Ad Missam in aurora*, artifact pp. 65–66, printed pp. 11–12); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 15** (invariant across Years A, B, and C).
  4. *Institutio Generalis Missalis Romani* (2002) / *General Instruction of the Roman Missal* (U.S., 2011, emended 2021); *Normae universales de anno liturgico et de calendario* (NUALC).

---

## 3. Civil Date, Cycle, and Occurrence Resolution (`2026-12-25`)

- **Requested civil date:** Friday, **25 December 2026** (`2026-12-25`).
- **Liturgical year and cycle calculation:**
  - Under NUALC nn. 32–35, 40, and 44 and OLM *Praenotanda* n. 66.2 (fn. 102), liturgical year 2026–2027 begins at Evening Prayer I of the First Sunday of Advent (`2026-11-29`, the Sunday closest to 30 November and the fourth Sunday before Friday, 25 December 2026) and runs through Saturday, `2027-11-27` (ending civil year `Y = 2027`).
  - Christmas Time (*Tempus Nativitatis*) opens at Evening Prayer I of the Nativity of the Lord on Thursday, 24 December 2026 (NUALC n. 33). Friday, `2026-12-25` is the **Solemnity of the Nativity of the Lord** (*In Nativitate Domini*), a Holy Day of Obligation in the United States.
  - **Liturgical year cycles:** Sunday Lectionary cycle `2027 mod 3 = 2` -> **Year B**; independent weekday cycle `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities and during Christmas Time).
  - **Celebration reading cycle (`PC-S05-ABC-DAWN`):** **`not applicable`**. `ABC` is a verified coverage marker indicating that Lectionary No. 15 repeats invariantly across Years A, B, and C without three-year cycle variation.
- **Computed finding aid:** `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` returns:
  - `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `candidates = ["nativity", "nativity-lord"]` (resolved as `same_celebration` in `src/sources/calendars/postconciliar/rubrics.yaml`, place 2 `place-2-great-day`), `commemorations = []`, `unresolved = []`.
- **Precedence and four-Mass structure:**
  - Under NUALC nn. 32–35 and 59 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`), the Nativity of the Lord occupies **Table of Liturgical Days, Part I, place 2** (with Epiphany, Ascension, and Pentecost, immediately beneath the Paschal Triduum). No sanctoral celebration competes on 25 December in the General Roman Calendar or the U.S. Proper Calendar (the older Roman commemoration of Saint Anastasia at the Dawn Mass does not appear in the postconciliar General Roman Calendar).
  - Unique in the Roman Rite, the Nativity carries **four proper Mass formularies**: Vigil Mass (No. 13, 24 December evening), Mass during the Night (No. 14), **Mass at Dawn** (No. 15, this leaf), and Mass during the Day (No. 16). Under OLM nn. 14–16, pastoral discretion allows any of the three Christmas Day Masses to draw readings from the other two day sets, while each Mass retains its own proper appointed set when celebrated at its proper hour.
- **Dated official witnesses in `src/sources/`:**
  - Verified front-matter passages of USCCB *Liturgical Calendar 2026* and *2027* (`principal-celebrations-and-cycles`) confirm liturgical year 2027 opening `2026-11-29` under Sunday Cycle B / Weekday Cycle I.
  - Verified passage `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17) explicitly witnesses Friday, 25 December 2026 — The Nativity of the Lord (Solemnity, Holyday of Obligation) with all four Masses (Lectionary Nos. 13–16).
  - OLM (1981) nn. 13–16 were verified directly at artifact pp. 65–66 (printed pp. 11–12) on 2026-08-01 (`propers.yaml`).
  - **Open offline boundary:** USCCB Daily Readings HTML pages for 25 December 2026 are not cached locally in `src/sources/`; protected proclaimed English wording of the U.S. Lectionary and Missal is neither retained nor reconstructed.

---

## 4. Complete Ordered Text-Bearing Element Inventory

Every text-bearing variable element of `PC-S05-ABC-DAWN` in liturgical order, synchronized with `proper-components.toml`, `chronology-inputs.toml`, and `instance/manifest.md`:

| Order | Planned Key | Liturgical Place | Textual Unit | Exact Locus / Identifier | Owner | Status & Alternative Branches |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Introductory Rites | Entrance Antiphon | *Lux fulgebit hodie super nos* (`Isa 9:1, 5; Lk 1:33` [Vg. `Isa 9:2, 6`]; collated public-domain Latin in shared owner) | Shared Missal owner | `required` unless replaced by a permitted U.S. sung option (`pc-s05-abc-dawn-entrance-chant`, GIRM 48); collated public-domain Latin printed (Pustet 1862 pp. 17–18); ICEL English withheld. |
| — | *(Order of Mass)* | Introductory Rites | Penitential Act | *Ordo Missae* nn. 3–6; GIRM 51 | Order of Mass | `required` Penitential Act (Forms A, B, or C; `pc-s05-abc-dawn-penitential-act`). |
| — | *(Order of Mass)* | Introductory Rites | *Gloria in excelsis* | IGMR / GIRM 53 | Order of Mass | `required` on Solemnities (`pc-s05-abc-dawn-gloria`). |
| 2 | `collect` | Introductory Rites | Collect | *Da, quaesumus, omnipotens Deus* (Missal audit in shared owner) | Shared Missal owner | `required`; single appointed Collect (long conclusion, IGMR 54; Feb. 2021 U.S. emendation); modern Latin and ICEL English withheld. |
| 3 | `first-reading` | Liturgy of the Word | First Reading | **Isaiah 62:11–12** (OLM 1981 n. 15, artifact pp. 65–66 / printed pp. 11–12; U.S. Lectionary No. 15) | Lectionary No. 15 (this leaf) | `required`; single form within Mass at Dawn (pastoral OLM nn. 14–16 cross-Mass option noted in `pc-s05-abc-dawn-mass-form-choice`). |
| 4 | `responsorial-psalm` | Liturgy of the Word | Responsorial Psalm | **Psalm 97 (Vg. 96):1, 6, 11–12** (OLM 1981 n. 15; U.S. Lectionary No. 15) | Lectionary No. 15 (this leaf) | `required` primary psalm; seasonal common Christmas psalm or sung *Graduale* / *Graduale Simplex* options remain open under GIRM 61 (`pc-s05-abc-dawn-responsorial-psalm`). |
| 5 | `second-reading` | Liturgy of the Word | Second Reading | **Titus 3:4–7** (OLM 1981 n. 15; U.S. Lectionary No. 15) | Lectionary No. 15 (this leaf) | `required`; single form within Mass at Dawn. |
| — | *(Order of Mass)* | Liturgy of the Word | Sequence | GIRM 64 | Order of Mass | `not applicable` on the Nativity (`pc-s05-abc-dawn-sequence`). |
| 6 | `gospel-acclamation` | Liturgy of the Word | Gospel Acclamation | **Alleluia** — **Luke 2:14** (OLM 1981 n. 15; U.S. Lectionary No. 15) | Lectionary No. 15 (this leaf) | `required` (outside Lent the Alleluia is used, GIRM 62; exact U.S. Lectionary wording withheld). |
| 7 | `gospel` | Liturgy of the Word | Gospel | **Luke 2:15–20** (OLM 1981 n. 15; U.S. Lectionary No. 15) | Lectionary No. 15 (this leaf) | `required`; continuous six-verse pericope (single form within Mass at Dawn). |
| — | *(Order of Mass)* | Liturgy of the Word | Homily, Creed, Universal Prayer | IGMR / GIRM 68; *Ordo Missae* pp. 303–308 | Order of Mass | Homily required (Holy Day of Obligation) and Universal Prayer required; Creed `required` (Solemnity) with `permitted` Apostles' Creed option (`pc-s05-abc-dawn-creed-form`). |
| — | *(Order of Mass)* | Liturgy of the Eucharist | Offertory Chant | GIRM 74 | Order of Mass | `permitted` open U.S. chant options (`pc-s05-abc-dawn-offertory-chant`); no Missal proper printed. |
| 8 | `prayer-over-the-offerings` | Liturgy of the Eucharist | Prayer over the Offerings | *Munera nostra, quaesumus, Domine* (Missal audit in shared owner) | Shared Missal owner | `required`; single prayer (short conclusion, IGMR 77); modern Latin and ICEL English withheld. |
| 9 | `preface-of-the-nativity` | Liturgy of the Eucharist | Preface (coupled with Eucharistic Prayer) | **Prefaces of the Nativity I–III** (`postconciliar:preface:nativity-1`, `-2`, `-3`; Missal audit in shared owner) | Shared Missal owner | `required` proper Preface slot (three Nativity Prefaces permitted; exact texts withheld offline), coupled (`pc-s05-abc-dawn-preface-and-ep`) with open choice of EP I (carrying proper Nativity *Communicantes*), EP II (GIRM 365(b)), or EP III (GIRM 365(c)); **EP IV excluded** under GIRM 365(d). |
| 10 | `communion-antiphon` | Communion Rite | Communion Antiphon | *Exsulta, filia Sion* (`Zech 9:9` lead; Missal audit in shared owner) | Shared Missal owner | `required` unless replaced by a permitted U.S. sung option (`pc-s05-abc-dawn-communion-chant`, GIRM 87); modern Latin and ICEL English withheld; Douay–Rheims `Zech 9:9` supplies study English with non-proclaimed notice. |
| 11 | `prayer-after-communion` | Communion Rite | Prayer after Communion | *Da nobis, Domine, Filii tui nativitatem* (Missal audit in shared owner) | Shared Missal owner | `required`; single prayer (short conclusion, IGMR 89); modern Latin and ICEL English withheld. |
| 12 | `solemn-blessing-nativity` | Concluding Rites | Optional Solemn Blessing for the Nativity of the Lord | GIRM 90; `postconciliar:2002:solemn-blessings:2` (*In Nativitate Domini*; Missal audit in shared owner) | Shared Missal owner / Order of Mass | `permitted` *ad libitum* enrichment of the required final blessing (`pc-s05-abc-dawn-solemn-blessing`); modern wording withheld. |

**Complete semantic branch list (synchronized with `instance/manifest.md`):**
`pc-s05-abc-dawn-mass-form-choice`, `pc-s05-abc-dawn-entrance-chant`, `pc-s05-abc-dawn-penitential-act`, `pc-s05-abc-dawn-gloria`, `pc-s05-abc-dawn-lectionary-readings`, `pc-s05-abc-dawn-responsorial-psalm`, `pc-s05-abc-dawn-sequence`, `pc-s05-abc-dawn-creed-form`, `pc-s05-abc-dawn-offertory-chant`, `pc-s05-abc-dawn-preface-and-ep`, `pc-s05-abc-dawn-communion-chant`, `pc-s05-abc-dawn-solemn-blessing`.

---

## 5. Lawful Study-Text Routes and Rights Boundaries

- **Prohibited reproductions:** No ICEL 2010/2011 *Roman Missal* English, no CCD/USCCB *Lectionary for Mass* (NAB/NABRE) English, no GIA/Conception Abbey Revised Grail psalmody, and no withheld modern Latin prayer or antiphon bodies (*Da, quaesumus, omnipotens Deus*, *Munera nostra*, Nativity Prefaces I–III, *Exsulta, filia Sion*, *Da nobis, Domine, Filii tui nativitatem*, Solemn Blessing n. 2) may be reproduced, reconstructed, or closely paraphrased.
- **Public-domain Entrance Antiphon Latin:** The collated public-domain Latin text of *Lux fulgebit hodie super nos* (Pustet 1862 pp. 17–18) is owned by `shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`; Fr. Francis Xavier Lasance's 1945 English rendering (p. 140) is cited strictly as a historical antecedent English witness and never as ICEL 2011.
- **Public-domain Scripture study text:** Tracked **Douay–Rheims (Challoner)** (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`) with the mandatory standing notice that it is a public-domain study translation and not the approved proclaimed English of the U.S. *Lectionary for Mass*. Tracked **Clementine Vulgate**, **Revised Version (1895)**, **Brenton Septuagint**, **SBL Greek New Testament (Luke)**, and **Robinson–Pierpont Byzantine Greek (Luke)** serve as textual and translational controls.
