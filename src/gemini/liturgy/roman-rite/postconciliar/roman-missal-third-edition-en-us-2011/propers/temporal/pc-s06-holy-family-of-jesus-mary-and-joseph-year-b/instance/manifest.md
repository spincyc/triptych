# Liturgical Instance Manifest — The Holy Family of Jesus, Mary, and Joseph (`PC-S06-B`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Permanent parent ID:** `PC-S06`
- **Permanent formula key:** `PC-S06-B`
- **Full publication slug:** `pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md) — sole owner of Missal edition verification across Years A, B, and C, Missal witness locators, rights dispositions, unextracted GIRM bounds (including vestment color), the withheld status of all Missal proper orations, Prefaces, Solemn Blessing, and antiphons, and the explicit `propers.yaml` caveat that the Entrance and Communion Antiphons were not read from the Missal and remain uncollated leads. This leaf references that owner and does not restate its Missal collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation, locators, and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 17** (*Sanctae Familiae Iesu, Mariae et Ioseph*, printed pp. 13–14 / artifact pp. 67–68); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 17** (Year B, carrying both the principal common four-role set and the optional Year B four-role set, the U.S. shorter Colossians option `Col 3:12–17`, and the longer and shorter Year B Gospel forms).
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America.
- **As-of date:** `2026-12-20`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Sunday, **27 December 2026** (`2026-12-27`)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Christmas Time (*Tempus Nativitatis*), within the Octave of the Nativity; **Feast of the Lord** — Table of Liturgical Days, Part II, place 5 (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 35(a), 59). Kept on the Sunday within the Octave of the Nativity (26–31 December), or on 30 December when no Sunday falls in that range (NUALC n. 35(a)). Because Friday, 25 December 2026 is Christmas Day, Sunday, 27 December 2026 is the Sunday within the Octave.
- **Liturgical year's Sunday and weekday cycles:** Sunday Lectionary cycle `2027 mod 3 = 2` → **Year B** (matches `PC-S06-B` exactly); independent weekday Lectionary cycle `Y = 2027` (odd) → **Year I** (OLM *Praenotanda* nn. 65, 69; governs Ordinary Time weekdays alone and does not govern Sundays or Christmas Time).
- **Occurrence and precedence outcome (`2026-12-27`):**
  - Verbatim output of `tools/calendar-days day --calendar postconciliar --date 2026-12-27 --format json`:
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2026-12-27","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"holy-family","name":"The Holy Family of Jesus, Mary, and Joseph","origin":"temporal","rule":"Universal Norms 6: the Sunday within the octave of the Nativity","section":"seasonal"},{"key":"saint-john-apostle-evangelist","name":"Saint John, Apostle and Evangelist","origin":"fixed-date","rank":"Feast","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
  - The computed finding aid intentionally leaves the two candidates unranked (`ranked = false`, `appointed = null`). Precedence is resolved from verified NUALC nn. 35(a), 59–60 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`): The Holy Family of Jesus, Mary, and Joseph is a **Feast of the Lord** (Table of Liturgical Days, Part II, **place 5**), outranking **Saint John, Apostle and Evangelist** (Feast of the General Roman Calendar, Part II, **place 7**). Saint John is therefore **omitted** in 2026 with no commemoration and no transfer.
  - Corroborated offline by verified USCCB calendar passages `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17: `"Holy Family Sunday 27 December (17, with the Year B alternative), so Saint John is not kept"`) and `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2026.christmas-handbook-pc-december-2026`, together with the restricted USCCB Daily Readings metadata record `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2026-12-27.lectionary-17-02d10071` (SHA-256 `02d100716572764fbd80e27d3cbc56597384ee86771e4327c1cbdabd4a1b9e63`, `https://bible.usccb.org/bible/readings/122726.cfm`, restricted bytes not tracked in Git).
- **Liturgical color:** Owned by the shared Missal formulary owner (`../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md`).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation, locators, uncollated-lead warnings, and rights bounds live exclusively in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s06-b-sanctoral-collision` | NUALC nn. 35(a), 59–60; USCCB *Liturgical Calendar 2027* pp. 15–17 | `omitted` | Saint John, Apostle and Evangelist (`12-27`, Feast, place 7) | Displaced by The Holy Family (Feast of the Lord, place 5) on Sunday, 27 December 2026; omitted without commemoration or transfer. |
| `pc-s06-b-entrance-chant` | U.S. GIRM 48; shared owner | `permitted` | Entrance Antiphon (`Luke 2:16` lead) / sung entrance options | Open rubrical choice among U.S. sung options or recitation of the Missal antiphon (see shared owner for uncollated-lead and rights status); no local choice assumed. |
| `pc-s06-b-penitential-or-sprinkling` | U.S. GIRM 51; shared owner | `permitted` | Penitential Act (Forms A/B/C) vs. Sunday Blessing and Sprinkling of Water | Open rubrical choice; because 27 December 2026 is a Sunday, the Rite for the Blessing and Sprinkling of Water may replace the Penitential Act under U.S. GIRM 51. No local choice assumed. |
| `pc-s06-b-gloria` | IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Required both as a Feast of the Lord and as a Sunday outside Advent and Lent. |
| `pc-s06-b-reading-provision-path` | OLM (1981) n. 17, printed pp. 13–14; U.S. Lectionary No. 17; USCCB Calendars 2019, 2023, 2024, 2027 | `appointed alternative` | Correlated four-role pre-Gospel provision: **Common (principal)** path (`Sir 3:2–6, 12–14` [Vg. `3:3–7, 14–17a`] / `Ps 128 [Vg. 127]:1–2, 3, 4–5` / `Col 3:12–21` / `Col 3:15a, 16a`) vs. **Optional Year B** path (`Gen 15:1–6; 21:1–3` / `Ps 105 [Vg. 104]:1b–2, 3–4, 5–6, 8–9` / `Heb 11:8, 11–12, 17–19` / `Heb 1:1–2`) | Both lawful four-role paths are studied in full and kept visibly distinct throughout all research and prose; no local selection assumed. |
| `pc-s06-b-second-reading-common-short` | U.S. Lectionary No. 17; USCCB Calendars 2019 & 2023 | `appointed alternative` | Common Second Reading: longer form (`second-reading-common`, `Col 3:12–21`) vs. U.S. shorter form (`second-reading-common-short`, `Col 3:12–17`) | Both forms declared as explicit elements; the U.S. shorter form omits the household code (`vv. 18–21`: wives, husbands, children, fathers). No local choice assumed. |
| `pc-s06-b-responsorial-psalm-options` | U.S. GIRM 61 | `appointed alternative` | Appointed Responsorial Psalms (`Ps 128 [Vg. 127]` or `Ps 105 [Vg. 104]`) vs. *Graduale* / seasonal common options | Both appointed proper psalms are studied in full; *Graduale Romanum* / *Graduale Simplex* and seasonal common options under GIRM 61 remain open pastoral choices (specific U.S. common Christmas psalm numbers are unextracted offline). |
| `pc-s06-b-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence is appointed for the Feast of the Holy Family. |
| `pc-s06-b-gospel-form` | OLM (1981) n. 17; U.S. Lectionary No. 17; USCCB Calendar 2024 | `appointed alternative` | Year B Gospel: longer form (`gospel-long`, `Luke 2:22–40`) vs. shorter form (`gospel-short`, `Luke 2:22, 39–40`) | Both appointed forms declared as explicit elements; the shorter form omits the Law of the Firstborn and turtledoves (`vv. 23–24`), Simeon's *Nunc dimittis* and prophecy (`vv. 25–35`), and Anna's witness (`vv. 36–38`). No local choice assumed. |
| `pc-s06-b-creed-form` | IGMR 68; U.S. GIRM 68 | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Required on **Sunday**, 27 December 2026 under IGMR/GIRM 68 (whereas on a weekday 30 December occurrence, a Feast omits the Creed); choice between Nicene-Constantinopolitan and Apostles' Creed remains open. |
| `pc-s06-b-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no proper Offertory printed in the Missal); no local choice assumed. |
| `pc-s06-b-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); shared owner | `required` (coupled choice) | Prefaces of the Nativity I–III + compatible Eucharistic Prayer (EP I with proper Nativity *Communicantes* within the Octave, EP II, or EP III; EP IV excluded) | Coupled proper Preface choice (I, II, or III) paired with EP I (proper Nativity *Communicantes*), EP II (GIRM 365(b)), or EP III (GIRM 365(c)); EP IV is excluded by GIRM 365(d) (locators and rights bounds in shared owner). No local choice assumed. |
| `pc-s06-b-communion-chant` | U.S. GIRM 87; shared owner | `permitted` | Communion Antiphon (`Baruch 3:38` [LXX `3:37`] lead) / sung Communion options | Open rubrical choice among U.S. sung options or recitation of the Missal antiphon (see shared owner for uncollated-lead and rights status); no local choice assumed. |
| `pc-s06-b-solemn-blessing` | U.S. GIRM 90; shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing for the Nativity | Optional *ad libitum* enrichment of the final blessing (locators and rights bounds in shared owner); no local choice assumed. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Venerunt pastores festinantes* (`Luke 2:16`; uncollated lead & withheld status in shared owner) |
| 2 | `collect` | Collect | Shared Missal owner | *Deus, qui praeclara nobis* (withheld; long conclusion IGMR 54; see shared owner) |
| 3 | `first-reading-common` | First Reading (Common Provision) | Lectionary No. 17 (this leaf) | `Sirach 3:2-6, 12-14` (U.S. / Heb.-Gk.) = `Ecclesiasticus (Sirach) 3:3-7, 14-17a` (OLM 1981 / Vg. / DR) |
| 4 | `first-reading-year-b` | First Reading (Optional Year B Set) | Lectionary No. 17 (this leaf) | `Genesis 15:1-6; 21:1-3` |
| 5 | `responsorial-psalm-common` | Responsorial Psalm (Common Provision) | Lectionary No. 17 (this leaf) | `Psalm 128:1-2, 3, 4-5` (Heb.; Vg. `Psalm 127:1-2, 3, 4-5`) |
| 6 | `responsorial-psalm-year-b` | Responsorial Psalm (Optional Year B Set) | Lectionary No. 17 (this leaf) | `Psalm 105:1b-2, 3-4, 5-6, 8-9` (Heb.; Vg. `Psalm 104:1b-2, 3-4, 5-6, 8-9`) |
| 7 | `second-reading-common` | Second Reading (Common, Longer) | Lectionary No. 17 (this leaf) | `Colossians 3:12-21` |
| 8 | `second-reading-common-short` | Second Reading (Common, Shorter) | Lectionary No. 17 (this leaf) | `Colossians 3:12-17` (appointed U.S. shorter alternative) |
| 9 | `second-reading-year-b` | Second Reading (Optional Year B Set) | Lectionary No. 17 (this leaf) | `Hebrews 11:8, 11-12, 17-19` |
| 10 | `acclamation-common` | Gospel Acclamation (Common Provision) | Lectionary No. 17 (this leaf) | `Colossians 3:15a, 16a` |
| 11 | `acclamation-year-b` | Gospel Acclamation (Optional Year B Set) | Lectionary No. 17 (this leaf) | `Hebrews 1:1-2` |
| 12 | `gospel-long` | Gospel (Year B, Longer) | Lectionary No. 17 (this leaf) | `Luke 2:22-40` |
| 13 | `gospel-short` | Gospel (Year B, Shorter) | Lectionary No. 17 (this leaf) | `Luke 2:22, 39-40` (appointed *brevior* alternative) |
| 14 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Hostiam tibi placationis offerimus* (withheld; short conclusion IGMR 77; see shared owner) |
| 15 | `prefaces-of-the-nativity` | Prefaces of the Nativity I–III | Shared Missal owner | Proper Christmas Octave Prefaces I–III with EP I–III (see shared owner) |
| 16 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Deus noster in terris visus est* (`Baruch 3:38` [LXX/RV `3:37`]; uncollated lead & withheld status in shared owner) |
| 17 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Quos caelestibus reficis sacramentis* (withheld; short conclusion IGMR 89; see shared owner) |
| 18 | `solemn-blessing-nativity` | Optional Solemn Blessing for the Nativity | Shared Missal owner | *Benedictio sollemnis n. 2: In Nativitate Domini* (optional; withheld; see shared owner) |
