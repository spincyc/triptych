# Liturgical Instance Manifest — The Nativity of the Lord: Mass during the Night (`PC-S05-ABC-NIGHT`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Production plan authorization:** [`guidance/liturgy/propers-production-plan.md`](../../../../../../../../../../guidance/liturgy/propers-production-plan.md) — authorized 2026-12-20 for provider `gemini`, identity `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s05-nativity-of-the-lord-abc-night` (standard postconciliar three-document mode; NOT `reference-only`)
- **Permanent parent ID:** `PC-S05`
- **Permanent formula key:** `PC-S05-ABC-NIGHT`
- **Full publication slug:** `pc-s05-nativity-of-the-lord-abc-night`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) — sole owner of Missal edition verification across all four Christmas Mass formularies, witness checksums, 2008 *Notitiae* variation bounds, rights audit, and collated public-domain Latin units (including `Ps 2:7` *Dominus dixit ad me* for the Night Mass). This leaf references that owner and does not restate its Missal collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 14** (invariant across Years A, B, and C); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 14**.
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America.
- **As-of date:** `2026-12-20`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Friday, 25 December 2026 (`2026-12-25`)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Christmas Time — Solemnity of the Nativity of the Lord, Table of Liturgical Days, Part I, place 2 (NUALC nn. 32–35, 59)
- **Sunday Lectionary cycle:** `2027 mod 3 = 2` -> **Year B** (non-governing for this celebration, because Lectionary No. 14 is invariant across Years A, B, and C: `ABC` coverage)
- **Independent weekday Lectionary cycle:** `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities and in Christmas Time)
- **Mass form & ritual context:** Second of the four distinct proper Mass formularies of the Solemnity (*Ad Missam in nocte* / Mass during the Night, Lectionary No. 14), standing after the Vigil Mass (`PC-S05-ABC-VIGIL`, No. 13, evening of 24 December) and before the Mass at Dawn (`PC-S05-ABC-DAWN`, No. 15) and Mass during the Day (`PC-S05-ABC-DAY`, No. 16).
- **Canonical obligation and Friday penance (`2026-12-25`):**
  - **Holy Day of Obligation:** Always obligatory in the universal Church (1983 CIC c. 1246 §1) and in the Dioceses of the United States (verified directly in USCCB *Liturgical Calendar 2027*, artifact pp. 15–17; the USCCB Complementary Norm on c. 1246 §2 HTML artifact is cataloged as a restricted lead only). The faithful fulfill the obligation by attending any of the four Christmas Mass formularies from the evening of 24 December through 25 December (1983 CIC c. 1248 §1).
  - **Friday penance lifted:** Because Friday, 25 December 2026 is a Solemnity, universal Friday abstinence and U.S. Friday penance are lifted (1983 CIC c. 1251).
- **Occurrence and precedence outcome (`2026-12-25`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` returns `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = false`, `appointed = null`, `candidates = [nativity, nativity-lord]`, `commemorations = []`, `unresolved = []`. Because two unranked index entries appear for the same celebration, identity collapse and precedence are resolved through `src/sources/calendars/postconciliar/rubrics.yaml` (`same_celebration: keep nativity, also [nativity-lord]`), NUALC nn. 32–35, 59–60, and the dated official USCCB 2027 Calendar witness (`christmas-handbook-pc-christmas-time-2026-2027`, artifact pp. 15–17).
  - Under NUALC nn. 32–35, 59–60, the Nativity of the Lord holds Table of Liturgical Days, Part I, place 2, yielding to no competing celebration on 25 December; no sanctoral celebration is inscribed on 25 December in the General Roman Calendar or the U.S. Proper Calendar (the ancient Roman remembrance of St. Anastasia at the Dawn station no longer enters the postconciliar Mass).
  - Verified directly in `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17, confirming Friday, 25 December 2026, Holy Day of Obligation, and Lectionary Nos. 13–16).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation and rights details live in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s05-night-mass-form-selection` | *Missale Romanum* (2002/2008), *In Nativitate Domini*; OLM (1981) nn. 13–16; USCCB *Liturgical Calendar 2027* | `required` (distinct proper form) | Whole Mass formulary (`PC-S05-ABC-NIGHT`, Lectionary No. 14) | Mass during the Night is selected here as its own complete proper Mass; Vigil (No. 13), Dawn (No. 15), and Day (No. 16) belong to separate consuming leaves. |
| `pc-s05-night-entrance-chant` | *Missale Romanum* (*Vel* antiphon option); U.S. GIRM 48 | `appointed alternative` / `permitted` | Entrance Antiphon (`Ps 2:7`, *Dominus dixit ad me*) or Missal *Vel* alternative (*Gaudeamus omnes in Domino*) or U.S. sung entrance options | Open rubrical choice between the two Missal antiphons (both inventoried in full; *Ps 2:7* collated in public-domain Latin, *Gaudeamus* withheld) and the four U.S. sung options of GIRM 48; no local choice assumed. |
| `pc-s05-night-penitential-act` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Penitential Act (Forms A, B, or C) | Open rubrical choice among the three Penitential Act forms on a Friday Solemnity (Sunday Sprinkling Rite does not apply on Friday, 25 December 2026); no local choice assumed. |
| `pc-s05-night-gloria` | IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Required on the Solemnity of the Nativity of the Lord. |
| `pc-s05-night-lectionary-readings` | OLM (1981) n. 14; U.S. Lectionary No. 14 | `required` | First Reading (`Is 9:1–6` [Vg. `9:2–7`]), Second Reading (`Tit 2:11–14`), Gospel (`Lk 2:1–14`) | Single appointed form for each reading, invariant across Years A, B, and C (no shorter form or cycle variation). |
| `pc-s05-night-responsorial-psalm` | OLM (1981) n. 14; U.S. GIRM 61 | `required` (with `permitted` sung *Graduale* options) | Responsorial Psalm (`Ps 96 [Vg. 95]:1–2a, 2b–3, 11–12, 13`) | Primary proper psalm studied in full; GIRM 61 permits *Graduale Romanum* / *Graduale Simplex* settings when sung; any seasonal common Christmas psalm option remains unextracted offline. |
| `pc-s05-night-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence is appointed for the Nativity of the Lord. |
| `pc-s05-night-creed-form` | IGMR 68; U.S. GIRM 68; *Ordo Missae* | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Creed required on a Solemnity; choice between Nicene-Constantinopolitan Creed and Apostles' Creed remains open. (The Christmas genuflection rubric at *Et incarnatus est* in GIRM 137 is not extracted in `src/sources/` and is noted as an offline boundary.) |
| `pc-s05-night-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no Missal proper printed); no local choice assumed. |
| `pc-s05-night-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); *Ordo Missae* pp. 311–354; shared owner | `required` (coupled choice) | Prefaces of the Nativity I–III (`postconciliar:preface:nativity-1`, `-2`, `-3`) + compatible Eucharistic Prayer (EP I with proper Christmas *Communicantes*, EP II, or EP III; EP IV excluded) | Coupled proper Preface choice (three Nativity Prefaces available) paired with EP I (carrying the proper *Communicantes* for the Nativity), EP II (with proper Preface), or EP III; EP IV is excluded by GIRM 365(d). No local choice assumed. |
| `pc-s05-night-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (*Verbum caro factum est*, `Jn 1:14`) / sung Communion options | Open rubrical choice among the four U.S. sung options or the Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s05-night-solemn-blessing` | U.S. GIRM 90; `missal-expected-targets-v1.toml` (artifact p. 371); shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing n. 2 (*In Nativitate Domini*) | Optional *ad libitum* enrichment of the required final blessing (`postconciliar:2002:solemn-blessings:2`); no local choice assumed. |
| `pc-s05-night-friday-penance` | 1983 CIC c. 1251 | `omitted` | Friday abstinence / penance | Solemnity falling on Friday, 25 December 2026 lifts the Friday penitential obligation. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Dominus dixit ad me* (`Psalm 2:7`; collated public-domain Latin) |
| 2 | `entrance-antiphon-alternative` | Entrance Antiphon (Alternative) | Shared Missal owner | *Gaudeamus omnes in Domino* (*Vel* alternative; withheld) |
| 3 | `collect` | Collect | Shared Missal owner | *Deus, qui hanc sacratissimam noctem* (withheld) |
| 4 | `first-reading` | First Reading | Lectionary No. 14 (this leaf) | `Isaiah 9:1-6` (OLM/Hebrew = Vulgate/DR `Isaiah 9:2-7`) |
| 5 | `responsorial-psalm` | Responsorial Psalm | Lectionary No. 14 (this leaf) | `Psalm 96:1-2a, 2b-3, 11-12, 13` (Hebrew = Vulgate/DR `Psalm 95:1-2a, 2b-3, 11-12, 13`) |
| 6 | `second-reading` | Second Reading | Lectionary No. 14 (this leaf) | `Titus 2:11-14` |
| 7 | `gospel-acclamation` | Gospel Acclamation | Lectionary No. 14 (this leaf) | Alleluia — `Luke 2:10-11` |
| 8 | `gospel` | Gospel | Lectionary No. 14 (this leaf) | `Luke 2:1-14` |
| 9 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Grata tibi sit, Domine* (withheld) |
| 10 | `preface-of-the-nativity` | Prefaces of the Nativity I–III | Shared Missal owner | `postconciliar:preface:nativity-1`, `-2`, `-3` (coupled with EP I proper *Communicantes* / II / III) |
| 11 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Verbum caro factum est* (`John 1:14`) |
| 12 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Da nobis, quaesumus, Domine Deus noster* (withheld) |
| 13 | `solemn-blessing-nativity` | Optional Solemn Blessing for the Nativity | Shared Missal owner | *In Nativitate Domini*, Solemn Blessing n. 2 (`postconciliar:2002:solemn-blessings:2`, optional) |
