# Target Composition Verification — Second Sunday of Advent, Year B (`PC-S02-B`)

- **Registry identity:** `PC-S02-B` (parent `PC-S02`, slug `pc-s02-second-sunday-of-advent-year-b`)
- **Canonical shared Missal formulary owner:** [`../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md`](../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md) — **sole owner of Missal formulary collation, witness checksums, 2008 *Notitiae* bounds, rights audit, and historical sacramentary antecedents**. This leaf references that owner and does not restate its collation evidence.
- **Dated occurrence record:** [`instance/manifest.md`](../instance/manifest.md) and [`propers/registry/occurrences-2026.md`](../../registry/occurrences-2026.md) (`2026-12-06`, Sunday Cycle B, Weekday Cycle I non-governing, Saint Nicholas omitted without commemoration under NUALC 59–60)
- **Lectionary locator:** *Ordo Lectionum Missae*, *editio typica altera* (1981), **No. 5** (Year B); *Lectionary for Mass for Use in the Dioceses of the United States of America*, Second Typical Edition (1998/2002), Volume I, **No. 5**
- **Appointed text completeness:** `rights-limited`
- **Collation date:** 2026-11-30 (verified in `research` against all offline tracked witnesses; open offline boundaries preserved explicitly in §4)

---

## 1. Complete Ordered Textual-Unit Inventory (`PC-S02-B`)

Every text-bearing variable element of the Second Sunday of Advent, Year B, in actual ritual sequence, distinguishing Missal-owned elements (by reference to the shared owner), Year B Lectionary elements (collated here), and Order-of-Mass variable rules:

| # | Liturgical Phase | Textual Unit | Owner | Citation / Identifier | Status & Closed Alternatives |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | Introductory Rites | Entrance Antiphon | Shared Missal owner | *Populus Sion* (`Is 30:19, 30` lead) | Required unless replaced by a permitted U.S. sung option (GIRM 48; branch `pc-s02-b-entrance-chant`); Missal collation open offline (see shared owner). |
| 2 | Introductory Rites | Penitential Act / Sprinkling Rite | Order of Mass (shared owner) | *Ordo Missae* nn. 3–6; GIRM 51 | Required Penitential Act (Forms A/B/C) or permitted Sunday Sprinkling Rite (`pc-s02-b-penitential-or-sprinkling`). |
| 3 | Introductory Rites | *Gloria in excelsis* | Order of Mass (shared owner) | GIRM 53 | **Omitted** on Sundays of Advent (`pc-s02-b-gloria`). |
| 4 | Introductory Rites | Collect | Shared Missal owner | *Omnipotens et misericors Deus* | Required; Latin incipit, rights status, secondary 2002 p. 87 comparison, and verified Old Gelasian antecedent (`Festinantes`, Wilson 1894 p. 219) owned by shared owner. |
| 5 | Liturgy of the Word | First Reading | Year B Lectionary (this leaf) | **Isaiah 40:1–5, 9–11** | Required; single form (OLM 1981 n. 5; intentionally omits vv. 6–8 per OLM *Praenotanda* n. 77). |
| 6 | Liturgy of the Word | Responsorial Psalm | Year B Lectionary (this leaf) | **Psalm 85 (Vg. 84):9ab–10, 11–12, 13–14** | Required; primary Year B appointment (OLM 1981 n. 5; refrain verse `Ps 85:8` [Vg 84:8 / Eng unnumbered 85:7] to be confirmed against U.S. Lectionary No. 5); closed seasonal common alternative in U.S. Lectionary No. 174 (Ps 25 or Ps 85) and sung *Graduale* options under GIRM 61 (`pc-s02-b-responsorial-psalm-common`). |
| 7 | Liturgy of the Word | Second Reading | Year B Lectionary (this leaf) | **2 Peter 3:8–14** | Required; single form (OLM 1981 n. 5). |
| 8 | Liturgy of the Word | Sequence | Order of Mass (shared owner) | GIRM 64 | **Not applicable** in Advent (`pc-s02-b-sequence`). |
| 9 | Liturgy of the Word | Gospel Acclamation | Year B Lectionary (this leaf) | **Alleluia** — *Parate viam Domini...* (**Luke 3:4, 6**) | Required (shared across A/B/C in OLM 1981 nn. 4–6; outside Lent the Alleluia is used, GIRM 62; the Alleluia omission-if-not-sung clause is unextracted offline in `src/sources/`; exact `Cf.` prefix and U.S. Lectionary wording open offline). |
| 10 | Liturgy of the Word | Gospel | Year B Lectionary (this leaf) | **Mark 1:1–8** | Required; single form (OLM 1981 n. 5). |
| 11 | Liturgy of the Word | Homily & Profession of Faith (Creed) | Order of Mass (shared owner) | GIRM 68; *Ordo Missae* (`ordo-missae-ritus-initiales-et-liturgia-verbi`, pp. 303–308; GIRM 66 unextracted offline) | Homily (obligatory on Sundays per *Ordo Missae* `ritus-initiales-et-liturgia-verbi`; GIRM 66 not extracted in `src/sources/`) and Creed required on Sunday (Nicene-Constantinopolitan Creed, or permitted Apostles' Creed, `pc-s02-b-creed-form`), followed by Universal Prayer. |
| 12 | Liturgy of the Eucharist | Offertory Chant | Order of Mass (shared owner) | GIRM 74 | Permitted sung options (no Missal proper printed; `pc-s02-b-offertory-chant`). |
| 13 | Liturgy of the Eucharist | Prayer over the Offerings | Shared Missal owner | *Placare, Domine* | Required; Latin incipit, rights status, verified secondary 2002 pp. 87–88 comparison, and verified Old Gelasian antecedent (Wilson 1894 p. 214) owned by shared owner. |
| 14 | Liturgy of the Eucharist | Preface & Eucharistic Prayer | Shared Missal owner / Order of Mass | **Advent Preface I** (`postconciliar:preface:advent-1`; title, date-boundary rubric, and body unextracted offline) + compatible Eucharistic Prayer (I, II, or III; EP IV excluded) | Coupled branch (`pc-s02-b-preface-and-ep`); verified bounds (`ordo-missae-praefationes`, `missal-expected-targets-v1.toml`, GIRM 364–365) and offline Preface boundaries owned by shared owner. |
| 15 | Communion Rite | Communion Antiphon | Shared Missal owner | *Ierusalem, surge* (`Bar 5:5; 4:36` lead) | Required unless replaced by a permitted U.S. sung option (GIRM 87; branch `pc-s02-b-communion-chant`); Missal collation open offline (see shared owner). |
| 16 | Communion Rite | Prayer after Communion | Shared Missal owner | *Repleti cibo* | Required; Latin incipit, rights status, and Hadrianum revision boundary owned by shared owner. |
| 17 | Concluding Rites | Final Blessing & Dismissal (Optional Solemn Blessing / Prayer over the People) | Shared Missal owner / Order of Mass | GIRM 90; 2008 *Variationes* p. 616 & n. 144 | Ordinary blessing required; Advent Solemn Blessing or Prayer over the People permitted *ad libitum* (`pc-s02-b-solemn-blessing`). |

---

## 2. Lectionary Collation, Boundaries, and Versification Audit (Year B, No. 5)

### Controlling Lectionary Witnesses

1. **Latin typical edition (*Ordo Lectionum Missae*, 1981):** `artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e` (SHA-256 `ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d`, restricted scan, not retained in Git). As documented in `src/sources/inventories/postconciliar-seasonal-collation-v1.toml` and `src/sources/calendars/postconciliar/propers.yaml` (entry `advent-2`), all five Lectionary slots for `advent-2` (Years A, B, and C, nn. 4–6) were read at 200 dpi at **artifact p. 60, printed p. 6** on 2026-08-01.
2. **OLM *Praenotanda* (General Introduction to the Lectionary):** Verified passages `praenotanda-65`, `praenotanda-66`, `praenotanda-69`, `praenotanda-70-71`, `praenotanda-76`, `praenotanda-77` (omission of verses while keeping essential sense intact), and English `praenotanda-65-69`, `praenotanda-74-77` (no. 74 expressly notes the seasonal reservation of Isaiah to Advent).
3. **U.S. Lectionary for Mass (Second Typical Edition, 1998/2002), No. 5 & Common Psalms No. 174:**
   - **Open offline boundary:** The dated U.S. Lectionary No. 5 page (`https://bible.usccb.org/bible/readings/120626.cfm`) has not been acquired or inspected offline; therefore U.S. pericope titles, exact U.S. NAB-based Lectionary verse numbering for Psalm 85, exact English refrain wording, and confirmation that U.S. Lectionary No. 5 adds no U.S.-specific shorter form or adaptation remain open offline checks.
   - **Seasonal Common Responsorial Psalms (U.S. Lectionary No. 174):** Restricted catalog leads `artifact.catholic-church.ordo-lectionum-missae.2026-11-23-modern-psalter-us-common-psalms.psalm-25-html-7c1bbedd` (SHA-256 `7c1bbeddf3877d2e4f1744a1602ac91cb24d3d2dec4cc6b9379d360cc5d3730a`, `n=174&s=0`) and `psalm-85-html-1447f8f2` (SHA-256 `1447f8f2b10e3755ea5ea9d06763befe18c4f2503291d1b99050ed61b27da697`, `n=174&s=1`) identify the two U.S. seasonal common Advent psalm settings (Psalm 25 and Psalm 85), without exposing restricted payloads offline.

### Passage-by-Passage Boundary and Versification Audit

| Lectionary Unit | OLM 1981 (n. 5) / `propers.yaml` | Douay–Rheims (Challoner) Study Locus | Versification & Boundary Notes |
| :--- | :--- | :--- | :--- |
| **First Reading** | `Isaiah 40:1–5, 9–11` | `Isaias 40:1–5, 9–11` | Verses align 1:1 across Hebrew/MT, Brenton LXX, Clementine Vulgate, and Douay–Rheims. **Deliberate omission of vv. 6–8** (*All flesh is grass... the word of our Lord endureth for ever*) under OLM *Praenotanda* n. 77 — examined directly against Jerome (*In Isaiam* XI) and Thomas Aquinas (*In Isaiam* XL) in `research/scope.md`. Note the LXX/MT divergence at v. 5: MT/Vulgate/DR end *that the mouth of the Lord hath spoken*, whereas LXX (`Is 40:5`, verified in Brenton) reads *and all flesh shall see the salvation of God*, matching the Gospel Acclamation (`Lk 3:6`). No shorter form in OLM n. 5 (`postconciliar-seasonal-collation-v1.toml`). |
| **Responsorial Psalm** | `Psalm 85:9ab–10, 11–12, 13–14` (converted from OLM Vulgate `Ps 84, 9ab-10. 11-12. 13-14`) | `Psalms 84:9–14` (whole verses; with title at v. 1 and refrain verse at v. 8) | Verified via tracked concordance `artifact.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581.psalm-numbering-ee3c7757` (lines 142–143) and `_chronology.to_canonical`: Vulgate `Ps 84:1` = MT/Hebrew `Ps 85:1` = unnumbered English superscription; Vulgate `Ps 84:2–14` = MT/Hebrew `Ps 85:2–14` = unnumbered-title English (KJV/RV) `Ps 85:1–13` (`english_offset = 1`, uniform). Thus OLM `Ps 84:9ab–10, 11–12, 13–14` maps to MT/NV `Ps 85:9ab–10, 11–12, 13–14` and unnumbered-title English `Ps 85:8–13`. **Colon boundary (`9ab`):** OLM stops at `9ab`, omitting the third clause `9c` (LXX/Vulgate/DR *and unto them that are converted to the heart*; MT/KJV/RV `85:8c` *but let them not turn again to folly*); exact Neo-Vulgate/OLM `9ab` break and U.S. Lectionary refrain (`Ps 85:8` MT/Vg = `85:7` unnumbered English) remain an explicit open offline boundary, so `chronology-inputs.toml` encodes only the verified OLM verse span `Psalm 85:9ab-10, 11-12, 13-14`. |
| **Second Reading** | `2 Peter 3:8–14` | `2 Peter 3:8–14` | Verses align 1:1 across Greek, Clementine Vulgate, Douay–Rheims, KJV, and RV 1895. No shorter form in OLM n. 5. Note lexical variation at v. 12 (*exspectantes et properantes*, DR *looking for and hasting unto* vs. RV 1895 *looking for and earnestly desiring*). |
| **Gospel Acclamation** | `Luke 3:4, 6` (*Parate viam Domini*) | `Luke 3:4, 6` (excerpted from `Luke 3:4–6`) | Verses align 1:1. Shared across A/B/C in OLM nn. 4–6; `Lk 3:4` cites `Is 40:3` and `Lk 3:6` cites LXX `Is 40:5` (*et videbit omnis caro salutare Dei*), bridging First Reading, Responsorial Psalm (`salutare tuum`), and Gospel (`Mk 1:3`). Whether OLM n. 5 prints `Cf.` before `Lc 3, 4. 6` and the exact U.S. English wording remain an open offline check. |
| **Gospel** | `Mark 1:1–8` | `Mark 1:1–8` | Verses align 1:1 across Greek, Clementine Vulgate, Douay–Rheims, KJV, and RV 1895. No shorter form in OLM n. 5. Textual crux at `Mk 1:2–3`: Vulgate, DR, and RV 1895 attribute the composite citation (`Mal 3:1` / `Ex 23:20` + `Is 40:3`) to *Isaias the prophet* (*in Isaia propheta*), whereas KJV (Textus Receptus) harmonizes to *in the prophets*. |

---

## 3. Lawful Study-Text Routes and Rights Dispositions

Under `guidance/liturgy/postconciliar-propers.md` and `guidance/liturgical-text-publication-policy.md`:

- **Withheld proclaimed texts:** CCD/USCCB *Lectionary for Mass* (NAB/NABRE), ICEL 2010/2011 *Roman Missal* English (including antiphons, orations, Preface I of Advent, and Advent Solemn Blessing), and modern postconciliar Latin bodies (except identifying incipits) are **not** reproduced, reconstructed, or closely paraphrased.
- **Public-domain study English:** Tracked Challoner Douay–Rheims (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`) supplies lawful study English for all scriptural readings, Responsorial Psalm, Gospel Acclamation verses, and the scriptural verses cited for the Entrance and Communion Antiphons (`Is 30:19, 30`; `Bar 5:5; 4:36`). Every reader-facing publication will carry the required standing notice stating that Douay–Rheims is a public-domain study translation and **not** the proclaimed Lectionary English.
- **Public-domain Latin biblical reference:** Tracked Clementine Vulgate (`edition.catholic-church.vulgata-clementina.ebible-latvuc`) supplies Latin scriptural reference and versification control (kept strictly distinct from the *Nova Vulgata* and from ancient Mass chant texts).
- **Orations:** Presented by *editio typica* Latin incipit and accurate description of the petition (no project translation or close ICEL paraphrase), supplemented for the Collect and Prayer over the Offerings by the verified public-domain Old Gelasian antecedents owned by the shared Missal owner.

## 4. Open Offline Verification Boundaries (Preserved Across `research`)

1. Direct inspection of the `2026-12-06` day entry in USCCB `2027cal.pdf` and live USCCB Daily Readings `https://bible.usccb.org/bible/readings/120626.cfm` (Lectionary No. 5) for U.S.-specific pericope titles, Psalm 85 verse/refrain numbering, `Cf.` notation on the Alleluia verse, and confirmation of no U.S. shorter-form adaptation.
2. Direct image check of OLM (1981) artifact p. 60 (n. 5) for the exact Responsorial Psalm refrain citation, `9ab` colon division, and `Cf.` marking on `Lc 3, 4. 6`.
3. Direct collation of the two Missal antiphons (*Populus Sion*, *Ierusalem, surge*), modern *Repleti cibo* text, Advent Preface I heading/title, date-boundary rubric, and body, Advent Solemn Blessing, and unextracted GIRM norms (GIRM 66, 305, 313, 346, and the Alleluia omission-if-not-sung clause) (all owned by the shared Missal formulary owner).
4. Exact U.S. Lectionary No. 174 common Advent psalm strophe spans (Ps 25 and Ps 85).
