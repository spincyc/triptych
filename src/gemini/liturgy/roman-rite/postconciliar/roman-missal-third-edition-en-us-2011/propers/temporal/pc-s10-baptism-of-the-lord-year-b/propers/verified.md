# Verified Target Composition — The Baptism of the Lord (Year B) (`PC-S10-B`)

- **Document:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s10-baptism-of-the-lord-year-b`
- **Occurrence:** Sunday, **10 January 2027** (Liturgical Year 2026–2027, Sunday Cycle **B**, Weekday Cycle **I**; Feast of the Lord, Table of Liturgical Days, Part II, place 5; NUALC nn. 33, 38, 59; closes Christmas Time; adopted in `propers/registry/occurrences-2027.md`).
- **Canonical shared Missal formulary owner:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md` — owns all Missal-level edition bounds, prayer collation, Alternative Collect (`occurrence = 2`) Latin provenance, uncollated-lead warnings for the Entrance and Communion Antiphons, and rubrical disposition. Those Missal-owner tables are not duplicated here.
- **Appointed text completeness:** `rights-limited`.

---

## 1. Leaf-Owned Lectionary Verification (`OLM 1981` n. 21 / U.S. Lectionary No. 21)

Verified against `src/sources/calendars/postconciliar/propers.yaml` (`baptism-of-the-lord`, `pc-s10` — read at 200 dpi in *Ordo lectionum Missae*, 1981, artifact `internet-archive-scan-pdf-ed4bc14e`, artifact pp. 69–70, printed pp. 15–16, n. 21), USCCB *Liturgical Calendar 2027* (`christmas-handbook-pc-christmas-time-2026-2027`), and structurally confirmed against the restricted USCCB Daily Readings witness for 2027-01-10 (`artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2027-01-10.lectionary-21-bf48bc75`, SHA-256 `bf48bc75c50db371ddaecf20cb6a63b1ecb927e47e7039a2327cc634abfc1962`; no NABRE or USCCB wording quoted or reproduced).

### Dual Pre-Gospel Provision in Year B
OLM 1981 n. 21 appoints a **principal/common pre-Gospel path** admitted across Years A, B, and C, together with a **Year B optional (*ad libitum*) pre-Gospel path** admitted solely in Year B; the **Year B Gospel (`Mark 1:7–11`) is always used**.

| Element Key | Role & Path | OLM 1981 / U.S. No. 21 Citation | Study Text & Versification Verification |
| :--- | :--- | :--- | :--- |
| `first-reading-common` | First Reading (Principal / Common) | `Isaiah 42:1–4, 6–7` (omits v. 5) | 1:1 verse alignment across MT, Clementine Vulgate, Douay–Rheims (Challoner), Brenton Septuagint, and 1895 Revised Version (RV). Notable textual differences: LXX inserts *"Jacob"* and *"Israel"* at v. 1 and reads *"and in his name shall the Gentiles trust"* at v. 4 (quoted in `Matt. 12:21`) against MT/Vulgate *"the islands shall wait for his law."* |
| `first-reading-year-b` | First Reading (Year B Optional) | `Isaiah 55:1–11` | 1:1 verse alignment across MT, Vulgate, Douay–Rheims, Brenton LXX, and RV. Notable lexical divergence: MT/Vulgate v. 1 reads *"wine and milk"* (`vinum et lac`), whereas LXX reads *"wine and fat"* (`στέαρ`). |
| `responsorial-psalm-common` | Responsorial Psalm (Principal / Common) | `Psalm 29:1a, 2, 3ac–4, 3b, 9b–10` (Hebrew; Vulgate `Ps 28`; refrain theme `Ps 29:11b` / Vg. `28:11b`) | Verified via `psalm-numbering-ee3c7757`: Hebrew `Ps 29` = Vulgate/LXX `Ps 28`. Three structural shifts affect study alignment: (1) Vulgate v. 1 opens with the superscription *in consummatione tabernaculi* (`ἐξοδίου σκηνῆς`) and pairs the LXX doublet *filii Dei* / *filios arietum* (*"children of God ... offspring of rams"*) against Hebrew *bene elim* (*"sons of the mighty"*); (2) Hebrew v. 1b (*"glory and strength"*) sits in Vulgate/DR v. 2a (*"glory and honour"*); (3) Douay–Rheims merges Vulgate vv. 10 and 11 into DR v. 10 (*"The Lord maketh the flood to dwell: and the Lord shall sit king for ever. The Lord will give strength to his people: the Lord will bless his people with peace"*). |
| `responsorial-psalm-year-b` | Responsorial Psalm (Year B Optional Canticle) | `Isaiah 12:2–3, 4bcd, 5–6` | 1:1 verse alignment across MT, Vulgate, Douay–Rheims, Brenton LXX, and RV. OLM omits v. 1 and v. 4a (*"And you shall say in that day:"*). Challoner printing at v. 3 verbatim: *"Thou shall draw waters with joy out of the saviour's fountains:"* (historical printing *"Thou shall"*). |
| `second-reading-common` | Second Reading (Principal / Common) | `Acts 10:34–38` | 1:1 verse alignment across Robinson–Pierpont Byzantine Greek (`ACT.csv`), Vulgate, Douay–Rheims, and RV. Verse 36 (*"word ... preaching peace by Jesus Christ [he is Lord of all]"*) displays a compressed Greek syntax (*τὸν λόγον ὃν ἀπέστειλεν...*) discussed by Chrysostom. |
| `second-reading-year-b` | Second Reading (Year B Optional) | `1 John 5:1–9` | 1:1 verse alignment across Vulgate, Douay–Rheims, and RV. Major textual crux at vv. 7–8: Clementine Vulgate and Douay–Rheims include the *Comma Johanneum* (three heavenly witnesses in v. 7), whereas critical Greek, 1895 RV, the modern Lectionary, and patristic witnesses (Bede PL 93, Ambrose *De Mysteriis* §20, Eucherius *Instructiones* 1.2) read the three earthly witnesses (*Spirit, water, and blood*) without the heavenly-triad clause. |
| `acclamation-common` | Gospel Acclamation (Principal / Common) | `Cf. Mark 9:6` (Vulgate / OLM 1981) = `Cf. Mark 9:7` (Greek / RV / U.S.) | 1-verse offset across Vulgate/DR vs. Greek/RV because Clementine Vulgate and Douay–Rheims print Greek `Mark 9:1` as `Mark 8:39`. Both refer to the Transfiguration voice (*"This is my most beloved Son. Hear ye him"*). |
| `acclamation-year-b` | Gospel Acclamation (Year B Optional) | `Cf. John 1:29` | 1:1 verse alignment across Robinson–Pierpont Byzantine Greek (`JOH.csv`), Vulgate, Douay–Rheims, and RV (*"Behold the Lamb of God, behold him who taketh away the sin of the world"*). |
| `gospel` | Gospel (Year B, always used) | `Mark 1:7–11` | 1:1 verse alignment across Robinson–Pierpont Byzantine Greek (`MAR.csv`), Vulgate, Douay–Rheims, and RV. Three textual highlights: (1) v. 10 Greek `σχιζομένους τοὺς οὐρανούς` (*"heavens rent asunder"*, same verb as the Temple veil at `Mk 15:38`, vs. `ἀνεῴχθησαν` *"opened"* in `Mt 3:16` / `Lk 3:21`); (2) Vulgate/DR v. 10 adds *et manentem in ipso* (*"and remaining on him"*), echoing `Jn 1:32`, absent from Byzantine/critical Greek `MAR.csv`; (3) v. 11 Byzantine Greek `ἐν ᾧ εὐδόκησα` (*"in whom"*) vs. Vulgate/DR/critical `ἐν σοὶ εὐδόκησα` (*"in thee I am well pleased"*), and Mark's second-person voice (*"Thou art"*) vs. Matthew's third-person voice (*"This is"*). |

---

## 2. Missal-Owned Propers (Delegated to Shared Owner)

All Missal-owned prayer bodies, incipits, conclusion rules, Proper Preface structure (`b-3`), and rubrics are owned by `../../shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md`:
- `entrance-antiphon` (*Baptizato Domino*, `Matt. 3:16–17`) and `communion-antiphon` (*Ecce de quo dicebat Ioannes*, `John 1:32, 34`) stand as **uncollated calendar leads** not yet read directly from the 2002/2008 Latin Missal; public-domain Douay–Rheims study translations of the underlying verses are supplied with mandatory non-proclaimed notice.
- `collect-alternative` (`occurrence = 2`, *Deus, cujus Unigenitus in substantia nostrae carnis apparuit*) has a collated, permitted public-domain Latin body from Mame 1922 p. 51 (`Deus, cujus Unigenitus in substantia nostrae carnis apparuit: praesta, quaesumus; ut per eum, quem similem nobis foris agnovimus, intus reformari mereamur: Qui tecum.`, normalized in the modern calendar orthography to `cuius` and modern punctuation), owned by the shared formulary owner; the Hadrianum Gregorian Sacramentary (Wilson 1915, pp. 17–18) transmits the same petition body (`presta`/`agnouimus`) with conclusion cue `per eundem.` (apparatus witness O: `qui tecum uiuit`). Its sense is explained in plain original English prose without echoing ICEL.
- `collect-primary` (*Omnipotens sempiterne Deus, qui Christum*), `prayer-over-the-offerings` (*Suscipe munera, Domine*), `preface-baptism-of-the-lord`, and `prayer-after-communion` (*Sacro munere satiati*) remain withheld offline and are never reconstructed.

---

## 3. Synchronized Semantic Branch IDs (Sunday, 10 January 2027)

Identical stable branch IDs govern `instance/manifest.md`, this file, and `sections/80-liturgical-resolution.tex`:
- `br-entrance-communion-chants` (GIRM 48, 61, 74, 87)
- `br-opening-sprinkling` (GIRM 51; before required *Gloria*, IGMR/GIRM 53)
- `br-collect-vel` (*Vel* choice between `collect-primary` and `collect-alternative`; IGMR 54)
- `br-pre-gospel-path` (OLM 1981 n. 21 Principal/Common path vs. Year B Optional path before invariant `Mark 1:7–11`; GIRM 62, 64)
- `br-preface-ep-coupling` (Proper Preface `b-3` coupled with EP I [no proper *Communicantes*], II, or III; EP IV excluded under GIRM 365(d))
- `br-monday-transfer-inactive` (Sunday occurrence requires both pre-Gospel readings and Creed under IGMR/GIRM 68, ordinary final blessing under GIRM 90; Monday transfer OLM n. 21 single-reading rubric inactive on 10 Jan. 2027)
