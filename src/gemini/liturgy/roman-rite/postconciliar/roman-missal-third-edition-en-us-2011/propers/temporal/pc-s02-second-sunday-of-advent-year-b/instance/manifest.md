# Liturgical Instance Manifest — Second Sunday of Advent, Year B (`PC-S02-B`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production under `proper-study` v20; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../registry/README.md) ([`formula-dispositions.md`](../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../registry/occurrences-2026.md))
- **Production plan authorization:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../guidance/liturgy/propers-production-plan.md) — authorized 2026-11-30 for provider `gemini`, identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s02-second-sunday-of-advent-year-b` (standard postconciliar three-document mode; NOT `reference-only`)
- **Permanent parent ID:** `PC-S02`
- **Permanent formula key:** `PC-S02-B`
- **Full publication slug:** `pc-s02-second-sunday-of-advent-year-b`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md`](../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md) (declared as explicit `Makefile` dependency for the study, concise synthesis, and homily targets; this leaf references that owner and does not duplicate its Missal collation)
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience (`ARGS.audience`):** `adult parish assembly`
- **Preliminary handoff (`ARGS.research_handoff`):** `none`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Latin Missal:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — edition verification and bounds owned by the shared formulary owner
- **Governing vernacular Missal:** *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; Collect conclusion emendation effective 17 February 2021)
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 5** (Year B); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 5**
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America
- **Governing calendars:** General Roman Calendar (2002/2008 with subsequent Dicastery decrees) and Proper Calendar for the Dioceses of the United States of America
- **As-of date:** `2026-11-30`

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date (`ARGS.date`):** Sunday, 6 December 2026 (`2026-12-06`)
- **Liturgical year:** 2026–2027 (opening at Evening Prayer I of the First Sunday of Advent on `2026-11-29` and ending Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Advent; Sunday of Advent — Table of Liturgical Days, Part I, place 2 (NUALC n. 59)
- **Sunday Lectionary cycle:** `2027 mod 3 = 2` → **Year B**
- **Requested study cycle vs. actual appointed cycle on `2026-12-06`:** Requested `PC-S02-B` (Year B) matches the actual appointed Sunday cycle on `2026-12-06` (Year B) exactly.
- **Independent weekday Lectionary cycle:** `Y = 2027` (odd) → **Year I** (OLM *Praenotanda* nn. 65, 69; recorded for liturgical-year completeness only; governs the Ordinary Time ferial course alone and does not apply to Sundays or Advent weekdays)
- **Mass form:** Ordinary Sunday Mass (single Mass form; no Vigil formulary is appointed in the Missal or OLM; an anticipated Saturday evening Mass on `2026-12-05` uses the same formulary)
- **Ritual context:** Ordinary Sunday celebration (no special vigil, scrutiny, or ritual Mass)
- **Occurrence and precedence outcome (`2026-12-06`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-06 --format json` emits two candidates: `advent-2` (Second Sunday of Advent, First Sunday of Advent + 7) and `saint-nicholas-bishop` (Saint Nicholas, Bishop, Optional Memorial on `12-06`).
  - Under NUALC nn. 5, 14, 59–60 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`) and `src/sources/calendars/postconciliar/rubrics.yaml`, the Second Sunday of Advent (Table Part I, place 2) completely outranks the Optional Memorial of Saint Nicholas, Bishop (Table Part III, place 12), and **no commemoration** is admitted (IGMR n. 355's optional-memorial Collect permission applies only to privileged weekdays, never to Sundays of Advent). Saint Nicholas, Bishop is omitted in 2026.
  - No U.S. national proper celebration falls on 6 December (Immaculate Conception falls on Tuesday, `2026-12-08`; Our Lady of Guadalupe on Saturday, `2026-12-12`). Diocesan, religious, and parish proper calendars lie outside universal/national resolution, and even a proper solemnity on 6 December would yield to the Second Sunday of Advent under NUALC 5, 59–60.
  - Corroborated offline by verified front-matter passages of USCCB *Liturgical Calendar 2026* and *2027* (`principal-celebrations-and-cycles`, verified 2026-07-25). Direct inspection of the `2026-12-06` day entry in `2027cal.pdf` and USCCB Daily Readings `120626.cfm` remains an explicit open offline boundary (see [`occurrences-2026.md`](../../registry/occurrences-2026.md)).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s02-b-occurrence-st-nicholas` | NUALC nn. 5, 14, 59–60; IGMR n. 355; fixed date `12-06` coinciding with Second Sunday of Advent in 2026 | `omitted` | Optional Memorial of Saint Nicholas, Bishop | Resolved: omitted in 2026 with no commemoration; temporal Sunday `PC-S02-B` celebrated whole. |
| `pc-s02-b-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (*Populus Sion*) / sung entrance options | Open rubrical choice among the four U.S. sung options (Missal/*Graduale Romanum* antiphon with psalm, *Graduale Simplex*, another approved psalm/antiphon collection, or another suitable approved chant) or recitation of Missal antiphon when not sung; study treats the Missal Entrance Antiphon without inventing a local selection. |
| `pc-s02-b-penitential-or-sprinkling` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Penitential Act (Forms A/B/C) or Sunday Blessing and Sprinkling of Water | Open rubrical choice; no local selection assumed. |
| `pc-s02-b-gloria` | Latin IGMR 53; U.S. GIRM 53 | `omitted` | *Gloria in excelsis* | Resolved: omitted on all Sundays of Advent. |
| `pc-s02-b-lectionary-readings` | OLM (1981) n. 5; U.S. Lectionary No. 5 | `required` | First Reading (`Is 40:1–5, 9–11`), Second Reading (`2 Pet 3:8–14`), Gospel (`Mk 1:1–8`) | Resolved: single appointed form for each reading (no shorter or alternate reading branch in OLM n. 5; confirm exact U.S. Lectionary No. 5 correspondence if online access becomes available). |
| `pc-s02-b-responsorial-psalm-common` | U.S. GIRM 61; U.S. Lectionary No. 174 (Common Responsorial Psalms for Advent) | `appointed alternative` | Responsorial Psalm (`Ps 85 [Vg 84]:9ab–10, 11–12, 13–14` vs. seasonal common Advent psalm — Ps 25 or Ps 85 — or *Graduale*/*Graduale Simplex* when sung) | Primary appointed text is `Ps 85 (Vg 84):9ab–10, 11–12, 13–14` (studied in full); closed U.S. seasonal common alternative (Lectionary No. 174, Psalm 25 or Psalm 85, registered as restricted leads) and sung *Graduale* options remain open pastoral choices; exact Lectionary No. 174 verse spans are uninspected offline. |
| `pc-s02-b-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | Resolved: no Sequence in Advent. |
| `pc-s02-b-creed-form` | Latin IGMR 68; U.S. GIRM 68; *Ordo Missae* (`ordo-missae-ritus-initiales-et-liturgia-verbi`) | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Creed required on Sunday; choice between Nicene-Constantinopolitan Creed and permitted Apostles' Creed remains open. |
| `pc-s02-b-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no proper Offertory text printed in the postconciliar Missal); no local selection invented. |
| `pc-s02-b-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); *Ordo Missae* (`ordo-missae-praefationes`, `prex-eucharistica-i`, `preces-eucharisticae-ii-iv`); `missal-expected-targets-v1.toml` | `required` (seasonal Advent Preface coupled with open compatible Eucharistic Prayer I, II, or III; EP IV excluded) | Advent Preface (`postconciliar:preface:advent-1`) + Eucharistic Prayer | Coupled branch: `ordo-missae-praefationes` (pp. 311–346) verifies two Prefaces of Advent (`postconciliar:preface:advent-1` and `postconciliar:preface:advent-2` in `missal-expected-targets-v1.toml`; the exact Advent Preface I heading/title, date-boundary rubric assigning Preface I vs. II, and Preface body remain unextracted offline). A seasonal Preface requires a compatible Eucharistic Prayer under GIRM 364–365 (EP I without proper Advent *Communicantes*/*Hanc igitur*, EP II with a qualifying seasonal Preface, or EP III; EP IV excluded by its invariable Preface under GIRM 365(d)). No local Eucharistic Prayer choice invented. |
| `pc-s02-b-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (*Ierusalem, surge*) / sung Communion options | Open rubrical choice among the four U.S. sung options or recitation of the Missal antiphon when not sung; study treats the Missal Communion Antiphon without inventing a local selection. |
| `pc-s02-b-solemn-blessing` | U.S. GIRM 90; 2008 *Variationes* p. 616 (`ordo-missae.toml`) | `permitted` | Concluding Rites — Optional Solemn Blessing for Advent or Prayer over the People (plus added 2008 dismissal options at n. 144) | Open *ad libitum* option; exact Advent Solemn Blessing text uninspected offline and rights-restricted; no local choice invented. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and downstream `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Populus Sion* (`Isaiah 30:19, 30` adaptation) |
| 2 | `collect` | Collect | Shared Missal owner | *Omnipotens et misericors Deus* |
| 3 | `first-reading` | First Reading | Year B Lectionary (this leaf) | `Isaiah 40:1-5, 9-11` |
| 4 | `responsorial-psalm` | Responsorial Psalm | Year B Lectionary (this leaf) | `Psalm 85:9ab-10, 11-12, 13-14` (Vg. `Ps 84:9ab-10, 11-12, 13-14`) |
| 5 | `second-reading` | Second Reading | Year B Lectionary (this leaf) | `2 Peter 3:8-14` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Year B Lectionary (this leaf) | *Parate viam Domini* (`Luke 3:4, 6`) |
| 7 | `gospel` | Gospel | Year B Lectionary (this leaf) | `Mark 1:1-8` |
| 8 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Placare, Domine* |
| 9 | `preface-of-advent-i` | Preface I of Advent | Shared Missal owner | `postconciliar:preface:advent-1` (`Advent Preface 1`; heading/rubric/body unextracted offline) |
| 10 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Ierusalem, surge* (`Baruch 5:5; 4:36` adaptation) |
| 11 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Repleti cibo* |
| 12 | `solemn-blessing-advent` | Optional Solemn Blessing for Advent | Shared Missal owner | *Benedictio sollemnis in tempore Adventus* (optional) |
