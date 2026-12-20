# Liturgical Instance Manifest — The Nativity of the Lord: Vigil Mass (`PC-S05-ABC-VIGIL`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md), [`occurrences-2027.md`](../../../registry/occurrences-2027.md))
- **Permanent parent ID:** `PC-S05`
- **Permanent formula key:** `PC-S05-ABC-VIGIL`
- **Full publication slug:** `pc-s05-nativity-of-the-lord-abc-vigil`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) — sole owner of Missal edition verification, witness checksums, 2008 *Notitiae* variation bounds, rights audit, and collated public-domain Latin provenance across all four Christmas Mass formularies. This leaf references that owner and does not restate its collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 13** (*Ad Missam in vigilia*, invariant across Years A, B, and C); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 13**.
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America.
- **As-of date:** `2026-12-20`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Thursday evening, 24 December 2026 (`2026-12-24`, evening Vigil of the Solemnity celebrated on Friday, 25 December 2026)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Transition from late Advent (`2026-12-24` morning) into Christmas Time — Solemnity of the Lord (*In Nativitate Domini*), Table of Liturgical Days, Part I, place 2 (NUALC nn. 32–35, 59); Holy Day of Obligation in the United States
- **Sunday Lectionary cycle:** `2027 mod 3 = 2` -> **Year B** (non-varying on the Nativity of the Lord: all four Christmas Masses are invariant across Years A, B, and C, marked `ABC`)
- **Independent weekday Lectionary cycle:** `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities)
- **Mass form & ritual context:** Proper Vigil Mass (*Ad Missam in vigilia*, Lectionary No. 13), celebrated on the evening of Thursday, 24 December 2026, either before or after First Vespers of the Nativity (NUALC n. 11; 2002 *Missale Romanum*, *In Nativitate Domini: Ad Missam in vigilia*, secondary digital PDF p. 103). Distinct from the Morning Mass of 24 December (`advent-december-24`, Late Advent weekday) and from the other three Christmas formularies (Night No. 14, Dawn No. 15, Day No. 16).
- **Occurrence and precedence outcome (`2026-12-24` evening / `2026-12-25` Solemnity):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-24 --format json` returns `year = 2027`, `season = "advent"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = true`, `appointed = "advent-december-24"`, representing the Morning Mass of 24 December before the evening celebration of the Vigil.
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` returns `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = false`, `appointed = null`, `commemorations = []`, `unresolved = []`, listing two unranked duplicate index entries for the same Solemnity: `candidates = [{key: "nativity", origin: "temporal", section: "seasonal"}, {key: "nativity-lord", origin: "fixed-date", rank: "Solemnity", section: "christological"}]`.
  - Official calendar resolution is confirmed offline by `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17), which resolves the Solemnity of the Nativity of the Lord unimpeded at Table of Liturgical Days, Part I, place 2, as a Holy Day of Obligation on Friday, 25 December 2026, with all four Christmas Mass formularies (Vigil No. 13, Night No. 14, Dawn No. 15, Day No. 16) and distinguishes the Morning Mass of 24 December from the evening Vigil Mass. No sanctoral celebration occurs on 24–25 December.

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation and rights details live in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s05-vigil-timing-vs-morning` | NUALC n. 11; 2002 Missal (*Ad Missam in vigilia*, digital PDF p. 103); USCCB 2027 Calendar pp. 15–16 | `conditional` | Morning Mass of 24 December (`advent-december-24`) vs. evening Vigil Mass (`PC-S05-ABC-VIGIL`) | Morning Masses on 24 December use the Late Advent weekday formulary; evening Masses on 24 December (before or after First Vespers) use `PC-S05-ABC-VIGIL`. |
| `pc-s05-vigil-mass-form-selection` | 2002 Missal (*In Nativitate Domini*, digital PDF pp. 103–110); OLM (1981) nn. 13–16; USCCB 2027 Calendar | `appointed alternative` | Four Christmas Mass formularies (Vigil No. 13, Night No. 14, Dawn No. 15, Day No. 16) | This leaf treats the Vigil Mass (`PC-S05-ABC-VIGIL`, No. 13) in full; pastoral cross-use of readings from another Christmas Mass where permitted by local norms is outside this leaf's resolved text. |
| `pc-s05-vigil-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (*Hodie scietis*) / sung entrance options | Open rubrical choice among four U.S. sung options or Missal antiphon (collated public-domain Latin in shared owner); no local choice assumed. |
| `pc-s05-vigil-penitential-act` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Penitential Act (Forms A/B/C) | Open rubrical choice among the three forms of the Penitential Act (Thursday evening Vigil; Sunday Sprinkling Rite not in view); no local choice assumed. |
| `pc-s05-vigil-gloria` | IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Required on the Solemnity of the Nativity of the Lord, including its Vigil Mass. |
| `pc-s05-vigil-first-second-readings` | OLM (1981) n. 13; U.S. Lectionary No. 13 | `required` | First Reading (`Isaiah 62:1–5`), Second Reading (`Acts 13:16–17, 22–25`) | Single appointed form for each reading (no shorter or alternate reading branch). |
| `pc-s05-vigil-responsorial-psalm` | U.S. GIRM 61; OLM (1981) n. 13 | `required` (with `permitted` sung *Graduale* options) | Responsorial Psalm (`Psalm 89 [Vg. 88]:4–5, 16–17, 27, 29`) | Primary appointed psalm studied in full; seasonal common Christmas psalms or sung *Graduale* options remain open pastoral choices under GIRM 61. |
| `pc-s05-vigil-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence is appointed for Christmas. |
| `pc-s05-vigil-gospel-form` | OLM (1981) n. 13; U.S. Lectionary No. 13 | `appointed alternative` | Gospel longer form (`Matthew 1:1–25`) vs. shorter form (`Matthew 1:18–25`) | **Both forms treated explicitly** as separate ordered elements (`gospel-long` and `gospel-short`); pastoral selection between the full genealogy (`1:1–25`) and the annunciation to Joseph alone (`1:18–25`) remains an open local choice. |
| `pc-s05-vigil-creed-form` | IGMR 68; U.S. GIRM 68 | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Required on the Solemnity; choice between Nicene-Constantinopolitan Creed and Apostles' Creed remains open. |
| `pc-s05-vigil-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no Missal proper printed); no local choice assumed. |
| `pc-s05-vigil-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); 2002 Missal (*Praefationes*, *Prex eucharistica I* n. 86); shared owner | `required` (coupled choice) | Prefaces I–III of the Nativity (`postconciliar:preface:nativity-1..3`) + compatible Eucharistic Prayer (EP I with proper Nativity *Communicantes*, EP II, or EP III; EP IV excluded) | Coupled choice of one of the three Nativity Prefaces with EP I (carrying the proper *Communicantes* for the Nativity), EP II, or EP III; EP IV is excluded under GIRM 365(d). No local choice assumed. |
| `pc-s05-vigil-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (*Revelabitur gloria Domini*) / sung Communion options | Open rubrical choice among four U.S. sung options or Missal antiphon (collated public-domain Latin in shared owner); no local choice assumed. |
| `pc-s05-vigil-solemn-blessing` | U.S. GIRM 90; 2002 Missal (*Benedictiones in fine Missae* n. 2); shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing n. 2 (*In Nativitate Domini*) | Optional *ad libitum* enrichment of final blessing (see shared owner); no local choice assumed. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Hodie scietis* (`Exodus 16:6-7` adaptation; collated public-domain Latin) |
| 2 | `collect` | Collect | Shared Missal owner | *Deus, qui nos redemptionis* (withheld offline) |
| 3 | `first-reading` | First Reading | Lectionary No. 13 (this leaf) | `Isaiah 62:1-5` |
| 4 | `responsorial-psalm` | Responsorial Psalm | Lectionary No. 13 (this leaf) | `Psalm 89:4-5, 16-17, 27, 29` (Heb.; Vg. `Psalm 88:4-5, 16-17, 27, 29`) |
| 5 | `second-reading` | Second Reading | Lectionary No. 13 (this leaf) | `Acts 13:16-17, 22-25` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Lectionary No. 13 / Shared Missal owner | *Crastina die delebitur* (non-scriptural; collated public-domain Latin) |
| 7 | `gospel-long` | Gospel (Longer Form) | Lectionary No. 13 (this leaf) | `Matthew 1:1-25` |
| 8 | `gospel-short` | Gospel (Shorter Form) | Lectionary No. 13 (this leaf) | `Matthew 1:18-25` |
| 9 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Tanto nos, Domine* (collated public-domain Latin) |
| 10 | `prefaces-of-nativity` | Prefaces I–III of the Nativity of the Lord | Shared Missal owner | `postconciliar:preface:nativity-1`, `-2`, `-3` (withheld offline) |
| 11 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Revelabitur gloria Domini* (`Isaiah 40:5` adaptation; collated public-domain Latin) |
| 12 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Da nobis, quaesumus, Domine* (withheld offline) |
| 13 | `solemn-blessing-nativity` | Optional Solemn Blessing for the Nativity of the Lord | Shared Missal owner | *In Nativitate Domini*, Solemn Blessing n. 2 (`postconciliar:2002:solemn-blessings:2`, optional) |
