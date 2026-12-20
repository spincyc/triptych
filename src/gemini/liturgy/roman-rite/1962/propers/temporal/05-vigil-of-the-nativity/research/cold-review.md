# Independent Blind-Reader Cold Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/05-vigil-of-the-nativity` (`en-US`, Google Gemini)
- **Liturgical occasion:** Vigil of the Nativity of the Lord (*In vigilia Nativitatis Domini*, *I classis*, *Statio ad S. Mariam maiorem*), Thursday, 24 December 2026 (1962 *Missale Romanum*)
- **Review date:** 2026-12-20
- **Reviewer role:** Independent blind-reader cold reviewer
- **Overall cold-review verdict:** `BLOCKING REMEDIATIONS REQUIRED` (**6 Blocking findings `B1`–`B6`**, **4 Important findings `I1`–`I4`**, **8 Minor / Polish items `M1`–`M8`**)

---

## Executive Rubric Summary

| Rubric | Verdict | Summary of What Was Checked |
|---|---|---|
| **1. 1962 Liturgical & Rubrical Accuracy (Thu 24 Dec 2026)** | **PASS WITH IMPORTANT REMEDIATIONS (`I1`)** | Verified all 1962 rubrics against tracked *Codex rubricarum* (`AAS 52 [1960]`), `Instructio de musica sacra` (`AAS 50 [1958]`), `src/sources/calendars/roman-1962/propers.yaml`, `rubrics.yaml`, `roman-1962-ordo-missae-v1.toml`, and `missal-expected-targets-v1.toml`. Core weekday/Sunday conditional handling (*Alleluia Crastina die* omitted without Tract, no *Credo*, Common Preface vs. Sunday Trinity Preface, violet, no *Gloria*, single oration triad, Advent closing at None, St. Mary Major station) is accurate and free of postconciliar contamination (`Is 62`, `Acts 13`, postconciliar titles/lectionary terms: 0 hits). Two imprecise rubric citations require repair (`I1`). |
| **2. Source Fidelity & Rights (`public-domain` Latin + English + Patristic / Sacramentary Witnesses)** | **FAIL (`B1`–`B4`, `I2`–`I3`)** | Verified all 10 proper Latin texts, Common Preface Latin, Challoner Douay–Rheims verses, Lasance 1945/1946 English texts, all 57 bindings' license/URL records, `author-standing-v1.toml`, and direct primary artifacts for all 15 cited patristic/scholastic/liturgical witnesses and 3 early sacramentaries. `02-appointed-text.tex` and all 10 CC BY-SA 4.0 / CC0 1.0 electronic-edition attributions are solid, **but** blocking defects were found: a rewritten/composite Collect quoted in `07`, `13`, `20` and misattributed to Lasance (`B1`), systematic misattribution of Chrysostom's *Homilies on Romans* `Homily I` to `Homily II` and wrong Catena passage IDs for Jerome *In Matthaeum* (`B2`), unbound/omitted NPNF8 witness for Augustine Ps. 67 plus Origen censure misstatement contradicting `author-standing-v1.toml` (`B3`), and factual errors in Veronese/Gelasian Latin quotes, Veronese page numbers, and `09-scope.tex` Lasance endings (`B4`). |
| **3. Theological Depth, Voice, Register & Cross-Document Coherence** | **FAIL (`B5`–`B6`, `I4`)** | All four interpretive lanes ask genuinely distinct exegetical questions and carry rich patristic/scholastic/liturgical depth; automated `house-voice`, `structural-meta-labels`, `references-used`, `chronology-*`, `check-proper-components`, and `check-proper-identity` passed (homily spoken count verified at 1,495 words). **However**, all four lanes close with forbidden ten-proper certification roll calls alongside audit-jargon leakage, repeated body self-narration, and lectern imperatives (`B5`), and `sections/20-homily.tex` suffers from lectern imperatives, guided-tour liturgical cues, a rapid-fire late-homily proper procession, and four stacked closing exhortations (`B6`). Compiled PDFs / `.aux` pagination proofs were not present in `build/` to verify `interpretive-pagination-v1` (`I4`). |

---

## Blocking Findings (`B1`–`B6`)

### B1 — Fabricated / composite English Collect printed in quotation marks across all three editions (`07`, `13`, `20`) and falsely attributed to Lasance 1945, plus unattributed composed translations quoted in `20-homily.tex`
- **Locations:**
  - `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:24`
  - `sections/13-concise-themes.tex:11`
  - `sections/20-homily.tex:1, 19, 25`
  - `sections/21-homily-note.tex:12`
- **Evidence:**
  1. Verified Lasance and Walsh 1945 Collect (`src/sources/works/francis-xavier-lasance/the-new-roman-missal/editions/benziger-revised-1945/artifacts/resume-orations-remaining-strict12-a160a2e7/english.tsv:13`, printed accurately in `sections/02-appointed-text.tex:27`) reads:
     > `"O God, Who dost gladden us year by year with the expectation of our redemption, grant that we, who now with joy receive Thine only begotten Son as our Redeemer, may behold Him also without fear, when He cometh as our judge, our Lord Jesus Christ. Who with thee."`
  2. Yet `sections/13-concise-themes.tex:11` and `sections/20-homily.tex:1` quote a silently rewritten composite version:
     > `"O God, Who dost gladden us year by year with the expectation of our redemption, grant that we who joyfully receive Thy only-begotten Son as our Redeemer, may also without fear behold Him coming as our Judge."`
     And `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:24` repeats the altered second half verbatim in quotation marks (`"that we who joyfully receive Thy only-begotten Son as our Redeemer, may also without fear behold Him coming as our Judge."`). Worse, `sections/21-homily-note.tex:12` explicitly asserts that `"the Collect follows Lasance and Walsh, The New Roman Missal (rev. 1945, p. 133)"`. Under `guidance/liturgy/roman-1962-propers.md` and `guidance/editorial.md`, English for vocal prayers is never composed, adapted, or paraphrased inside quotation marks.
  3. Similarly, `sections/20-homily.tex:1, 19` quotes `"This day you shall know that the Lord will come, and save us: and in the morning you shall see his glory."` and `sections/20-homily.tex:25` quotes `"the glory of the Lord shall be revealed: and all flesh shall see the salvation of our God"` as direct Scripture quotations, while `sections/21-homily-note.tex:12` claims `"Scripture English follows the public-domain Douay--Rheims Bible (Challoner revision, Vulgate psalm numbering)"`. Neither string is Douay–Rheims (Challoner Ex. 16:6–7 reads `"In the evening you shall know that the Lord hath brought you forth out of the land of Egypt: And in the morning you shall see the glory of the Lord"`, and Is. 40:5 reads `"And the glory of the Lord shall be revealed, and all flesh together shall see, that the mouth of the Lord hath spoken"`).
- **Required remediation:**
  - Replace the rewritten Collect quotations in `07:24`, `13:11`, and `20:1` with the exact verbatim Lasance 1945 wording (`"...grant that we, who now with joy receive Thine only begotten Son as our Redeemer, may behold Him also without fear, when He cometh as our judge..."`).
  - In `20-homily.tex` (and `21-homily-note.tex`), either paraphrase the adapted Introit and Septuagint Communion in the preacher's plain prose without quotation marks (quoting Challoner Douay–Rheims verbatim where quotation marks are used, e.g., Luke 3:6 `"and all flesh shall see the salvation of God"`), or verify and bind a registered public-domain hand-missal English witness (such as Lasance 1945/1946) and disclose its exact provenance in `21-homily-note.tex`.

### B2 — Systematic misattribution of St. John Chrysostom's *Homilies on Romans* (`Homily II` cited where every passage stands in `Homily I`) and wrong Catena passage IDs for St. Jerome *In Matthaeum*
- **Locations:**
  - `sections/03-detailed-commentary.tex:24`
  - `sections/05-lane-son-of-david-and-power-of-resurrection.tex:8, 25, 46`
  - `sections/08-comparison.tex:14, 31`
  - `sections/10-references.tex:31`
  - `sections/14-concise-commentary.tex:25, 67`
  - `sections/15-concise-apparatus.tex:24`
  - `sections/21-homily-note.tex:6, 29`
  - `research/scope.md:8`, `research/interpretations.md:27`, `research/source-bindings.toml:325`, `research/source-dispositions.toml:400, 436`
- **Evidence:**
  1. Direct inspection of the bound Greek passages in `src/sources/works/john-chrysostom/homilies-on-romans/editions/2026-sophia-scriptura-pg60-greek/passages/` confirms that **`homily-01.toml` (Homily I)** expounds **Rom. 1:1–7** in full — including `servus`/`vocatus` (vv. 1–2), `"Τί ποιεῖς, ὦ Παῦλε;"` (v. 3), `Τοῦ ὁρισθέντος` and all five proofs of Christ's divine Sonship (v. 4), AND Paul humbling imperial Rome by numbering Romans alongside Scythians and Thracians (`μετὰ Σκυθῶν καὶ Θρᾳκῶν`, vv. 5–6). **`homily-02.toml` (Homily II)** expounds **Rom. 1:8–17**, which lies completely outside this Vigil's Epistle and is never substantively used. Yet `05:25, 46`, `08:31`, and `14:25` explicitly cite **`Homily II on Romans`** for the five proofs of `horisthentos` and the humbling of Rome, and every bibliography/audit file cites `Homilies I–II` / `homily-02`.
  2. In `research/source-dispositions.toml:400`, St. Jerome's *Commentarii in Matthaeum* is admitted under `passage_ids = ["...liber-1-18", "...liber-1-19", "...liber-1-20", "...liber-1-21"]`. Direct inspection of those four TOML files proves they are Book 1 **Pericopes 18–21** (Matt. 6:25–7:23: Trust in Divine Providence, Judging Others, False Prophets), not Matt. 1:18–21. Jerome's actual commentary on Matt. 1:17–25 is **`passage.jerome.commentariorum-in-evangelium-matthaei.2026-sophia-scriptura-pl26-latin.liber-1-2`** (`PL 26:23c–26a`).
- **Required remediation:**
  - Correct every `Homily II on Romans` and `Homilies I–II` reference across `03`, `05`, `08`, `10`, `14`, `15`, `21`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml` (`loci = ["1"]`), and `research/source-dispositions.toml` (drop `homily-02`) to **`Homily I on Romans`** (PG 60).
  - Replace `liber-1-18`..`liber-1-21` in `research/source-dispositions.toml:400` with `["passage.jerome.commentariorum-in-evangelium-matthaei.2026-sophia-scriptura-pl26-latin.liber-1-2"]` and update `research/source-bindings.toml` locus to `liber-1.2` (`PL 26:23c–26a`).

### B3 — Unbound / wrongly cited edition for St. Augustine on Psalm 67 [68] (omitted by NPNF1 Vol. 8), plus Origen censure misstatement contradicting `author-standing-v1.toml` and wrong Origen chapter (`§ 4` vs. `§ 5`)
- **Locations:**
  - `sections/03-detailed-commentary.tex:28`
  - `sections/05-lane-son-of-david-and-power-of-resurrection.tex:8, 25, 26`
  - `sections/08-comparison.tex:14, 31`
  - `sections/09-scope.tex:33`
  - `sections/10-references.tex:26, 43`
  - `sections/14-concise-commentary.tex:25, 26`
  - `sections/15-concise-apparatus.tex:19, 31`
  - `research/source-bindings.toml:382, 418`, `research/source-dispositions.toml:512`
- **Evidence:**
  1. **St. Augustine, *Enarr. in Ps.* 67 [68] on Rom. 1:3–4 (`unus atque idem`):** `03:28`, `05:26`, `10:26`, `14:26`, `15:19`, and `research/source-bindings.toml:382` (`loci = ["23.1-10", "67.1", "79.2-4"]`) attribute this point — including the Latin quote `unus atque idem` at `05:26` — solely to `Nicene and Post-Nicene Fathers, Series I, Vol. 8` (`ccel-npnf108-text-d6841950`). Direct inspection of `ccel-npnf108-text-d6841950/source.txt` proves that the Oxford/NPNF translation **abridges and omits the entire Rom. 1:3–4 sentence with an ellipsis** (`In the New Testament such expressions are most difficult to find. [2735] ...`). The actual passage stands in **Ps. 67 [68], § 18** (not `67.1`) in the tracked Latin Migne PL 36 witness (`artifact.augustine.enarrationes-in-psalmos.latin-migne-corpus-corporum-wikisource-web-2026-09-05.wikisource-part-7-latin-text`: *"tanquam alius sit Filius Dei qui factus est ex semine David secundum carnem, et alius Jesus Christus Dominus noster, cum sit unus atque idem"*), which is completely absent from `research/source-bindings.toml` and `References`.
  2. **Origen's standing and censure status (`09-scope.tex:33`):** `09-scope.tex:33` asserts flatly that `"certain speculative errors attributed to him were condemned by the Fifth Ecumenical Council (Constantinople II, 553)"`. This directly contradicts `src/sources/inventories/author-standing-v1.toml:883–901`, which records the 400 Council of Alexandria and the 543 local synod of Constantinople under Mennas (following Justinian's edict) and explicitly instructs: `"Prat reports disputed reception of the 553 anathemas; this row does not settle their conciliar status."`
  3. **Origen's chapter citation (`§§ 4–5`) and soul-union clause (`03:28`, `05:25`):** Direct inspection of `1-4.toml` and `1-5.toml` proves that **`1.4` (§ 4)** expounds Rom. 1:2 (containing Origen's speculative discussion of Christ preaching an "eternal Gospel" to the angels), whereas **only `1.5` (§ 5)** expounds Rom. 1:3–4 (`destinatus` vs. `praedestinatus`). Moreover, `03:28` (`"while discussing Christ's human soul united indissolubly with the Word"`) and `05:25` (`"while observing that Jesus' human soul clung so closely to the Lord as to become one spirit of sanctification with him"`) summarize Origen's `anima Iesu` mediation passage in `1.5`, touching directly adjacent to the *De principiis* propositions on Christ's soul censured in 543, when the leaf's own scope rule (`09:33`) restricts Origen strictly to his philological observation on `destinatus`.
- **Required remediation:**
  - Bind `artifact.augustine.enarrationes-in-psalmos.latin-migne-corpus-corporum-wikisource-web-2026-09-05.wikisource-part-7-latin-text` in `research/source-bindings.toml` (with corresponding disposition in `research/source-dispositions.toml`), cite Migne PL 36, *Enarr. in Ps.* 67 [Heb. 68], **§ 18** in `03`, `05`, `10`, `14`, and `15`, and remove the erroneous `67.1` locus from the NPNF8 binding.
  - Revise `09-scope.tex:33` to match `author-standing-v1.toml` faithfully (recording the 400 Council of Alexandria and the 543 local synod of Constantinople under Mennas, noting that the conciliar reception of the 553 anathemas is disputed).
  - Narrow every Origen Rom. 1:3–4 citation across `03`, `05`, `08`, `09`, `10`, `14`, `15`, `source-bindings.toml`, and `source-dispositions.toml` from `§§ 4–5` (`1.4`, `1.5`) to **`Book I, § 5` (`1.5`)**, and drop the `anima Iesu` clause at `03:28` and `05:25` so Origen is cited strictly for his philological distinction between `destinatus` and `praedestinatus`.

### B4 — Factual errors in Veronese and Old Gelasian Latin quotations, Veronese Mass VIII page number, and Lasance abbreviated endings in `09-scope.tex`
- **Locations:**
  - `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:14, 37`
  - `sections/09-scope.tex:20, 24`
  - `sections/10-references.tex:10`
- **Evidence:**
  1. `07:14` (quoting Old Gelasian I.i) and `07:37` (quoting Veronese Section XL, Mass V) both print `Da nobis, quaesumus, omnipotens Deus, ut sicut adoranda Filii tui natalicia praevenimus` — inserting `quaesumus` into both early sacramentaries! Direct inspection of the tracked witnesses proves NEITHER prints `quaesumus`: Veronese reads `Da nobis omp̄ Ds̄ ut sicut adoranda Filii tui natalicia praevenimus` (`nativity-propers-checked-latin-b18f7ad3/text.txt:21`) and Old Gelasian I.i (Wilson 1894, p. 1) reads `Da nobis, omnipotens Deus, ut sicut adoranda Filii tui natalitia praevenimus` (also spelling `natalitia`, not `natalicia`). This directly contradicts `02-appointed-text.tex:88` (`without quaesumus`) and `03-detailed-commentary.tex:64` (`lacking only quaesumus`).
  2. `07:37`, `09:20`, and `10:10` all cite Veronese `Section XL, Masses V and VIII, p. 162`. Direct verification against `nativity-xl-m08-04-oratio.toml` proves Mass V stands on **p. 162** (ll. 18–20), whereas Mass VIII (`Da nobis Dn̄e quaesumus ipsius recensita nativitate vegetari`) stands on **p. 164** (ll. 3–4).
  3. `09-scope.tex:24` states that Lasance and Walsh preserve the abbreviated hand-missal endings `("Through our Lord.", "Through the same.")`. That is factually false (copy-paste residue from Advent IV): none of the Vigil of the Nativity orations ends `"Through our Lord."`; the actual endings verified in `english.tsv` and printed in `02-appointed-text.tex` are **`"Who with thee."`** (Collect), **`"Who with Thee."`** (Secret), and **`"Through the same."`** (Postcommunion).
- **Required remediation:**
  - Remove `quaesumus` from the Old Gelasian I.i (`07:14`, also restoring `natalitia`) and Veronese Mass V (`07:37`) quotations.
  - Correct the Veronese page range in `07:37`, `09:20`, and `10:10` to `Section XL, Mass V, p. 162, and Mass VIII, p. 164`.
  - Correct `09-scope.tex:24` to `("Who with thee.", "Who with Thee.", "Through the same.")`.

### B5 — Forbidden closing ten-proper certification roll calls on ALL FOUR interpretive lanes, plus internal audit/digitization leakage, repeated body self-narration, and register tics
- **Locations:**
  - Closing roll calls: `sections/04-lane-just-joseph-and-virginal-espousal.tex:46`, `sections/05-lane-son-of-david-and-power-of-resurrection.tex:39`, `sections/06-lane-manna-from-heaven-and-eternal-morning.tex:58`, `sections/07-lane-stational-proeorte-and-eucharistic-breath.tex:46`
  - Audit/digitization leakage: `sections/06-lane-manna-from-heaven-and-eternal-morning.tex:10` (`1909 Washbourne checked extracts`), `06:37` (`Washbourne 1909 checked text`), `sections/09-scope.tex:34` (`verified Latin or Greek text`), `09:36` (`Cornelius a Lapide's verified commentaries`), `sections/02-appointed-text.tex:4` (`complete collation details`)
  - Body self-narration: `sections/04-lane-just-joseph-and-virginal-espousal.tex:12, 24, 33, 35`, `sections/05-lane-son-of-david-and-power-of-resurrection.tex:14` (five repetitions of `(in this study's own English of the Latin/Greek, ...)`)
  - Lectern imperatives, text-as-agent `answering`, AI cliché: `sections/03-detailed-commentary.tex:18, 32, 80` (`Notice`), `sections/04-lane-just-joseph-and-virginal-espousal.tex:42` (`answering the Introit's adapted Exodus promise`), `sections/06-lane-manna-from-heaven-and-eternal-morning.tex:37` (`weave this manna theology directly into`)
- **Evidence:**
  - Every single one of the four interpretive lanes concludes with an identical ten-element checklist paragraph asserting unified coverage (`"Viewed from this Gospel center, the rest of the Vigil Mass falls into quiet order. The Introit... the Gradual... the Collect... the Epistle... the Sunday conditional Alleluia... the Secret... the Communion... and the Postcommunion..."` in `04:46`, and matching ten-element sweeps in `05:39`, `06:58`, and `07:46`). `guidance/liturgy/propers-three-documents.md` forbids this explicitly: *"Do not open or close an interpretation by declaring that every element takes its place in one movement, and do not certify coverage with a closing roll call that gives each text a part."*
  - `guidance/editorial.md` forbids internal QA/digitization terms (`checked extracts`, `checked text`, `verified commentaries`, `collation`) on reader-facing surfaces, forbids repeating translation-authorship disclaimers in body prose (*"Who made a translation is recorded once, in the scope appendix or the references"*), and forbids lectern imperatives (`Notice`), text-as-agent `answering`, and `weave` metaphors.
- **Required remediation:**
  - Delete the four ten-proper closing roll-call paragraphs (`04:46`, `05:39`, `06:58`, `07:46`); fold any element that genuinely bears on a lane's argument into the body paragraph where that argument uses it, and let each lane end on its strongest patristic/liturgical conclusion.
  - Replace all audit/digitization terms (`checked extracts`, `checked text`, `verified Latin or Greek text`, `verified commentaries`, `collation details`) with clean book-language prose.
  - Remove all five `(in this study's own English of the Latin/Greek, ...)` parentheticals from `04` and `05` (retaining the clear single disclosure in `09-scope.tex` and `15-concise-apparatus.tex`), replace `Notice` (`03:18, 32, 80`), `answering` (`04:42`), and `weave` (`06:37`) with direct plain-prose statements.

### B6 — Homily craft defects in `sections/20-homily.tex` (lectern imperatives, guided-tour liturgical cues, rapid-fire proper procession, and four stacked closing assignments)
- **Locations:** `sections/20-homily.tex:5, 13, 17, 23, 25, 27`
- **Evidence:**
  - While `sections/20-homily.tex` hits the spoken-word target cleanly (verified mechanically at **1,495 spoken words**, matching `21-homily-note.tex:4`) and has warm, preachable passages (especially Joseph's silence in Nazareth and Bernard's swathing-clothes of poverty), reading it aloud exposes four structural craft defects banned by `guidance/liturgy/propers-three-documents.md` and `guidance/editorial.md`:
    1. **Three lectern imperatives:** `"Listen again to the Gospel:"` (`l. 5`), `"Notice the Name heaven sends down"` (`l. 13`), `"Notice too how St. Paul addresses"` (`l. 17`).
    2. **Guided-tour liturgical cues:** `"of whom our choir sings at the Offertory:"` (`l. 17`), `"In the Gradual we cry"` (`l. 23`).
    3. **Rapid-fire late-homily proper procession (`l. 25`):** Paragraph 13 marches mechanically through three remaining propers in four sentences (`"In the Secret we pray... At Communion Isaiah promises... And after Communion, the Church begs with one vivid Latin word — respirare —"`), sounding like a rubrical checklist rather than continuous proclamation.
    4. **Four stacked closing assignments (`l. 27`):** The closing paragraph stacks four separate instructions in rapid succession — (1) lay down any harsh verdict or lingering bitterness in family or parish, (2) bring what burdens your conscience honestly to Jesus, (3) put away worldly pride, and (4) hold fast to the root of charity and come to the altar. `propers-three-documents.md` directs: *"One practicable response may close the application; it comes from the text and is said once, in ordinary words."*
- **Required remediation:**
  - Strip all three lectern imperatives (`Listen again`, `Notice`) and all guided-tour proper labels (`at the Offertory`, `In the Gradual`, `In the Secret`, `At Communion`, `And after Communion`); let the prayers and chants speak organically within the preaching arc (compare the post-remediation craft of `04-fourth-sunday-of-advent/sections/20-homily.tex`).
  - Unify paragraph 14 around **one** concrete, text-earned pastoral invitation (e.g., keeping St. Joseph's charitable silence and bringing hidden burdens honestly to the Saviour whose Name is Jesus, so we come to this altar to draw fresh breath before Midnight), keeping the total spoken length within 1,300–1,700 words and updating the exact count in `21-homily-note.tex:4`.

---

## Important Findings (`I1`–`I4`)

### I1 — Imprecise 1962 rubric citations (`Instructio de musica sacra` n. 81 a vs. n. 83 c; `RG 109` vs. `RG 30`)
- **Locations:** `sections/09-scope.tex:6, 8, 10`, `sections/15-concise-apparatus.tex:4, 6, 16`, `sections/21-homily-note.tex:4, 20`, `research/context.md:14`, `research/source-bindings.toml:87, 103`
- **Evidence:**
  1. Direct verification of `src/sources/works/holy-see/acta-apostolicae-sedis/editions/1958-acta-aas-050/artifacts/instructio-de-musica-sacra-nn-81-83-checked-text-14343045/instructio-de-musica-sacra-nn-81-83.txt` proves that **`n. 81 a`** states the *prohibition* of the organ and musical instruments during Advent (*a primis Vesperis dominicae primae Adventus usque ad Nonam vigiliae Nativitatis Domini*), whereas **`n. 83 c`** grants the exception permitting organ or harmonium in Mass and Vespers *solummodo ad cantum sustentandum* ("solely to sustain the singing"). Attributing both the prohibition and the vocal-accompaniment permission to `n. 81 a` alone (`09:10`, `research/context.md:14`, `source-bindings.toml:103`) misstates `n. 81 a`.
  2. Direct verification of `rubricae-generales-n-30.txt` and `rubricae-generales-n-109.txt` proves that **`RG 109`** defines the six classes of privileged commemorations, while **`RG 30`** (`Hae vigiliae festis quibuslibet praeferuntur, et nullam admittunt commemorationem`) is the rule that excludes all commemorations on a first-class Vigil (alongside `RG 111 a` and `RG 112 c`). Citing `RG 109` as excluding commemorations (`09:8`, `15:6`, `21:4`, `source-bindings.toml:87`) is imprecise.
- **Recommended remediation:** Bind `passage.acta-papal-archives.aas.050.1958-acta-aas-050.instructio-de-musica-sacra-n-83` and cite **`nn. 81 a, 83 c`** wherever vocal accompaniment is mentioned; cite **`RG 30`** (with `Variationes II.13, IV.18`) for the exclusion of commemorations and extra seasonal orations on 24 December.

### I2 — Wrong Migne PL 24 column range for St. Jerome *In Isaiam* Book XI (`cols. 481–483` vs. `415a–417b`) and raw JSON API URL for Ambrosiaster in `References`
- **Locations:**
  - Jerome columns: `sections/03-detailed-commentary.tex:72`, `sections/06-lane-manna-from-heaven-and-eternal-morning.tex:10, 54`, `sections/10-references.tex:30`, `sections/14-concise-commentary.tex:54`, `sections/15-concise-apparatus.tex:23`, `research/source-bindings.toml:307`
  - Ambrosiaster URL: `sections/10-references.tex:40`, `sections/15-concise-apparatus.tex:28`
- **Evidence:**
  1. In the bound 1845 Migne PL 24 passages (`11-40-3.toml` and `11-40-6.toml`), St. Jerome's commentary on Is. 40:3–6 stands at **`PL 24, cols. 415a–417b`**. The numerals `482` and `483` printed inline in the digitized text belong to Vallarsi's columnation (carried in the 1865 PL reprint), not the 1845 PL 24 edition metadata.
  2. `10-references.tex:40` and `15-concise-apparatus.tex:28` print the raw machine JSON endpoint `https://sophiascriptura.com/data/idx/text/ambrosiaster-romanos.json` instead of the human-readable edition URL documented in `src/sources/works/ambrosiaster/commentarius-in-epistolam-ad-romanos/editions/2026-sophia-scriptura-pl17-latin/edition.toml` (`https://sophiascriptura.com/fathers/ambrosiaster-romanos/`).
- **Recommended remediation:** Cite `PL 24 (1845), cols. 415--417` (noting `Vallarsi cols. 481--483` if helpful) across all editions and `source-bindings.toml`, and replace the `.json` URL in `10:40` and `15:28` with `https://sophiascriptura.com/fathers/ambrosiaster-romanos/`.

### I3 — Unexpounded `ST III, q. 29, a. 2` citation in `main.tex` and inconsistent companion-work bibliography in `21-homily-note.tex`
- **Locations:** `sections/04-lane-just-joseph-and-virginal-espousal.tex:8`, `sections/08-comparison.tex:10`, `sections/10-references.tex:34`, `sections/21-homily-note.tex:4, 8, 19, 27, 28, 31`
- **Evidence:**
  1. `04:8`, `08:10`, and `10:34` cite St. Thomas Aquinas, `ST III, q. 29, arts. 1--2`, yet `q. 29, a. 2` (whether there was a true marriage between Mary and Joseph) is never expounded anywhere in `03`, `04`, or `14` (only `q. 29, a. 1` and `q. 37, a. 2` are developed).
  2. `21-homily-note.tex` includes Hilary of Poitiers (`l. 27`), Jerome *In Isaiam* (`l. 28`), and Rupert of Deutz (`l. 31`) in `References` even though none informs the homily — they appear only in the "remain in the companion studies" sentence at `l. 8`, alongside Ambrosiaster, Origen, Bellarmine, Lapide, and Guéranger (none of whom appear in `References`). Meanwhile `21:4` cites AAS 52 `p. 601` (`RG 30 a`) while `21:19` omits `RG 30 a`.
- **Recommended remediation:** Either add a brief grounded discussion of `ST III, q. 29, a. 2` in `04` (why Joseph and Mary's union was a true marriage in consent though virginal) or narrow `04:8`, `08:10`, `10:34`, and `source-bindings.toml:374` to `q. 29, a. 1` and `q. 37, a. 2`. In `21-homily-note.tex`, align `References` strictly with the works actually used in the homily and its note (adding `RG 30 a` to `l. 19` and removing unused companion-study-only entries or keeping the "remain in companion studies" note clean of bibliographic drift).

### I4 — Unverified PDF pagination (`interpretive-pagination-v1`) and unsubstantiated `"against ... compiled PDFs"` inspection claim in `web-edition.toml`
- **Locations:** `web-edition.toml:11, 16, 21`; `proper-components.toml:4`
- **Evidence:** `web-edition.toml` states on all three editions (`main`, `synthesis`, `homily`) that inspection audited rendered HTML/Markdown `"against TeX sources and compiled PDFs"`, yet no compiled PDFs or settled `.aux` files exist in `build/` for `05-vigil-of-the-nativity`. Consequently, physical page placement required by `interpretive-pagination-v1` (concise inventory + overview on page 1, generated chronology on page 2, themes on pages 3–4, commentary beginning on page 5, total lengths 20–50 pp. for `main` and 10–12 pp. for `synthesis`) could not be independently verified via `tools/tpt check-proper-components --aux` in this cold review. (Substantive prose extents in TeX are ample: ~18,000+ words in `main`, ~5,600 words in `synthesis`, and 1,495 spoken words in `homily` — note that after removing the closing roll calls in `B5`, the expansive and concise lengths should be re-checked against the 20–50 pp. and 10–12 pp. PDF bounds, as ~5,600 TeX words in `synthesis` may run slightly over 12 pages unless checked in PDF!)
- **Recommended remediation:** After completing `B1`–`B6` and `I1`–`I3`, build all three PDFs with `tools/print-document`, run `tools/tpt check-proper-components --aux` to prove exact `interpretive-pagination-v1` page assignments and total page counts (20–50 pp. / 10–12 pp.), visually inspect rendered pages, and refresh `web-edition.toml` hashes and truthful inspection metadata.

---

## Minor / Polish Items (`M1`–`M8`)

1. **Minor Challoner Douay–Rheims punctuation and spelling slips in inline quotes:**
   - `sections/03-detailed-commentary.tex:6` (Ex. 16:15): remove stray comma in `"This is the bread, which..."` (`02-exodus.tsv` reads `"This is the bread which the Lord hath given you to eat."`).
   - `sections/03-detailed-commentary.tex:52` and `sections/04-lane-just-joseph-and-virginal-espousal.tex:42` (Matt. 1:21): change `"Jesus: for he shall save"` to `"Jesus. For he shall save"` matching `47-matthew.tsv`.
   - `sections/06-lane-manna-from-heaven-and-eternal-morning.tex:6` (Ex. 16:6–7): capitalize `"And"` after the colon (`"Egypt: And in the morning"` matching `02-exodus.tsv`).
   - `sections/20-homily.tex:15` (Rom. 1:3–4): change colon to comma after `"according to the flesh,"` matching `52-romans.tsv`.
   - `sections/20-homily.tex:23` (Ps. 79:2): change `"cherubim"` inside quotation marks to `"cherubims"` matching `21-psalms.tsv` (or render outside quotation marks).
2. **Unexpanded `LXX` in `01-opening.tex:32` and redundant acronym re-expansions in `04`–`07`:** Replace `(LXX/Old Latin)` at `01-opening.tex:32` with `(Septuagint/Old Latin)` (matching `11-concise-inventory.tex:15`), since `LXX` is never expanded in `main.tex`. Trim redundant re-expansions of `[ST]`, `[PL]`, `[PG]`, and `[NPNF]` at `04:8, 22`, `06:10`, and `07:8` after first expansion in `03-detailed-commentary.tex`.
3. **Collect map summary phrasing (`sections/11-concise-inventory.tex:8`):** Replace `"asking to meet as fearless friends the Judge"` with `"asking to behold without fear the Judge"` — the Latin Collect (*venientem quoque iudicem securi videamus*) says *securi* ("without fear"), not "friends."
4. **Sloppy Preface boundary phrasing (`research/context.md:21`):** Replace `"begins only at First Vespers / Midnight Mass of the Nativity"` with `"begins only with the Midnight Mass of the Nativity"` (a Preface belongs to Mass, not Vespers; `02-appointed-text.tex:120` already states this accurately).
5. **Gradual verse quotation blending (`sections/13-concise-themes.tex:17`):** `"Give ear, O thou that rulest Israel: thou that leadest Joseph like a sheep: thou that sittest upon the cherubim, appear before Ephraim, Benjamin, and Manasses."` blends Challoner Douay–Rheims diction with the Roman Psalter's *appare* ("appear" for Douay–Rheims "shine forth") inside quotation marks without a note. Present as an in-sentence gloss of the Latin chant or quote Douay–Rheims verbatim with the *appare* difference noted.
6. **Natural prose tightening (`sections/01-opening.tex:6`, `sections/05-lane-son-of-david-and-power-of-resurrection.tex:29`):** Replace `"two surprising juxtapositions draw the believer's eye"` (`01:6`) with direct concrete wording, and replace the colloquial `"pauses over a pastoral gem that hits straight home"` (`05:29`) with dignified plain prose matching the rest of the study.
7. **Note on `20-homily.tex` quotation consistency:** Ensure the remaining Scripture quotes in `20-homily.tex` align strictly with Challoner Douay–Rheims (and once `B1` is repaired, check that `21-homily-note.tex:12` accurately describes every quoted proper text in `20-homily.tex`).
8. **Sync `binding_sha256` after research-record repairs:** After updating `research/source-bindings.toml` (for `B2`, `B3`, `I1`, `I2`, `I3`), regenerate every corresponding `binding_sha256` in `research/source-dispositions.toml` and rerun `check-content-preflight` across all three editions (`research`, `synthesis`, `homily`).

---

## Checks Executed During This Cold Review

- **Direct primary-source verification:** Checked `src/sources/calendars/roman-1962/propers.yaml`, `rubrics.yaml`, `roman-1962-ordo-missae-v1.toml`, `missal-expected-targets-v1.toml`, `author-standing-v1.toml`, checked *Codex rubricarum* (`AAS 52`) and `Instructio de musica sacra` (`AAS 50`) texts, registered 1962 Vigil page-image passages (`temporal-vigil-nativity-lord-orations`, `coldrev-1962-vigil-nativity-alleluia-1962`, `advent-primer-20261119-advent-christmas-stations`), Cummiskey 1861, Lasance 1945/1946 English TSVs, Challoner Douay–Rheims TSVs, Clementine Vulgate TSVs, all 57 binding rights/license/URL records, and tracked artifacts for Veronese (Feltoe 1896), Old Gelasian (Wilson 1894), Gregorian *Hadrianum* (Wilson 1915), Jerome (*In Matthaeum* & *In Isaiam*), John Chrysostom (*In Matthaeum* & *In Romanos*), Peter Chrysologus (*Sermones* 145–146), Hilary (*In Matthaeum*), Aquinas (*Catena Aurea* & *ST* III), Augustine (*Enarr. in Pss.* 23, 67, 79 in both NPNF1 Vol. 8 and PL 36), Bellarmine (*Explanatio* Pss. 23 & 79), Ambrosiaster (*In Romanos*), Origen (*In Romanos* `1.4` & `1.5`), Bernard (*Sermons for Christmas Eve* I, III, VI), Cyril of Alexandria (*In Isaiam*), Rupert of Deutz (*De divinis officiis* III.13), Cornelius a Lapide (*In Exodum* 16 & *In Romanos* 1), Bl. Schuster (*The Sacramentary* Vol. 1), and Dom Guéranger (*The Liturgical Year* Vol. 1).
- **Automated repository checks run (read-only):**
  - `tools/tpt check-content-preflight --edition research`: PASS (all 17 checks).
  - `tools/tpt check-content-preflight --edition synthesis` & `--edition homily` (`house-voice`, `structural-meta-labels`, `references-used`, `chronology-claims-supported`): PASS.
  - `tools/tpt check-proper-components` (manifest phase, without `--aux`): PASS.
  - `tools/check-proper-identity`: PASS (`Identity 05 is registered in the roman-1962 calendar`).
  - Mechanical spoken word count of `sections/20-homily.tex`: **1,495 spoken words** (matches `21-homily-note.tex:4`).
- **Not verified in this review:** Compiled PDFs and settled `.aux` physical page boundaries under `interpretive-pagination-v1` (no built PDFs present in `build/`; flagged in `I4`), and live remote CMAA 1962 page-image inspection of the six scriptural proper bodies (`storage = "remote"`, honestly disclosed in `propers/verified.md`).
