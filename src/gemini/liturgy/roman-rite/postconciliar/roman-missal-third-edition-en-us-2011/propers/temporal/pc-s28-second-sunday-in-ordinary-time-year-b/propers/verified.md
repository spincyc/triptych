# Verified Target Composition — Second Sunday in Ordinary Time (Year B) (`PC-S28-B`)

- **Document:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s28-second-sunday-in-ordinary-time-year-b`
- **Occurrence:** Sunday, **17 January 2027** (Liturgical Year 2026–2027, Sunday Cycle **B**, Weekday Cycle **I**; Sunday in Ordinary Time, Table of Liturgical Days, Part II, place 6; NUALC nn. 4, 43–44, 59; omits Obligatory Memorial of St. Anthony, Abbot [17 January, place 10] without commemoration; adopted in `propers/registry/occurrences-2027.md`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/ordinary-time/weeks/02/propers/verified.md` — owns all Missal-level edition bounds, collated public-domain Latin witnesses for the Entrance Antiphon, Collect, Prayer over the Offerings, and Prayer after Communion, uncollated-lead notices for both Communion Antiphons, Preface range, and rubrical disposition. Those Missal-owner tables are not duplicated here.
- **Appointed text completeness:** `rights-limited`.

---

## 1. Leaf-Owned Lectionary Verification (`OLM 1981` n. 65 / U.S. Lectionary No. 65)

Verified against `src/sources/calendars/postconciliar/propers.yaml` (`ot-2`, `pc-s28` — verified in *Ordo lectionum Missae*, 1981, artifact `internet-archive-scan-pdf-ed4bc14e`, artifact p. 99, printed p. 45, n. 65), USCCB *Liturgical Calendar 2027* (`ordinary-time-week-numbering`, `principal-celebrations-and-cycles`), and structurally confirmed against the restricted USCCB Daily Readings witness for 2027-01-17 (`artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-15-page-for-2027-01-17.lectionary-65-8188a1eb`, SHA-256 `8188a1ebb9bcf8e4a3060953bd37cc08ca621b5688c94a807c10b91552befebd`, `https://bible.usccb.org/bible/readings/011727.cfm`; structure and citation verification only, zero NABRE or USCCB wording quoted).

### Ordinary Time Correlation Structure
On Sundays in Ordinary Time, the Lectionary follows a dual-track design (*Ordo lectionum Missae* praenotanda): the **First Reading (`1 Samuel 3:3b–10, 19`)** is **officially correlated** with the **Gospel (`John 1:35–42`)** around prophetic call and recognition, anchored by the **Responsorial Psalm (`Psalm 40 [Vg. 39]`)** and **Gospel Acclamation (`John 1:41, 17b`)**; the **Second Reading (`1 Corinthians 6:13c–15a, 17–20`)** follows a **semi-continuous** Pauline course across the early Sundays of Ordinary Time in Year B; and the shared **Missal prayers** (`weeks/02`) follow an independent annual course across Years A, B, and C, with Ordinary Time rubric 6 inviting selection of the Communion Antiphon that best accords with the Gospel (`1 John 4:16` Option 2 harmonizing directly with St. John's Gospel).

| Element Key | Role & Relation | OLM 1981 / U.S. No. 65 Citation | Study Text & Versification Verification |
| :--- | :--- | :--- | :--- |
| `first-reading` | First Reading (**officially correlated** with Gospel) | `1 Samuel 3:3b–10, 19` (Vulgate/Douay `1 Kings 3:3b–10, 19`; omits vv. 11–18) | 1:1 chapter-and-verse alignment across MT, Clementine Vulgate (`1 Kings 3`), Challoner Douay–Rheims (`1 Kings 3`), Brenton Septuagint (`1 Kings [1 Kingdoms] 3`), and 1895 Revised Version (RV). Notable textual differences: (1) v. 3 LXX reads *"before the lamp of God was trimmed"* (`ἐπισκευασθῆναι`) vs. MT/Vulgate/DR *"before the lamp of God went out"*; (2) LXX anticipates the double call *"Samuel, Samuel"* already in vv. 4 and 6, whereas MT/Vulgate/DR reserve the double vocative for the fourth call at v. 10; (3) OLM omits the stern judgment oracle against Eli's house (vv. 11–18), closing on v. 19's confirmation of Samuel's unfailing prophetic word. |
| `responsorial-psalm` | Responsorial Psalm (**responsorial** to First Reading) | `Psalm 40 [Vg. 39]:2, 4ab, 7–8a, 8b–9, 10` (refrain theme from vv. 8a, 9a; GIRM 61) | Verified via `psalm-numbering-ee3c7757`: Hebrew `Ps. 40` = Vulgate/LXX/Douay–Rheims `Ps. 39`, and **both Hebrew/OLM and Vulgate/DR assign verse 1 to the superscription** (*"Unto the end, a psalm for David himself"*), so Masoretic/OLM verses `2, 4ab, 7–8a, 8b–9, 10` correspond 1:1 with Vulgate/DR `Ps. 39:2, 4ab, 7–8a, 8b–9, 10`, whereas English-convention Bibles (such as the 1895 RV, which leaves the inscription unnumbered) shift every body verse down by one (`Ps. 40:1, 3ab, 6–7a, 7b–8, 9`). Major textual crux at v. 7 (RV v. 6): Hebrew/Clementine Vulgate/DR read *"but thou hast pierced ears for me"* (`aures autem perfecisti mihi`), whereas the Septuagint (`σῶμα δὲ κατηρτίσω μοι`), `Hebrews 10:5`, and Latin patristic citations (St. Ambrose, St. Augustine) read *"a body hast thou prepared/perfected for me"* (`corpus autem aptasti/perfecisti mihi`). |
| `second-reading` | Second Reading (**semi-continuous** Pauline course) | `1 Corinthians 6:13c–15a, 17–20` (omits vv. 15b–16) | 1:1 verse alignment across Clementine Vulgate, Douay–Rheims, 1895 RV, and the Greek commentary lemmata of St. John Chrysostom (PG 61) and Theodoret of Cyrus (PG 82) (Robinson–Pierpont `1Cor` has no local CSV payload in `src/sources/`). Notable textual difference at v. 20: Clementine Vulgate/DR (*"Glorify and bear God in your body"*, `glorificate et portate Deum in corpore vestro`) and Byzantine Greek (*"and in your spirit, which are God's"*, reflected in Chrysostom PG 61) have longer endings against the shorter critical Greek/RV text (*"glorify God therefore in your body"*). |
| `gospel-acclamation` | Gospel Acclamation (**acclamatory** verse) | `John 1:41, 17b` (GIRM 62) | 1:1 verse alignment across Robinson–Pierpont Byzantine Greek (`JOH.csv`), Vulgate, Douay–Rheims, and RV. Joins Andrew's confession (`Jn 1:41`, *"We have found the Messias, which is, being interpreted, the Christ"*) with the Prologue's culmination (`Jn 1:17b`, *"grace and truth came by Jesus Christ"*). |
| `gospel` | Gospel (governing Year B pericope) | `John 1:35–42` | 1:1 verse alignment across Robinson–Pierpont Byzantine Greek (`JOH.csv`), Vulgate, Douay–Rheims, and RV. Notable textual points: (1) v. 39 Byzantine Greek `ἴδετε` / Vulgate `videte` (*"Come and see"*) vs. critical Greek `ὄψεσθε` / RV *"and ye shall see"*; (2) v. 42 Byzantine Greek `Ἰωνᾶ` / Vulgate `Jona` (*"son of Jona"*) vs. critical Greek `Ἰωάννου` / RV *"son of John"* (also read *filius Joannis* by St. Augustine, Tractate 7). |

---

## 2. Missal-Owned Propers (Delegated to Shared Owner `weeks/02`)

All Missal-level edition bounds, historical witness collations, artifact locators, verbatim Latin prayer bodies, conclusion rules, Preface options, and rubrical dispositions are owned exclusively by `../shared/ordinary-time/weeks/02/propers/verified.md` and are not restated here. This leaf adopts the shared formulary's seven Missal elements in order:
- `entrance-antiphon` — incipit *Omnis terra adoret te* (`Ps. 66 [Vg. 65]:4`; liturgical antiphon preserves the LXX/Old Latin closing vocative *Altissime* absent from Clementine Vulgate/DR `Ps. 65:4`; collated witness and edition bounds owned by `weeks/02`).
- `collect` — incipit *Omnipotens sempiterne Deus, qui caelestia* (long Trinitarian conclusion under IGMR 54; collated witness and edition bounds owned by `weeks/02`).
- `prayer-over-the-offerings` — incipit *Concede nobis, quaesumus* (short conclusion under IGMR 77; collated witness and edition bounds owned by `weeks/02`).
- `preface-ordinary-time-sundays` — Prefaces of the Sundays in Ordinary Time I–VIII (or EP IV's own invariant Preface under GIRM 365(d); owned by `weeks/02`).
- `communion-antiphon-psalm-23` — Option 1 incipit *Parasti in conspectu meo mensam* (`Ps. 23 [Vg. 22]:5`; uncollated-wording status owned by `weeks/02`; Douay–Rheims study English supplied).
- `communion-antiphon-1-john-4` — Option 2 (*Vel*) incipit *Nos cognovimus et credidimus* (`1 John 4:16`; preferred under Ordinary Time rubric 6 when according with the Gospel; uncollated-wording status owned by `weeks/02`; Douay–Rheims study English supplied).
- `prayer-after-communion` — incipit *Spiritum nobis* (short conclusion under IGMR 89; collated witness and edition bounds owned by `weeks/02`).

---

## 3. Synchronized Semantic Branch IDs (Sunday, 17 January 2027)

Identical stable branch IDs govern `instance/manifest.md`, this file, and `sections/80-liturgical-resolution.tex`:
- `br-entrance-communion-chants` (GIRM 48, 61, 74, 87)
- `br-opening-sprinkling` (GIRM 51; before required *Gloria*, IGMR/GIRM 53)
- `br-preface-ep-coupling` (Prefaces of Sundays in Ordinary Time I–VIII with EP I–III, or EP IV with its own Preface under GIRM 365(d); IGMR 77, 89)
- `br-communion-antiphon-vel` (Ordinary Time rubric 6 *Vel* choice between `communion-antiphon-psalm-23` and `communion-antiphon-1-john-4`)
- `br-concluding-blessing` (ordinary blessing or optional Solemn Blessing / Prayer over the People for Ordinary Time, GIRM 90)
- `br-memorial-anthony-omitted` (Second Sunday in Ordinary Time [place 6] omits Obligatory Memorial of St. Anthony, Abbot [17 Jan., place 10] without commemoration; Profession of Faith required [IGMR/GIRM 68]; no Sequence [GIRM 64])
