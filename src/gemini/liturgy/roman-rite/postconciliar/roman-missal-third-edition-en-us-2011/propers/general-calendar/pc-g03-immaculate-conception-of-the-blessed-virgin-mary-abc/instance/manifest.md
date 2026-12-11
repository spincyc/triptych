# Liturgical Instance Manifest — The Immaculate Conception of the Blessed Virgin Mary (`PC-G03-ABC`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production under `proper-study` v21; borrows nothing from GPT, Claude, the 1962 Roman Rite calendar family, or the separate Gemini Immaculate Conception monograph)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Production plan authorization:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../../../guidance/liturgy/propers-production-plan.md) — authorized 2026-12-09 for provider `gemini`, identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/general-calendar/pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc` (standard postconciliar three-document mode; NOT `reference-only`)
- **Permanent parent ID:** `PC-G03`
- **Permanent formula key:** `PC-G03-ABC`
- **Full publication slug:** `pc-g03-immaculate-conception-of-the-blessed-virgin-mary-abc`
- **Calendar family:** `general-calendar` (postconciliar Roman Rite, fixed non-Sunday General Calendar Solemnity)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-g03-immaculate-conception-of-the-blessed-virgin-mary/propers/verified.md`](../../shared/formularies/pc-g03-immaculate-conception-of-the-blessed-virgin-mary/propers/verified.md) (declared as explicit `Makefile` dependency for the study, concise synthesis, and homily targets; this leaf references that owner and does not duplicate its Missal collation)
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience (`ARGS.audience`):** `adult parish assembly`
- **Preliminary handoff (`ARGS.research_handoff`):** `none`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Latin Missal:** *Missale Romanum*, *editio typica tertia* (2002), *reimpressio emendata* (2008) — edition verification, witness checksums, 2008 *Notitiae* bounds, and Missal formulary collation owned by the shared formulary owner
- **Governing vernacular Missal:** *The Roman Missal*, Third Typical Edition (ICEL English, confirmed for the dioceses of the United States of America, 2011; Collect conclusion emendation effective 17 February 2021)
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 689** (invariant annual readings across Years A, B, and C); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), **No. 689**
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America
- **Governing calendars:** General Roman Calendar (2002/2008 with subsequent Dicastery decrees) and Proper Calendar for the Dioceses of the United States of America
- **As-of date:** `2026-12-09`

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date (`ARGS.date`):** Tuesday, 8 December 2026 (`2026-12-08`)
- **Liturgical year:** 2026–2027 (opening at Evening Prayer I of the First Sunday of Advent on `2026-11-29` and ending Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Fixed General Calendar Solemnity occurring within Advent — Table of Liturgical Days, Part I, place 3 (NUALC n. 59; Solemnities of the Lord, of the Blessed Virgin Mary, and of the saints inscribed in the General Roman Calendar)
- **Liturgical year's Sunday and weekday cycles:** Sunday Lectionary cycle `2027 mod 3 = 2` → **Year B**; independent weekday Lectionary cycle `Y = 2027` (odd) → **Year I** (OLM *Praenotanda* nn. 65, 69; governs the Ordinary Time ferial course alone)
- **Celebration reading cycle (`PC-G03-ABC`):** **`not applicable`** (`guidance/liturgy/postconciliar-propers-registry.md`; `guidance/liturgy/calendar-computation.md`). `ABC` is a verified coverage marker indicating invariant annual readings across Years A, B, and C (OLM n. 689), not a fourth Lectionary cycle. No divergence or substitution exists between the requested target `PC-G03-ABC` and the actual celebration appointed on `2026-12-08`.
- **Mass form:** Single proper Solemnity Mass formulary (no separate Vigil formulary is appointed in the 2002/2008 Latin or 2011 U.S. Missal; an anticipated evening Mass on Monday, `2026-12-07`, uses the same proper formulary)
- **Ritual context:** Solemnity Mass on a Tuesday in Advent (no special vigil, scrutiny, or ritual Mass)
- **Occurrence and precedence outcome (`2026-12-08`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-08 --format json` emits two candidates: `advent-2-tuesday` (Tuesday of the Second Week of Advent, temporal, week-2 run ending 16 December) and `immaculate-conception-blessed-virgin-mary` (The Immaculate Conception of the Blessed Virgin Mary, fixed-date Solemnity on `12-08`, `pc-12-08`).
  - Under NUALC nn. 5, 16(c), 59–60 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`), 1969 *Calendarium Romanum* (printed p. 32), OLM 1981 `feriae-adventus-175-201`, and `src/sources/calendars/postconciliar/rubrics.yaml`, the Solemnity of the Immaculate Conception (Table Part I, place 3) completely outranks Tuesday of the Second Week of Advent (Table Part III, place 13). Because 8 December 2026 is a Tuesday (the Second Sunday of Advent occurred on `2026-12-06`), the Solemnity is not impeded and requires no transfer under NUALC nn. 5 or 60; Tuesday of the Second Week of Advent is omitted in 2026 with no commemoration.
  - Corroborated offline by verified front-matter passages of USCCB *Liturgical Calendar 2026* and *2027* (`principal-celebrations-and-cycles`, verified 2026-07-25) and registered restricted USCCB Daily Readings metadata for Tuesday, `2026-12-08` (`artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-11-30-page-for-2026-12-08.lectionary-689-defbfd49`, retrieved `2026-11-30`, confirming Lectionary No. 689). Direct inspection of the `2026-12-08` day entry in `2027cal.pdf`, live HTML of `120826.cfm`, and the full texts of USCCB Canon 1246 §2 / U.S. Patronal Solemnity decrees remains an explicit open offline boundary (see [`occurrences-2026.md`](../../../registry/occurrences-2026.md)).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-g03-abc-occurrence-advent-2-tuesday` | NUALC nn. 5, 16(c), 59–60; OLM `feriae-adventus-175-201`; fixed date `12-08` falling on Tuesday of Week 2 of Advent in 2026 | `omitted` | Tuesday of the Second Week of Advent (`advent-2-tuesday`) | Resolved: omitted on `2026-12-08` with no commemoration; General Calendar Solemnity `PC-G03-ABC` celebrated whole without transfer. |
| `pc-g03-abc-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (`Is 61:10`) / sung entrance options | Open rubrical choice among the four U.S. sung options (Missal/*Graduale Romanum* antiphon with psalm, *Graduale Simplex*, another approved psalm/antiphon collection, or another suitable approved chant) or recitation of Missal antiphon when not sung; study treats the Missal Entrance Antiphon (`Is 61:10`) without inventing a local selection. |
| `pc-g03-abc-penitential-act` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `required` (Sunday Sprinkling Rite `not applicable`) | Penitential Act (Forms A/B/C) | Resolved: Penitential Act Forms A/B/C remain an open rubrical choice; the Sunday Blessing and Sprinkling of Water (GIRM 51) is `not applicable` because 8 December is a weekday in 2026 and never displaces an Advent Sunday under NUALC nn. 5 and 59. |
| `pc-g03-abc-gloria` | Latin IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Resolved: required on Solemnities even during Advent. |
| `pc-g03-abc-lectionary-readings` | OLM (1981) n. 689; U.S. Lectionary No. 689 | `required` | First Reading (`Gen 3:9–15, 20`), Second Reading (`Eph 1:3–6, 11–12`), Gospel (`Lk 1:26–38`) | Resolved: single invariant annual form for all three readings across Years A, B, and C (no shorter form or alternative in OLM n. 689; OLM n. 689 directs `Gen 3:15b` to be interpreted according to the Hebrew). |
| `pc-g03-abc-responsorial-psalm-options` | U.S. GIRM 61; OLM (1981) n. 689 | `permitted` | Responsorial Psalm (`Ps 98:1, 2–3ab, 3cd–4` [Vg. `Ps 97:1, 2–3ab, 3cd–4`]) vs. sung *Graduale* / approved collection options | Primary appointed text is **Psalm 98:1, 2–3ab, 3cd–4** (Vg. Psalm 97:1, 2–3ab, 3cd–4; studied in full); U.S. GIRM 61 permits *Graduale Romanum*, *Graduale Simplex*, or another approved collection when sung; exact U.S. Lectionary No. 689 refrain citation/wording and any U.S. Lectionary common Marian psalm option remain uninspected offline. |
| `pc-g03-abc-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | Resolved: no Sequence appointed for the Immaculate Conception. |
| `pc-g03-abc-creed-form` | Latin IGMR 68; U.S. GIRM 68; *Ordo Missae* (`ordo-missae-ritus-initiales-et-liturgia-verbi`) | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Creed required on Solemnities; choice between Nicene-Constantinopolitan Creed and permitted Apostles' Creed remains open. |
| `pc-g03-abc-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no proper Offertory text printed in the postconciliar Missal); no local selection invented. |
| `pc-g03-abc-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); *Ordo Missae* (`ordo-missae-praefationes`, `prex-eucharistica-i`, `preces-eucharisticae-ii-iv`); `missal-expected-targets-v1.toml` (`postconciliar:2002:preface-index:c-1-iii`) | `required` (Proper Preface of the Immaculate Conception coupled with open compatible Eucharistic Prayer I, II, or III; EP IV excluded) | Proper Preface (`postconciliar:2002:preface-index:c-1-iii`) + Eucharistic Prayer | Coupled branch: `missal-expected-targets-v1.toml` confirms the Proper Preface of the Immaculate Conception (`Index praefationum C-1-III`, indexed printed body p. 879; printed within the 8 December formulary in 2002 PDF pp. 529–530; exact title and wording unextracted offline). A Proper Preface requires a compatible Eucharistic Prayer under GIRM 364–365: EP I (Roman Canon, no proper *Communicantes*/*Hanc igitur* for 8 December), EP II (with qualifying proper Preface, GIRM 365(b)), or EP III (preferred on Sundays and festive days, GIRM 365(c)); **EP IV is excluded** by its invariable Preface under GIRM 365(d). No local Eucharistic Prayer choice invented. |
| `pc-g03-abc-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (uncited proper) / sung Communion options | Open rubrical choice among the four U.S. sung options or recitation of the uncited Missal Communion Antiphon when not sung; exact Latin and ICEL English wording withheld/unestablished offline; no local selection or 1962 substitution invented. |
| `pc-g03-abc-solemn-blessing` | U.S. GIRM 90; `missal-expected-targets-v1.toml` (`postconciliar:2002:solemn-blessings:15`); 2008 *Variationes* p. 616 & n. 144 (`ordo-missae.toml`) | `permitted` | Concluding Rites — Optional Solemn Blessing (*De beata Maria Virgine*, n. 15) or Prayer over the People (plus added 2008 dismissal options at n. 144) | Open *ad libitum* option; exact Latin and ICEL English wording of Solemn Blessing n. 15 unextracted offline and rights-restricted; no local choice invented. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and downstream `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | `Isaiah 61:10` (checked in ICEL 2010 Antiphonary p. 149 / printed p. 141; 2008 Latin body unestablished offline) |
| 2 | `collect` | Collect | Shared Missal owner | *Deus, qui per immaculatam Virginis Conceptionem* (collated public-domain Latin body owned by shared owner) |
| 3 | `first-reading` | First Reading | Lectionary (this leaf) | `Genesis 3:9-15, 20` |
| 4 | `responsorial-psalm` | Responsorial Psalm | Lectionary (this leaf) | `Psalm 98:1, 2-3ab, 3cd-4` (Vg. `Psalm 97:1, 2-3ab, 3cd-4`) |
| 5 | `second-reading` | Second Reading | Lectionary (this leaf) | `Ephesians 1:3-6, 11-12` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Lectionary (this leaf) | `Cf. Luke 1:28` (Alleluia) |
| 7 | `gospel` | Gospel | Lectionary (this leaf) | `Luke 1:26-38` |
| 8 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | Proper *Super oblata* of 8 December (2002 PDF p. 529; Biblia Clerus `glt.htm#y1`; U.S. eMissal `#Dec08`; wording withheld offline) |
| 9 | `proper-preface-immaculate-conception` | Proper Preface of the Immaculate Conception | Shared Missal owner | `postconciliar:2002:preface-index:c-1-iii` (*Immaculate Conception*, `Index praefationum C-1-III`; wording unextracted offline) |
| 10 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | Proper uncited Communion Antiphon (checked uncited in ICEL 2010 Antiphonary p. 149 / printed p. 141; wording withheld/unestablished offline) |
| 11 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Sacramenta quae sumpsimus, Domine Deus noster* (collated public-domain Latin body owned by shared owner) |
| 12 | `solemn-blessing-blessed-virgin-mary` | Optional Solemn Blessing of the Blessed Virgin Mary | Shared Missal owner | `postconciliar:2002:solemn-blessings:15` (*De beata Maria Virgine*, optional; wording unextracted offline) |
