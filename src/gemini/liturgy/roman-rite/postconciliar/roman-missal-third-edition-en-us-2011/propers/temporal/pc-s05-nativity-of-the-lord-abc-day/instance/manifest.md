# Liturgical Instance Manifest — The Nativity of the Lord: Mass during the Day (`PC-S05-ABC-DAY`)

## 1. Identity and Registry Anchors

- **Provider:** `gemini` (independent Gemini three-document production; borrows nothing from GPT, Claude, or the 1962 Roman Rite calendar family)
- **Stable registry:** [`guidance/liturgy/postconciliar-propers-registry.md`](../../../../../../../../../../guidance/liturgy/postconciliar-propers-registry.md)
- **Edition-locale registry:** [`propers/registry/`](../../../registry/README.md) ([`formula-dispositions.md`](../../../registry/formula-dispositions.md), [`occurrences-2026.md`](../../../registry/occurrences-2026.md))
- **Permanent parent ID:** `PC-S05`
- **Permanent formula key:** `PC-S05-ABC-DAY`
- **Full publication slug:** `pc-s05-nativity-of-the-lord-abc-day`
- **Calendar family:** `temporal` (postconciliar Roman Rite)
- **Canonical shared Missal formulary owner:** [`../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md) — sole owner of Missal edition verification across the four Nativity forms, witness checksums, 2008 *Notitiae* variation bounds, rights audit, and the collated public-domain Latin bodies for the Entrance Antiphon (*Puer natus est nobis*), Gospel Acclamation (*Dies sanctificatus*), Communion Antiphon (*Viderunt omnes fines terrae*), and Prayer after Communion (*Praesta, misericors Deus*). This leaf references that owner and does not duplicate its Missal collation evidence.
- **Appointed text completeness:** `rights-limited` (canonical PDF label when exported: `Research PDF`)
- **Requested audience:** `adult parish assembly`

## 2. Governing Editions, Language, Territory, and Calendars

- **Governing Missal editions:** *Missale Romanum*, *editio typica tertia* (2002) / *reimpressio emendata* (2008), and *The Roman Missal*, Third Typical Edition (U.S. English, 2011; Collect conclusion emendation effective 17 February 2021) — edition collation and rights bounds owned by the shared formulary owner.
- **Governing Lectionary:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 16** (*In Nativitate Domini, Ad Missam in die*, invariant across Years A, B, and C); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 16**.
- **Approved language and territory:** English (`en-US`), Dioceses of the United States of America.
- **Governing calendars:** General Roman Calendar and Proper Calendar for the Dioceses of the United States of America.
- **As-of date:** `2026-12-20`.

## 3. Dated Occurrence, Cycle, and Precedence Resolution

- **Requested civil date:** Friday, 25 December 2026 (`2026-12-25`)
- **Liturgical year:** 2026–2027 (First Sunday of Advent `2026-11-29` through Saturday, `2027-11-27`; ending civil year `Y = 2027`)
- **Season and rank:** Christmas Time (*Tempus Nativitatis*); Solemnity of the Lord — Table of Liturgical Days, Part I, place 2 (NUALC nn. 32–35, 59); Holy Day of Obligation in the United States (1983 CIC c. 1246; USCCB *Liturgical Calendar 2027*, `christmas-handbook-pc-christmas-time-2026-2027`, artifact pp. 15–17). Because Friday, 25 December 2026 is a Solemnity, universal Friday abstinence is lifted (1983 CIC c. 1251).
- **Liturgical year's Sunday and weekday cycles:** Sunday Lectionary cycle `2027 mod 3 = 2` -> **Year B**; independent weekday Lectionary cycle `Y = 2027` (odd) -> **Year I** (OLM *Praenotanda* nn. 65, 69; non-governing on Solemnities and during Christmas Time).
- **Celebration reading cycle (`PC-S05-ABC-DAY`):** **`not applicable`**. `ABC` is an invariant coverage marker showing that the proper formulary and readings of Lectionary No. 16 serve Years A, B, and C identically rather than constituting a fourth Lectionary cycle.
- **Mass form & ritual context:** Fourth of the four proper Mass formularies of *In Nativitate Domini* — **Mass during the Day** (*Ad Missam in die*, Lectionary No. 16), distinct from the Vigil Mass (`PC-S05-ABC-VIGIL`, No. 13), Mass during the Night (`PC-S05-ABC-NIGHT`, No. 14), and Mass at Dawn (`PC-S05-ABC-DAWN`, No. 15). Under OLM nn. 14–16, where pastorally useful, readings from any of the Christmas Day Masses may be selected.
- **Occurrence and precedence outcome (`2026-12-25`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` returns `year = 2027`, `season = "christmas"`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `ranked = false`, `appointed = null`, `candidates = ["nativity", "nativity-lord"]`, `commemorations = []`, `unresolved = []`. Because the calendar helper intentionally leaves the two candidate keys unranked (`ranked = false`, `appointed = null`), `rubrics.yaml` collapses `nativity` and `nativity-lord` under `same_celebration` as one celebration (*The Nativity of the Lord*), confirmed by NUALC nn. 32–35, 59–60 and USCCB *Liturgical Calendar 2027*.
  - No sanctoral memorial or competing temporal celebration falls on 25 December; the Nativity of the Lord holds Table of Liturgical Days, Part I, place 2 (outranking every feast and lower solemnity without commemoration under NUALC nn. 59–60).
  - Corroborated offline by verified passage `passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.christmas-handbook-pc-christmas-time-2026-2027` (artifact pp. 15–17, confirming Friday, 25 December 2026 as the Nativity of the Lord, Holy Day of Obligation, with Lectionary Nos. 13–16). USCCB Daily Readings HTML for `2026-12-25` is not cached locally (standing offline boundary; see [`occurrences-2026.md`](../../../registry/occurrences-2026.md)).

## 4. Semantic Branch Universe, Resolved Selections, and Unresolved Open Choices

Controlled branch statuses follow `guidance/liturgy/postconciliar-propers.md`: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, `not applicable`. Missal-owned collation and rights details live in the shared formulary owner.

| Branch ID | Authority and Trigger | Controlled Status | Units Affected | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `pc-s05-day-mass-form-selection` | *Missale Romanum* *In Nativitate Domini*; OLM nn. 13–16 | `appointed alternative` | Four proper Christmas Masses (Vigil, Night, Dawn, Day) | This leaf treats the Mass during the Day (`PC-S05-ABC-DAY`, Lectionary No. 16); the three sibling forms have their own consuming leaves. |
| `pc-s05-day-entrance-chant` | U.S. GIRM 48 | `permitted` | Entrance Antiphon (*Puer natus est nobis*, `Is 9:5 [Vg. 6]`) / sung entrance options | Open rubrical choice among U.S. sung options or the Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s05-day-penitential-act` | U.S. GIRM 51; *Ordo Missae* nn. 3–6 | `permitted` | Penitential Act (Forms A/B/C) | Open rubrical choice among the three forms of the Penitential Act (Sprinkling Rite is proper to Sundays; 25 December 2026 is a Friday); no local choice assumed. |
| `pc-s05-day-gloria` | IGMR 53; U.S. GIRM 53 | `required` | *Gloria in excelsis* | Required on the Solemnity of the Nativity of the Lord. |
| `pc-s05-day-pastoral-readings-swap` | OLM (1981) rubric across nn. 14–16 | `permitted` | First Reading, Responsorial Psalm, Second Reading, Gospel | OLM permits taking more pastorally suitable readings from any of the Christmas Day Masses (Night, Dawn, Day); this study treats the proper Mass during the Day (No. 16) in full while documenting this pastoral branch. |
| `pc-s05-day-responsorial-psalm-options` | U.S. GIRM 61 | `appointed alternative` | Responsorial Psalm (`Ps 98 [Vg. 97]:1, 2–3ab, 3cd–4, 5–6`) vs. *Graduale* / seasonal common options | Appointed proper psalm studied in full; *Graduale Romanum* / *Graduale Simplex* and seasonal common psalm options under GIRM 61 remain open pastoral choices (specific U.S. common Christmas psalm numbers are unextracted offline). |
| `pc-s05-day-sequence` | U.S. GIRM 64 | `not applicable` | Sequence | No Sequence is appointed for Christmas Day. |
| `pc-s05-day-gospel-form` | OLM (1981) n. 16; `propers.yaml` (`nativity` / `day`) | `appointed alternative` | Gospel: longer form (`Jn 1:1–18`, `gospel-long`) vs. shorter form (`Jn 1:1–5, 9–14`, `gospel-short`) | Both appointed forms are treated explicitly as full proper elements; the shorter form omits John the Baptist's witness (`vv. 6–8, 15`) and the Law-to-grace, Father's-bosom climax (`vv. 16–18`). No local choice assumed. |
| `pc-s05-day-creed-form` | IGMR 68; U.S. GIRM 68 | `required` (with `permitted` Apostles' Creed alternative) | Profession of Faith | Required on the Solemnity; choice between Nicene-Constantinopolitan Creed and Apostles' Creed remains open. |
| `pc-s05-day-offertory-chant` | U.S. GIRM 74 | `permitted` | Offertory Chant | Open rubrical choice (no Missal proper printed); no local choice assumed. |
| `pc-s05-day-preface-and-ep` | U.S. GIRM 364, 365(a)–(d); *Ordo Missae* pp. 311–366; shared owner | `required` (coupled choice) | Prefaces of the Nativity I–III (`postconciliar:preface:nativity-1..3`) + compatible Eucharistic Prayer (EP I with proper *Communicantes* for the Nativity, EP II, or EP III; EP IV excluded) | Coupled proper Preface choice (I, II, or III) paired with EP I (carrying proper Nativity *Communicantes*), EP II (GIRM 365(b)), or EP III (GIRM 365(c)); EP IV is excluded by GIRM 365(d). No local choice assumed. |
| `pc-s05-day-communion-chant` | U.S. GIRM 87 | `permitted` | Communion Antiphon (*Viderunt omnes fines terrae*, `Ps 98 [Vg. 97]:3`) / sung Communion options | Open rubrical choice among U.S. sung options or the Missal antiphon (see shared owner); no local choice assumed. |
| `pc-s05-day-solemn-blessing` | U.S. GIRM 90; *Ordo Missae* p. 371; shared owner | `permitted` | Concluding Rites — Optional Solemn Blessing n. 2 (*In Nativitate Domini*) | Optional *ad libitum* enrichment of the final blessing (see shared owner); no local choice assumed. |

## 5. Ordered Proper Element Inventory

Canonical ordered element keys synchronizing this instance manifest, `research/context.md`, `research/chronology-inputs.toml`, and `proper-components.toml`:

| Order | Element Key | Textual Unit | Owner | Citation / Identifier |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `entrance-antiphon` | Entrance Antiphon | Shared Missal owner | *Puer natus est nobis* (`Isaiah 9:5` [Vg. `9:6`] adaptation; collated Latin owned by shared owner) |
| 2 | `collect` | Collect | Shared Missal owner | *Deus, qui humanae substantiae dignitatem* (withheld) |
| 3 | `first-reading` | First Reading | Lectionary No. 16 (this leaf) | `Isaiah 52:7-10` |
| 4 | `responsorial-psalm` | Responsorial Psalm | Lectionary No. 16 (this leaf) | `Psalm 98:1, 2-3ab, 3cd-4, 5-6` (Heb.; Vg. `Psalm 97:1, 2-3ab, 3cd-4, 5-6`) |
| 5 | `second-reading` | Second Reading | Lectionary No. 16 (this leaf) | `Hebrews 1:1-6` |
| 6 | `gospel-acclamation` | Gospel Acclamation | Shared Missal / Lectionary No. 16 | *Dies sanctificatus illuxit nobis* (collated Latin owned by shared owner) |
| 7 | `gospel-long` | Gospel (Longer Form) | Lectionary No. 16 (this leaf) | `John 1:1-18` |
| 8 | `gospel-short` | Gospel (Shorter Form) | Lectionary No. 16 (this leaf) | `John 1:1-5, 9-14` |
| 9 | `prayer-over-the-offerings` | Prayer over the Offerings | Shared Missal owner | *Oblatio tibi sit, Domine* (withheld) |
| 10 | `prefaces-of-the-nativity` | Prefaces of the Nativity I–III | Shared Missal owner | `postconciliar:preface:nativity-1`, `-2`, `-3` (with EP I proper *Communicantes* option) |
| 11 | `communion-antiphon` | Communion Antiphon | Shared Missal owner | *Viderunt omnes fines terrae* (`Psalm 98:3` [Vg. `97:3`]; collated Latin owned by shared owner) |
| 12 | `prayer-after-communion` | Prayer after Communion | Shared Missal owner | *Praesta, misericors Deus* (collated Latin owned by shared owner) |
| 13 | `solemn-blessing-nativity` | Optional Solemn Blessing for the Nativity | Shared Missal owner | *Benedictio sollemnis n. 2: In Nativitate Domini* (`postconciliar:2002:solemn-blessings:2`, optional) |
