# Liturgical Instance Manifest — Solemnity of Mary, the Holy Mother of God (`PC-S07-ABC`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2027.md`](../../../registry/occurrences-2027.md))
- **Permanent parent ID:** `PC-S07`
- **Permanent formula key:** `PC-S07-ABC`
- **Full publication slug:** `pc-s07-mary-holy-mother-of-god-abc`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md`](../../shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md) — sole owner of Missal edition verification, witness checksums, 2008 *Notitiae* variation bounds, rights audit, uncollated Communion Antiphon lead disclosure, withheld-body bounds for Prayer over the Offerings and Prayer after Communion, and collated public-domain Latin bodies for both Entrance Antiphons (*Salve, sancta Parens* and *Lux fulgebit hodie super nos*) and the Collect (*Deus, qui salutis aeternae*). This leaf references that owner and does not duplicate its Missal collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 18** (*In Octava Nativitatis Domini — Sollemnitas Sanctae Dei Genetricis Mariae*, artifact p. 68 / printed p. 14, invariant across Years A, B, and C); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 18**.
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America, with the 1991 USCCB complementary norm to Canon 1246 §2 (confirmed by the Congregation for Bishops on 4 July 1992, effective 1 January 1993).
- **As-of date:** `2026-12-21`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Friday, 1 January 2027 (`2027-01-01`)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Christmas Time (*Tempus Nativitatis*), Octave Day of the Nativity of the Lord (*In Octava Nativitatis Domini*); Solemnity — Table of Liturgical Days, **Part I, place 3** (*Normae universales de anno liturgico et de calendario* [NUALC], nn. 35(f), 59). Fixed on 1 January whether Sunday or weekday.
- **Holy Day of Obligation (United States):** Under the 1991 USCCB complementary norm to Canon 1246 §2 (confirmed 4 July 1992, effective 1 January 1993), 1 January, the Solemnity of Mary, Mother of God, is a Holy Day of Obligation in the Latin Rite dioceses of the United States of America, with the precept abrogated only when 1 January falls on a Saturday or a Monday. Because 1 January 2027 falls on a **Friday**, the precept of obligation stands (1983 CIC c. 1247).
- **Liturgical year's Sunday and weekday cycles:** Sunday Lectionary cycle `2027 mod 3 = 2` -> **Year B**; independent weekday Lectionary cycle `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities and during Christmas Time).
- **Celebration reading cycle (`PC-S07-ABC`):** **`not applicable`**. `ABC` is an invariant coverage marker showing that the proper formulary and readings of Lectionary No. 18 serve Years A, B, and C identically rather than constituting a fourth Lectionary cycle.
- **Mass form & ritual context:** Single proper Solemnity Mass formulary (`PC-S07-ABC`, Lectionary No. 18); no separate Vigil Mass formulary exists (anticipated evening celebration on 31 December uses the same formulary; NUALC n. 11). Also coincides with the World Day of Peace (St. Paul VI, *Marialis Cultus*, n. 5).
- **Verbatim computed calendar finding aid (`tools/tpt calendar-days day --calendar postconciliar --date 2027-01-01 --format json`):**
  ```json
  {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-01","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"mary-mother-of-god","name":"Solemnity of Mary, the Holy Mother of God","origin":"temporal","rule":"1 January","section":"seasonal"},{"key":"mary-holy-mother-god","name":"Mary, the Holy Mother of God","origin":"fixed-date","rank":"Solemnity","rule":"the calendar's own index pins this mass to this month and day","section":"marian"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
  ```
- **Occurrence and precedence outcome (`2027-01-01`):**
  - Both computed candidates (`mary-mother-of-god` in `seasonal` and `mary-holy-mother-god` in `marian`) name the single Solemnity of 1 January (Table of Liturgical Days, Part I, place 3; NUALC nn. 35(f), 59); no conflicting General or U.S. Proper Calendar celebration falls on 1 January.
  - Corroborated offline by verified passage `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17: Friday, 1 January 2027, Solemnity of Mary, the Holy Mother of God, Holyday of Obligation, Lectionary No. 18) and `passage.united-states-conference-of-catholic-bishops.complementary-norm-canon-1246.english-usccb-web-2026-12-09.christmas-handbook-pc-decree-1991`. The USCCB Daily Readings HTML page for `2027-01-01` is not cached locally (explicit offline boundary).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation and rights details live in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s07-entrance-antiphon-choice` | *Missale Romanum* *In Octava Nativitatis Domini* (*Vel* rubric); U.S. GIRM 48 | `appointed alternative` (with `permitted` sung options) | Entrance Antiphon Option 1 (*Salve, sancta Parens*) vs. Option 2 (*Lux fulgebit hodie super nos*, `Is 9:1, 5 [Vg. 9:2, 6]; Lk 1:33`) vs. U.S. sung entrance options | Both appointed Latin Missal alternatives are studied in full (collated public-domain Latin owned by shared owner; ICEL English withheld); open rubrical choice among the two antiphons and U.S. sung options under GIRM 48, with no local selection assumed. |
| `pc-s07-penitential-act` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `required` (Forms A/B/C) | Penitential Act | Because 1 January 2027 falls on a Friday rather than a Sunday, the Penitential Act (Forms A, B, or C) is used rather than the Sunday Sprinkling Rite (GIRM 51); no local form assumed. |
| `pc-s07-gloria` | IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Required on the Solemnity of Mary, the Holy Mother of God. |
| `pc-s07-responsorial-psalm-options` | U.S. GIRM 61 | `appointed alternative` | Responsorial Psalm (`Ps 67 [Vg. 66]:2–3, 5, 6, 8`) vs. *Graduale* / seasonal common options | Appointed proper psalm studied in full; *Graduale Romanum* / *Graduale Simplex* and seasonal common options under GIRM 61 remain open pastoral choices (specific U.S. common Christmas psalm numbers are unextracted offline). |
| `pc-s07-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence is appointed for 1 January. |
| `pc-s07-creed-form` | IGMR 68; U.S. GIRM 68 | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Required on the Solemnity; choice between Nicene–Constantinopolitan Creed and Apostles' Creed remains open. |
| `pc-s07-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no Missal proper printed); no local choice assumed. |
| `pc-s07-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); *Ordo Missae* pp. 311–366; shared owner | `required` (coupled choice) | Preface I of the Blessed Virgin Mary (`postconciliar:preface:mary-1`, *Et te in sollemnitate*) + compatible Eucharistic Prayer (EP I with proper Christmas Octave *Communicantes*, EP II, or EP III; EP IV excluded) | Coupled proper Preface paired with EP I (carrying proper Christmas Octave *Communicantes* on the Octave Day), EP II (GIRM 365(b)), or EP III (GIRM 365(c)); EP IV is excluded by GIRM 365(d). No local choice assumed. |
| `pc-s07-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (uncollated lead *Iesus Christus heri et hodie*, `Heb 13:8`) / sung Communion options | Open rubrical choice among U.S. sung options or the Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s07-solemn-blessing` | U.S. GIRM 90; *Ordo Missae* p. 371; shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing n. 3 (*Initio anni*, At the Beginning of the Year) | Optional *ad libitum* enrichment of the final blessing (see shared owner); no local choice assumed. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon-salve` | Entrance Antiphon (Option 1) | Shared Missal owner | *Salve, sancta Parens* (Sedulius; collated public-domain Latin owned by shared owner; ICEL English withheld) |
| 2 | `entrance-antiphon-lux-fulgebit` | Entrance Antiphon (Option 2, *Vel*) | Shared Missal owner | *Lux fulgebit hodie super nos* (`Isaiah 9:1, 5 [Vulgate 9:2, 6]; Luke 1:33`; collated public-domain Latin owned by shared owner; ICEL English withheld) |
| 3 | `collect` | Collect | Shared Missal owner | *Deus, qui salutis aeternae* (collated public-domain Latin matching 2008 emendation owned by shared owner; ICEL English withheld) |
| 4 | `first-reading` | First Reading | Lectionary No. 18 (this leaf) | `Numbers 6:22-27` |
| 5 | `responsorial-psalm` | Responsorial Psalm | Lectionary No. 18 (this leaf) | `Psalm 67:2-3, 5, 6, 8` (Hebrew MT / U.S. Lectionary No. 18; Vulgate `Psalm 66:2-3, 5, 6, 8`; English RV `Psalm 67:1-2, 4, 5, 7`) |
| 6 | `second-reading` | Second Reading | Lectionary No. 18 (this leaf) | `Galatians 4:4-7` |
| 7 | `gospel-acclamation` | Gospel Acclamation | Lectionary No. 18 (this leaf) | `Hebrews 1:1-2` |
| 8 | `gospel` | Gospel | Lectionary No. 18 (this leaf) | `Luke 2:16-21` |
| 9 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | Incipit *Deus, qui bona cuncta inchoas* (modern Latin body and ICEL English withheld; never reconstructed) |
| 10 | `preface-bvm-1` | Preface I of the Blessed Virgin Mary | Shared Missal owner | `postconciliar:preface:mary-1` (*Et te in sollemnitate*, with EP I proper Christmas Octave *Communicantes* option; withheld) |
| 11 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | Uncollated lead *Iesus Christus heri et hodie* (`Hebrews 13:8`; Missal wording not read offline; modern Latin and ICEL English withheld) |
| 12 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | Incipit *Sumpsimus, Domine, laeti* (modern Latin body and ICEL English withheld; never reconstructed) |
| 13 | `solemn-blessing-new-year` | Optional Solemn Blessing at the Beginning of the Year | Shared Missal owner | *Benedictio sollemnis n. 3: Initio anni* (`postconciliar:2002:solemn-blessings:3`, optional; withheld) |
