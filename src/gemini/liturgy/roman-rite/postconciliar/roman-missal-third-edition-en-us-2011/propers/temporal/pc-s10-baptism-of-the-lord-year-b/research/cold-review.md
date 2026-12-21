# Independent Blind-Reader Cold Review — The Baptism of the Lord (Year B) (`PC-S10-B`)

- **Target leaf:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s10-baptism-of-the-lord-year-b`
- **Celebration & occurrence:** The Baptism of the Lord (Year B), U.S. Lectionary No. 21, Sunday, 10 January 2027 (Liturgical Year 2026–2027, Sunday Cycle B / Weekday Cycle I; Feast of the Lord, Table of Liturgical Days, Part II, place 5)
- **Review date:** `2026-12-20`
- **Review mode:** Independent blind-reader cold audit against `guidance/editorial.md`, `guidance/liturgy/postconciliar-propers.md`, `guidance/liturgy/propers-three-documents.md`, `guidance/liturgy/postconciliar-propers-registry.md`, `THIRD_PARTY.md`, all three standalone editions (`main.tex`, `synthesis.tex`, `homily.tex` and their sections), all leaf research/manifest records, the canonical shared Missal owner (`../../shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md`), and primary source files directly on disk under `src/sources/`.
- **Verdict:** **DO NOT RELEASE — 12 Blocking (`B1`–`B12`), 10 Important (`I1`–`I10`), 6 Minor/Polish (`M1`–`M6`).**

---

## Summary & Audit Coverage

### Finding Counts

| Severity | Count | Primary Categories |
| :--- | :-: | :--- |
| **Blocking (`B`)** | **12** | Fabricated/distorted primary-source expositions (`B1`–`B5`); unbound, non-existent, and unused citations (`B6`); missing CC BY-SA 4.0 license & source URLs across all three editions (`B7`); false "word-for-word" Alternative Collect claim vs. Wilson 1915 and Mame 1922 (`B8`); undisclosed catena attribution of PG 27 *Expositiones in Psalmos* (`B9`); missing 5-column Liturgical Branch Table & semantic branch IDs (`B10`); materially inaccurate self-check certifications in `production-review.md` (`B11`); banned pipeline/digitization jargon (`Unicode CSV`, `Project Gutenberg`, `digital Latin text`, `calendar lead`) in reader editions (`B12`). |
| **Important (`I`)** | **10** | Secondary patristic/catena precision slips (`I1`); inline Douay–Rheims misquotes & unlabeled own translations inside `"..."` (`I2`); forbidden numbered section refs & wrong section order in `10-opening.tex` (`I3`); grouped mega-bullet `References` in `synthesis` (3 items) and `homily` (2 items) (`I4`); sequential lane recaps masquerading as interleaved commentary in `synthesis/40-commentary.tex` (`I5`); inline edition/translator overload in `synthesis/30-themes.tex` (`I6`); composite-thesis over-crediting & closing roll calls in `main` (`I7`); AI clichés & text-as-agent verbs (`I8`); unexpanded abbreviations at first use (`I9`); homily craft triad & pastoral-note attribution mismatch (`I10`). |
| **Minor / Polish (`M`)** | **6** | `Ps. 29:11b` refrain omission in `chronology-inputs.toml` (`M1`); parenthetical `notice` in `30-detailed-commentary` (`M2`); Wikisource/Corpus Corporum wording (`M3`); `cujus`/`cuius` consistency (`M4`); `creche` accent (`M5`); environment note on `web-edition` Markdown pin (`M6`). |

### Verified Passing Controls (No Rework Required)
- **Rights boundaries for withheld texts:** Zero copyrighted ICEL 2010/2011 English, zero CCD/NABRE/Revised Grail Lectionary text, and zero modern copyrighted Latin prayer bodies (*Omnipotens sempiterne Deus, qui Christum*, *Suscipe munera, Domine*, Proper Preface `b-3`, *Sacro munere satiati*) are reproduced, reconstructed, or closely paraphrased across any of the three editions.
- **Calendar, rank, rubrics, and shared-owner separation:** Verbatim `tools/tpt calendar-days day --calendar postconciliar --date 2027-01-10 --format json` output matches `instance/manifest.md` and `research/context.md` byte-for-byte. Real tracked USCCB artifact ID (`lectionary-21-bf48bc75`, SHA-256 confirmed on disk) and USCCB 2027 calendar passage (`christmas-handbook-pc-christmas-time-2026-2027`) are used. Canonical shared owner (`../../shared/formularies/pc-s10-baptism-of-the-lord/propers/verified.md`), NUALC rank (**Part II, place 5**), Sunday 10 January 2027 occurrence closing Christmas Time, Gloria (`IGMR 53`), Sunday Creed (`IGMR 68`), Proper Preface (`b-3`) + EP I–III (no proper *Communicantes* on EP I; EP IV excluded by `GIRM 365d`), unextracted white vestments (`GIRM 346`), dual Lectionary No. 21 pre-Gospel paths + Year B Gospel `Mark 1:7–11`, and honest non-collation disclosure for Entrance (*Baptizato Domino*) and Communion (*Ecce de quo dicebat Ioannes*) Antiphons are all substantively sound.
- **Binding hygiene:** Zero `sophia-scriptura-claude` or `hcf-chatgpt` bindings; all 6 restricted/remote leads are catalog-only (zero restricted artifacts bound as `verified`); 116 bindings / 116 dispositions align 1:1.
- **Douay–Rheims block quotes in `sections/20-appointed-texts.tex`:** All 11 full `englishwitness` blocks match the tracked Challoner Gutenberg `.tsv` files on disk with **0 character differences** (including historical Challoner `"Thou shall draw"` at `Is. 12:3` and merged `Ps. 28:10`).
- **Terminology, dual psalm numbering, and structural bounds:** Zero pre-1970 liturgical prayer terms (`Secret`, `Postcommunion`, `Introit`, `Gradual` as prayer/chant labels; only `Graduale` as chant book); zero single-numbered psalms anywhere across all three editions; `synthesis/30-themes.tex` respects ≤120 words per prose paragraph (actual 63–95 Pandoc words) and ≤2 consecutive prose paragraphs per subsection, and avoids falsely placing the 20-row chronology table on p. 2; `homily/10-homily.tex` delivers **1,528 spoken words** (1,537 Pandoc words minus the 9-word title), names 3 vivid saints aloud, and contains zero lectern imperatives, zero `Because...` fragments, and zero Communion-in-the-hand assumption.
- **Read-only deterministic gates checked:** `tools/check-proper-components --phase content`, `tools/check-generation-metadata`, `tools/document-schema check`, and `tools/check-web-edition` all exited `0`.
- **Checks NOT executed in this read-only cold pass (stated transparently):**
  1. `tools/check-content-preflight` (4 editions) and `scripts/_proper_study.py source-dispositions` timed out scanning `src/sources/` (~90 s without completing) and were cancelled;
  2. `tools/web-edition` failed in this environment before emitting Markdown due to system Python Markdown version mismatch (`expected 3.10.3, found 3.11.4`), so the three SHA-256 digests and rendered word counts in `web-edition.toml` were not independently recomputed;
  3. PDFs (`main.pdf`, `synthesis.pdf`, `homily.pdf`) were not rebuilt or visually inspected in this pass (all three will require rebuild and re-verification after fixes below).

---

## Blocking Findings (`B1`–`B12`)

### `B1` — Fabricated and severely distorted expositions attributed to St. Bede (`first-john-138`) and St. Eucherius of Lyon (`1.2`) across all three editions
- **Locations:**
  - `sections/30-detailed-commentary.tex:L66`
  - `sections/60-lane-covenant-water-and-blood.tex:L12, L24`
  - `sections/synthesis/30-themes.tex:L31`
  - `sections/synthesis/40-commentary.tex:L35, L47`
  - `sections/homily/10-homily.tex:L18` + `sections/homily/90-note.tex:L9, L21`
  - `sections/95-references.tex:L30` & `sections/synthesis/90-apparatus.tex:L14`
  - `research/source-bindings.toml` (`passage.bede.super-epistolas-catholicas-expositio.latin-migne-pl93.first-john-138` and `passage.eucherius-of-lyon.instructiones-ad-salonium.2026-sophia-scriptura-csel31-latin.1-2`)
- **Quoted text in leaf:**
  - `sections/30-detailed-commentary.tex:L66`: *"St. Bede (Super Epistolas Catholicas Expositio, on 1 John 5:1--9, PL 93)... Bede expounds this verse with luminous sacramental unity: Christ came by the water of his Jordan baptism, in which he sanctified our washing, and by the blood of his Passion, in which he redeemed us from death---not by water alone, as though baptism could save apart from the Cross! Bede and Eucherius immediately cite John 19:34, where the soldier's lance opened Jesus' side and 'immediately there came out blood and water,' after Jesus had bowed his head and given up the Spirit (John 19:30). Thus the three earthly witnesses---Spirit, water, and blood (v. 8)---agree in one: the Spirit who descended at the Jordan and is poured out at Pentecost, the water of baptismal rebirth, and the blood of redemption made present in the Eucharist."*
  - `sections/60-lane-covenant-water-and-blood.tex:L12`: repeats the identical claims for Bede and Eucherius (*"Jordan washing to consecrate our regeneration... Baptism, the Eucharistic chalice, and the indwelling Spirit"*).
- **Direct disk evidence:**
  - Bound `src/sources/works/bede/super-epistolas-catholicas-expositio/editions/latin-migne-pl93/passages/first-john-138.toml` is a **single paragraph on `1 John 5:8` only** (NOT `1 John 5:1–9` or `5:6–8`), whose lemma actually reads `Quoniam tres sunt qui testimonium dant in terra, etc.` Bede's argument is anti-Docetic: the Spirit testified at baptism that Jesus is the truth (`Spiritus dedit testimonium quoniam Jesus est veritas, quando super baptizatum descendit`), blood and water flowing *vivaciter* from the dead side on the Cross proved the reality of his assumed flesh (`veram carnis naturam`), and his bloody sweat in **Luke 22** (`sudor ejus sicut guttae sanguinis decurrentis in terram`) likewise proved true flesh and testified that he would wash the whole Church worldwide in his blood. Bede says **nothing** about Jordan water sanctifying our washing, **nothing** about `"not by water alone"`, **nothing** about `John 19:30`, **nothing** about Pentecost, and **nothing** about the Eucharist! Furthermore, because PL 93 prints `in terra` in the lemma, claiming Bede witnesses `1 John 5:1–9` *"without the later Comma Johanneum"* overstates what the single bound paragraph supports (check whether PL 93 prints v. 7 or omits it before claiming its text form).
  - Bound `src/sources/works/eucherius-of-lyon/instructiones-ad-salonium/editions/2026-sophia-scriptura-csel31-latin/passages/1-2.toml` DOES cite `John 19:30` and `19:34`, and gives two readings: (1) `aqua = baptismum`, `sanguis = martyrium` (**martyrdom**, NOT the Eucharist!), `spiritus =` the human spirit passing to the Lord through martyrdom; (2) a Trinitarian mystical reading: `aqua = Pater` (`Jer. 2:13`), `sanguis = Christus` (Passion), `spiritus = Spiritus Sanctus` (`Matt. 3:16–17`). Eucherius says **nothing** about Pentecost or the Eucharist!
- **Concrete fix:** Rewrite every Bede and Eucherius passage across all three editions (and `source-bindings.toml` / `95-references.tex` / `synthesis/90-apparatus.tex` / `homily/90-note.tex`) to report strictly what each bound text actually teaches: Bede (`first-john-138`, on `1 John 5:8`) for the Spirit at baptism, the *vivaciter* blood and water from the dead side proving Christ's true flesh and life-giving death, and the bloody sweat of `Luke 22` washing the Church worldwide; Eucherius (`Instructiones`, 1.2) for `John 19:30, 34` and his twofold baptism/martyrdom/spirit and Trinitarian (Father/Christ/Spirit) readings; and Ambrose (`De Mysteriis`, §20) for the water-blood-Spirit concurrence in Christian initiation (where water without the Cross is an empty element). Do not import Pentecost or the Eucharist into Bede or Eucherius.

---

### `B2` — Misattributed patristic locus for St. Gregory of Nazianzus, *Oration 39*, §20 (content belongs to unbound §17)
- **Locations:**
  - `sections/50-lane-consecration-waters-rebirth.tex:L12`
  - `sections/synthesis/30-themes.tex:L35`
  - `sections/95-references.tex:L34` & `sections/synthesis/90-apparatus.tex:L14`
  - `research/source-bindings.toml` (`passage.nicene-and-post-nicene-fathers.series-2-volume-7.new-york-1894.christmas-handbooks-gregory-oration-39.20`)
- **Quoted text in leaf:**
  - `50-lane-consecration-waters-rebirth.tex:L12`: *"...while every washing of the Old Law gives way to the illumination of Christian rebirth (§20)."*
  - `source-bindings.toml`: `context = "St. Gregory of Nazianzus: Christian baptism surpassing every washing of the Old Law."`
- **Direct disk evidence:** `christmas-handbooks-gregory-oration-39.20.toml` contains **zero** mention of Old Law washings. It is Gregory's closing moral exhortation (`"Wash you, make you clean"` from `Is. 1:16`, urging purification and walking as lights beside the Great Light) and final Trinitarian doxology (`"to Whom be the glory and the might for ever and ever. Amen."`). Gregory's famous contrast of Christian baptism with Moses' and John's baptisms is in *Oration 39*, **§17** (unbound).
- **Concrete fix:** Either bind *Oration 39*, §17 if that comparison is needed, or replace the §20 claim in `50-lane` L12 and `source-bindings.toml` with what §20 actually says (the feast's moral call to keep the illumination pure and shine as lights before the Trinity), or drop §20 from the citations/bindings if unused.

---

### `B3` — Wrong loci and conflated works for St. Ambrose of Milan, *De Mysteriis*, §§24, 26 (Naaman, Red Sea, and *In Lucam* II)
- **Locations:**
  - `sections/50-lane-consecration-waters-rebirth.tex:L16`
  - `sections/synthesis/40-commentary.tex:L15, L24`
  - `research/source-bindings.toml` (`passage.ambrose.de-mysteriis.1896-npnf2-10-ccel.24` and `.26`)
- **Quoted text in leaf:**
  - `50-lane-consecration-waters-rebirth.tex:L16`: *"Ambrose, addressing the newly baptized during Easter Week in De Mysteriis, invokes the Jordan miracle alongside the Old Testament types of Naaman and the Red Sea: the water of the font heals not by its own natural chemistry, but because the Holy Spirit descends upon it and Christ's flesh once sanctified the stream (§§24, 26)."*
- **Direct disk evidence:** In `src/sources/works/ambrose/de-mysteriis/editions/1896-npnf2-10-ccel/`:
  - The **Red Sea** type is in **§12** (unbound); **Naaman** is in **§§16–18, 21** (unbound); water not healing by natural virtue is in **§§17, 19** (unbound).
  - Bound **`24.toml`** expounds the Pool of Bethesda paralytic (`John 5`), `John 1:32–33`, and Noah's dove as the type of the sacrament.
  - Bound **`26.toml`** cites `Matt. 3:17`, the dove, `Ps. 28 [29]:3`, Gideon (Jerubbaal), and Elijah's fire consecrating the sacrifice.
  - Neither §24 nor §26 mentions Naaman, the Red Sea, or Christ's flesh sanctifying the stream (that last phrase is Ambrose, *Expositio Evangelii secundum Lucam*, Book II on `Luke 3:21`, as quoted by Aquinas in `ST`, III, q. 39, a. 1, NOT *De Mysteriis*!).
- **Concrete fix:** Rewrite `50-lane` L16, `synthesis/40-commentary` L15/L24, and `source-bindings.toml` either to report strictly what §§24 and 26 contain (Bethesda, `John 1:32–33`, Noah's dove, `Matt. 3:17`, `Ps. 28 [29]:3`, Gideon, and Elijah's fire), or bind the additional *De Mysteriis* sections (§§12, 16–19, 21) if Naaman/Red Sea are retained, and cite Ambrose *In Lucam* II via Aquinas `ST`, III, q. 39, a. 1 cleanly for Christ's flesh sanctifying the waters.

---

### `B4` — Multiple locus and content misattributions in St. Cyril of Alexandria (*In Isaiam* `2.1.16–17`, `3.5.19–20`, `5.2.15`; *In Ioannem* Book II `Gen. 6:3`)
- **Locations:**
  - `sections/30-detailed-commentary.tex:L20–26, L48–50, L100`
  - `sections/40-lane-trinitarian-theophany.tex:L12`
  - `sections/50-lane-consecration-waters-rebirth.tex:L25`
  - `sections/synthesis/30-themes.tex:L17, L29`
  - `sections/synthesis/40-commentary.tex:L11, L36`
  - `research/source-bindings.toml` (Cyril *In Isaiam* `2-1-16`, `2-1-17`, `3-5-19`, `3-5-20`, `5-2-15`)
- **Direct disk evidence:**
  1. **`In Isaiam` `2.1.16–17` (`Is. 12:3`):** `30-detailed-commentary` L50 and `50-lane` L25 claim Cyril *"identifies the Savior's fountains directly with the life-giving grace of holy baptism and the living water of the Holy Spirit promised in John 7:37--38."* Actual Greek `2-1-17.toml` explicitly defines: `water = the life-giving Word of God`, `fountains = the holy apostles, evangelists, and prophets`, `Salvation = Christ` (`Ὕδωρ μὲν οὖν ἀποκαλεῖ τὸν ζωοποιὸν τοῦ Θεοῦ λόγον· πηγὰς δὲ τοὺς ἁγίους ἀποστόλους τε καὶ εὐαγγελιστὰς, προσθείην δ᾽ ἂν ὅτι καὶ αὐτοὺς τοὺς προφήτας· Σωτήριον δὲ τὸν Χριστόν`). There is **zero** mention of holy baptism or `John 7:37–38` in `2.1.16–17`! (`John 7:37–38` appears in Cyril `5.2.13` on `Is. 55:1` and Jerome `15.55.1`.)
  2. **`In Isaiam` `3.5.19` and `3.5.20` (`Is. 42:1, 6–7`):** Bound `3-5-19.toml` begins at **`Is. 42:2`** (`Ἀλλ᾽ οὐ κεκράξεται`) and does NOT expound `Is. 42:1` ("I have put my Spirit upon him" / receiving the Spirit in assumed humanity); bound `3-5-20.toml` ends before `Is. 42:7b` and contains neither `οἶκος φυλακῆς` (prison house) nor `φωτισμός` (`phōtismós`). The actual passages expounding `Is. 42:1` and `Is. 42:6b–7` sit on disk as **unbound siblings `3-5-18.toml` and `3-5-21.toml`**!
  3. **`In Isaiam` `5.2.15`:** `source-bindings.toml` describes `5-2-15.toml` as *"on Is 55:4-5: Christ calling unknown nations into covenant"*, whereas the body of `5-2-15.toml` expounds **`Is. 55:3`** (the everlasting covenant and faithful mercies of David, merely printing the vv. 4–5 lemma at the top before expounding v. 3).
  4. **`In Ioannem` Book II (`book-02-john-01-32-34.toml`):** Three places (`30-detailed-commentary` L100; `40-lane` L12; `synthesis/40-commentary` L11) state that Cyril cites **`Gen. 6:3`** (*"God declared that his Spirit would not abide in sinful flesh (Gen. 6:3)"*). Actual Greek `book-02-john-01-32-34.toml` has **zero** occurrence of `Gen. 6:3` (`καταμείν` = 0 hits). Cyril's actual scriptural citations for the Spirit's departure after the Fall are **Gen. 1:27 / 2:7 / 3:19** (`ἐνεφύσησεν`, `Γῆ εἶ, καὶ εἰς γῆν ἀπελεύσῃ`) and **Wisdom 1:4–5** (`Ἅγιον γὰρ Πνεῦμα σοφίας, φεύξεται δόλον... Οὐ κατοικήσει ἐν σώματι κατάχρεῳ ἁμαρτίας`).
- **Concrete fix:** Bind `3-5-18.toml` and `3-5-21.toml` (and update `source-bindings.toml` / `source-dispositions.toml`) for `Is. 42:1` and `Is. 42:6b–7` (removing the fabricated `phōtismós` claim unless attested in Greek); correct `2.1.17` across all editions to Cyril's actual Word/apostles/Christ exposition (moving `John 7:37–38` strictly to `Is. 55:1` / `5.2.13`); correct `5.2.15`'s binding context to `Is. 55:3` (or bind the sibling on `55:4–5`); and replace `Gen. 6:3` in Cyril *In Ioannem* II with his actual **Gen. 2:7 / 3:19** and **Wis. 1:4–5** citations.

---

### `B5` — Non-existent `Explanation 11` and misrepresented `Explanation 10` for St. Robert Bellarmine (*Commentary on the Book of Psalms*, Ps. 28 [29])
- **Locations:**
  - `sections/30-detailed-commentary.tex:L44`
  - `sections/50-lane-consecration-waters-rebirth.tex:L14`
  - `sections/60-lane-covenant-water-and-blood.tex:L18`
  - `sections/95-references.tex:L38`
  - `sections/synthesis/40-commentary.tex:L24`
  - `sections/synthesis/90-apparatus.tex:L14`
  - `research/scope.md:L16` & `research/source-bindings.toml`
- **Quoted text in leaf:**
  - `30-detailed-commentary.tex:L44`: *"Bellarmine (Explanations 9--11) echoes both the literal rule of God over Noah's deluge and the spiritual reign of Christ in the hearts of the baptized, crowned by the two gifts of v. 11: interior strength (virtutem) for spiritual combat and enduring peace (in pace)."*
- **Direct disk evidence:** In `src/sources/works/robert-bellarmine/commentary-on-the-book-of-psalms/editions/2026-09-05-osullivan-ecatholic2000/artifacts/historical-text-357551e1/`, Psalm 28 [29] has **only 10 Explanations** (`Explanation 10` expounds both v. 10 and v. 11); **`Explanation 11` does not exist!** Worse, O'Sullivan's Explanation 10 reads the literal flood as **wholesome rain nourishing vegetation** and the spiritual flood as **the Day of Judgment inundating the wicked** (merely adding in passing that he will not contradict weighty writers who refer it to Noah's deluge or baptism), and explains v. 11 spiritually as strength to resist temptation and *"a 'Blessing'; namely, everlasting life in the world to come."* Moreover, `virtutem` and `in pace` are Latin terms not present in O'Sullivan's English artifact.
- **Concrete fix:** Remove every reference to `Explanation 11` (change to `Explanations 1–10` / `Explanation 10`), rewrite `30-detailed-commentary` L44 and `50-lane` L14 to reflect O'Sullivan's actual Explanation 10 accurately (rain / Judgment flood, concession to deluge/baptism readings, and strength against temptation + everlasting life), and remove Latin `virtutem`/`in pace` unless attributed strictly to the Clementine Vulgate text of `Ps. 28:11`.

---

### `B6` — Unbound, non-existent, and unused citations across prose and all three reference lists
- **Locations & disk evidence:**
  1. **St. Augustine, *Enarrationes in Psalmos*, Ps. 28 [29] (`§§2, 9`, `§§1–11`):** Only `28.1`, `28.3`, `28.10`, and `28.11` are bound in `source-bindings.toml`, and **`28.9.toml` does not exist on disk** (the edition's `passages/` directory contains only `28.1–28.5, 28.10–28.11`). Yet the study cites `§§1--2` (`30-detailed-commentary` L42, summarizing unbound `28.2.toml`'s *"children of God ... offspring of rams"*!), `§§1, 9--11` (`60-lane` L18; `synthesis/40-commentary` L36), and `§§1--11` (`95-references` L28; `synthesis/30-themes` L19; `synthesis/90-apparatus` L14). Also, `60-lane` L18/L25 uses `28.1` (`in consummatione tabernaculi`) for eschatological consummation, whereas `28.1.toml` explicitly defines it as *"the perfection of the Church **in this world, where she wars in time against the devil**."*
  2. **St. Chromatius of Aquileia, *Tract. in Matt.* (`1.1–3`, `2.3`):** Only `2.1` and `2.2` are bound and used in prose, yet `1.1–3` and `2.1–3` are listed in `95-references` L31, `synthesis/90-apparatus` L14, `research/scope.md`, and `research/interpretations.md`.
  3. **St. John Chrysostom, *Homilies on John*, Homily 18:** Never cited anywhere in body prose across all three editions (only Homily 17 §§1–3 appear), yet bound and printed in `95-references` L37 and `synthesis/90-apparatus` L14.
  4. **St. Thomas Aquinas, *ST*, III, q. 39:** `50-lane` L20–22 cites `a. 1, ad 2` and `a. 5, body and ad 1--2`, yet neither `III.39.1.reply-2` nor `III.39.5.reply-1` is listed in `source-bindings.toml` `loci` — and `a. 5, ad 1` is Aquinas citing the supposititious *Opus Imperfectum*! Moreover, `90-scope` L14 and `synthesis/90-apparatus` L8 claim Aquinas quotes the *Opus Imperfectum* in `aa. 1, 5, and 6`, omitting **`a. 3, ad 4`** (explicitly flagged twice in `pg19950` L19553, L19560) and omitting **`a. 8, ad 2`**'s attribution of Fulgentius (*De Fide ad Petrum*) under Augustine's name (L20023).
  5. **Unbound & unused rubrics (`IGMR 355`, `GIRM 63`, `GIRM 79`):** None of these three rubric numbers is bound in `source-bindings.toml` or cited anywhere in `main` or `synthesis` body prose, yet both `95-references` L15 and `synthesis/90-apparatus` L13 list `IGMR nn. 53, 54, 68, 77, 89, 355; GIRM nn. 48, 51, 53, 61--64, 68, 74, 79, 87, 90, 364, 365(a)--(d)`.
  6. **Unused references in `synthesis/90-apparatus.tex` L14:** Lists `St. Jerome, Commentarii in Isaiam, IV` (never cited in `synthesis`) and `St. Thomas Aquinas, Catena Aurea in Marcum, on 1:4--11` (`synthesis` cites `Catena Aurea` only on `Mark 9:6 [9:7]`, never on `1:4–11`). Also lists Robinson–Pierpont `Matt. 3` and `Acts 10`, neither of which is cited in `synthesis`.
- **Concrete fix:** Audit every reference list 1:1 against actual body citations in each standalone edition and against bound `source-bindings.toml` loci: bind `28.2.toml` if retained and drop non-existent `28.9` (citing strictly `§§1–3, 10–11` or `§§1, 3, 10–11`); correct `28.1`'s church-militant sense; restrict Chromatius to `2.1–2`; drop unused Chrysostom Homily 18; add `III.39.1.reply-2` / `III.39.5.reply-1` to `source-bindings.toml` (or drop `a. 5, ad 1`) and update the *Opus Imperfectum* note to include `a. 3, ad 4` (and `a. 8, ad 2` Fulgentius); remove `IGMR 355`, `GIRM 63` (write `61--62, 64`), and `GIRM 79`; and remove unused works/loci from `synthesis/90-apparatus.tex` and `homily/90-note.tex`.

---

### `B7` — Missing Creative Commons BY-SA 4.0 license & source URLs across ALL THREE editions (CC 4.0 §3(a)(1) violation)
- **Locations:**
  - `sections/95-references.tex:L28, L31, L33, L35, L36` (CC BY-SA 4.0) and `L29, L32, L37` (CC0 1.0)
  - `sections/synthesis/90-apparatus.tex:L14`
  - `sections/homily/90-note.tex:L21` (Jerome `In Isaiam` PL 24 is CC BY-SA 4.0)
- **Direct disk evidence:** Six bound Sophia Scriptura Latin editions carry `rights_status = "licensed"`, `license = "CC-BY-SA-4.0"`:
  1. Jerome, *Commentarii in Isaiam* (`https://sophiascriptura.com/fathers/jerome-commentarii-isaiam/`)
  2. Jerome, *Commentariorum in Evangelium Matthaei* (`https://sophiascriptura.com/fathers/jerome-commentarii-matthaeum/`)
  3. Hilary of Poitiers, *Commentarius in Matthaeum* (`https://sophiascriptura.com/fathers/hilary-commentarius-matthaeum/`)
  4. Chromatius of Aquileia, *Tractatus in Matthaeum* (`https://sophiascriptura.com/fathers/chromatius-tractatus-matthaeum/`)
  5. Eucherius of Lyon, *Instructiones ad Salonium* (`https://sophiascriptura.com/fathers/eucherius-instructiones/`)
  6. Augustine, *De Consensu Evangelistarum* (`https://sophiascriptura.com/fathers/augustine-consensu-evangelistarum/`)
  - Under CC BY-SA 4.0 §3(a)(1) (and `guidance/editorial.md` L655 / `THIRD_PARTY.md`), downstream redistribution/attribution requires both the **source work URI** and the **license URI (`https://creativecommons.org/licenses/by-sa/4.0/`)** (and for CC0 1.0 editions — Basil `PG 29`, Cyril `PG 70`, Cyril `PG 73–74`, Chrysostom `PG 60` — `https://creativecommons.org/publicdomain/zero/1.0/` and their work URLs are also omitted). All three standalone reference lists omit every single URL!
- **Concrete fix:** Add the exact Sophia Scriptura work URL and the CC BY-SA 4.0 license URL (`\url{https://creativecommons.org/licenses/by-sa/4.0/}`) to every CC BY-SA 4.0 reference entry in `95-references.tex`, `synthesis/90-apparatus.tex`, and `homily/90-note.tex` (and add the CC0 1.0 URL `\url{https://creativecommons.org/publicdomain/zero/1.0/}` and work URLs to CC0 1.0 entries where Sophia Scriptura is credited).

---

### `B8` — False "word-for-word" claim and undisclosed pointing/cue divergence on the Alternative Collect (`Hadrianum` Wilson 1915 vs. Mame 1922)
- **Locations:**
  - `sections/20-appointed-texts.tex:L4, L24, L27`
  - `sections/30-detailed-commentary.tex:L16`
  - `sections/50-lane-consecration-waters-rebirth.tex:L16`
  - `sections/synthesis/30-themes.tex:L13` & `sections/synthesis/90-apparatus.tex:L8`
  - `sections/homily/90-note.tex:L13`
- **Quoted text in leaf:**
  - `20-appointed-texts.tex:L24`: *"Complete public-domain Latin body attested word-for-word in Missale Romanum (Tours: Mame, 1922, p. 51, In Octava Epiphaniae) and the Hadrianum Gregorian Sacramentary (ed. H. A. Wilson, 1915, pp. 17--18)."*
  - `20-appointed-texts.tex:L27`: `Deus, cuius Unigenitus in substantia nostrae carnis apparuit, praesta, quaesumus, ut, per eum, quem similem nobis foris agnovimus, intus reformari mereamur. Qui tecum.`
- **Direct disk evidence:**
  - **Hadrianum Wilson 1915 (`english-completion-20261029-...-source.toml`):** Actual printed text is `Deus cuius unigenitus in substantia nostrae carnis apparuit. presta quaesumus ut per eum quem similem nobis foris agnouimus. intus reformari mereamur. per eundem.` It ends **`per eundem.`**, NOT `Qui tecum.` (`qui tecum uiuit` appears only in apparatus witness O), and prints `presta` and `agnouimus`! The passage record itself explicitly warns: *"No full formula is invented; the differing literal cues remain explicit."*
  - **Mame 1922 (`text.tsv` L12):** Actual printed text is `Deus, cujus Unigenitus in substantia nostrae carnis apparuit: praesta, quaesumus; ut per eum, quem similem nobis foris agnovimus, intus reformari mereamur: Qui tecum.` (uses `cujus`, colon/semicolon pointing, and no comma after `ut`).
  - `20-appointed-texts.tex:L27` prints the modernized 2002 orthography/pointing (`cuius`, commas, `ut, per eum,`) without disclosing either the pointing/orthography normalization against Mame 1922 or the `per eundem.` conclusion cue difference in Wilson 1915, violating `guidance/editorial.md` L772.
- **Concrete fix:** Either print Mame 1922 p. 51 strictly verbatim (`cujus`, `: ... ; ... : Qui tecum.`) in `20-appointed-texts.tex` L27, or explicitly state that the petition wording follows Mame 1922 p. 51 (with modernized `i/u` orthography and punctuation) and that Hadrianum Wilson 1915 pp. 17–18 transmits the same petition body (`presta`/`agnouimus`) with conclusion cue `per eundem.` (apparatus witness O: `qui tecum uiuit`). Replace `"word-for-word"` across all three editions with that exact statement.

---

### `B9` — Undisclosed catena/mixed-authorship status of PG 27 *Expositiones in Psalmos* presented unqualifiedly as St. Athanasius, Doctor of the Church
- **Locations:**
  - `sections/10-opening.tex:L20`
  - `sections/30-detailed-commentary.tex:L42`
  - `sections/50-lane-consecration-waters-rebirth.tex:L8, L14`
  - `sections/90-scope.tex:L14`
  - `sections/95-references.tex:L27`
  - `sections/synthesis/30-themes.tex:L19`, `sections/synthesis/40-commentary.tex:L24`, `sections/synthesis/90-apparatus.tex:L14`
- **Direct disk evidence:** The tracked edition metadata (`edition.toml`) explicitly warns that PG 27 *Expositiones in Psalmos* is *"partly a catena containing comments by Eusebius, Origen, and later writers."* Indeed, bound `28.toml` visibly embeds a bracketed sentence copied verbatim from St. Basil's Homily on Ps. 28 (`[Προσκύνησις δὲ οὐ χρὴ ἔξω τῆς ἐκκλησίας, ἀλλ᾽ ἐν αὐτῇ τῇ αὐλῇ τοῦ Θεοῦ τελουμένη...]`). Counting it unqualifiedly among `"twelve Doctors of the Church (St. Athanasius of Alexandria, ...)"` (`90-scope` L14) conceals a known textual-attribution caveat documented in the source repository itself.
- **Concrete fix:** Qualify every citation of PG 27 *Expositiones in Psalmos* as *"the Athanasian Expositiones in Psalmos (PG 27, a text transmitted under St. Athanasius's name that incorporates catena excerpts)"* (and adjust `"twelve Doctors"` in `90-scope` L14 to eleven Doctors plus the Athanasian catena, noting the mixed transmission explicitly in `90-scope` and `synthesis/90-apparatus`).

---

### `B10` — Missing required 5-column Liturgical Branch Table and stable semantic branch IDs (`postconciliar-propers.md`), plus misstated Monday-transfer rule
- **Locations:**
  - `sections/80-liturgical-resolution.tex:L6–44, L52`
  - `instance/manifest.md:L50–64`
  - `propers/verified.md`
- **Guidance requirement (`guidance/liturgy/postconciliar-propers.md` L483–491):**
  > When reader-relevant branches exist, use: `| Branch ID | Authority and trigger | Status | Units affected | Resolution |`. Use one stable semantic branch ID unchanged in the appendix, manifest, and leaf audit. ... Model dependent Preface and Eucharistic Prayer selections as coupled branches under the governing rubric.
- **Defect:** Neither `instance/manifest.md` nor `propers/verified.md` nor `sections/80-liturgical-resolution.tex` defines stable semantic branch IDs, and `80-liturgical-resolution.tex` prints a 3-column table (`Liturgical Moment | Lawful Options | Governing Norm`) instead of the mandated 5-column branch table with coupled Preface/EP branch modeling. Additionally, `80-liturgical-resolution.tex:L52` describes the Monday-transfer reading rule as *"only one reading precedes the Gospel when ferial custom is followed under OLM rules"*; per OLM 1981 n. 21 (and `postconciliar-propers-registry.md` L343), the one-reading-before-the-Gospel arrangement on a Monday transfer is an explicit rubric of OLM n. 21 for the Feast when transferred to Monday, not `"ferial custom"`.
- **Concrete fix:** Define stable semantic branch IDs (e.g., `br-opening-sprinkling`, `br-collect-vel`, `br-pre-gospel-path`, `br-preface-ep-coupling`, `br-chants-entrance-communion`, `br-monday-transfer-inactive`) identically in `instance/manifest.md`, `propers/verified.md`, and the mandated 5-column table in `sections/80-liturgical-resolution.tex`, coupling the Proper Preface and EP I–III/EP IV exclusion explicitly, and correct L52's Monday-transfer wording.

---

### `B11` — Materially false self-check certifications in `research/production-review.md`
- **Locations:** `research/production-review.md:L16, L42–45`
- **False claims documented against disk:**
  1. L42: *"Challoner Douay–Rheims study English printed strictly verbatim"* — **False** for 10 inline quotations across `main` and `synthesis` (see `I2`: `Mark 1:4`, `Is. 42:1`, `Is. 55:1`, `Acts 10:36`, and 6 occurrences of `1 John 5:6` with an inserted comma).
  2. L43: *"All mandatory Creative Commons (CC BY-SA 4.0, CC0 1.0) and translator/editor credits ... verified against disk and matched 1:1 to cited works in all three standalone editions"* — **False** (`B6` & `B7`: all CC BY-SA 4.0 and Sophia Scriptura URLs missing; multiple unbound/unused works and rubrics present in every edition).
  3. L16: *"zero unused references in `sections/homily/90-note.tex`"* — **False** (see `I4` & `I10`: `Chrysostom Hom. on John 17 §2` is credited for an idea in `10-homily.tex` L8 that actually follows Ambrose/Aquinas; unused rubrics/editions are bundled in the mega-bullets).
  4. L44: *"Automated scan confirmed 0 audit/repo/sandbox jargon tokens ... 0 AI clichés ... 0 text-as-agent verbs ... and full first-use expansion of every abbreviation in each standalone edition"* — **False** (see `B12`, `I8`, `I9`: `Unicode CSV`, `digital Latin text`, `electronic revision`, `Project Gutenberg`, `calendar lead`; `two opposite errors`, `anchor(s)`, `keystone`, `center of gravity`; `seals`, `crowns`; unexpanded `Vg.` at first use in `main` and unexpanded `NT` in `synthesis` and `homily`).
- **Concrete fix:** After remediating `B1`–`B12` and `I1`–`I10`, re-run actual deterministic verification and rewrite `research/production-review.md` to record only genuinely verified facts (never certifying assertions disproved by the files on disk).

---

### `B12` — Banned digitization/pipeline jargon leaked into reader-facing editions (`Unicode CSV`, `Project Gutenberg`, `electronic revision`, `digital Latin text`, `calendar lead`)
- **Locations:**
  - `sections/95-references.tex:L10`: `(public domain, Unicode CSV with Nestle--Aland variants)` — **`Unicode CSV` is explicitly banned verbatim by `guidance/editorial.md` L408!**
  - `sections/95-references.tex:L28, L31, L33, L35, L36`: `digital Latin text via Sophia Scriptura` (5 lines / 6 works) and `L27, L29, L32, L37`: `digital Greek text via Sophia Scriptura` (4 lines / 5 works).
  - `sections/95-references.tex:L39`, `sections/synthesis/90-apparatus.tex:L14`, `sections/homily/90-note.tex:L21`: `electronic revision by David McClamrock (Project Gutenberg eBook 19950)`.
  - `calendar lead` (pipeline/tracker jargon) appears **10 times** in reader-facing files: `sections/20-appointed-texts.tex:L4, L8, L162`; `sections/30-detailed-commentary.tex:L9, L98`; `sections/80-liturgical-resolution.tex:L19, L41`; `sections/synthesis/30-themes.tex:L11, L37`; `sections/synthesis/90-apparatus.tex:L8`; `sections/homily/90-note.tex:L13`.
- **Concrete fix:** Delete `Unicode CSV`, `electronic revision ... Project Gutenberg eBook 19950`, and `digital Latin/Greek text`; cite the published books cleanly (with Sophia Scriptura's attribution name, work URL, and license URL required under `B7`), and replace `calendar lead` with plain reader English (e.g., *"attested in secondary liturgical calendars but not yet verified directly against the 2002/2008 Latin altar Missal"*).

---

## Important Findings (`I1`–`I10`)

### `I1` — Secondary patristic/catena precision slips (Bede sandal-latchet vs. Victor of Antioch; dove/raven/"carrion" conflation; Jerome `15.55.10` "bread to the eater")
- **Locations & disk evidence:**
  1. **`sections/30-detailed-commentary.tex:L79`:** Credits **Bede** for noting *"that stooping to loose a sandal strap was the lowliest task of a servant---and also evokes the levirate custom..."* Actual `bede/.../mark-1-4-8.toml` contains ONLY the levirate/Bridegroom explanation and the dead-skins/Incarnation explanation (`Corrigia ergo calceamenti est ligatura mysterii`). The servant-station remark (`"Not even in the station of his servant am I worthy to be reckoned"`) in `Catena Aurea in Marcum` `01-04-08.toml` is attributed to **`Pseudo-Chrys., Vict. Ant. e Cat. in Marc.`** (Victor of Antioch), NOT Bede!
  2. **`sections/30-detailed-commentary.tex:L87`:** States that *"Bede (In Marcum, I), Nazianzen (Oration 39, §16), and Augustine (Tractates 5--6) converge on three classical reasons"* (Noah's dove with olive branch; dove without gall; *"unlike a raven that feeds on carrion and abandons the ark"*). On disk: Bede (`mark-1-9-11.toml`) mentions ONLY simplicity / no gall (`a malitia fellis alienum`); Nazianzen (`39.16.toml`) mentions ONLY honoring the Body and Noah's dove proclaiming the end of the Deluge (no olive branch, no gall, no raven); Augustine (`Tractate 6`) discusses the dove without gall, the olive branch (= charity), and the raven dying in the waters / seeking its own — with **zero** mention of `"feeds on carrion"` (`carrion: 0 hits` across all bound texts).
  3. **`sections/30-detailed-commentary.tex:L36` & `sections/60-lane-covenant-water-and-blood.tex:L16`:** Claim Jerome (`In Isaiam`, XV, on `Is. 55:10–11`) reads `"bread to the eater"` as *"Eucharistic sustenance"* / *"upon the altar"*. Actual `jerome/.../15-55-10.toml` explicitly defines `panem` as **`panem doctrinae evangelicae` / `panem doctrinae Dei`** (the bread of evangelical doctrine / God's teaching, not the Eucharistic altar; Jerome's Eucharistic exposition appears in `15.55.1` on `vinum et lac` and LXX `adipem`, not `15.55.10`).
- **Concrete fix:** Attribute the servant-station remark in `30-detailed-commentary` L79 to Victor of Antioch's Mark catena (via *Catena Aurea*) rather than Bede; assign each dove motif in L87 accurately to its actual author and remove the unsourced `"feeds on carrion"`; and revise `30-detailed-commentary` L36 and `60-lane` L16 so Jerome `15.55.10` reads `"bread to the eater"` as evangelical teaching (`panem doctrinae evangelicae`).

---

### `I2` — Inline Douay–Rheims misquotations and unlabeled own translations inside double quotation marks
- **Locations & disk evidence:** While all 11 block quotes in `sections/20-appointed-texts.tex` match tracked Challoner DR `.tsv` files verbatim (0 diffs), several inline `"..."` strings drift or conceal unlabeled own translations:
  1. `sections/50-lane-consecration-waters-rebirth.tex:L6`: quotes `"a baptism of penance for the remission of sins" (Mark 1:4)`. Actual Challoner DR `Mark 1:4` is `"the baptism of penance, unto remission of sins"` (the printed string blends DR `Luke 3:3` with KJV/RV).
  2. `sections/30-detailed-commentary.tex:L22`: quotes `"I have put my Spirit upon him"` without labeling it Brenton LXX `Is. 42:1` (Challoner DR `Is. 42:1` reads `"I have given my spirit upon him"`, as printed in `40-lane:L6`).
  3. `sections/30-detailed-commentary.tex:L32`: quotes `"without silver and without price"` — absent from DR (`"without money, and without any price"`), RV (`"without money and without price"`), and Brenton (`"without money or price"`); this is an unlabeled own translation of Vulgate `absque argento`.
  4. `sections/30-detailed-commentary.tex:L56`: quotes `"the word which He sent unto the children of Israel"` (unlabeled RV/KJV wording with capitalized `He`; Challoner DR `Acts 10:36` reads `"God sent the word to the children of Israel"`).
  5. `sections/10-opening.tex:L21`, `sections/30-detailed-commentary.tex:L66`, `sections/60-lane-covenant-water-and-blood.tex:L12`, `sections/90-scope.tex:L18`, `sections/synthesis/30-themes.tex:L31`, `sections/synthesis/40-commentary.tex:L31`: print `"not by water only, but by water and blood"` — inserting a comma absent from Challoner DR `1 John 5:6` (`"not by water only but by water and blood"`, printed accurately in `20-appointed-texts:L103`, `60-lane:L6`, and `homily/10-homily:L18`).
  6. `sections/20-appointed-texts.tex:L14`: prints `"When the Lord was baptized"` in double quotation marks as an unlabeled own gloss of `Baptizato Domino`.
- **Concrete fix:** Align every inline Douay–Rheims quotation character-for-character with the tracked Challoner `.tsv` files (or explicitly label Brenton LXX / 1895 RV where those controls are quoted), and remove quotation marks around own Latin glosses (`When the Lord was baptized`, `without silver and without price`).

---

### `I3` — Forbidden numbered section references, wrong section order, and meta self-narration in `sections/10-opening.tex:L24`
- **Location:** `sections/10-opening.tex:L24`
- **Quoted text:** *"The pages that follow present the appointed texts and their rights boundaries (Section 2), a sequential commentary across every liturgical moment (Section 3), dedicated expositions of all three interpretations through the four senses of Scripture (Sections 4--6), a structured cross-comparison (Section 7), a practical resolution of every rubric and lawful option for Sunday, January 10, 2027 (Section 8), an explicit account of scope and boundaries (Section 9), a complete bibliography (Section 10), and the scriptural date and location orientation appendix."*
- **Defects:**
  1. `guidance/liturgy/propers-three-documents.md` forbids numbered section references because the propers template leaves all sections unnumbered.
  2. The listed order is factually wrong: in `main.tex`, `generated/scriptural-date-location` comes **before** `80-liturgical-resolution`, `90-scope`, and `95-references`, not after Section 10!
  3. Meta self-narration (*"The pages that follow present..."*) violates `guidance/editorial.md` ("Let the work disappear").
- **Concrete fix:** Delete L24 entirely (or replace it with a single concise unnumbered orientation sentence naming the sections by topic if needed, matching `main.tex`'s actual order).

---

### `I4` — Grouped mega-bullet `References` in `synthesis/90-apparatus.tex` (3 bullets) and `homily/90-note.tex` (2 bullets) obscure citations and conceal unused works
- **Locations:** `sections/synthesis/90-apparatus.tex:L12–14`; `sections/homily/90-note.tex:L19–21`
- **Defect:** Collapsing ~35 works into 3 giant bullets in `synthesis` and ~20 works into 2 giant bullets in `homily` makes verification opaque and concealed multiple unused/unbound entries (`IGMR 355`, `GIRM 63, 79`, `Chromatius 1.1–3, 2.3`, `Chrysostom Hom. 18`, `Bellarmine Expl. 11`, `Jerome In Is. IV`, `Catena Aurea 1:4–11`, `Chrysostom Hom. on John 17 §2`).
- **Concrete fix:** Break both reference lists into clean, compact per-work or per-author bullet items (matching the clean layout of `95-references.tex`, while remaining compact enough to preserve `synthesis` within 10–12 pp. and `homily` within 4–6 pp.), containing **only** works and loci actually used in that standalone edition.

---

### `I5` — `sections/synthesis/40-commentary.tex` presents thinly disguised sequential lane recaps rather than genuinely interleaved comparison
- **Location:** `sections/synthesis/40-commentary.tex:L5–38`
- **Defect:** Each of the three subsections devotes ~85–90% of its prose (both detailed bullets) to a single interpretation — Q1 = Lane 1 (`L9–13`), Q2 = Lane 2 (`L21–25`), Q3 = Lane 3 (`L33–37`) — followed by a perfunctory 1–2 sentence closing nod (`The other two interpretations engage/balance/steady...`). `guidance/liturgy/propers-three-documents.md` requires the concise commentary to organize around shared exegetical questions and genuinely interleave how the three interpretations answer each question in dialogue.
- **Concrete fix:** Restructure each subsection so the bullet points themselves place all three interpretations in direct, proportional conversation on the shared question (e.g., showing how Cyril/Jerome, Hilary/Aquinas, and Augustine/Bede read the *same* Jordan pericope, psalm, or Johannine witness differently rather than siloing each lane into its own subsection).

---

### `I6` — `sections/synthesis/30-themes.tex` violates "Cite like a book" with dense inline bibliographic/translator strings
- **Location:** `sections/synthesis/30-themes.tex:L11–37`
- **Quoted examples:** `(Homilies on Matthew, 12, Nicene and Post-Nicene Fathers [NPNF], Series 1, Vol. 10)`, `(Mame 1922 p. 51; Hadrianum Wilson 1915 pp. 17--18; Bl. Ildefonso Schuster, Vol. 1, pp. 408--409)`, `(trans. John O'Sullivan, 1866)`, `(Oxford 1842, trans. John Dalgairns)`.
- **Defect:** Violates `guidance/editorial.md` L491–493 (*"Who made a translation is recorded once, in the references; the body names the author and work... Cite like a book"*) and `propers-three-documents.md` (*"Two pages of authorities with one-line verdicts orient no one"*).
- **Concrete fix:** Keep author and short work title cleanly in running prose (preserving first-use expansions only for abbreviations still needed in the body, or expanding `PL`/`PG`/`CSEL`/`NPNF` cleanly once in `90-apparatus.tex` if moved there) and move all series volumes, translators, publishers, and print years strictly into `90-apparatus.tex` `References`. (Keep paragraph lengths ≤120 words and ≤2 consecutive prose paragraphs, which currently pass cleanly.)

---

### `I7` — Composite-thesis over-crediting ("led by A, B, C, D, E...") and closing synthesis roll calls in `main`
- **Locations:**
  - `sections/10-opening.tex:L19–21`
  - `sections/40-lane-trinitarian-theophany.tex:L8, L31`
  - `sections/50-lane-consecration-waters-rebirth.tex:L8, L38`
  - `sections/60-lane-covenant-water-and-blood.tex:L8, L31`
- **Defect:** Opening sentences of the form *"led by St. Gregory of Nazianzus, St. Hilary of Poitiers, St. Basil of Caesarea, St. Thomas Aquinas, and St. Ambrose of Milan, joined by St. Bede, St. Athanasius of Alexandria, St. Robert Bellarmine, and Bl. Ildefonso Schuster... these teachers show that..."* credit every listed writer with the entire composite thesis (explicitly warned against in `guidance/liturgy/propers-three-documents.md` L321–324). Likewise, each lane ends with a repetitive `Cross-Proper Synthesis and Liturgical Coherence` paragraph reciting the whole Mass order from Entrance to Dismissal.
- **Concrete fix:** State each interpretation's central claim cleanly in the opening paragraph without attaching an exhaustive 8–9 author roll call to the composite thesis (credit each author strictly for the specific point they make in the exposition paragraphs), and replace the formulaic closing roll calls with a tighter theological conclusion grounded in the actual texts discussed.

---

### `I8` — AI clichés and text-as-agent verbs across `main` and `synthesis`
- **Locations:**
  - **AI clichés:** `sections/30-detailed-commentary.tex:L40` (`anchors the storm-theophany`), `L56` (`two opposite errors`), `L58` (`planting the anchor`); `sections/40-lane-trinitarian-theophany.tex:L14` (`divine anchor`); `sections/50-lane-consecration-waters-rebirth.tex:L16` (`anchor this consecration`); `sections/60-lane-covenant-water-and-blood.tex:L12` (`lay the sacramental keystone`); `sections/70-comparison.tex:L16` (`shift the center of gravity`); `sections/synthesis/40-commentary.tex:L46, L47` (`Central anchor:` twice).
  - **Text-as-agent verbs:** `sections/30-detailed-commentary.tex:L103` (`seals the assembly's reception`); `sections/60-lane-covenant-water-and-blood.tex:L18` (`crowns this interpretation`); `sections/synthesis/40-commentary.tex:L15` (`seals him as the sole interior Baptizer`).
- **Concrete fix:** Replace each stock metaphor and text-as-agent verb with direct, concrete theological prose (e.g., `"two rival distortions"` -> name the two positions directly without the stock frame; replace `anchor`/`keystone`/`center of gravity`/`seals`/`crowns` with plain verbs describing what the liturgy or commentator actually states).

---

### `I9` — Unexpanded abbreviations at first use in standalone editions (`Vg.` in `main`; `NT` in `synthesis` and `homily`; `NPNF 1`/`NPNF 2` drift in `synthesis`)
- **Locations:**
  - **`main`:** `Vg.` first appears unexpanded at `sections/50-lane-consecration-waters-rebirth.tex:L30` (`Ps. 29 [Vg. 28]:3, 10`); earlier sections wrote out `Vulgate` without introducing `[Vg.]`.
  - **`synthesis`:** `NT` appears unexpanded at `sections/synthesis/90-apparatus.tex:L12` (`Byzantine Textform Greek NT`). Also `30-themes:L11` introduces `NPNF, Series 1, Vol. 10`, then `L19, L23, L31, L35, L37` switch to unintroduced shorthand `NPNF 1` / `NPNF 2`.
  - **`homily`:** `NT` appears unexpanded at `sections/homily/90-note.tex:L19` (`Byzantine Greek NT`).
- **Concrete fix:** Introduce `Vulgate [Vg.]` on first use in `main` (`sections/20-appointed-texts.tex` L64); spell out `New Testament` (never bare `NT`) in `synthesis/90-apparatus.tex` and `homily/90-note.tex`; and standardize `NPNF, Series 1/2` consistently in `synthesis`.

---

### `I10` — Homily craft triad (`10-homily.tex:L22`) and pastoral-note source mismatch (`90-note.tex:L9, L21`)
- **Locations:** `sections/homily/10-homily.tex:L8, L18, L22`; `sections/homily/90-note.tex:L9, L19–21`
- **Defects:**
  1. `10-homily.tex:L22` contains the three-venue relatable life-inventory phrase *"whether in our own household, at work, or in the pew beside us"* (flagged by `propers-three-documents.md`'s caution against demographic/life-setting lists).
  2. `90-note.tex:L9` credits St. John Chrysostom (`Homilies on John`, Homily 17, §2: *"baptism needing Christ's power"*) for `10-homily.tex:L8`, whereas L8 actually speaks of the water needing *"to be made holy by the touch of his sinless flesh"* — which is St. Ambrose (*In Lucam* II) quoted in **St. Thomas Aquinas, `ST`, III, q. 39, a. 1** (neither Ambrose nor `a. 1` is cited in `90-note.tex`!).
  3. `10-homily.tex:L18` combines *"after he had given up the Spirit"* (`John 19:30`) with Baptism and Eucharist and attributes that synthesis in `90-note.tex:L9, L21` solely to Bede (`first-john-138`, which has neither `John 19:30` nor the Eucharist — see `B1`!).
- **Concrete fix:** Replace L22's three-venue triad with a direct, concrete moral sentence (preserving spoken word count near ~1,528 words); update `90-note.tex:L9, L21` to credit Aquinas `ST`, III, q. 39, a. 1 (quoting Ambrose) for L8 (removing unused Chrysostom `Hom. on John 17 §2` unless actually echoed in L8), and credit Ambrose `De Mysteriis` §20 (and/or Eucherius `1.2` strictly for `John 19:30, 34` without attributing the Eucharist to Eucherius or Bede) alongside Bede's actual `first-john-138` witness.

---

## Minor / Polish Findings (`M1`–`M6`)

- **`M1` — `research/chronology-inputs.toml` omits `Ps. 29:11b` refrain verse:** Under `responsorial-psalm-common`, `citations` lists `Psalm 29:1a, 2, 3ac-4, 3b, 9b-10` without the refrain verse `Psalm 29:11b` (whereas `responsorial-psalm-year-b` includes its refrain verse `Is. 12:3` inside `Isaiah 12:2-3, 4bcd, 5-6`). Adding `11b` (or noting the refrain exclusion explicitly) improves symmetry.
- **`M2` — Parenthetical `notice` in `sections/30-detailed-commentary.tex:L72`:** `(notice John's singular "the sin,"...)` has a slight lecturing imperative tone; tighten to `(John uses the singular "the sin,"...)`.
- **`M3` — Digital-channel wording for Bede *In Marcum* in `sections/95-references.tex:L30` and `sections/synthesis/90-apparatus.tex:L14`:** `public-domain Latin derivative via Latin Wikisource and Corpus Corporum` reads like an internal repository clearance note. Cite `ed. J.-P. Migne, PL 92` cleanly as a book (or, if naming the online editions, give standard bibliographic form without the pipeline term `"derivative"`).
- **`M4` — Uniform `cujus`/`cuius` spelling across editions:** `95-references.tex:L20` prints `Deus, cujus Unigenitus` while L19 and body prose print `Deus, cuius Unigenitus`. Standardize alongside the `B8` Alternative Collect fix.
- **`M5` — `sections/homily/10-homily.tex:L4` accent:** `creche` -> `cr\`eche` (`crèche`) for clean print typography.
- **`M6` — Re-verification after edits (`web-edition.toml` & PDFs):** After fixing `B1`–`B12` and `I1`–`I10`, rebuild all three PDFs (`main.pdf`, `synthesis.pdf`, `homily.pdf`) to verify page counts (especially keeping `synthesis.pdf` at 10–12 pp. and Page 1 strictly within Physical Page 1 after expanding `90-apparatus.tex` from 3 bullets to clean per-work entries), re-run `tools/web-edition` in the repository's pinned Markdown `3.10.3` environment to refresh `web-edition.toml` SHA-256 digests and rendered word counts, and re-run all four `tools/check-content-preflight` editions plus `scripts/_proper_study.py source-dispositions`.
