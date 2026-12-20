# Liturgical Instance Manifest — The Nativity of the Lord: Mass at Dawn (`PC-S05-ABC-DAWN`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Production plan authorization:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../../../guidance/liturgy/propers-production-plan.md) — authorized 2026-12-20 for provider `gemini`, identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn` (standard postconciliar three-document mode; NOT `reference-only`)
- **Permanent parent ID:** `PC-S05`
- **Permanent formula key:** `PC-S05-ABC-DAWN`
- **Full publication slug:** `pc-s05-nativity-of-the-lord-abc-dawn`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) — sole owner of Missal edition verification, witness checksums, 2008 *Notitiae* variation bounds, rights audit, and the collated public-domain Latin text of the Entrance Antiphon (*Lux fulgebit hodie super nos*, Pustet 1862 pp. 17–18). This leaf references that owner and does not restate its Missal collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 15** (*Ad Missam in aurora*, artifact pp. 65–66, printed pp. 11–12); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 15** (invariant across Years A, B, and C).
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America.
- **As-of date:** `2026-12-20`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Friday, 25 December 2026 (`2026-12-25`)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Christmas Time (*Tempus Nativitatis*), opened at Evening Prayer I on 24 December (NUALC n. 33); Solemnity of the Lord — Table of Liturgical Days, Part I, place 2 (NUALC nn. 32–35, 59); Holy Day of Obligation in the United States.
- **Liturgical year cycles vs. celebration reading cycle:**
  - Liturgical year Sunday cycle: `2027 mod 3 = 2` -> **Year B**; independent weekday cycle: `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities and during Christmas Time).
  - **Celebration reading cycle (`PC-S05-ABC-DAWN`):** **`not applicable`** (`ABC` is a verified coverage marker confirming that Lectionary No. 15 is invariant across Years A, B, and C, not a fourth Lectionary cycle).
- **Mass form & ritual context:** Third of the four proper Christmas Masses — **Mass at Dawn** (*Ad Missam in aurora*, Lectionary No. 15), celebrated at early morning on 25 December (between Mass during the Night [No. 14] and Mass during the Day [No. 16], after the evening Vigil Mass of 24 December [No. 13]). Under OLM nn. 14–16, a pastoral rubric permits Christmas Day Masses to draw the most suitable readings from any of the three day formularies; this leaf treats the proper Mass at Dawn formulary (`No. 15`) in full.
- **Occurrence and precedence outcome (`2026-12-25`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` returns `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `candidates = ["nativity", "nativity-lord"]` (resolved as `same_celebration` in `src/sources/calendars/postconciliar/rubrics.yaml`, place 2 `place-2-great-day`), `commemorations = []`, `unresolved = []`.
  - No sanctoral memorial or feast competes with 25 December on the General Roman Calendar or the U.S. Proper Calendar (the historical commemoration of Saint Anastasia once attached to the Roman *stational* Mass at Dawn is not inscribed in the postconciliar General Roman Calendar).
  - Corroborated directly offline by USCCB *Liturgical Calendar for the Dioceses of the United States of America 2027*, `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17: Friday, 25 December 2026 — The Nativity of the Lord, Solemnity, Holyday of Obligation, four Masses with Lectionary 13–16). USCCB Daily Readings HTML pages for 25 December 2026 are not cached locally (explicit offline boundary).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation and rights details live in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s05-abc-dawn-mass-form-choice` | OLM (1981) nn. 14–16; *Missale Romanum* *In Nativitate Domini* | `appointed alternative` | Four Christmas Masses (Nos. 13–16); pastoral cross-selection among the three Day reading sets (Nos. 14–16) | Mass at Dawn (*Ad Missam in aurora*, Lectionary No. 15) is studied whole as the appointed third formulary; pastoral selection from Night (No. 14) or Day (No. 16) readings remains open where pastoral need warrants. |
| `pc-s05-abc-dawn-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (*Lux fulgebit hodie super nos*) / sung entrance options | Open rubrical choice among four U.S. sung options or Missal antiphon (collated public-domain Latin in shared owner); no local choice assumed. |
| `pc-s05-abc-dawn-penitential-act` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `required` (open form choice) | Penitential Act (Forms A, B, or C) | Required Penitential Act (Friday Solemnity; Sunday Sprinkling Rite does not apply); choice among Forms A, B, and C remains open. |
| `pc-s05-abc-dawn-gloria` | IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Required on Solemnities. |
| `pc-s05-abc-dawn-lectionary-readings` | OLM (1981) n. 15; U.S. Lectionary No. 15 | `required` | First Reading (`Isa 62:11–12`), Second Reading (`Titus 3:4–7`), Gospel (`Lk 2:15–20`) | Single appointed form for each reading within Mass at Dawn (no shorter form within No. 15). |
| `pc-s05-abc-dawn-responsorial-psalm` | U.S. GIRM 61; OLM (1981) n. 15 | `required` (with `permitted` sung options) | Responsorial Psalm (`Ps 97 [Vg. 96]:1, 6, 11–12`) | Primary psalm studied in full; seasonal common Christmas psalm or sung *Graduale* / *Graduale Simplex* options remain open under GIRM 61. |
| `pc-s05-abc-dawn-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence at the Nativity of the Lord. |
| `pc-s05-abc-dawn-creed-form` | IGMR 68; U.S. GIRM 68 | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Creed required on Solemnities; choice between Nicene-Constantinopolitan Creed and Apostles' Creed remains open. |
| `pc-s05-abc-dawn-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no Missal proper printed); no local choice assumed. |
| `pc-s05-abc-dawn-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); shared owner | `required` (coupled choice) | Prefaces of the Nativity I–III (`postconciliar:preface:nativity-1`, `-2`, `-3`) + compatible Eucharistic Prayer (EP I with proper *Communicantes* for the Nativity, EP II, or EP III; EP IV excluded) | Coupled proper Preface choice (three Nativity Prefaces permitted; exact texts withheld offline) paired with EP I (carrying proper Nativity *Communicantes*), EP II (GIRM 365(b)), or EP III (GIRM 365(c)); **EP IV excluded** under GIRM 365(d). No local choice assumed. |
| `pc-s05-abc-dawn-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (*Exsulta, filia Sion*, `Zech 9:9` lead) / sung Communion options | Open rubrical choice among four U.S. sung options or Missal antiphon (modern Latin and ICEL English withheld; study English supplied from Douay–Rheims `Zech 9:9`); no local choice assumed. |
| `pc-s05-abc-dawn-solemn-blessing` | U.S. GIRM 90; shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing n. 2 (*In Nativitate Domini*, `postconciliar:2002:solemn-blessings:2`) | Optional *ad libitum* enrichment of final blessing (exact text withheld offline); no local choice assumed. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Lux fulgebit hodie super nos* (`Isa 9:1, 5; Lk 1:33` [Vulgate `Isa 9:2, 6`]; collated public-domain Latin owned by shared owner) |
| 2 | `collect` | Collect | Shared Missal owner | *Da, quaesumus, omnipotens Deus* (withheld) |
| 3 | `first-reading` | First Reading | Lectionary No. 15 (this leaf) | `Isaiah 62:11-12` |
| 4 | `responsorial-psalm` | Responsorial Psalm | Lectionary No. 15 (this leaf) | `Psalm 97:1, 6, 11-12` (Heb.; Vg. `Psalm 96:1, 6, 11-12`) |
| 5 | `second-reading` | Second Reading | Lectionary No. 15 (this leaf) | `Titus 3:4-7` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Lectionary No. 15 (this leaf) | *Alleluia* — `Luke 2:14` |
| 7 | `gospel` | Gospel | Lectionary No. 15 (this leaf) | `Luke 2:15-20` |
| 8 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Munera nostra, quaesumus, Domine* (withheld) |
| 9 | `preface-of-the-nativity` | Prefaces of the Nativity of the Lord I–III | Shared Missal owner | `postconciliar:preface:nativity-1`, `-2`, `-3` (withheld) |
| 10 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Exsulta, filia Sion* (`Zechariah 9:9` lead; modern Latin and ICEL English withheld) |
| 11 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Da nobis, Domine, Filii tui nativitatem* (withheld) |
| 12 | `solemn-blessing-nativity` | Optional Solemn Blessing for the Nativity of the Lord | Shared Missal owner | `postconciliar:2002:solemn-blessings:2` (*In Nativitate Domini*, optional; withheld) |
