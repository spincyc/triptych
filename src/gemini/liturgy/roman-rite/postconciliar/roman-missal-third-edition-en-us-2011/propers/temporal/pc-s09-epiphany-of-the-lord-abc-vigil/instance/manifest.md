# Liturgical Instance Manifest — The Epiphany of the Lord: Vigil Mass (`PC-S09-ABC-VIGIL`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2027.md`](../../../registry/occurrences-2027.md))
- **Permanent parent ID:** `PC-S09`
- **Permanent formula key:** `PC-S09-ABC-VIGIL`
- **Full publication slug:** `pc-s09-epiphany-of-the-lord-abc-vigil`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md) — sole owner of Missal edition verification across the Epiphany Vigil and Day forms, witness locators, 2008 variation bounds, rights audit, uncollated antiphon-lead disclosures, and the withheld-body (`body_status = "removed"`) audit for all three Vigil proper orations (*Corda nostra, quaesumus, Domine*; *Suscipe, quaesumus, Domine, munera nostra*; *Sacra alimonia renovati*). This leaf references that owner and does not duplicate its Missal collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 20** (*In Epiphania Domini*, single annual reading set shared between the Vigil Mass and the Mass during the Day, invariant across Years A, B, and C); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 20**.
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America (where the Epiphany is transferred from 6 January to the Sunday falling between 2 January and 8 January inclusive under NUALC n. 7(a)).
- **As-of date:** `2026-12-21`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Saturday evening, 2 January 2027 (`2027-01-02`, before or after First Vespers of the Epiphany, anticipating the U.S. Sunday observance on 3 January 2027)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Christmas Time (*Tempus Nativitatis*); Solemnity of the Lord — Table of Liturgical Days, **Part I, place 2** (NUALC nn. 7, 11, 37, 59). Under NUALC n. 7(a) in the dioceses of the United States of America, the Epiphany is transferred to Sunday, 3 January 2027; under NUALC n. 11 and *Missale Romanum* 2002 (artifact p. 112), the proper Vigil Mass (*Ad Missam in Vigilia*) may be celebrated on the evening of the preceding day, Saturday, 2 January 2027, before or after First Vespers of the Epiphany. Morning Mass on Saturday, 2 January 2027 keeps the obligatory Memorial of Saints Basil the Great and Gregory Nazianzen, Bishops and Doctors of the Church (Lectionary No. 205). Anticipating Sunday's Solemnity on Saturday evening satisfies the Sunday Mass obligation (1983 CIC c. 1248 §1).
- **Liturgical year's Sunday and weekday cycles:** Sunday Lectionary cycle `2027 mod 3 = 2` -> **Year B**; independent weekday Lectionary cycle `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities and during Christmas Time).
- **Celebration reading cycle (`PC-S09-ABC-VIGIL`):** **`not applicable`**. `ABC` is an invariant coverage marker showing that the proper Vigil formulary and single Lectionary No. 20 reading set serve Years A, B, and C identically rather than constituting a fourth Lectionary cycle.
- **Mass form & ritual context:** **Vigil Mass** (*Ad Missam in Vigilia*, `PC-S09-ABC-VIGIL`, Lectionary No. 20), distinct in its Entrance Antiphon (*Surge, Ierusalem*, `Bar 5:5`), three proper orations (*Corda nostra, quaesumus, Domine*; *Suscipe, quaesumus, Domine, munera nostra*; *Sacra alimonia renovati*), and Communion Antiphon (*Claritas Dei illuminavit*, `Rev 21:23`) from the Mass during the Day (`PC-S09-ABC-DAY`), while sharing the single Lectionary No. 20 reading set, the Preface of the Epiphany (`epiphany-1`), the Roman Canon proper *Communicantes* option, and Optional Solemn Blessing n. 4.
- **Verbatim computed calendar finding aids (`tools/tpt calendar-days`):**
  - Preceding civil day (`2027-01-02`, morning calendar candidates before evening Vigil):
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-02","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"christmas-january-2","name":"2 January, a Weekday of Christmas Time","origin":"temporal","rule":"2 January, a weekday of Christmas Time","section":"seasonal"},{"key":"saints-basil-great-gregory-nazianzen-bishops","name":"Saints Basil the Great and Gregory Nazianzen, Bishops and Doctors of the Church","origin":"fixed-date","rank":"Memorial","rule":"the calendar's own index pins this mass to this month and day","section":"sanctoral"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
  - Anticipated Solemnity day (`2027-01-03`, U.S. Sunday observance):
    ```json
    {"advisory":"Computed, not celebrated. Every date here is derived from the arithmetic in guidance/liturgy/calendar-computation.md and is a finding aid only. The competent General, territorial, diocesan, religious, parish and church calendar, the approved books and the competent annual Ordo control an actual celebration. Verify against a dated official witness before relying on any date, and never cite this file as an occurrence witness.","date":"2027-01-03","days":[{"appointed":null,"calendar":"postconciliar","candidates":[{"key":"epiphany","name":"The Epiphany of the Lord","origin":"temporal","rule":"the Sunday falling 2-8 January","section":"seasonal","territorial":"epiphany-transferred-to-sunday"},{"key":"second-sunday-after-nativity","name":"Second Sunday after the Nativity","origin":"temporal","rule":"the Sunday falling 2-5 January","section":"seasonal","territorial":"epiphany-january-6"},{"key":"most-holy-name-jesus","name":"The Most Holy Name of Jesus","origin":"fixed-date","rank":"Optional memorial","rule":"the calendar's own index pins this mass to this month and day","section":"christological"}],"commemorations":[],"ferial_formulary":[],"lectionary":{"note":"The cycle turns at the First Sunday of Advent and nowhere else. The weekday numeral is resolved independently of the Sunday letter and governs the Ordinary Time ferial course alone.","sunday":"B","weekday":"I"},"ranked":false,"season":"christmas","unresolved":[],"week":null,"year":2027}],"status":"ok","v":1}
    ```
- **Occurrence and precedence outcome (`2027-01-02` evening):**
  - Under the U.S. territorial transfer (`epiphany-transferred-to-sunday`, NUALC n. 7(a)), the Epiphany of the Lord (Part I, place 2) takes Sunday, 3 January 2027, replacing the Second Sunday after the Nativity and omitting the Optional Memorial of the Most Holy Name of Jesus. On Saturday evening, 2 January 2027, before or after First Vespers (NUALC n. 11), the proper Vigil Mass (*Ad Missam in Vigilia*) opens the Solemnity, while morning celebrations on 2 January keep the Memorial of Saints Basil the Great and Gregory Nazianzen.
  - Corroborated offline by verified passage `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17), NUALC n. 11, and `src/sources/calendars/postconciliar/propers.yaml`. No separate USCCB Daily Readings HTML page for the Vigil Mass is cached offline (explicit offline boundary).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation and rights details live in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s09-vigil-mass-form-selection` | *Missale Romanum* *In Epiphania Domini* (artifact p. 112); NUALC n. 11 | `appointed alternative` | Vigil Mass (`PC-S09-ABC-VIGIL`) on evening of 2 January 2027 vs. Mass during the Day (`PC-S09-ABC-DAY`) on Sunday, 3 January 2027 | This leaf treats the Vigil Mass (*Ad Missam in Vigilia*, `PC-S09-ABC-VIGIL`, Lectionary No. 20); `PC-S09-ABC-DAY` is treated separately in its own leaf sharing the `PC-S09` owner. |
| `pc-s09-vigil-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (uncollated calendar lead *Surge, Ierusalem*, `Bar 5:5`) / sung entrance options | Open rubrical choice among U.S. sung options or the Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s09-vigil-penitential-act` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Penitential Act (Forms A/B/C) or Rite for the Blessing and Sprinkling of Water (proper to Sundays, including anticipated Saturday-evening celebration of Sunday) | Either a form of the Penitential Act or, since this Vigil anticipates the Sunday observance of the Solemnity, the Rite for the Blessing and Sprinkling of Water may be used (GIRM 51); no local choice assumed. |
| `pc-s09-vigil-gloria` | IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Required on the Solemnity of the Epiphany of the Lord, including its Vigil Mass. |
| `pc-s09-vigil-responsorial-psalm-options` | U.S. GIRM 61 | `appointed alternative` | Responsorial Psalm (`Ps 72 [Vg. 71]:1–2, 7–8, 10–11, 12–13`) vs. *Graduale* / seasonal common options | Appointed proper psalm studied in full; *Graduale Romanum* / *Graduale Simplex* and seasonal common options under GIRM 61 remain open pastoral choices (specific U.S. common Christmas psalm numbers are unextracted offline). |
| `pc-s09-vigil-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence is appointed for the Epiphany of the Lord. |
| `pc-s09-vigil-announcement-of-easter` | *Missale Romanum* (2002/2008), *In Epiphania Domini* referral; USCCB metadata lead `2026-12-14-web` | `permitted` | Optional Proclamation of the Date of Easter and the Moveable Feasts after the Gospel | Ancient optional custom permitted after the Gospel of the Epiphany; exact Latin and USCCB English text remain withheld offline (never reconstructed) and no local choice is assumed. |
| `pc-s09-vigil-creed-form` | IGMR 68; U.S. GIRM 68 | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Required on the Solemnity; choice between Nicene-Constantinopolitan Creed and Apostles' Creed remains open. |
| `pc-s09-vigil-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no Missal proper printed); no local choice assumed. |
| `pc-s09-vigil-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); *Ordo Missae* pp. 311–366; shared owner | `required` (coupled choice) | Preface of the Epiphany (`postconciliar:preface:epiphany-1`) + compatible Eucharistic Prayer (EP I with proper *Communicantes* for the Epiphany, EP II, or EP III; EP IV excluded) | Coupled proper Preface paired with EP I (carrying proper Epiphany *Communicantes*), EP II (GIRM 365(b)), or EP III (GIRM 365(c)); EP IV is excluded by GIRM 365(d). No local choice assumed. |
| `pc-s09-vigil-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (uncollated calendar lead *Claritas Dei illuminavit*, `Rev 21:23`) / sung Communion options | Open rubrical choice among U.S. sung options or the Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s09-vigil-solemn-blessing` | U.S. GIRM 90; *Ordo Missae* p. 372; shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing n. 4 (*In Epiphania Domini*) | Optional *ad libitum* enrichment of the final blessing (see shared owner); no local choice assumed. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | Uncollated calendar lead *Surge, Ierusalem* (`Baruch 5:5`; Missal wording not read offline) |
| 2 | `collect` | Collect | Shared Missal owner | Incipit *Corda nostra, quaesumus, Domine* (`body_status = "removed"`; modern Latin body and ICEL English withheld) |
| 3 | `first-reading` | First Reading | Lectionary No. 20 (this leaf) | `Isaiah 60:1-6` |
| 4 | `responsorial-psalm` | Responsorial Psalm | Lectionary No. 20 (this leaf) | `Psalm 72:1-2, 7-8, 10-11, 12-13` (Heb.; Vg. `Psalm 71:2, 7-8, 10-11, 12-13`) |
| 5 | `second-reading` | Second Reading | Lectionary No. 20 (this leaf) | `Ephesians 3:2-3a, 5-6` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Lectionary No. 20 (this leaf) | `Matthew 2:2` |
| 7 | `gospel` | Gospel | Lectionary No. 20 (this leaf) | `Matthew 2:1-12` |
| 8 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | Incipit *Suscipe, quaesumus, Domine, munera nostra* (`body_status = "removed"`; modern Latin body and ICEL English withheld) |
| 9 | `preface-of-the-epiphany` | Preface of the Epiphany | Shared Missal owner | `postconciliar:preface:epiphany-1` (with EP I proper *Communicantes* option; withheld) |
| 10 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | Uncollated calendar lead *Claritas Dei illuminavit* (`Revelation 21:23`; Missal wording not read offline) |
| 11 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | Incipit *Sacra alimonia renovati* (`body_status = "removed"`; modern Latin body and ICEL English withheld) |
| 12 | `solemn-blessing-epiphany` | Optional Solemn Blessing for the Epiphany | Shared Missal owner | *Benedictio sollemnis n. 4: In Epiphania Domini* (`postconciliar:2002:solemn-blessings:4`, optional; withheld) |
