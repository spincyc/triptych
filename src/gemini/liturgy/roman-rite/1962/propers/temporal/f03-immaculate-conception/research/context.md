# Context and Complete Text Inventory: Immaculate Conception of the Blessed Virgin Mary (1962 *Missale Romanum*)

## 1. Publication Authorization, Identity, and Mode

- **Workflow / Run:** `proper-study` v20, run `276dc455450761ad`, seed commit `04f1d1fce10eced33821b79ad7cb8c3ac08700a2`
- **Canonical leaf (`DOCUMENT_ROOT`):** `src/gemini/liturgy/roman-rite/1962/propers/temporal/f03-immaculate-conception`
- **Provider:** `gemini` (independent Gemini production; strict provider independence and strict 1962 liturgical isolation)
- **Permanent catalog identity:** 1962 `F`-series registry `F03` (`guidance/liturgy/roman-1962-propers.md`), calendar key `conceptione-immaculata-beatae-mariae-virginis` in `src/sources/calendars/roman-1962/propers.yaml` (lines 28709–28881), fixed calendar date `12-08`, singular registry `1962-12-08`
- **Production plan authorization:** Explicitly authorized on 2026-11-29 in `guidance/liturgy/propers-production-plan.md` line 293 (`- Authorized 2026-11-29: provider gemini, identity liturgy/roman-rite/1962/propers/temporal/f03-immaculate-conception.`) for Tuesday, 8 December 2026, under the three-document contract (`guidance/liturgy/propers-three-documents.md`).
- **Appointed-text publication mode:** **Full-text (`appointed_text_completeness = "complete"`)**; derived canonical print label `Full PDF`. Checked `guidance/liturgy/propers-production-plan.md`: no reference-only scope is declared for `gemini` or for `f03-immaculate-conception`. All three deliverables (`main.tex` expansive study, `synthesis.tex` concise study, `homily.tex` homily) will be produced under `proper-components.toml` schema 2 (`format_contract = "propers-format-v1"`, `presentation_contract = "interpretive-pagination-v1"`, `authority_contract = "authority-standing-v1"`, `chronology_presentation = "orientation-v3"`) and document type `proper-study-v1`.
- **Requested arguments:**
  - `date`: `2026-12-08` (Tuesday, 8 December 2026)
  - `audience`: `adult parish assembly`
  - `research_handoff`: `none`
- **Source owner reservation:** `src/gemini/liturgy/roman-rite/1962/propers/temporal/f03-immaculate-conception/main.tex` created with the required single-line reservation comment (`% Proper-study source owner reserved; author-study supplies the document.`).

---

## 2. Governing Books, Territory, Formulary Heading, and Cycle

- **Liturgical family and rite:** Roman Rite, 1962 *Missale Romanum* (strictly isolated from the postconciliar Roman Missal, Lectionary, and calendar; no postconciliar cycle letter, readings, prayers, or rubrics are imported).
- **Controlling liturgical edition:** *Missale Romanum ex decreto SS. Concilii Tridentini restitutum, Summorum Pontificum cura recognitum, editio typica* (Vatican City: Typis Polyglottis Vaticanis; declared typical by Sacred Congregation of Rites decree *Novo rubricarum corpore*, 23 June 1962).
  - Controlling facsimile witness: Church Music Association of America (CMAA) facsimile PDF, registered as `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf` (SHA-256 `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`, `storage = "remote"`, `rights_status = "unresolved"`).
  - Tracked 1962 page-image collation witness for the four composed propers: `passage.catholic-church.missale-romanum.vatican-typica-1962.immaculate-conception-selected-feast-four-propers-word-collation-2026-10-20` (200/400 dpi page-image collation on CMAA PDF pp. 518–519 / printed pp. 437–438, verified 2026-10-20).
- **Controlling rubrical code:** *Codex rubricarum* (*Rubricae Breviarii et Missalis Romani*), approved by Pope John XXIII's motu proprio *Rubricarum instructum* (25 July 1960) and promulgated by general decree of the Sacred Congregation of Rites (26 July 1960, effective 1 January 1961), *Acta Apostolicae Sedis* 52 (1960), pp. 597–729 (`passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-n-91-tabella`, `rubricae-generales-n-109`, `rubricae-generales-n-111-a`, `rubricae-generales-missalis-n-507`, plus `passage.catholic-church.missale-romanum.vatican-typica-1962.rubricae-generales-missalis` and `src/sources/calendars/roman-1962/rubrics.yaml`).
- **Printed formulary heading, place in the book, and rank:**
  - Heading: *Die 8 decembris — In Conceptione Immaculata Beatae Mariae Virginis*, `I classis`.
  - Place in book: *Proprium Sanctorum* (*Festa Decembris*), printed pp. 437–438 (opening numeral suppressed on p. 437), CMAA facsimile PDF pp. 518–519 (`src/sources/calendars/roman-1962/propers.yaml` lines 28861–28862; `passage.catholic-church.missale-romanum.vatican-typica-1962.immaculate-conception-selected-feast-four-propers-word-collation-2026-10-20`).
  - Rank and precedence: **1st-class feast** (*I classis*, `RG 91` row 4: *Festa Immaculatae Conceptionis et Assumptionis B. Mariae Virg.*), ranking above even 1st-class Sundays of Advent (`RG 91` row 6).
  - Station: None in the Roman *Proprium Sanctorum* (unlike Advent Sundays).
- **Territory and canonical scope:** Universal General Roman Calendar of the 1962 *Missale Romanum*. No diocesan, national, religious-order, or church-specific proper calendar or indult (such as a national Patronal solemnity or local titular) is assumed; any competent particular calendar or annual Ordo governs local celebration. Present canonical authorization to celebrate Mass according to the 1962 *Missale Romanum* is a separate disciplinary question outside this proper study's scope.
- **Lectionary cycle:** **Not applicable.** The 1962 Roman Missal has a single annual proper cycle: formulary, chants, and readings are appointed together and repeat every year (`guidance/liturgy/calendar-computation.md`).

---

## 3. Dated Occurrence Resolution: Tuesday, 8 December 2026

### 3.1 Calendar computation (finding aid)

Resolved under `guidance/liturgy/calendar-computation.md` and `tools/tpt calendar-days day --calendar roman-1962 --date 2026-12-08`:

- **Liturgical-year anchors (2026–2027):** Christmas Day (25 December 2026) falls on Friday. The First Sunday of Advent (`advent-1`) falls on Sunday, 29 November 2026; the Second Sunday of Advent (`advent-2`) falls on Sunday, 6 December 2026. **Tuesday, 8 December 2026** is **Feria III Hebdomadae II Adventus** (a 3rd-class Advent feria before 17 December, `RG 91` row 25).
- **Universal calendar candidates on Tuesday, 8 December 2026:**
  1. `conceptione-immaculata-beatae-mariae-virginis` — *In Conceptione Immaculata Beatae Mariae Virginis*, 1st-class Marian feast (`RG 91` row 4).
  2. *Feria III Hebdomadae II Adventus* — 3rd-class Advent feria (`RG 91` row 25), whose ferial Mass uses the orations of `advent-2` (*Dominica II Adventus*).
- **Occurrence, precedence, and commemoration result (`src/sources/calendars/roman-1962/rubrics.yaml` & checked *AAS* 52 texts):**
  - **Winner:** *In Conceptione Immaculata Beatae Mariae Virginis* (`RG 91` row 4, I classis).
  - **Required privileged commemoration:** **Feria III Hebdomadae II Adventus** (`RG 109 e`: *de feriis Adventus, Quadragesimae et Passionis*; `RG 111 a`: on a 1st-class liturgical day one privileged commemoration is admitted; corroborated by the explicit rubric *Et fit commemoratio feriae* printed after each oration in 1962, `propers.yaml` line 28877).
  - **Commemoration texts:** Because Tuesday of the Second Week of Advent has no proper ferial orations, the commemoration takes the three proper orations of the **Second Sunday of Advent** (`advent-2`, `propers.yaml` lines 830–936; 1962 CMAA collation `passage.catholic-church.missale-romanum.vatican-typica-1962.temporal-advent-2-orations`, verified 2026-09-03):
    1. **Collect** (printed p. 3, no. 12; PDF p. 84 L): *Excita, Domine, corda nostra ad praeparandas Unigeniti tui vias: ut, per ejus adventum, purificatis tibi mentibus servire mereamur: Qui tecum vivit et regnat in unitate.*
    2. **Secret** (printed p. 4, no. 18; PDF p. 85 R): *Placare, quaesumus, Domine, humilitatis nostrae precibus et hostiis: et, ubi nulla suppetunt suffragia meritorum, tuis nobis succurre praesidiis. Per Dominum.*
    3. **Postcommunion** (printed p. 4, no. 20; PDF p. 85 R): *Repleti cibo spiritualis alimoniae, supplices te, Domine, deprecamur: ut, hujus participatione mysterii, doceas nos terrena despicere et amare caelestia. Per Dominum.*
  - **Abolished pre-1955 octave:** Under the 1955 *Cum hac nostra aetate* and 1960 *Codex rubricarum* reforms, the former Octave of the Immaculate Conception printed in pre-1955 missals (e.g., Tournai Desclée 1889, Tours Mame 1922) was suppressed and does not govern 1962 (`propers.yaml` line 28880).
  - **Imposed and votive prayers and oration conclusions:** Under `RGMR 454` and `457 d`, an ordinary *oratio imperata* is barred on 1st-class days. Mass on Tuesday, 8 December 2026 therefore has **two Collects, two Secrets, and two Postcommunions** (the feast followed by the single privileged Advent II ferial commemoration). Under 1962 `RGMR 436–437`, `480–481`, and `505` (`src/sources/calendars/roman-1962/rubrics.yaml` lines 1134, 1265–1269), the principal oration of the Mass and a single commemoration are never combined under one conclusion: **each takes its own separate conclusion** (feast Collect ending *Per eundem Dominum... Amen*, Advent II Collect ending *Qui tecum vivit et regnat... Amen*, and likewise separate conclusions for the two Secrets and the two Postcommunions).

### 3.2 Dated 2026 Ordo witness check (honest disclosure)

Audited `src/sources/works/fssp-france/`, `src/sources/works/icrsp-france/`, `src/sources/works/fsspx/`, and `src/sources/works/society-of-saint-pius-x/`: tracked 2026 institutional Ordo records cover September through 29 November 2026 only. No dated December 2026 institutional or diocesan 1962 Ordo is currently tracked in `src/sources/`, and this execution environment has no outbound HTTP access. Occurrence and precedence for Tuesday, 8 December 2026 therefore rest strictly on the 1962 *Codex rubricarum* (*AAS* 52 checked texts `RG 91`, `RG 109`, `RG 111 a`), the 1962 Missal's own *Et fit commemoratio feriae* rubric, and `tools/tpt calendar-days` computation; any particular local Ordo or diocesan overlay remains outside universal scope.

---

## 4. Complete Inventory of Appointed Text-Bearing Elements

### 4.1 The ten active proper elements of `conceptione-immaculata-beatae-mariae-virginis` (Tuesday, 8 December 2026)

Element keys match `tools/tpt proper-chronology loci --provider gemini --document liturgy/roman-rite/1962/propers/temporal/f03-immaculate-conception` exactly (note `lesson` rather than `epistle` for *Lectio libri Sapientiae*):

| # | Element key | Proper | Liturgical place | Incipit & biblical locus (Vulgate; Heb. in parens) | 1962 Missal locus (printed / PDF / unit) | Status & branches |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `introit` | Introit | Entrance chant (after Prayers at the Foot of the Altar, before *Kyrie*) | *Gaudens gaudebo in Domino...* — Antiphon: Isa 61:10 (liturgical chant omits Vulgate *quasi sponsum decoratum corona, et* and sings directly *indumento justitiae circumdedit me, quasi sponsam ornatam monilibus suis*); Verse: Ps 29:2 (Heb. Ps 30:2, *Exaltabo te, Domine, quoniam suscepisti me: nec delectasti inimicos meos super me*); *Gloria Patri*; repeat of antiphon. | Printed p. 437, PDF p. 518 | Required. *Gloria Patri* retained. |
| 2 | `collect` | Collect (*Oratio*) | Concluding the Introductory Rites (immediately after *Gloria in excelsis*) | *Deus, qui per immaculatam Virginis Conceptionem dignum Filio tuo habitaculum praeparasti... Per eundem Dominum.* — Composed liturgical prayer. | Printed p. 437, PDF p. 518, no. 1873 (word-collated at 200/400 dpi) | Required. Followed on 8 Dec 2026 by privileged commemoration Collect of Advent II (*Excita, Domine, corda nostra*). |
| 3 | `lesson` | Lesson (*Lectio libri Sapientiae*) | First reading (before Gradual) | *Dominus possedit me in initio viarum suarum... Qui me invenerit, inveniet vitam, et hauriet salutem a Domino.* — Prov 8:22–35 (traditional liturgical rubric title *Lectio libri Sapientiae*). | Printed pp. 437–438, PDF pp. 518–519 | Required. Matches Clementine Vulgate Prov 8:22–35 verbatim. |
| 4 | `gradual` | Gradual | Intervening chant after Lesson | *Benedicta es tu, Virgo Maria, a Domino Deo excelso, prae omnibus mulieribus super terram.* V. *Tu gloria Jerusalem, tu laetitia Israel, tu honorificentia populi nostri.* — Jdt 13:23; 15:10 (liturgical chant omits Jdt 13:23 narrative frame and substitutes *Virgo Maria* for Vulgate *filia*). | Printed p. 438, PDF p. 519 | Required on 8 Dec (Paschal alternative no. 1878 is inactive on Dec 8). |
| 5 | `alleluia` | Alleluia | Chant before Gospel (following Gradual) | *Alleluia, alleluia.* V. *Tota pulchra es, Maria: et macula originalis non est in te. Alleluia.* — Cant 4:7 (liturgical chant adapts *amica mea* → *Maria* and adds *originalis* to *macula*). | Printed p. 438, PDF p. 519 | Required on 8 Dec. **Inactive votive branch:** Tract no. 1877 (Ps 86:1–2, 3, 5) applies *only* in votive Masses after Septuagesima (`propers.yaml` lines 28870–28872). |
| 6 | `gospel` | Gospel (*Sequentia sancti Evangelii secundum Lucam*) | Proclamation of the Gospel (after Alleluia, before *Credo*) | *In illo tempore: Missus est Angelus Gabriel a Deo... Ave gratia plena: Dominus tecum: benedicta tu in mulieribus.* — Luke 1:26–28 (replaces Vulgate *In mense autem sexto* with liturgical incipit *In illo tempore:*). | Printed p. 438, PDF p. 519 | Required. |
| 7 | `offertory` | Offertory | Chant at the preparation of the gifts | *Ave, Maria, gratia plena: Dominus tecum: benedicta tu in mulieribus, alleluia.* — Luke 1:28 (liturgical chant inserts vocative *Maria* and adds *alleluia*; *alleluia* is omitted only in votive Masses after Septuagesima). | Printed p. 438, PDF p. 519 | Required (with *alleluia* on 8 Dec). |
| 8 | `secret` | Secret (*Secreta*) | Prayer over the offerings, said silently (*secreto*) except closing *Per omnia saecula saeculorum* | *Salutarem hostiam, quam in solemnitate immaculatae Conceptionis beatae Virginis Mariae tibi, Domine, offerimus... Per Dominum.* — Composed liturgical prayer. | Printed p. 438, PDF p. 519, no. 1881 (collated at 200/400 dpi) | Required. 1962 prints `solemnitate (commemoratione)`; dated 8 Dec selects `solemnitate` (conservative `collated-exact` grade). Followed by Advent II Secret commemoration (*Placare, quaesumus*). |
| 9 | `communion` | Communion | Chant during/after Communion | *Gloriosa dicta sunt de te, Maria: quia fecit tibi magna qui potens est.* — Uncited composed liturgical cento fusing Ps 86:3 (Heb. 87:3, *civitas Dei* → *Maria*) and Luke 1:49 (*mihi* → *tibi*); 1962 prints no Bible citation. | Printed p. 438, PDF p. 519, no. 1882 (word-collated at 200/400 dpi) | Required. Classified `composed` (`(no scripture)` in chronology table because uncited liturgical cento). |
| 10 | `postcommunion` | Postcommunion (*Postcommunio*) | Concluding prayer after Communion and ablutions | *Sacramenta quae sumpsimus, Domine Deus noster: illius in nobis culpae vulnera reparent; a qua immaculatam beatae Mariae Conceptionem singulariter praeservasti. Per Dominum nostrum.* — Composed liturgical prayer. | Printed p. 438, PDF p. 519, no. 1883 (word-collated at 200/400 dpi) | Required. Followed by Advent II Postcommunion commemoration (*Repleti cibo*). |

### 4.2 Inactive seasonal / votive alternatives (excluded from active 8 December formulary)

- **Tract (no. 1877, Ps 86:1–2, 3, 5):** expressly rubricated *In Missis votivis post Septuagesimam, omissis Alleluia et versu sequenti* (`propers.yaml` lines 28870–28872; attested in Tournai Desclée 1889 p. 444 lines 50582–50592). Inactive on 8 December.
- **Paschal Gradual substitution (no. 1878):** *Tempore Paschali omittitur Graduale...* (`propers.yaml` lines 28873–28874; Tournai Desclée 1889 p. 444 lines 50595–50603). Inactive on 8 December.
- **Post-Septuagesima Offertory *alleluia* omission:** applies only to votive Masses after Septuagesima (`propers.yaml` lines 28874–28875). Inactive on 8 December.

### 4.3 Governed variable Ordinary elements on Tuesday, 8 December 2026

| Ordinary / seasonal variable | 1962 appointment on Tuesday, 8 December 2026 | Controlling locus | Contrast / branch note |
| --- | --- | --- | --- |
| **Liturgical color** | White (*albus*, feast of the Blessed Virgin Mary) | Standard 1962 Marian-feast rubric (`RG 122`); note that `RG 122` is not yet tracked as a verbatim *AAS* 52 passage in `src/sources/` and is noted honestly as a rubrical bound. | Displaces Advent violet on this 1st-class Marian feast. |
| ***Gloria in excelsis*** | **Required** | 1st-class feast (`RGMR 431–432`, `rubricae-generales-missalis.toml`). | Sung on 8 December even though Advent Sundays omit *Gloria*. |
| ***Credo*** | **Required** | 1st-class feast + explicit `Credo.` printed rubric in 1962 (`propers.yaml` line 28878; `RGMR 475–476`). | Said on 8 December (pre-1955 octave extension abolished). |
| **Preface** | ***Praefatio de beata Maria Virgine*** with insertion ***Et te in Conceptione immaculata*** | 1962 printed p. 438 / PDF p. 519 raw line 72 (`propers.yaml` line 28716); Preface body at n. 1083 printed p. 294 / PDF p. 375, visually collated against Mame 1922 printed pp. 336–337 (`artifact...coldrev-1962-ordinary-exact-latin`, `text.tsv` line 11; `roman-1962-ordo-missae-v1.toml` line 3807). | Historic English witness: Lasance 1945 printed pp. 814–815 (`artifact...english-completion-20261029-ordinary-prefaces-complete-b-en`, `text.tsv` line 4; retains `. . .` blank). |
| **Canon, Dismissal, Last Gospel** | Standard Roman Canon; *Ite, missa est* (`RGMR 507` checked verbatim in *AAS* 52 pp. 680–681); Ordinary Last Gospel John 1:1–14 (`RGMR 509–510`). | `rubricae-generales-missalis.toml`, `passage...rubricae-generales-missalis-n-507`. | Advent II feria has no proper Last Gospel. |
| **Commemorations** | **Feria III Hebdomadae II Adventus** (three orations of `advent-2`) | `RG 109 e`, `RG 111 a`, printed rubric *Et fit commemoratio feriae* (`propers.yaml` line 28877). | Sole commemoration admitted on this 1st-class day. |

---

## 5. Existing Source Library Audit, Lawful Routes, and Verification Bounds

### 5.1 Controlling rights settlements already tracked in `src/sources/inventories/`

- `src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`: CMAA 1962 PDF stays `storage = "remote"`, `rights_status = "unresolved"`; preexisting Latin texts inherited verbatim from pre-1931 editions travel under **17 U.S.C. § 103(b) + a registered public-domain witness** (Tours Mame 1922, Tournai Desclée 1889, Pustet Ratisbon 1862).
- `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`: Lasance/Walsh *The New Roman Missal* (Benziger 1937 / 1945 revised) is public domain in the United States by non-renewal (excluding lettered inserts pp. 1298a–1298n and 1302a–1302d). All Dec 8 propers (pp. 851–854), Marian Preface (pp. 814–815), and Advent II orations (p. 109) lie inside the cleared body.
- `src/sources/inventories/roman-1962-finding-aid-coverage-v1.toml`: bounds `propers.yaml` as a finding aid rather than a source of record.

### 5.2 Lawful Latin and English study-text routes & honest collation bounds

1. **Four composed propers (Collect 1873, Secret 1881, Communion 1882, Postcommunion 1883):**
   - **1962 visual collation:** Verified at 200/400 dpi on CMAA PDF pp. 518–519 (`passage...immaculate-conception-selected-feast-four-propers-word-collation-2026-10-20`).
   - **Latin publication witnesses:** Tracked editorial projection (`artifact...immaculate-conception-four-propers-5f582ed9`, `project-created`) backed by public-domain Tours Mame 1922 (`artifact...immaculate-conception-four-propers-la-checked-18084e74`, PDF 607/609, printed pp. 493/495) and corroborated by Tournai Desclée 1889 (`ia-djvu-ocr-715f57fd`, printed pp. 443–445, lines 50511–50659). Note exact minor differences disclosed: Secret 1962 prints `solemnitate (commemoratione)` (dated 8 Dec selects `solemnitate` at `collated-exact` grade); Mame ends Secret `Per Dominum nostrum.` / Postcommunion `Per Dominum.` vs. 1962 Secret `Per Dominum.` / Postcommunion `Per Dominum nostrum.`; Mame orthography `eumdem`/`ejus` + comma after `praevisa`.
   - **Historical English witnesses:** Lasance 1945 checked public-domain passages (`publish-conceptione-immaculata-beatae-mariae-virginis--main--{collect,secret,communion,postcommunion}--all--1`, printed pp. 851–854).
2. **Six scriptural propers (Introit, Lesson, Gradual, Alleluia, Gospel, Offertory):**
   - **1962 appointment & collation bound (honest disclosure):** `propers.yaml` records the 2026-08-08 embedded-layer citation pass for these six scriptural elements (`Isa 61:10; Ps 29:2`, `Prov 8:22–35`, `Jdt 13:23; 15:10`, `Cant 4:7`, `Luke 1:26–28`, `Luke 1:28`) and explicitly notes no 200/400 dpi word-collation pass has been performed on those six bodies (`propers.yaml` lines 28867–28870). Because the CMAA 1962 PDF is `storage = "remote"` and this workspace runs offline, direct page-image collation of these six scriptural bodies on CMAA PDF pp. 518–519 remains an open verification bound disclosed honestly in `propers/verified.md`, `research/scope.md`, and the terminal scope appendix.
   - **Public-domain liturgical & biblical witnesses:** Tracked **Tournai Desclée 1889** (`ia-djvu-ocr-715f57fd`, printed pp. 443–445, lines 50492–50624 — promulgating Pius IX's 25 September 1863 *Gaudens gaudebo* formulary verbatim for all six scriptural elements, including the exact liturgical adaptations in Introit, Gradual, Alleluia, Gospel, and Offertory), corroborated by **Bl. Ildefonso Schuster** (*The Sacramentary* Vol. 3, pp. 301–304) and **Dom Prosper Guéranger** (*The Liturgical Year* Vol. 1, pp. 415–423), and controlled against the **Clementine Vulgate** (`edition.catholic-church.vulgata-clementina.ebible-latvuc`). (Note: Pustet Ratisbon 1862 predates the 1863 *Gaudens gaudebo* formulary and is therefore NOT used as a witness for F03, though it remains the verified witness for the Advent II commemoration orations.)
   - **Historical English witnesses:** **Douay–Rheims (Challoner)** (`american-1899-ebible` and `challoner-gutenberg-1581`) resolved strictly in Vulgate numbering (`Ps 29:2` = Heb. `30:2`), explicitly disclosing every liturgical adaptation where the Missal's Latin chant modifies the Vulgate (Introit omission of *quasi sponsum decoratum corona, et*; Gradual *Virgo Maria* for *filia*; Alleluia *Maria* + *originalis*; Gospel *In illo tempore:*; Offertory *Maria* + *alleluia*) rather than inventing a custom English translation.
3. **Marian Preface & Advent II Commemoration Orations:**
   - **Marian Preface:** Latin visually collated in `artifact...coldrev-1962-ordinary-exact-latin` (Mame 1922 pp. 336–337 matching 1962 n. 1083 with `Et te in Conceptione immaculata` from 1962 p. 438); English in Lasance 1945 pp. 814–815 (`english-completion-20261029-ordinary-prefaces-complete-b-en`).
   - **Advent II Commemoration Orations:** Latin visually collated in `passage...temporal-advent-2-orations` (backed by Pustet 1862 pp. 4–5); English in Lefebvre 1925 p. 339 (Collect) and Lasance 1945 p. 109 (Secret and Postcommunion).

### 5.3 Shared Scripture chronology readiness

`tools/tpt proper-chronology loci --provider gemini --document liturgy/roman-rite/1962/propers/temporal/f03-immaculate-conception` confirms all six scriptural elements resolve cleanly in `catholic-comprehensive-v1`:
- `introit`: `Is.61.10`, `Ps.29.2` (`dated`)
- `lesson`: `Prov.8.22`–`Prov.8.35` (`composition-only`)
- `gradual`: `Jdt.13.23`, `Jdt.15.10` (`composition-only`)
- `alleluia`: `Cant.4.7` (`composition-only`)
- `gospel`: `Luke.1.26`–`Luke.1.28` (`composition-only`)
- `offertory`: `Luke.1.28` (`composition-only`)
- `collect`, `secret`, `communion`, `postcommunion`: `(no scripture)`

The research stage will generate `research/chronology.toml`, `research/chronology-annotations.tex`, and `research/chronology-table.tex` mechanically via `tools/tpt proper-chronology`, complete the bounded reception sweep across tracked patristic, Doctoral, saintly, liturgical, and magisterial witnesses (strictly respecting `src/sources/inventories/author-standing-v1.toml`), write `propers/retrieved.txt`, `propers/verified.md`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/review-dependencies.toml`, and pass cleanly to `source-registration`.
