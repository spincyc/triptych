# Liturgical Instance Manifest — Third Sunday of Advent, Year B (`PC-S03-B`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production under `proper-study` v20; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Production plan authorization:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../../../guidance/liturgy/propers-production-plan.md) — authorized 2026-12-02 for provider `gemini`, identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s03-third-sunday-of-advent-year-b` (standard postconciliar three-document mode; NOT `reference-only`)
- **Permanent parent ID:** `PC-S03`
- **Permanent formula key:** `PC-S03-B`
- **Full publication slug:** `pc-s03-third-sunday-of-advent-year-b`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md`](../../shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md) (declared as explicit `Makefile` dependency for the study, concise synthesis, and homily targets; this leaf references that owner and does not duplicate its Missal collation)
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience (`ARGS.audience`):** `adult parish assembly`
- **Preliminary handoff (`ARGS.research_handoff`):** `none`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Latin Missal:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — edition verification and bounds owned by the shared formulary owner
- **Governing vernacular Missal:** *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; Collect conclusion emendation effective 17 February 2021)
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 8** (Year B); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 8** (with Common Responsorial Psalms for Advent at **No. 174**)
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America
- **Governing calendars:** General Roman Calendar (2002/2008 with subsequent Dicastery decrees) and Proper Calendar for the Dioceses of the United States of America
- **As-of date:** `2026-12-02`

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date (`ARGS.date`):** Sunday, 13 December 2026 (`2026-12-13`)
- **Liturgical year:** 2026–2027 (opening at Evening Prayer I of the First Sunday of Advent on `2026-11-29` and ending Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Advent; Sunday of Advent — Table of Liturgical Days, Part I, place 2 (NUALC n. 59)
- **Sunday Lectionary cycle:** `2027 mod 3 = 2` → **Year B**
- **Requested study cycle vs. actual appointed cycle on `2026-12-13`:** Requested `PC-S03-B` (Year B) matches the actual appointed Sunday cycle on `2026-12-13` (Year B) exactly.
- **Independent weekday Lectionary cycle:** `Y = 2027` (odd) → **Year I** (OLM *Praenotanda* nn. 65, 69; recorded for liturgical-year completeness only; governs the Ordinary Time ferial course alone and does not apply to Sundays or Advent weekdays)
- **Mass form:** Ordinary Sunday Mass (single Mass form; no Vigil formulary is appointed in the Missal or OLM; an anticipated Saturday evening Mass on `2026-12-12` uses the same formulary)
- **Ritual context:** Ordinary Sunday celebration (no special vigil, scrutiny, or ritual Mass)
- **Occurrence and precedence outcome (`2026-12-13`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-13 --format json` emits two candidates: `advent-3` (Third Sunday of Advent, First Sunday of Advent + 14) and `saint-lucy-virgin-martyr` (Saint Lucy, Virgin and Martyr, Obligatory Memorial on `12-13`, `pc-12-13`).
  - Under NUALC nn. 5, 14, 59–60 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`) and `src/sources/calendars/postconciliar/rubrics.yaml`, the Third Sunday of Advent (Table Part I, place 2) completely outranks the Obligatory Memorial of Saint Lucy, Virgin and Martyr (Table Part III, place 10), transfer under NUALC 60 is reserved to impeded solemnities, and **no commemoration** is admitted (IGMR n. 355's memorial-Collect permission applies only to privileged weekdays, never to Sundays of Advent). Saint Lucy, Virgin and Martyr is omitted in 2026 without transfer or commemoration.
  - No U.S. national proper celebration falls on 13 December (adjacent fixed dates in `propers.yaml` fall on Saturday, `2026-12-12` [Our Lady of Guadalupe] and Monday, `2026-12-14` [Saint John of the Cross]). Diocesan, religious, and parish proper calendars lie outside universal/national resolution, and even a proper solemnity (place 4) on 13 December would yield to the Third Sunday of Advent (place 2) under NUALC 5, 59–60.
  - Corroborated offline by verified front-matter passages of USCCB *Liturgical Calendar 2026* and *2027* (`principal-celebrations-and-cycles`, verified 2026-07-25). Direct inspection of the `2026-12-13` day entry in `2027cal.pdf` and USCCB Daily Readings `121326.cfm` remains an explicit open offline boundary (see [`occurrences-2026.md`](../../../registry/occurrences-2026.md)).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s03-b-occurrence-st-lucy` | NUALC nn. 5, 14, 59–60; IGMR n. 355; fixed date `12-13` coinciding with Third Sunday of Advent in 2026 | `omitted` | Obligatory Memorial of Saint Lucy, Virgin and Martyr (`pc-12-13`) | Resolved: omitted in 2026 with no transfer and no commemoration; temporal Sunday `PC-S03-B` celebrated whole. |
| `pc-s03-b-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (*Gaudete in Domino*) / sung entrance options | Open rubrical choice among the four U.S. sung options (Missal/*Graduale Romanum* antiphon with psalm, *Graduale Simplex*, another approved psalm/antiphon collection, or another suitable approved chant) or recitation of Missal antiphon when not sung; study treats the Missal Entrance Antiphon without inventing a local selection. |
| `pc-s03-b-penitential-or-sprinkling` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Penitential Act (Forms A/B/C) or Sunday Blessing and Sprinkling of Water | Open rubrical choice; no local selection assumed. |
| `pc-s03-b-gloria` | Latin IGMR 53; U.S. GIRM 53 | `omitted` | *Gloria in excelsis* | Resolved: omitted on all Sundays of Advent. |
| `pc-s03-b-lectionary-readings` | OLM (1981) n. 8; U.S. Lectionary No. 8 | `required` | First Reading (`Is 61:1–2a, 10–11`), Second Reading (`1 Thess 5:16–24`), Gospel (`Jn 1:6–8, 19–28`) | Resolved: single appointed form for each reading (no shorter or alternate reading branch in OLM n. 8; confirm exact U.S. Lectionary No. 8 correspondence if online access becomes available). |
| `pc-s03-b-responsorial-psalm-common` | U.S. GIRM 61; U.S. Lectionary No. 174 (Common Responsorial Psalms for Advent) | `appointed alternative` | Responsorial Psalm / Canticle (`Lk 1:46–48, 49–50, 53–54` [Magnificat] vs. seasonal common Advent psalm — Ps 25 or Ps 85 — or *Graduale*/*Graduale Simplex* when sung) | Primary appointed text is the Gospel Canticle **Luke 1:46–48, 49–50, 53–54** (studied in full); closed U.S. seasonal common alternative (Lectionary No. 174, Psalm 25 or Psalm 85, registered as restricted leads) and sung *Graduale* options remain open pastoral choices; exact Lectionary No. 174 verse spans and U.S. No. 8 refrain citation remain uninspected offline. |
| `pc-s03-b-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | Resolved: no Sequence in Advent. |
| `pc-s03-b-creed-form` | Latin IGMR 68; U.S. GIRM 68; *Ordo Missae* (`ordo-missae-ritus-initiales-et-liturgia-verbi`) | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Creed required on Sunday; choice between Nicene-Constantinopolitan Creed and permitted Apostles' Creed remains open. |
| `pc-s03-b-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no proper Offertory text printed in the postconciliar Missal); no local selection invented. |
| `pc-s03-b-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); *Ordo Missae* (`ordo-missae-praefationes`, `prex-eucharistica-i`, `preces-eucharisticae-ii-iv`); `missal-expected-targets-v1.toml` | `required` (seasonal Advent Preface coupled with open compatible Eucharistic Prayer I, II, or III; EP IV excluded) | Advent Preface (`postconciliar:preface:advent-1`) + Eucharistic Prayer | Coupled branch: `ordo-missae-praefationes` (pp. 311–346) verifies two Prefaces of Advent (`postconciliar:preface:advent-1` and `postconciliar:preface:advent-2` in `missal-expected-targets-v1.toml`; the exact Advent Preface I heading/title, date-boundary rubric assigning Preface I through 16 December vs. Preface II from 17 December, and Preface body remain unextracted offline). A seasonal Preface requires a compatible Eucharistic Prayer under GIRM 364–365 (EP I without proper Advent *Communicantes*/*Hanc igitur*, EP II with a qualifying seasonal Preface, or EP III; EP IV excluded by its invariable Preface under GIRM 365(d)). No local Eucharistic Prayer choice invented. |
| `pc-s03-b-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (*Dicite: Pusillanimes*) / sung Communion options | Open rubrical choice among the four U.S. sung options or recitation of the Missal antiphon when not sung; study treats the Missal Communion Antiphon without inventing a local selection. |
| `pc-s03-b-solemn-blessing` | U.S. GIRM 90; `missal-expected-targets-v1.toml` (`postconciliar:2002:solemn-blessings:1`); 2008 *Variationes* p. 616 (`ordo-missae.toml`) | `permitted` | Concluding Rites — Optional Solemn Blessing for Advent (*In Adventu*) or Prayer over the People (plus added 2008 dismissal options at n. 144) | Open *ad libitum* option; exact Advent Solemn Blessing wording uninspected offline and rights-restricted; no local choice invented. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, future `research/chronology-inputs.toml`, and downstream `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Gaudete in Domino* (`Philippians 4:4-5` adaptation lead) |
| 2 | `collect` | Collect | Shared Missal owner | *Deus, qui conspicis* |
| 3 | `first-reading` | First Reading | Year B Lectionary (this leaf) | `Isaiah 61:1-2a, 10-11` |
| 4 | `responsorial-psalm` | Responsorial Psalm (Canticle of Mary, *Magnificat*) | Year B Lectionary (this leaf) | `Luke 1:46-48, 49-50, 53-54` |
| 5 | `second-reading` | Second Reading | Year B Lectionary (this leaf) | `1 Thessalonians 5:16-24` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Year B Lectionary (this leaf) | *Spiritus Domini super me* (`Isaiah 61:1`) |
| 7 | `gospel` | Gospel | Year B Lectionary (this leaf) | `John 1:6-8, 19-28` |
| 8 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Devotionis nostrae* (collated public-domain Latin body owned by shared owner) |
| 9 | `preface-of-advent-i` | Preface I of Advent | Shared Missal owner | `postconciliar:preface:advent-1` (`Advent Preface 1`; heading/rubric/body unextracted offline) |
| 10 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Dicite: Pusillanimes* (`Isaiah 35:4` adaptation lead) |
| 11 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Tuam, Domine, clementiam* |
| 12 | `solemn-blessing-advent` | Optional Solemn Blessing for Advent | Shared Missal owner | *Benedictio sollemnis in tempore Adventus* (`In Adventu`, optional) |
