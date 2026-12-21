# Production Remediation Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity` (`en-US`, Google Gemini)
- **Occasion:** Sunday within the Octave of the Nativity (*Dominica infra octavam Nativitatis Domini*, second class; Sunday, 27 December 2026, 1962 *Missale Romanum*)
- **Remediation date:** 2026-12-20
- **Source of findings:** Independent blind-reader cold review in `research/cold-review.md` (left completely untouched as the permanent independent review record)
- **Remediation status:** **ALL 8 Blocking (`B1`–`B8`), 7 Important (`I1`–`I7`), and 6 Minor/Polish (`M1`–`M6`) findings remediated and verified across all three editions, research/control records, compiled PDFs, web editions, and all four `check-content-preflight` editions.**

---

## 1. Blocking Findings (`B1`–`B8`)

### `B1` — Wrong Translator Credited for St. Augustine, *De Civitate Dei*, XVII.16
- **Before:** Six files (`03:40`, `06:12`, `10:25`, `14:40`, `15:20`, `source-bindings.toml`) credited `Marcus Dods` as translator of Book XVII.16 (whereas Dods was the editor and **George Wilson** translated Books IV, XVII, and XVIII in the 1871 T. & T. Clark edition).
- **After:** Corrected every occurrence across `sections/03-detailed-commentary.tex`, `sections/06-lane-royal-beauty-and-girded-humility.tex`, `sections/09-scope.tex`, `sections/10-references.tex`, `sections/14-concise-commentary.tex`, `sections/15-concise-apparatus.tex`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml` to **`trans. George Wilson, ed. Marcus Dods (Edinburgh: T. & T. Clark, 1871)`**.

### `B2` — Six Primary-Source Misrepresentations and Attribution Bleeds
1. **St. Hilary of Poitiers (*In Matthaeum*, cap. 2):** Separated Hilary cleanly from Rupert of Deutz and Sicard of Cremona across `03`, `07`, `08`, `14`, `research/scope.md`, `research/interpretations.md`, and `source-bindings.toml`: Hilary reads the flight to Egypt as Christ passing to the idol-filled Gentiles, Rachel weeping as the Church, and Joseph's withdrawal under Archelaus into Galilee as the Apostles departing Judea's continuing unbelief for Galilee of the Gentiles; Israel's eschatological recall (`Rom. 11`, `Luke 15`) is credited strictly to **Rupert of Deutz** (III.23) and **Sicard of Cremona** (V.8).
2. **St. John Chrysostom (*Homilies on Matthew*, IX, § 5):** Corrected `03`, `07`, `08`, `14`, `research/scope.md`, `research/interpretations.md`, and `source-bindings.toml` to distinguish the two patristic harmonizations of Luke 2:39 with Matt. 2:13–23: St. Augustine (`De consensu` II.14–17) and St. Bede (*Catena Aurea*, p. 94) treat Luke 2:39 as telescoping directly across Egypt to the post-Egypt home in Nazareth, whereas **St. John Chrysostom** explicitly teaches **two arrivals in Nazareth** (a first return after Mary's purification before Egypt, and a second return after Herod's death).
3. **St. Jerome (*In Galatas*, II) vs. St. Augustine (§ 30) on `mulier`:** Corrected `03`, `05`, `14`, `research/scope.md`, `research/interpretations.md`, and `source-bindings.toml` to credit Genesis 2:22 and Hebrew idiom (`more locutionis Hebraeorum`) strictly to **St. Augustine (§ 30)**, and Greek usage (`secundum intelligentiam Graecitatis`) plus Luke 2 / John 2 strictly to **St. Jerome** (`PL 26, cols. 372–373`).
4. **Gregorian *Hadrianum* printed p. 104 & p. 16 / p. 164:** Replaced `"St. Peter in Chains, p. 104"` across `02`, `03`, `07`, `09`, `10`, `15`, `propers/verified.md`, `research/context.md`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml` with **`September Ember Saturday (Sabbatum ad Sanctum Petrum in XII. Lectiones, p. 104, fol. 102v)`**, and aligned `p. 16` (`ORATIO IN ALIA DOMINICA`) and `p. 164` (`fol. 159v, Dominica II post Natale Domini`).
5. **Origen (*Homiliae in Lucam*, XVI–XVII):** Updated `03`, `04`, `08`, `14`, `15`, `research/scope.md`, `research/interpretations.md`, and `source-bindings.toml` to (a) credit Origen accurately with advancing **both** the two-group anti-Marcionite reading (`Deut. 32:39`) and an intrapersonal `utilis ruina` reading of sin falling within the believer (prefiguring St. Basil's exclusive intrapersonal development), and (b) specify that St. Thomas Aquinas (*ST* III, q. 27, a. 4, ad 2) reviews a softened grief-reading under Origen's name while transparently disclosing that Origen's own Homily XVII advances an unorthodox claim of maternal `infidelitatis gladius` at the Passion rejected by St. Thomas and Catholic doctrine.
6. **St. Cyril of Alexandria vs. Bl. Schuster (`20-homily.tex:17` & `07-lane:35`):** Split the attribution cleanly in `20-homily.tex` (Cyril on the Word's submission to ordinary human childhood; Bl. Schuster on the thirty silent years in Nazareth's carpenter workshop) and removed the unattested `"and today hiding beneath the Eucharistic species"` clause from the sentence attributed to Bl. Schuster (p. 390) in `07-lane`.

### `B3` — 1962 Rubrical Corrections and Binding Summaries
- Replaced wrong `RG 118` across all 7 files (`09`, `10`, `15`, `21`, `propers/verified.md`, `research/context.md`, `research/production-review.md`) with **`RG 117–132` (specifically `RG 119–122` for white vestments)**.
- Corrected Holy Innocents (Monday, 28 December 2026) in `research/context.md` (and noted in `09`, `10`, `15`) from violet to unconditional **red vestments** (*color ruber*, *Te Deum*, *Gloria*, *Alleluia*) per `AAS 52 (1960), p. 709`, *Variationes in Proprio de Tempore*, cap. IV, n. 21 a–c, and bound `passage.holy-see.acta-apostolicae-sedis.volume-52-1960.christmas-handbook-1962-hist-variationes-proprio-de-tempore-christmas`.
- Bound and cited **`RG 67–69`** (the exact 1960 rubrics governing the Christmas Octave and Sunday within the Octave) and **`RG 115 a–c`** (`RG 115 c` governing the Collect's `Qui tecum` ending).
- Corrected all three misstated rubric summaries in `research/source-bindings.toml` (`RG 72` distinguishing `Tempus natalicium` through 13 Jan from `Tempus Nativitatis` `RG 72 a` through None of 5 Jan; `RG 108` excluding Vespers — `tantum in Laudibus, in Missis conventualibus et in omnibus Missis lectis`; `RGMR 507` prescribing `Ite, missa est` generally regardless of `Gloria`), and narrowed `rubricae-generales-missalis` (`[6]`) to its exact tracked scope (`nn. 424–432, 471–476, 480–481, 500–503, 507–510`).

### `B4` — Dropped Cross-Family `qualified-public-domain` Binding & Fixed Mame 1922 *Communicantes* Page
- Dropped cross-family `artifact.triptych.postconciliar-coldrev-2026-11-25-ordinary-qpd...` (`[24]`) completely from `research/source-bindings.toml` and `research/source-dispositions.toml`.
- Bound the verified 1962 typical edition passage (`passage.catholic-church.missale-romanum.vatican-typica-1962.canon-communicantes`, pp. 302–305, nn. 1090, 1093–1100) alongside the public-domain 1922 Tours Mame common Canon witness (`passage.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.english-completion-20261030-ordinary-communicantes-common`, **printed p. 341**, printing `Per eumdem`).
- Corrected Mame 1922 citations across `02`, `09`, `10`, `15`, `21`, and `propers/verified.md` so `p. 329` names ONLY `Praefatio de Nativitate` and `p. 341` names the common `Communicantes`.

### `B5` — Eliminated All Unlabeled Own Translations Inside Double Quotation Marks
- Audited and remediated every quotation across `01`, `02`, `03`, `04`, `05`, `06`, `07`, `08`, and `14`:
  - Replaced unlabeled liturgical English quotes (`01:4`, `02:77`, `03:10, 48, 69`, `07:45`) with indirect unmarked glosses, explicit inline `(our translation: "...")` markers, or verbatim Lasance/Challoner text (`03:79` now quotes Lasance 1945 p. 798 verbatim; `07:45` quotes Lasance 1945 p. 163 verbatim).
  - Replaced Ambrosiaster Q. 77's newly translated quote (`04:34`, `14:26`) with the verified public-domain Oxford *Catena Aurea* rendering (pp. 90–91, trans. Ryder, ed. Newman).
  - Converted all newly translated patristic/scholastic snippets from Ambrose, Aquinas, Jerome, Augustine *In Galatas*, Basil *Ps. 44*, and Chrysostom *Ps. 44* (`03`, `04`, `05`, `06`, `07`, `14`) into unmarked indirect paraphrase alongside the cited Latin/Greek terms.

### `B6` — Complete Translator, Editor, Wikisource, Commit-Pin, and License Credits
- Added **Thomas Dudley Ryder** (trans.) and **John Henry Newman** (ed.) to *Catena Aurea in Lucam* across `04`, `09`, `10`, `14`, `15`, `21`, `research/scope.md`, and `source-bindings.toml`.
- Added **Anonymous Oxford translator, rev. Gross Alexander, ed. Philip Schaff** to St. John Chrysostom *Galatians* (`10`, `15`, `research/scope.md`, `source-bindings.toml`).
- Added **Wikisource contributors** and URL (`https://la.wikisource.org/wiki/Expositio_Epistolae_ad_Galatas_(ed._Migne)`, public domain) to St. Augustine *Epistolae ad Galatas expositio* across `10`, `15`, `21`, and fixed `source-bindings.toml` (removing false `"CC BY-SA 4.0"`).
- Fixed the three `CC0 1.0` Sophia Scriptura artifacts mislabeled as `CC BY-SA 4.0` in `research/source-bindings.toml` (Ambrosiaster *In Galatas*, Chrysostom *Expositio in Psalmos*, Basil *Homiliae in Psalmos*).
- Added **Corpus Thomisticum (Leonine 1903 web text, ed. Enrique Alarcón)** to Aquinas *Summa Theologiae* (`10`, `15`, `research/scope.md`, `source-bindings.toml`) and exact commit pins `2813e3a5` (`OpenGreekAndLatin/csel-dev`) and `acc0fb6b` (`farant/lapide`) in `10` and `15`.

### `B7` — Scrubbed Host Path + Fixed Control-File Metadata Defects
- Removed all absolute host filesystem paths from `research/production-review.md` (using workspace-relative paths only).
- Corrected Lasance Nativity Preface context in `research/source-bindings.toml` (`cum Thronis et Dominationibus`, not `et potestatibus`).
- Corrected all four Lasance 1945 printed page numbers in `research/source-bindings.toml` and `research/source-dispositions.toml` (`pp. 160–161` Sunday Collect; `p. 150`, `p. 153`, `p. 153` St. John orations).
- Added `passage.augustine.enarrationes-in-psalmos.1888-oxford-coxe.psalm-44-coxe-1-3` to `augustine-enarr-ps44-coxe` in `research/source-dispositions.toml` (updating `locus` to `§§ 1–7`).

### `B8` — Homily Factual Error, Attribution Bleed, Register Polish, and Exact Word Count
- Fixed `"twelve quiet words"` (introducing an 18-word English Postcommunion quote) -> `"one brief prayer"` (`20-homily.tex:19`).
- Separated St. Cyril of Alexandria from Bl. Schuster at `20-homily.tex:17`.
- Removed `"sound almost harsh to modern ears"`, `"Centuries before our own restless age"`, verbless opener fragments (`"A sword inside the Christmas Octave. A sign spoken against..."`), `"Sentiment cannot survive January"`, `"quietly"`, `"walk out of this church today"`, and bare `"Psalm 92"` (rendering naturally as `"today's psalm"` aloud while preserving `Ps. 92 (93)` in `21-homily-note.tex`).
- Recomputed spoken word count identically across both LaTeX whitespace tokenization and Pandoc plain-text extraction: **1,480 spoken words** (11.0–11.8 min at 125–135 wpm; 11.4–12.3 min at 120–130 wpm), recorded verbatim in `sections/21-homily-note.tex`.

---

## 2. Important Findings (`I1`–`I7`)

- **`I1` (Editorial self-narration removed):** Removed all four `"editorial synthesis"` meta-labels from body prose (`04:45`, `05:41`, `06:52`, `07:8`), keeping source-scope boundaries in `09`, `15`, and `21`.
- **`I2` (Ambrosiaster on `elementa mundi`):** Distinguished Ambrosiaster's double-layered reading (Jews venerating the Creator at v. 3, yet drawn by Jewish sabbaths and new moons back into pagan astral calendars at vv. 10–11) from Chrysostom's direct identification across `03`, `05`, `08`, `14`, `research/scope.md`, `research/interpretations.md`, and `source-bindings.toml`.
- **`I3` (Verbatim micro-alterations restored):** Restored Houghton Basil `"Let the worse fall, so that the better..."` (`03:58`), Challoner Ps. 44:2 `"a good word: I speak my works to the king: My tongue"` (`03:38`, `06:6`), Challoner Wis. 18:15 word order (`03:10`), and bracketed `[(night) omitted]` transparently in Lasance's `Communicantes` head (`02:133`).
- **`I4` (Abbreviations expanded & dual psalm numbering standardized):** Expanded `O.S.B.` (`Order of St. Benedict`) and `U.S.C.` (`United States Code`) on first use in each standalone edition; replaced `XML encoding` and `OCR/encoding` with `digital encoding`; standardized dual Vulgate/Hebrew psalm numbering (`Ps. 44 [45]`, `Ps. 92 [93]`) across all headings, tables, and patristic citations in `01`, `03`, `06`, `08`, `09`, `10`, `13`, `14`, `15`, `21`.
- **`I5` (House voice & 1962 terminology):** Replaced `"Notice what the Roman chant does..."` (`03:10`) declaratively; removed text-as-agent constructions (`01`, `03`, `13`, `20`); pruned `"striking"`, `"illuminate"`, `"nuance"`, `"richness"`, `"quietly"`; replaced `"the Holy Family"` with `"Mary, Joseph, and the Child"` throughout all `.tex` files to avoid confusion with the 1962 Feast of the Holy Family (Sunday after Epiphany).
- **`I6` (Concise study parity):** Propagated every primary-source, attribution, rubric, translation, and bibliography fix into `13-concise-themes.tex`, `14-concise-commentary.tex`, and `15-concise-apparatus.tex`, preserving the 10-page `interpretive-pagination-v1` layout.
- **`I7` (Pinned Python-Markdown `3.10.3` web conversion):** Regenerated all three web editions through the official `tools/web-edition` pipeline and `we.render_markdown` inside the pinned venv (`Python-Markdown 3.10.3`), verified 100% resolved anchors, 0 raw TeX, 0 empty `<th>`, and refreshed `web-edition.toml` with exact post-remediation word counts and SHA-256 digests (disclosing candidly that no headless Chromium viewport capture was run inside the sandbox).

---

## 3. Minor / Polish Findings (`M1`–`M6`)

- **`M1`:** Corrected Jerome *In Galatas* Gal. 4:3 column citation from `col. 370` to **`cols. 371–372`** (`PL 26:371a–372a`) across `03`, `05`, `14`, and `source-bindings.toml`.
- **`M2`:** Smoothed paragraph 10 of `sections/20-homily.tex` so the Palm Sunday Secret/Postcommunion insight flows organically into Dom Guéranger's Communion call and the brief Postcommunion prayer without sounding like a three-proper checklist.
- **`M3`:** Replaced `"OCR/encoding by Jouve"` in `10-references.tex` (and `XML encoding` across `10`, `15`, `21`) with `"digital encoding"`.
- **`M4`:** Added a dedicated `"Negative Results and Unconsulted Witnesses"` section to `research/scope.md` documenting excluded restricted files, absent standalone Latin Bellarmine *Explanatio* and Luke 2 Bede *In Lucam* extracts, absent Bernard *Super Missus est* III.6 extract, dropped Tournai 1889 raw OCR, dropped cross-family `qpd` Canon artifact, abolished pre-1955 saints' octaves, and the offline remote-PDF boundary.
- **`M5`:** Aligned `propers/verified.md`, `research/context.md`, `09-scope.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex` with `RG 67–69`, `RG 115 c`, `RG 117–132` (`119–122` white vestments), and `AAS 52 (1960), p. 709, n. 21` (Holy Innocents red vestments).
- **`M6`:** Dropped uncollated Tournai Desclée 1889 raw OCR (`ia-djvu-ocr-715f57fd`) from `10-references.tex`, `15-concise-apparatus.tex`, `21-homily-note.tex`, `09-scope.tex`, `propers/verified.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml`, relying strictly on verified Pustet 1862 (`pp. 27–28`), Mame 1922 (`p. 329` Preface; `p. 341` common `Communicantes`), and the 1962 typical edition.

---

## 4. Post-Remediation Artifacts & Verification Gates (All Exit 0)

### Compiled PDFs (3-Pass `pdflatex`, `HOME=/tmp`, 0 Errors / 0 Undefined Refs / 0 Overfull `\hbox`)
| Edition | Pages | Contract Target | Final-Page & Pagination Status |
| --- | ---: | --- | --- |
| Expansive Study (`main.tex`) | **42** | 20–50 pp. | Balanced final page (22 lines on p. 42). |
| Concise Comparative Study (`synthesis.tex`) | **10** | 10–12 pp. | Exact `interpretive-pagination-v1` `.aux` anchors: `inventory` + `overview` + 4 senses on **p. 1**, `chronology` on **p. 2**, `themes` on **pp. 3–4** (max para 113 words, max 2 consecutive), `commentary` starting on **p. 5** (30 lines on p. 10). |
| Parish Homily (`homily.tex`) | **4** | 4–6 pp. | **1,480 spoken words** (11.0–11.8 min at 125–135 wpm; balanced 4-page layout). |

### Web Editions (Pinned Python-Markdown `3.10.3`)
| Edition | Rendered Words | Fragment Links | Raw TeX / Empty `<th>` | Markdown SHA-256 |
| --- | ---: | :---: | :---: | --- |
| Main (`07-sunday-within-octave-of-nativity`) | **26,493** | 16 / 16 | 0 / 0 | `493427260e98e6edf61a5a1b7e9ffe79f12105577fc36de95aac6086f1274049` |
| Synthesis (`07-sunday-within-octave-of-nativity-synthesis`) | **6,008** | 5 / 5 | 0 / 0 | `4aa40f3299d1aa3685ea453015486aba4ac6fcb6e1363090cee556531e88f4c6` |
| Homily (`07-sunday-within-octave-of-nativity-homily`) | **2,912** | 2 / 2 | 0 / 0 | `cd001b11f055495a462ecbf3bb86036c44ba2f1c72ff569893b144a6b16dd852` |

### Mandatory Automated Gates (All Exit 0)
1. `tools/proper-chronology record --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --check` — **EXIT 0**
2. `tools/proper-chronology annotations --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --presentation orientation-v4 --check` — **EXIT 0**
3. `tools/document-types refresh --leaf gemini/liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0**
4. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --phase content` — **EXIT 0** (`Proper component manifests valid: 1.`)
5. `tools/check-proper-components --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --phase artifacts --build-root <build-root>` — **EXIT 0** (`Proper component manifests valid: 1.`)
6. `tools/check-generation-metadata --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** (`1 canonical record(s), 0 inherited record(s)`)
7. `tools/document-schema check --leaf gemini/liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** (`1 documents, 3 outputs: 0 source schema errors.`)
8. `tools/check-web-edition --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity` — **EXIT 0** (`1 eligible, 0 conditional, 0 ineligible.`)
9. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --edition leaf` — **EXIT 0** (`79 bindings`, `0 restricted`, `57/57 refs`, `24 files 0 house-voice errors`)
10. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --edition research` — **EXIT 0** (`79 bindings`, `25/25 refs`, `10/10 loci`)
11. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --edition synthesis` — **EXIT 0** (`79 bindings`, `21/21 refs`, `8/8 loci`)
12. `tools/check-content-preflight --provider gemini --document liturgy/roman-rite/1962/propers/temporal/07-sunday-within-octave-of-nativity --edition homily` — **EXIT 0** (`79 bindings`, `11/11 refs`)
