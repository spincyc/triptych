# Independent Blind-Reader Cold Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord` (`en-US`, Google Gemini)
- **Liturgical occasion:** The Nativity of the Lord (*In Nativitate Domini*, Feast of the First Class with Second-Class Octave), Friday, 25 December 2026 (1962 *Missale Romanum*)
- **Scope reviewed:** All 37 leaf files (`publication.toml`, `proper-components.toml`, `web-edition.toml`, `main.tex`, `synthesis.tex`, `homily.tex`, `generation-metadata.tex`, `propers/retrieved.txt`, `propers/verified.md`, `research/*`, `generated/scriptural-date-location-page.tex`, and `sections/01`–`15`, `20`–`21`), verified directly against `src/sources/`, `src/claude/liturgy/roman-rite/1962/reference/assembling-the-mass/`, and the governing `guidance/` profiles.
- **Review date:** 2026-12-20
- **Overall verdict:** **`BLOCKING REMEDIATIONS REQUIRED`**
- **Findings summary:** **9 Blocking (`B1`–`B9`)**, **6 Important (`I1`–`I6`)**, **8 Minor / Polish (`M1`–`M8`)**.

---

## Rubric Verdict Summary

| Rubric Dimension | Verdict | Primary Drivers |
| --- | --- | --- |
| 1. 1962 Three-Mass Liturgical & Rubrical Accuracy (Friday, 25 Dec 2026) | **FAIL** | Four systematically wrong *Codex rubricarum* numbers across 12+ files (`B1`); imprecise Friday-abstinence / rank-term canon law (`I1`); occurrence vs. concurrence & conventual Mass omissions on 27 Dec 2026 + "Blessed Pope John XXIII" (`I2`). |
| 2. Zero Postconciliar Cross-Contamination | **PASS** *(minor note `I1`)* | Zero postconciliar readings, lectionary numbers, or prayer-part labels. Only one postconciliar/1983 rank term (`the solemnity` in `01-opening.tex:4`) used without distinguishing 1917 CIC from 1983 CIC (`I1`). |
| 3. Verbatim Latin & English Propers Fidelity & Rights | **FAIL** *(text PASS; bindings/credits FAIL)* | All 33 Latin & English propers, Nativity Preface, and Christmas *Communicantes* match verified `public-domain` witnesses cleanly. Fails on binding a `restricted` HTML artifact for Bellarmine, binding a `remote` OCR-XML artifact for Pustet 1862, and omitting required CC BY-SA contributor/project credits (`B5`). |
| 4. Patristic, Scholastic & Liturgical Quotation & Citation Fidelity | **FAIL** | Four altered/fabricated patristic quotations presented in quotation marks as verbatim NPNF translations (`B2`); four factual/source misrepresentations including Gregory's Lot/Joshua & Apoc. 22:9, fabricated St. Anastasia in Guéranger p. 127, misread Honorius III 1216 date, and misread Bellarmine (`B3`); five wrong PL column / section / page citations (`B4`). |
| 5. Theological Depth, Lane Distinctness & Concise Architecture | **FAIL** *(expansive depth PASS; concise structure/pagination FAIL)* | Expansive lanes I–IV genuinely unify all three Christmas Masses and Roman stations. Fails `interpretive-pagination-v1` (68-row chronology table overflows physical Page 2; `synthesis.tex` renders 6,321 words vs. 3,200–4,500 target), fails to interleave Concise comparative commentary (`B6`), claims unbuilt PDF audits in `web-edition.toml` (`B6`), and collapses individual proper names in Concise Inventory (`I4`). |
| 6. Plain-Prose Register & Zero Audit/Pipeline Leakage | **FAIL** | Internal/audit vocabulary in reader prose (`tracked`, `checked text`, `not re-run in this session`, explicit `editorial/deliberate synthesis` self-narration, `B7`); pervasive banned text-as-agent `answers`/`replies`, lectern imperatives, AI clichés, maxim closers, and editorial exclamation marks (`B8`). |
| 7. Homily Craft & Preachability (`sections/20-homily.tex`) | **FAIL** | Spoken length is right on target (1,588 words) and voice is warm and 1962-grounded, but fails due to 5 lectern imperatives, guided-tour Missal-cue march, carried-over Gregory/Leo textual errors, stock closing call, and 4 stacked closing imperatives (`B9`). |

---

## Blocking Findings (`B1`–`B9`)

### B1 — Four systematically wrong 1960 *Codex rubricarum* citations across 12+ files
Every one of the four rubric numbers below was cross-checked directly against the page-image-collated 1962 Latin *Rubricae generales* (`src/claude/liturgy/roman-rite/1962/reference/assembling-the-mass/rubric-index.md`, `55-preface-last-gospel.tex`, `60-worked-cases-a.tex`, `65-worked-cases-b.tex`) and `src/sources/inventories/roman-1962-ordo-missae-v1.toml`:

1. **`RGMR 510 a` cited for omitting the Day Mass Last Gospel (12 files):**
   - **Locations:** `propers/retrieved.txt:95`; `propers/verified.md:15`; `research/context.md:39`; `sections/01-opening.tex:4`; `sections/02-appointed-text.tex:209, 257`; `sections/03-detailed-commentary.tex:52`; `sections/07-lane-three-stations-and-threefold-nativity.tex:37`; `sections/11-concise-inventory.tex:4`; `sections/13-concise-themes.tex:5`; `sections/15-concise-apparatus.tex:6` (and general `509--510` in `09:6`, `10:6`, `15:15`, `21:4, 19`).
   - **Verified 1962 rule:** `RGMR 510 a` omits the Last Gospel in Masses where *Benedicamus Domino* is said (`55-preface-last-gospel.tex:164-171`). The omission at the Third Mass of Christmas is **`RGMR 510 b`** (*in festo Nativitatis Domini, ad tertiam Missam*). (Midnight and Dawn retain the ordinary Last Gospel of John 1:1–14 under `RGMR 509` — that substantive statement is correct, only the sub-clause letter for Day is wrong.)
2. **`RGMR 494 a` cited for the Nativity Preface (5 files):**
   - **Locations:** `research/context.md:31`; `sections/09-scope.tex:6`; `sections/10-references.tex:6`; `sections/15-concise-apparatus.tex:15`; `sections/21-homily-note.tex:4, 19`.
   - **Verified 1962 rule:** `RGMR 494` governs the **Preface of the Most Holy Trinity** (`55-preface-last-gospel.tex:63`). The **Nativity Preface** is **`RGMR 484`** (`484 a` proper on Christmas Day and within its Octave; `484 b` *de Tempore* on days within the Octave and Jan. 2–5; cf. `roman-1962-ordo-missae-v1.toml:386`, `55-preface-last-gospel.tex:35`).
3. **`RGMR 518 b` cited as granting every priest permission to celebrate three Masses on Christmas Day (6 files):**
   - **Locations:** `propers/verified.md:6`; `research/context.md:13`; `sections/09-scope.tex:6`; `sections/10-references.tex:6`; `sections/15-concise-apparatus.tex:6, 15`; `sections/21-homily-note.tex:4, 19`.
   - **Verified 1962 rule:** `RGMR 518 b` has nothing to do with trination — it prescribes that **all genuflect while *Et incarnatus est* is sung in the Creed** on the Nativity of the Lord (all three Masses) and the Annunciation (`rubric-index.md:143`, `60-worked-cases-a.tex:231-235`). The canonical authority permitting every priest to celebrate three Masses on Christmas Day is **1917 CIC c. 806 §1** (tracked in `src/sources/works/catholic-church/codex-iuris-canonici-1917/`), and the ablution rubric for celebrating consecutive Christmas Masses stands in *Ritus servandus* and the Christmas rubrics of the *Missale Romanum*.
4. **`RG 124` cited for white vestments (7 files):**
   - **Locations:** `research/context.md:29`; `sections/01-opening.tex:4`; `sections/09-scope.tex:6`; `sections/10-references.tex:6`; `sections/13-concise-themes.tex:5`; `sections/15-concise-apparatus.tex:6, 15`; `sections/21-homily-note.tex:4, 19`.
   - **Verified 1962 rule:** **`RG 124` governs RED vestments** (e.g., Holy Innocents in red under `RG 124 e`, `60-worked-cases-a.tex:217`, `65-worked-cases-b.tex:162-163`). White vestments for Christmas, Christmastide, and feasts of the Lord are **`RG 119`–`120`** (`RG 119` / `RG 120 a`).

- **Remediation:** Replace `RGMR 510 a` with `RGMR 510 b`; replace `RGMR 494 a` with `RGMR 484 a` (and `484` for the Octave); replace `RGMR 518 b` for trination with **1917 CIC c. 806 §1** (and optionally cite `RGMR 518 b` accurately for the Creed genuflection); replace `RG 124` with **`RG 119`–`120`** across all affected `.tex`, `propers/`, and `research/` files.

---

### B2 — Fabricated, recomposed, or modernized patristic quotations presented in quotation marks as verbatim NPNF translations
`sections/09-scope.tex:10` and `sections/15-concise-apparatus.tex:11` explicitly assure the reader that public-domain English patristic translations (including NPNF) are *"quoted verbatim"*. Four high-profile patristic block/inline quotes fail direct collation against the bound artifacts:

1. **St. Augustine, *Tractate II on John* (`sections/04-lane-eternal-generation-and-logos.tex:28`):**
   - **Printed quote:** `"How shall I get there? The Word was made flesh, and dwelt among us\dots{} He became the way for thee by taking flesh, so that by the wood of the Cross---despised by the proud---thou mightest cross the sea of this world"` (citing `NPNF, Series I, Vol. 7`).
   - **Verified bound text (`artifact.augustine-of-hippo.tractatus-in-evangelium-ioannis.1888-npnf1-vol7-gibb-innes.ccel-text-266502c9`, Tractate II, § 2):** Contains **zero** occurrences of `"get there"`, `"way for thee"`, or `"despised by the proud"`. Actual Gibb/Innes NPNF1 Vol. 7 text reads: *"That there might be a way by which we could go, He has come from Him to whom we wished to go. And what has He done? He has appointed a tree by which we may cross the sea. For no one is able to cross the sea of this world, unless borne by the cross of Christ."*
2. **St. Augustine, *Enarr. in Ps. 2* § 6 (`sections/04-lane-eternal-generation-and-logos.tex:10`, echoed in `14-concise-commentary.tex:11`):**
   - **Printed quote:** `"Although the words 'this day' may also be taken prophetically... yet because 'this day' denotes the present, and in eternity nothing is past as though it had ceased to be, nor future as though it were not yet, but all is present only, because whatever is eternal always is; the words, 'This day have I begotten Thee,' are most fittingly understood of the eternal generation of the Power and Wisdom of God..."` (citing `NPNF, Series I, Vol. 8`).
   - **Verified bound text (`ccel-npnf108-text-d6841950`, Ps. 2 § 6):** Actual NPNF1 Vol. 8 reads: *"Although that day may also seem to be prophetically spoken of, on which Jesus Christ was born according to the flesh; yet as 'today' intimates presentiality, and in eternity nothing is past as if it had ceased to be, nor future as if it were not yet, but present only, since whatever is eternal, always is; a divine interpretation is given to that expression, 'To-day have I begotten Thee,' whereby the uncorrupt and Catholic faith proclaims the eternal generation of the Power and Wisdom of God, who is the Only-begotten Son."* The printed quote is a smooth paraphrase masquerading inside verbatim quotation marks.
3. **St. Leo the Great, *Sermon XXI* § 3 (`sections/05-lane-manger-bread-and-sacred-exchange.tex:30`, `sections/08-comparison.tex:14`, `sections/14-concise-commentary.tex:25`, `sections/20-homily.tex:25`):**
   - **Printed quote:** `"Christian, remember your dignity, and now that you share in God's own nature, do not return by degenerate conduct to your former base condition. Remember who is your Head and of whose Body you are a member"` (explicitly citing `NPNF II, Vol. 12`).
   - **Verified bound text (`leo-sermo-21.3.txt`, Feltoe 1895):** Actual Feltoe text reads: *"Christian, acknowledge thy dignity, and becoming a partner in the Divine nature, refuse to return to the old baseness by degenerate conduct. Remember the Head and the Body of which thou art a member."* The wording printed in the leaf is a modern/Liturgy-of-the-Hours-style rendering (not public-domain Feltoe 1895), raising both quotation-fidelity and potential unverified-modern-translation concerns.
4. **St. Leo the Great, *Sermon XXI* § 2 (`sections/04-lane-eternal-generation-and-logos.tex:30`):**
   - **Printed quote:** `"each nature retains its own proper character without defect"` (citing *Sermon XXI*, § 2, `NPNF II, Vol. 12`).
   - **Verified bound text (`leo-sermo-21.2.txt`, Feltoe 1895):** Feltoe actually renders *Salva igitur proprietate utriusque substantiae* as *"Without detriment therefore to the properties of either substance which then came together in one person"*. The quoted phrase is a modern rendering of the parallel clause in Leo's *Tome* (*Ep.* 28), not Feltoe's *Sermon XXI* § 2.

- **Remediation:** Replace all four quotations verbatim from the bound public-domain NPNF artifacts (exact wording, capitalization, and punctuation) across all three editions (`04`, `05`, `08`, `14`, `20`), or drop quotation marks where summarizing in plain prose.

---

### B3 — Factual misrepresentations & fabricated attributions of patristic and liturgical witnesses
Four claims attributed to named Fathers or liturgical commentators contradict the actual texts in `src/sources/`:

1. **St. Gregory the Great, *Homilia VIII* § 2 (`sections/05-lane-manger-bread-and-sacred-exchange.tex:26`; `sections/14-concise-commentary.tex:21`; `sections/20-homily.tex:13`; `research/interpretations.md:27`):**
   - **Claim:** All four files report that Gregory contrasts **`Abraham or Lot`** receiving angelic homage with St. John forbidden to kneel in **`Apoc. 19:10`**.
   - **Verified bound text (`complete-extracted-text-dc25dd69`, *Hom. VIII* § 2):** Gregory cites **Lot and Joshua** (*"Loth (Genes. XIX, 1) et Josue (Josue V, 15)"* — **not Abraham!**) and quotes **`Apoc. XXII, 9`** (*"Vide ne feceris, conservus enim tuus sum et fratrum tuorum"* — **not Apoc. 19:10!**).
2. **Dom Prosper Guéranger, *The Liturgical Year: Christmas I* (`sections/07-lane-three-stations-and-threefold-nativity.tex:35, 37`; `sections/09-scope.tex:6`; `sections/10-references.tex:23`; `sections/14-concise-commentary.tex:42`; `research/context.md:8`; `research/interpretations.md:58`; `research/source-bindings.toml:586`):**
   - **Fabricated St. Anastasia citation:** `14-concise-commentary.tex:42` explicitly cites `Guéranger, Christmas I, Dublin, 1868, p. 127` as highlighting St. Anastasia's name ("Resurrection") beside the crib, and `07:35` cites Guéranger's `"checked text"` on St. Anastasia. Direct inspection of the bound artifact (`christmas-handbooks-b-gueranger-christmas-vol-1-checked-318dc354`) confirms **zero occurrences of `Anastasia`** anywhere in the artifact; p. 127 discusses the three Masses and Friday meat-eating, not St. Anastasia. Moreover, `10-references.tex:23` cites `pp. 125--178`, whereas `source-bindings.toml:585` binds only `vol-ii-p-127` and the artifact lacks pp. 125–126, 129–136, and 145–183.
   - **Misread date of Pope Honorius III's Friday-abstinence decree:** `research/context.md:8`, `07:37`, and `09:6` claim **"Pope Honorius III's 1216 decree / 1216 ruling"**. Actual Guéranger p. 127 reads: *"This dispensation was granted by Pope Honorius III., who ascended the Papal Throne in 1216."* **1216 is the year of Honorius III's election**, not the date of the decretal (X. 3.46.3 *Consilium*, issued during his pontificate 1216–1227).
3. **St. Robert Bellarmine, *Explanatio in Psalmos* (`sections/06-lane-grace-regeneration-and-shepherds-watch.tex:36`):**
   - **Claim:** Attributes to Bellarmine on Ps. 117:23 that Christ's coming is *"wonderful in our eyes" because "human minds could never have invented a God born in a stable"*, and on Ps. 92:1 `"inward splendor of grace"`.
   - **Verified text (`historical-text-357551e1` in `src/sources/works/robert-bellarmine/`):** On Ps. 117:22–23 Bellarmine applies *"wonderful in our eyes"* specifically to **Christ crucified, dead, buried, and rising on the third day**, not a God born in a stable; on Ps. 92:1 he refers *"clothed with beauty"* to **Christ's glorious body in the Resurrection** (while applying vv. 1–2 to Christ's kingdom established in the Church). This is a clear consequence of `source-bindings.toml` binding a restricted HTML record with no local payload (`B5`) rather than reading the tracked text.
4. **Unbound patristic attribution on "firstborn" (`sections/03-detailed-commentary.tex:16`):**
   - **Claim:** States that `"firstborn"` in Luke 2:7 does not imply later children `"as St. Jerome and St. Ambrose insist"`.
   - **Verified text:** Neither St. Jerome's *Adversus Helvidium* nor St. Ambrose's *De institutione virginis* is bound or cited in `References`. In Ambrose's bound *Exp. in Luc.* Book II, `primogenitum` appears only in the Gospel lemma with no such grammatical explanation at Luke 2:7.

- **Remediation:** Correct Gregory's examples to **Lot (Gen. 19:1) and Joshua (Jos. 5:15)** and **`Apoc. 22:9`** in `05`, `14`, `20`, and `research/interpretations.md`; remove the fabricated Guéranger St. Anastasia attribution and narrow `10-references.tex:23` to inspected pages only (attributing the "Resurrection" etymology only to a verified bound witness, or stating the Greek meaning *anastasis* plainly without misattributing it to Guéranger p. 127); fix Honorius III to *"Pope Honorius III (elected 1216)"*; re-write `06:36` (and `03:30, 34`, `14:35`) directly from Bellarmine's tracked `historical-text-357551e1` without projecting Christmas-stable wording into his Passion/Resurrection exegesis; and either drop the unbound Jerome/Ambrose naming in `03:16` or bind the actual works.

---

### B4 — Five wrong Migne PL column numbers, section ranges, and page citations
Direct verification against the bound Sophia Scriptura passage records, Migne PL 92 PDF, NPNF1 Vol. 8, and Schuster Vol. 1 turned up five concrete citation errors:

1. **St. Jerome, *Commentarii in Zachariam*, Book II (Zach. 9:9):**
   - **Cited as:** `PL 25, cols. 1483--1486` in 5 files (`03:36`, `06:32`, `10:17`, `14:35`, `15:23`).
   - **Verified locus:** Per the bound Sophia Scriptura edition (`edition.toml` and `2-9-5.toml`), *In Zachariam* does not even begin until `PL 25:1485a` (Book I, ch. 1); the exposition of **Zach. 9:9** stands **70 columns later** at **`PL 25, cols. 1553–1556`** (`1553b–1556d`).
2. **St. Jerome, *Commentarii in Isaiam*, Book III (Is. 9:2, 6):**
   - **Cited as:** `PL 24, cols. 123--128` (`06:28`, `10:17`, `15:23`, `source-bindings.toml:538`, `source-dispositions.toml:682`) and `PL 24, cols. 126--128` (`03:40`, `14:35`, `21:8, 27`).
   - **Verified locus:** Per bound Sophia Scriptura passage records, `3-8-19.toml` (Is. 8:19–22) is `PL 24:123d–125d`; **`3-9-1.toml` (Is. 9:1–2) is `PL 24:125d–127c`**; and **`3-9-6.toml` (Is. 9:6–7) is `PL 24:129d–131b`** (cols. `132–134` in the 1865 PL reprinting markers embedded in the text). Thus `cols. 126--128` completely misses Is. 9:6!
3. **St. Bede, *In Lucae Evangelium Expositio*, Book I (Luke 2:7):**
   - **Cited as:** `PL 92, col. 330` in 7 places (`05:16, 18`, `10:14`, `14:23`, `15:21`, `21:6, 25`).
   - **Verified locus:** Bound passage `passage.bede.in-lucae-evangelium-expositio.i-lk-2.7` verifies **`PL 92, col. 331 C–D`** (PDF p. 170).
4. **St. Augustine, *Enarrationes in Psalmos*, Ps. 117 (Heb. 118):**
   - **Cited as:** `§§ 22--24` (`03:30`, `10:13`, `research/scope.md:33`, `research/source-bindings.toml:493`).
   - **Verified locus:** Bound NPNF1 Vol. 8 ends *Enarr. in Ps. 117* at § 22; the Dawn Gradual verses (vv. 23, 26, 27) are expounded in **`§§ 17, 20–21`**.
5. **Bl. Ildefonso Schuster, *The Sacramentary*, Vol. 1 (*Dies sanctificatus*):**
   - **Cited as:** `p. 375` (`03:46`, `07:16`, `research/scope.md:46`).
   - **Verified locus:** Bound text `isidore-machine-text-e78f3515` places *"The alleluiatic verse is borrowed from the Byzantine Liturgy"* on **`p. 376`**.

- **Remediation:** Correct all five loci across every section `.tex`, `research/scope.md`, `research/source-bindings.toml`, and `research/source-dispositions.toml` (re-syncing `binding_sha256` after editing `source-bindings.toml`).

---

### B5 — Source-binding integrity defects (`source-bindings.toml`) and missing CC BY-SA attributions
1. **Restricted HTML artifact bound for St. Robert Bellarmine (`research/source-bindings.toml:564`):**
   - Binds `artifact.robert-bellarmine.commentary-on-the-book-of-psalms.2026-09-05-osullivan-ecatholic2000.full-text-html-c74854f0`, which has `storage = "restricted"` / `rights_status = "unresolved"` and **no local payload** (`tools/tpt check-content-preflight` explicitly flagged `1 of them restricted`), yet claims `states = ["cataloged", "acquired", "inspected", "verified"]`. A tracked `public-domain` text artifact (`historical-text-357551e1`) exists in the exact same edition directory and should have been bound and read instead.
2. **Remote OCR-XML artifact bound for Pustet 1862 (`research/source-bindings.toml:109`):**
   - Binds `artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.ia-djvu-xml-16a96a03`, which has `storage = "remote"` and **no local payload**, and whose own `artifact.toml` warns against using its OCR for chant wording — yet claims `states = ["cataloged", "acquired", "inspected", "verified"]` while `propers/verified.md:14` claims `"Verified across tracked public-domain Pustet Ratisbon 1862 (pp. 16–20)"`. Rebind to the tracked 2.5 MB `public-domain` text artifact `missale-romanum-1862-text-f34bc7cf` (which we verified matches all 20 scriptural Latin propers cleanly).
3. **Missing required CC BY-SA attribution credits in reader-facing `References` (`10-references.tex`, `15-concise-apparatus.tex`, `21-homily-note.tex`):**
   - **St. Gregory the Great, *Homiliae in Evangelia* (Latin Wikisource, CC BY-SA 3.0):** The bound `artifact.toml` requires crediting **contributor `Mizardellorsa`**, which is missing in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex` (the exact defect remediated as `B1` in `04-fourth-sunday-of-advent`).
   - **St. Jerome, *Commentarii in Zachariam* (CC BY-SA 4.0):** The bound `artifact.toml` credits the **University of Leipzig / Open Greek and Latin PL digital corpus** (via Sophia Scriptura), omitted in `10-references.tex` and `15-concise-apparatus.tex`.
4. **Unbound canonical authorities cited in text:**
   - The leaf cites **1917 CIC c. 1252 §4** (`research/context.md:8`), Friday abstinence law, and trination (**1917 CIC c. 806 §1**, needed to fix `B1`), plus 2026 universal law (**1983 CIC c. 1251**, `I1`). Both Codes have registered tracked passages under `src/sources/works/catholic-church/` that should be explicitly bound in `research/source-bindings.toml` and `research/source-dispositions.toml`.

- **Remediation:** Rebind Bellarmine to `historical-text-357551e1` and Pustet 1862 to `missale-romanum-1862-text-f34bc7cf`; bind the relevant `1917 CIC` (`c. 806 §1`, `c. 1252 §4`) and `1983 CIC` (`c. 1251`) passages; add `Mizardellorsa` and `University of Leipzig / Open Greek and Latin` credits across `10`, `15`, and `21`; resync `research/source-dispositions.toml` `binding_sha256` hashes and re-run `tools/tpt check-content-preflight`.

---

### B6 — Concise Study (`synthesis.tex`) pagination overflow, non-interleaved commentary, and unverified PDF claim in `web-edition.toml`
1. **Physical Page 2 overflow violating `interpretive-pagination-v1`:**
   - `proper-components.toml` declares `presentation_contract = "interpretive-pagination-v1"`, which requires `Scriptural Date and Location` to fit cleanly on **physical page 2**, `Themes and Movement` on **physical pages 3–4**, and `Comparative Commentary` to begin on **physical page 5**, within a **10–12 physical page total (~3,200–4,500 words)** (`guidance/liturgy/propers-three-documents.md`).
   - However, `research/chronology-table.tex` contains **68 orientation rows and 28 midrules** (nearly 4× the 18 rows of `04-fourth-sunday-of-advent`), which physically spans ~2.5–3.5 pages and blows every page anchor in `synthesis.tex`.
   - Furthermore, `synthesis.tex` renders **6,321 words** (5,081 authored + table) — over **1,800 words above** the 4,500-word ceiling, pushing total length to ~14–16+ pages.
2. **Unverified PDF claim in `web-edition.toml` (lines 11, 16, 21):**
   - All three edition entries assert `"audit against TeX sources and compiled PDFs"`, yet `build/gemini/liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord/` does not exist (no PDFs or `.aux` files were built and `tools/tpt check-proper-components --aux` was never passed). Recording an audit against non-existent compiled PDFs is a verification-integrity failure.
3. **Concise Study commentary fails to interleave (`sections/14-concise-commentary.tex`):**
   - Under `guidance/liturgy/propers-three-documents.md` (§ "The concise study"), `14-concise-commentary.tex` must **interleave** the four interpretive readings around shared questions of the feast rather than re-summarizing Lane I, then Lane II, then Lane III, then Lane IV in sequential blocks. Currently its four subsections (`lines 7, 17, 27, 37`) simply repeat the four lanes in strict 1–2–3–4 order.

- **Remediation:** Curate `research/chronology-table.tex` for the Concise Study (grouping or consolidating repeated psalm/Gospel verse clusters under the feast's shared chronology rules so `Scriptural Date and Location` fits cleanly on physical page 2); rewrite `14-concise-commentary.tex` as tightly interleaved cross-proper questions comparing the four traditions side by side while trimming `11`–`15` into the ~3,200–4,500 word / 10–12 physical page budget; compile all three PDFs via `tools/print-document`, verify `tools/tpt check-proper-components --aux` on actual `.aux` page numbers, visually inspect the rendered pages, and update `web-edition.toml` truthfully afterwards.

---

### B7 — Editorial self-narration, internal repository/audit vocabulary leakage, and unsupported compiler-intent claims
Reader-facing `.tex` sections leak internal repository, audit, and editorial-production mechanics (`guidance/editorial.md` § "A screen finds some of this"):

- `sections/02-appointed-text.tex:4`: `"the tracked pre-1931 Missals"` — `tracked` is Git/repository jargon; write `"pre-1931 Roman Missals (Ratisbon 1862 and Tours 1922)"`.
- `sections/07-lane-three-stations-and-threefold-nativity.tex:35`: `"checked text"` printed verbatim in body prose!
- `sections/09-scope.tex:8`: `"fresh direct inspection of the remote 1962 facsimile images for the twenty scriptural bodies was not re-run in this session."` — exposes session/storage workflow mechanics (`remote`, `re-run in this session`) in a reader appendix. State edition-level provenance plainly in book language.
- `sections/04-lane-eternal-generation-and-logos.tex:6`, `05-lane-manger-bread-and-sacred-exchange.tex:6`, `06-lane-grace-regeneration-and-shepherds-watch.tex:6`: explicitly label the editor's own synthesis in body prose (`"is a deliberate synthesis"`, `"is an editorial synthesis"`). Disclose scope cleanly without self-narrating editorial synthesis; move any provenance boundary to `09-scope.tex`.
- `sections/03-detailed-commentary.tex:4`: `"conduct the parish through a deliberate liturgical progression"` — unsupported compiler-intent claim (`deliberate`). Describe the actual movement of the three Masses without claiming what an unnamed medieval compiler intended.

---

### B8 — Pervasive plain-prose and editorial-register defects
Across all three editions, prose repeatedly trips explicit bans in `guidance/editorial.md` (§ "Say what the texts say, plainly"):

1. **Banned text-as-agent `answers`/`answered`/`answering`/`replies` (11 instances):**
   - `sections/01-opening.tex:47` (`answered by`); `03-detailed-commentary.tex:14` (`answered by`), `:24` (`replies`), `:40` (`answers`), `:42` (`answers`), `:50` (`answering`); `04-lane-eternal-generation-and-logos.tex:18` (`answers`); `05-lane-manger-bread-and-sacred-exchange.tex:26` (`answers`); `13-concise-themes.tex:17` (`answered by`), `:23` (`answered by`). *(Note: `07:21` "He answers" and `14:11` "Augustine answers" have personal subjects and are fine.)*
2. **Lectern imperatives, AI clichés, asserted significance, maxim closers, and editorial exclamation points:**
   - Lectern imperative in commentary: `Notice how` (`03:42`).
   - AI-cliché & meta-narrative vocabulary: `arc` (`01:6`, `04:30`, `21:10`), `weaves`/`weaving` (`03:24`, `06:6`, `21:6`), `hinge` (`03:48`), `crowns`/`seals` (`03:52`, `04:26`, `13:27`, `14:13`, `21:10`), `thunderous` (`03:48`, `04:4`), `unforgettable` (`03:18`, `14:23, 31`), unmotivated `not merely` (`03:52`, `05:32`, `06:12`, `20:15`).
   - Chiasmic/aphoristic maxim closers: `05:32` (`"The crib of Bethlehem is already the altar of the Church, and the altar of the Church is Bethlehem renewed."`), `06:16` (`"Grace precedes works as root precedes fruit."`).
   - Editorial exclamation points in scholarly prose: `03:44` (`Alleluia!`), `07:4` (`broad daylight!`). *(Note: `06:14` `"Strange!"` is inside a verbatim Chrysostom quote and stays.)*

- **Remediation:** Sweep `01`, `03`–`08`, `13`–`14`, and `21` to replace every text-as-agent `answers`/`replies` with concrete liturgical verbs (`follows`, `pairs with`, `echoes`, `responds in the verse`), eliminate lectern imperatives and banned clichés, remove editorial exclamation marks, and replace closing aphorisms with concrete doctrinal or liturgical conclusions.

---

### B9 — Homily craft defects (`sections/20-homily.tex`)
Read aloud in spirit, `sections/20-homily.tex` has real strengths: its spoken length (**1,588 words**, ~12 min at 130 wpm) sits comfortably inside the 1,300–1,700 word target, its imagery (Bethlehem as House of Bread, shepherds' vigilance, Mary pondering) is warm and concrete, and it stays firmly grounded in the 1962 Christmas propers. However, it fails four explicit preaching rules in `guidance/liturgy/propers-three-documents.md` (§ "The homily"):

1. **Five lectern imperatives:** `Yet look closely` (L5), `And look at` (L11), `Look at what follows` (L13), `Notice that` (L17), `Look at the shepherds` (L21).
2. **Guided-tour three-Mass lecture structure & syllabus preview:** Paragraph 2 (`L5`) announces a three-point syllabus (`"At midnight... at dawn... by day... If we walk all three steps today"`), and subsequent paragraphs march through Missal cues sequentially (`"At midnight..."` L7, `"right before the Gospel"` L9, `"over the bread and wine at Midnight Mass"` L15, `"at the Dawn Mass"` L15, `"First, at Midnight..."` L17, `"Then, at Dawn..."` L19, `"the Dawn Collect"` L19, `"at Dawn... commemorated right inside the Dawn Mass"` L21, `"Finally, in the full light of Day... the final prayer of Christmas Day"` L23). A parish congregation hears one Mass at a time; a preachable homily integrates the three-Mass mystery organically into a single movement of proclamation and worship rather than reciting a liturgical itinerary.
3. **Factual and textual errors carried straight into the pulpit:** Repeats the `B3` Gregory error (`"Abraham or Lot"` / `"Apoc. 19:10"`, L13) and the `B2` modernized Leo quote (`"Christian, remember your dignity!"`, L25).
4. **Stock closing call + four stacked imperatives (`L25`):** Opens the closing with a banned stock phrase (`"Take St. Leo the Great's Christmas call home with you today..."`) and stacks four separate pastoral assignments (`"Do not drag..."`, `"Make room..."`, `"Come to this altar..."`, plus the tacked-on one-sentence St. Anastasia moral at L21). Also includes unmotivated `"not merely"` and an aphoristic closer in L15.

- **Remediation:** Recast `sections/20-homily.tex` to strip all five lectern imperatives and sequential Missal-tour cues, fix the Gregory (Lot & Joshua / Apoc. 22:9) and Leo (Feltoe verbatim or clean indirect speech) references, integrate St. Anastasia naturally (or drop the tacked-on sentence), and land on **one** concrete, text-earned response for an adult parishioner at Christmas Mass. Update `sections/21-homily-note.tex` spoken word count and reading time afterward.

---

## Important Findings (`I1`–`I6`)

### I1 — Canon-law precision & rank terminology for Friday abstinence (Friday, 25 December 2026)
- **Locations:** `sections/01-opening.tex:4` (`"the solemnity dispenses the ordinary Friday law of abstinence"`), `07-lane-three-stations-and-threefold-nativity.tex:37`, `09-scope.tex:6`, `11-concise-inventory.tex:4`, `13-concise-themes.tex:5`, `14-concise-commentary.tex:5` (`one solemnity`), `15-concise-apparatus.tex:6`, `21-homily-note.tex:4`, `research/context.md:8`.
- **Issue:** First, calling Christmas `"the solemnity"` in `01-opening.tex:4` imports a postconciliar / 1983 CIC rank term into a 1962 *Missale Romanum* rubric summary (where Christmas is a **feast of the first class**, *festum I classis*). Second, under `guidance/editorial.md`, canon-law statements for 2026 must distinguish **1962-era law** from **present universal law in 2026** and use exact canonical verbs:
  - Under **1917 CIC c. 1252 §4**, the law of Friday abstinence **ceases** (*cessat* — technically cessation of law rather than a dispensation) on Sundays and holy days of precept outside Lent (Christmas being a holy day of precept, `1917 CIC c. 1247 §1`).
  - Under **present universal law in 2026 (1983 CIC c. 1251)**, Friday abstinence does not bind when a **solemnity** falls on a Friday (Christmas is a solemnity under the 1983 Code).
- **Remediation:** State both codes cleanly (e.g., *"Because 25 December falls on a Friday in 2026, Friday abstinence ceases under both the 1962-era discipline for a holy day of precept (1917 CIC c. 1252 §4) and present universal law for a solemnity (1983 CIC c. 1251)"*) and avoid unqualified `"the solemnity"` as a 1962 liturgical rank in `01-opening.tex:4`.

### I2 — Two rubrical slips on 27 December 2026 and "Blessed Pope John XXIII"
- **Locations:** `research/context.md:35, 46`; `sections/07-lane-three-stations-and-threefold-nativity.tex:37`; `sections/09-scope.tex:6`.
- **Issues:**
  1. `research/context.md:35` refers to **`Blessed Pope John XXIII`** — he was canonized **Saint John XXIII** on 27 April 2014 (already correctly called `Pope St. John XXIII` in `01:4`, `09:6`, `15:6`).
  2. `research/context.md:46` attributes the 27 December 2026 collision (Sunday within the Octave vs. St. John the Evangelist) to **`1960/1962 concurrence rules`**. Concurrence (`RG 103–105`) governs **Vespers** of successive days, never Mass! Same-day collisions at Mass are governed by **occurrence rules** (`RG 91–92`, `107–108`, `111 b`).
  3. `research/context.md:46`, `07:37`, and `09:6` say St. John is commemorated `"at Low Mass"` / `"at Low Mass only"`. Under **`RG 108`**, a privileged commemoration occurring on a Second-Class Sunday is made at **all Low Masses and in Conventual Mass** (omitted only in non-conventual Sung Masses).
- **Remediation:** Change `"Blessed Pope John XXIII"` to `"Pope St. John XXIII"`, change `"concurrence"` to `"occurrence"`, and write `"at Low and Conventual Masses"` (or `"at Low Mass and Conventual Mass, RG 108"`).

### I3 — Unexpanded abbreviations on first use in independent editions
- **Locations:**
  - `sections/11-concise-inventory.tex:4` uses **`RGMR`** on Page 1 before `sections/13-concise-themes.tex:5` expands it on Page 3.
  - `sections/11-concise-inventory.tex:13` and `sections/01-opening.tex:47` use **`LXX`** without expanding `"Septuagint (LXX)"` on first use in either edition.
  - `sections/21-homily-note.tex:12` uses **`17 U.S.C. § 103(b)`** unexpanded (contrast `09-scope.tex:8`, which properly writes `"United States copyright law (17 U.S.C. § 103(b))"`).
- **Remediation:** Expand every abbreviation on first occurrence within each standalone document (`main.tex`, `synthesis.tex`, `homily.tex`).

### I4 — Concise Inventory (`sections/11-concise-inventory.tex`) omits individual proper names and collapses Dawn Alleluia/Offertory
- **Location:** `sections/11-concise-inventory.tex:8-15`.
- **Issue:** Collapsing all 33 propers into 9 summary rows (`Night Chants`, `Dawn Chants`, `Day Chants`, etc.) omits individual proper names (`Introit`, `Gradual`, `Alleluia`, `Offertory`, `Communion`), drops the **`Luke 1:33`** clause from the Dawn Introit citation (`Is. 9:2, 6` only), and merges the Dawn Alleluia (`Ps. 92:1`) and Dawn Offertory (`Ps. 92:1–2`) into a single `Ps. 92:1--2`, making it impossible for a Concise Study reader to distinguish all five chants per Mass.
- **Remediation:** List each proper distinctly inside compact labeled cells (e.g., `Intr. Is. 9:2, 6; Lk. 1:33; Ps. 92:1` | `Grad. Ps. 117:26, 27, 23` | `All. Ps. 92:1` | `Off. Ps. 92:1–2` | `Comm. Zach. 9:9`) so Page 1 remains a crisp, complete 33-element inventory fitting on Physical Page 1.

### I5 — `research/source-dispositions.toml:761-762` misclassifies William Durandus as `not-commentary`
- **Location:** `research/source-dispositions.toml:755-762`.
- **Issue:** Bl. Schuster (`L735`) and Dom Guéranger (`L748`) are properly classified `relationship = "liturgical-commentary"` (`disposition = "deferred"`), while William Durandus's *Rationale divinorum officiorum* (`L761-762`) is classified `relationship = "not-commentary"` / `disposition = "not-commentary"`. `guidance/liturgy/propers-three-documents.md` explicitly defines Durandus alongside Schuster and Guéranger as a liturgical commentator.
- **Remediation:** Update `durandus-rationale-book-vi-cap-xiii` to `relationship = "liturgical-commentary"` and `disposition = "deferred"` (matching Schuster and Guéranger), with an accurate reason note.

### I6 — Mixed biblical book-naming conventions across the leaf
- **Locations:** Throughout `01`, `03`–`08`, `11`, `13`–`15`, `20`–`21`.
- **Issue:** Uses Douay–Rheims/Vulgate names **`Zacharias`**, **`2 Kings`**, and **`Apoc.`** alongside Hebrew/modern **`Isaiah`** (instead of Douay–Rheims **`Isaias`**), even when quoting Douay–Rheims directly.
- **Remediation:** Standardize consistently to Douay–Rheims (`Isaias`, `Zacharias`, `2 Kings`, `Apocalypse`) throughout — or adopt modern names uniformly with a single orientation note — rather than mixing systems in adjacent sentences.

---

## Minor / Polish Items (`M1`–`M8`)

1. **M1 — Cummiskey Nativity Preface page span (`propers/verified.md:19`):** Cites `pp. xxix–xxx`, whereas `02:299`, `09:8`, `10:9`, and `15:18` accurately cite `pp. xxviii--xxx` (*"It is truly meet..."* begins on p. xxviii). Align `propers/verified.md:19` to `pp. xxviii–xxx`.
2. **M2 — Stale section number in `research/scope.md:22, 27`:** Cites Augustine *Enarr. in Ps.* 109 as `§§ 1–14` and `§ 14`, whereas all `.tex` files and `source-bindings.toml:493` correctly cite **`§ 10`**. Align `research/scope.md`.
3. **M3 — Misplaced antithesis in `research/interpretations.md:13` and `research/source-bindings.toml:503`:** Both ascribe `"born of the Father without mother, born of a mother without father"` to Augustine *Sermones* 185.1 & 191.1. Neither bound sermon contains that exact antithesis (it belongs to *Sermones* 184, 190, and 196); it did not leak into `.tex`, so simply trim the note in those two research files.
4. **M4 — Silent omission of translator bracket inside Aquinas quote (`sections/07-lane-three-stations-and-threefold-nativity.tex:23`):** Verbatim English Dominican *ST* III, q. 83, a. 2, ad 2 reads `"as the day-star in our [Vulg.: 'your'] hearts"`; `07:23` drops `[Vulg.: 'your']` silently. Restore the bracket or quote the shorter clause cleanly.
5. **M5 — Truncated sentence without ellipsis in Augustine Ps. 109 quote (`sections/04-lane-eternal-generation-and-logos.tex:12`):** Ends `"from My very substance."` without marking the omitted clause `; this is the meaning of "from the womb"` present in NPNF1 Vol. 8. Add `\dots` or include the closing clause.
6. **M6 — Sophia Scriptura URL consistency (`10-references.tex:11, 12, 16`; `15-concise-apparatus.tex:19, 20, 23`; `21-homily-note.tex:23, 27`):** Links use `/read/` subpaths (matching `artifact.toml` `source_url`), while `04-fourth-sunday-of-advent` uses the root work URLs (matching `edition.toml`). Both resolve; unify if desired for corpus uniformity.
7. **M7 — Explicit rubric citations for Gospel and Creed genuflections (`sections/01-opening.tex:4`):** Once `RGMR 518 b` is removed from trination (`B1`), cite **`RGMR 518 b`** accurately for the *Et incarnatus est* genuflection in all three Masses and **`RGMR 522 b`** (with Missal rubric *Hic genuflectitur*) for the Day Gospel genuflection at *Et Verbum caro factum est*.
8. **M8 — Register polish (`sections/05:32`, `sections/20-homily.tex:7`):** In `05:32`, trim the brief closing mini-sweep of Secrets and Postcommunions so the section ends cleanly on St. Leo/Eucharistic exchange; in `20-homily.tex:7`, `"before a single galaxy turned in space"` sits abruptly next to St. Augustine's patristic voice — `"before the morning star was lit, before a single star was set in the sky"` keeps the register seamless.

---

## What Passed Verification (Confirmed Strengths)

- **Complete 33-element 1962 three-Mass proper corpus:** Every Latin composed oration (9 principal prayers + 3 St. Anastasia prayers + Day Alleluia *Dies sanctificatus*) matches `src/sources/calendars/roman-1962/propers.yaml` verbatim. Every one of the 20 scriptural Latin propers — including Roman Psalter / Old Latin / Septuagint liturgical variants (`Puer natus est`, `magni consilii Angelus`, `Exsulta satis`, `cujus regni non erit finis`, `Viderunt omnes fines terrae`, `Tui sunt caeli`, and Clementine Luke 2:7 `eis`) — matches tracked Pustet 1862 (`missale-romanum-1862-text-f34bc7cf`) and Clementine Vulgate TSVs accurately.
- **Public-domain English propers & Ordinary texts:** All 7 continuous Douay–Rheims readings (`Tit. 2:11–15`, `Lk. 2:1–14`, `Tit. 3:4–7`, `Lk. 2:15–20`, `Heb. 1:1–12`, `Jn. 1:1–14`, `Zach. 9:9`) match Challoner TSVs verbatim; all 10 Lasance/Walsh 1945 English prayers + Day Alleluia match `roman-1962-proper-translations-v1.toml` verbatim; Cummiskey 1861 (`Dawn Secret`, `Dawn Postcommunion`, `Nativity Preface`) and Lefebvre 1925 (`Communicantes`) match their bound TSV artifacts verbatim.
- **1962 Christmas liturgy & historical stational data:** The three Roman stations (*S. Maria Maggiore ad Praesepe*, *S. Anastasia*, *S. Maria Maggiore*), St. Gregory VII's transfer of the Day station from St. Peter's to St. Mary Major (verified in Schuster Vol. 1, p. 372), the *Communicantes* Midnight vs. Dawn/Day distinction (*noctem sacratissimam* vs. *diem sacratissimum*), the 13 November 1962 St. Joseph insertion (*AAS* 54 [1962], p. 873, effective 8 December 1962), the obligatory Commemoration of St. Anastasia even at Sung Mass, the Nativity Preface ending *cum Thronis et Dominationibus*, and Durandus *Rationale* VI.13 §§ 17–24 (Lyon 1612, pp. 176–177) all check out cleanly.
- **Verified patristic witnesses & author standing:** St. Augustine *Sermones* 185.1 & 191.1 (PL 38 cols. 997–998, 1009–1010), St. John Chrysostom *Homilies on Titus* V & *Hebrews* II, St. Ambrose *Expositio in Lucam* II §§ 50, 53–54, and author-standing designations against `author-standing-v1.toml` (including Bl. Schuster, St. Bede, St. Robert Bellarmine, and William Durandus without honorific) are accurate.
- **Zero postconciliar cross-contamination:** Zero Novus Ordo readings (`Is. 52:7–10`, `Is. 62:11–12`, `Heb. 1:1–6`, `Jn. 1:1–18`), Lectionary 14–16 identifiers, or postconciliar Mass-part names appear anywhere in the leaf.
- **Theological scope of the Expansive Study (`04`–`08`):** Unlike many single-Mass treatments, all four interpretive lanes and `08-comparison.tex` genuinely draw together all three Christmas Masses across distinct patristic, scholastic, and liturgical-historical lines; once the textual, rubrical, citation, and prose defects (`B1`–`B8`) are corrected, the theological architecture will be genuinely strong.
