# Liturgical Instance Manifest — Fourth Sunday of Advent, Year B (`PC-S04-B`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Production plan authorization:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../../../guidance/liturgy/propers-production-plan.md) — authorized 2026-12-14 for provider `gemini`, identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s04-fourth-sunday-of-advent-year-b` (standard postconciliar three-document mode; NOT `reference-only`)
- **Permanent parent ID:** `PC-S04`
- **Permanent formula key:** `PC-S04-B`
- **Full publication slug:** `pc-s04-fourth-sunday-of-advent-year-b`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md`](../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md) — sole owner of Missal edition verification, witness checksums, 2008 *Notitiae* variation bounds, rights audit, and historical sacramentary/missal antecedents. This leaf references that owner and does not restate its collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 11** (Year B); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 11** (with Common Responsorial Psalms for Advent at **No. 174**).
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America.
- **As-of date:** `2026-12-14`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Sunday, 20 December 2026 (`2026-12-20`)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Late Advent (17–24 December); Sunday of Advent — Table of Liturgical Days, Part I, place 2 (NUALC n. 59)
- **Sunday Lectionary cycle:** `2027 mod 3 = 2` -> **Year B** (exact match with `PC-S04-B`)
- **Independent weekday Lectionary cycle:** `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Sundays and in Advent)
- **Mass form & ritual context:** Ordinary Sunday Mass (single Mass form; anticipated Saturday evening Masses on `2026-12-19` use the same proper)
- **Occurrence and precedence outcome (`2026-12-20`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-20 --format json` returns `year = 2027`, `season = "advent"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = true`, `appointed = "advent-4"`, `candidates = [advent-4]` (`First Sunday of Advent +21`), `commemorations = []`, `unresolved = []`.
  - No fixed-date sanctoral celebration falls on 20 December in the General Roman Calendar or U.S. Proper Calendar (`Saint Peter Canisius` is Monday, `2026-12-21`). The privileged late-Advent weekday of 20 December (Part II, place 9, OLM n. 196) yields to the Fourth Sunday of Advent (Part I, place 2) under NUALC nn. 5, 59–60 without transfer or commemoration.
  - Corroborated offline by verified front-matter passages of USCCB *Liturgical Calendar 2026* and *2027* (`principal-celebrations-and-cycles`) and registered USCCB Daily Readings metadata for `2026-12-20` (`lectionary-11-3f663810`). Direct inspection of the `2026-12-20` day entry in `2027cal.pdf` and live HTML of `122026.cfm` remains a standing offline boundary (see [`occurrences-2026.md`](../../../registry/occurrences-2026.md)).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation and rights details live in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s04-b-occurrence-feria-dec-20` | NUALC nn. 5, 59–60; 20 December falling on Sunday in 2026 | `omitted` | Privileged late-Advent weekday of 20 December (OLM n. 196) | Displaced without transfer or commemoration; temporal Sunday `PC-S04-B` celebrated whole. |
| `pc-s04-b-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (*Rorate, caeli*) / sung entrance options | Open rubrical choice among four U.S. sung options or Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s04-b-penitential-or-sprinkling` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Penitential Act (Forms A/B/C) or Sunday Sprinkling Rite | Open rubrical choice; no local choice assumed. |
| `pc-s04-b-gloria` | IGMR 53; U.S. GIRM 53 | `omitted` | *Gloria in excelsis* | Omitted on all Sundays of Advent. |
| `pc-s04-b-lectionary-readings` | OLM (1981) n. 11; U.S. Lectionary No. 11 | `required` | First Reading (`2 Sam 7:1–5, 8b–12, 14a, 16`), Second Reading (`Rom 16:25–27`), Gospel (`Lk 1:26–38`) | Single appointed form for each reading (no shorter or alternate reading branch). |
| `pc-s04-b-responsorial-psalm-common` | U.S. GIRM 61; U.S. Lectionary No. 174 | `appointed alternative` | Responsorial Psalm (`Ps 89 [Vg. 88]:2–3, 4–5, 27, 29`, response `2a`) vs. seasonal common Advent psalm (Ps 25 [Vg. 24] or Ps 85 [Vg. 84]) or *Graduale* options | Primary psalm studied in full; closed U.S. common Advent psalm alternatives (No. 174) and sung *Graduale* options remain open pastoral choices. |
| `pc-s04-b-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence in Advent. |
| `pc-s04-b-creed-form` | IGMR 68; U.S. GIRM 68 | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Sunday Creed required; choice between Nicene-Constantinopolitan Creed and Apostles' Creed remains open. |
| `pc-s04-b-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no Missal proper printed); no local choice assumed. |
| `pc-s04-b-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); shared owner | `required` (coupled choice) | Advent Preface II (`postconciliar:preface:advent-2`) + compatible Eucharistic Prayer (EP I, II, or III; EP IV excluded) | Coupled late-Advent seasonal Preface (see shared owner for verification bounds) paired with EP I (no proper Advent inserts), EP II, or EP III; EP IV excluded under GIRM 365(d). No local choice assumed. |
| `pc-s04-b-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (*Ecce Virgo concipiet*) / sung Communion options | Open rubrical choice among four U.S. sung options or Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s04-b-solemn-blessing` | U.S. GIRM 90; shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing for Advent or Prayer over the People | Optional *ad libitum* enrichment of final blessing (see shared owner); no local choice assumed. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Rorate, caeli* (`Isaiah 45:8` adaptation lead) |
| 2 | `collect` | Collect | Shared Missal owner | *Gratiam tuam* (verified Latin owned by shared owner) |
| 3 | `first-reading` | First Reading | Year B Lectionary (this leaf) | `2 Samuel 7:1-5, 8b-12, 14a, 16` |
| 4 | `responsorial-psalm` | Responsorial Psalm | Year B Lectionary (this leaf) | `Psalm 89:2-3, 4-5, 27, 29` (Heb.; Vg. `Psalm 88:2-3, 4-5, 27, 29`; response `2a`) |
| 5 | `second-reading` | Second Reading | Year B Lectionary (this leaf) | `Romans 16:25-27` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Year B Lectionary (this leaf) | *Ecce ancilla Domini* (`Luke 1:38`) |
| 7 | `gospel` | Gospel | Year B Lectionary (this leaf) | `Luke 1:26-38` |
| 8 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Altari tuo* |
| 9 | `preface-of-advent-ii` | Preface II of Advent | Shared Missal owner | `postconciliar:preface:advent-2` |
| 10 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Ecce Virgo concipiet* (`Isaiah 7:14` adaptation lead) |
| 11 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Sumpto pignore* |
| 12 | `solemn-blessing-advent` | Optional Solemn Blessing for Advent | Shared Missal owner | *Benedictio sollemnis in tempore Adventus* (optional) |
