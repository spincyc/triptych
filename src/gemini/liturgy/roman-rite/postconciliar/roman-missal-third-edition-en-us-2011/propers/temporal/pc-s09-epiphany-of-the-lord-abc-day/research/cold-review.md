# Independent Blind-Reader Cold Review — The Epiphany of the Lord: Mass during the Day (`PC-S09-ABC-DAY`)

- **Target Leaf:** `src/gemini/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s09-epiphany-of-the-lord-abc-day`
- **Formula / Occasion:** `PC-S09-ABC-DAY` — The Epiphany of the Lord: Mass during the Day (U.S. Lectionary No. 20; *Ordo lectionum Missae* [OLM] 1981, n. 20; transferred Sunday, 3 January 2027, Liturgical Year 2026–2027)
- **Reviewed Artifacts:** All three standalone editions (`main.tex` + `sections/10–95`, `synthesis.tex` + `sections/synthesis/10–90`, `homily.tex` + `sections/homily/10, 90`), leaf metadata and research controls (`publication.toml`, `proper-components.toml`, `web-edition.toml`, `instance/manifest.md`, `propers/verified.md`, `research/context.md`, `research/scope.md`, `research/interpretations.md`, `research/production-review.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/chronology-inputs.toml`, `research/review-dependencies.toml`), shared formulary owner (`../shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`), and direct spot-checks against tracked primary sources under `src/sources/`.
- **Guidance Audited Against:** `guidance/editorial.md`, `guidance/liturgy/postconciliar-propers.md`, `guidance/liturgy/propers-three-documents.md`, `guidance/liturgical-text-publication-policy.md`, `guidance/web-editions.md`.
- **Release Verdict:** **BLOCKED — DO NOT RELEASE.**
- **Finding Counts:** **9 Blocking (`B1`–`B9`)** | **8 Important (`I1`–`I8`)** | **5 Minor / Polish (`M1`–`M5`)**

---

## Executive Summary & Verification Boundaries

### What Passed Independent Disk Verification
- **Automated mechanical checks (all exited `0`):**
  - `tools/tpt calendar-days day --calendar postconciliar --date 2027-01-03 --format json` matches the verbatim JSON in `instance/manifest.md` (L34) and `research/context.md` character for character.
  - `scripts/_proper_study.py source-dispositions --provider gemini --document ... --mode source` exited `0`.
  - `tools/check-proper-components --phase content`, `tools/check-web-edition`, `tools/document-schema check`, and `tools/check-generation-metadata` all exited `0`.
  - `tools/check-content-preflight` for `leaf`, `research`, `synthesis`, and `homily` all exited `0` (demonstrating that mechanical preflight does not catch semantic fabrications, wrong sermon/section loci, or misbound artifacts).
  - Zero `sophia-scriptura-claude` bindings and zero `restricted` artifacts inflated to `verified`/`inspected` across all 129 entries in `research/source-bindings.toml`.
- **Rights, withheld modern texts, and calendar/rubrical accuracy:**
  - Zero reproduction, reconstruction, or close paraphrase of copyrighted CCD/NABRE/Grail or ICEL 2010/2011 wording for the Entrance Antiphon (*Ecce advenit Dominator Dominus*), Communion Antiphon (*Vidimus stellam eius in Oriente*), Epiphany Preface (`epiphany-1`), proper *Communicantes* for Epiphany, Solemn Blessing n. 4, or the optional Announcement of Easter.
  - The three public-domain Mame 1922 Latin oration bodies (*Deus, qui hodierna die Unigenitum tuum*, *Ecclesiae tuae, quaesumus, Domine*, *Caelesti lumine, quaesumus, Domine*; Mame 1922 pp. 47, 48–49, 52) match the tracked Mame 1922 TSV and `postconciliar-proper-latin-provenance-v1.toml` target-normalized Latin verbatim, with zero ICEL 2010/2011 English echoes in the indirect descriptions.
  - All Challoner Douay–Rheims study-English quotations in `sections/20-appointed-texts.tex` and `sections/homily/10-homily.tex` match `src/sources/bibles/douay-rheims/` verbatim.
  - Calendar rank (**Table of Liturgical Days, Part I, place 2**), U.S. Sunday transfer to 3 January 2027 (replacing Second Sunday after the Nativity and omitting Most Holy Name of Jesus), required *Gloria* (GIRM 53) and Creed (GIRM 68), EP I–III pairing and EP IV exclusion (GIRM 365d), unextracted white vestments (`IGMR 346`), accurate `Ps 72:1–2` vs. Vulgate `Ps 71:2` verse fusion, and 1:1 alignment of all 12 `pc-s09-day-*` branch IDs between `sections/80-liturgical-resolution.tex` and `instance/manifest.md` are all verified clean.
- **Primary-source loci verified accurate on disk:** St. Augustine on `Ps. 71 [72]` (`§§1–2, 13–14` quotes verbatim); St. Robert Bellarmine (`Explanations 7, 11` Jordan endorsement and `v. 12` quotation verbatim); St. Hilary (`In Matt. 1`); St. Jerome (`In Matt. 1.3` Balaam/Juvencus/`Librariorum hic error est`, `In Eph. 3:10` `"Herod persecutes, but the Magi worship..."` verbatim); St. Cyril of Alexandria (`In Isaiam` V genuine bridges to `Eph. 2:11–17` and `Ps. 71 [72]:10–11`); St. John Chrysostom (`In Matt. VI` `Acts 17` altar parallel; `In Eph. VI` `syssoma` quote verbatim); St. Bernard of Clairvaux (`Epiphany Sermon I` Washbourne 1909 pp. 152–153 quotes verbatim); St. Thomas Aquinas (`ST` III q. 36 a. 7 quote verbatim); Bl. Schuster (`p. 403` `"profoundly dogmatic representation of the incarnate Word"` verbatim).
- **Homily craft controls verified clean:** `sections/homily/10-homily.tex` sits within target length (~1,610 spoken words, matching `90-note.tex`), contains zero lectern imperatives (`Listen`, `Notice`, `Look at`, `Pause`), zero Q&A `Because...` fragments, zero demographic/listener-inventory lists, zero Communion-in-the-hand assumptions, and zero withheld-prayer reconstructions.

### Environment Limitations (Candid Disclosure)
- **`tools/web-edition` could not re-render Markdown** in this sandbox because the host Python environment has `Markdown 3.11.4` installed against the repo's bound dependency lock `3.10.3`.
- **`tools/print-document build` could not re-compile PDFs** in this sandbox because `mktexfmt` fails building `pdflatex.fmt` under the sandbox's read-only TeXLive tree.
- Consequently, the SHA-256 Markdown hashes and compiled PDF page counts (`36` / `10` / `5` pp.) reported in `web-edition.toml` could not be independently regenerated here; all `.tex` structural, length, and link claims were audited directly from source files.

---

## Blocking Findings (`B1`–`B9`)

### `B1` — Wrong Chrysostom *Homilies on Matthew* English Artifact Bound (Homily LIX Instead of VI–VIII) + Misquoted Prevost/Riddle English
- **Where:**
  - `research/source-bindings.toml` (binding #75, `source_id = "artifact.john-chrysostom.homiliae-in-matthaeum.1888-prevost-riddle-english-web-2026-09-29.complete-page-text-358ca393"`, `loci = ["6", "7", "8"]`, `states = ["verified"]`)
  - `research/source-dispositions.toml` (`patristic-chrys-matt-en`)
  - `sections/30-detailed-commentary.tex:L53`
  - `sections/40-lane-star-sign-and-prophecy.tex:L16`
  - `sections/synthesis/40-commentary.tex:L11`
- **Problem:**
  1. **Misbound artifact:** The bound artifact `complete-page-text-358ca393` does **not** contain Homilies VI–VIII. Its `artifact.toml` on disk (`src/sources/works/john-chrysostom/homiliae-in-matthaeum/editions/1888-prevost-riddle-english-web-2026-09-29/artifacts/complete-page-text-358ca393/artifact.toml`) states explicitly: **`Complete Homily LIX on Matthew`**. Claiming `loci = ["6", "7", "8"]` as `verified` against an artifact containing only Homily LIX is a false verification record. The actual tracked NPNF I.10 English witness for Homilies VI–VIII is `artifact.nicene-and-post-nicene-fathers.series-1-volume-10.2026-09-17-ccel-web.ccel-text-adb8f1c9` (unbound).
  2. **Altered direct quotation inside `"..."`:** All three TeX locations quote Prevost/Riddle as:
     > ``not one of the many stars, or rather not a star at all, as it seems at least to me, but some invisible power transformed into this appearance''
     (and shortened ``not one of the many stars ...'' in `40` and `synthesis/40`).
     On disk, `ccel-text-adb8f1c9/source.txt` (Homily VI) reads verbatim:
     > **"not of the common sort, or rather not a star at all, as it seems at least to me, but some invisible power transformed into this appearance"**
     A back-translation of Greek `οὐδὲ τῶν πολλῶν` was spliced inside quotation marks attributed to Prevost and Riddle.
- **Fix:** Replace binding #75 (and `source-dispositions.toml` `patristic-chrys-matt-en`) with `artifact.nicene-and-post-nicene-fathers.series-1-volume-10.2026-09-17-ccel-web.ccel-text-adb8f1c9` (inspecting Homilies VI–VIII directly), and restore the verbatim Prevost/Riddle wording (`"not of the common sort, or rather not a star at all, as it seems at least to me, but some invisible power transformed into this appearance"`) in `sections/30-detailed-commentary.tex:L53`, `sections/40-lane-star-sign-and-prophecy.tex:L16`, and `sections/synthesis/40-commentary.tex:L11`.

---

### `B2` — Fabricated Patristic Bridge Attributed to St. Jerome on `Mal. 3:1` (`Ps. 71 [72]:2` and `John 5:22` Absent from `3-1.toml`)
- **Where:**
  - `research/source-bindings.toml:L605` (binding #68: `identifies Dominator coming to his temple with the Son of God, citing Ps 71 [72]:2 and John 5:22`)
  - `research/scope.md:L18`, `research/interpretations.md:L9–10`
  - `sections/20-appointed-texts.tex:L16`
  - `sections/30-detailed-commentary.tex:L10`
  - `sections/40-lane-star-sign-and-prophecy.tex:L10`
  - `sections/50-lane-coheirs-and-nations.tex:L8`
  - `sections/90-scope.tex:L12` (calling this a `"remarkable patristic bridge"`)
  - `sections/synthesis/30-themes.tex:L11`
  - `sections/synthesis/40-commentary.tex:L24`
- **Problem:** Across ten files, the study claims that St. Jerome (*Commentarii in Malachiam* on `Mal. 3:1`) directly links Malachi's *Dominator* to **`Ps. 72 (Vulgate 71):2`** and **`John 5:22`**. Direct inspection of the complete tracked passage `src/sources/works/jerome/commentarii-in-malachiam/editions/2026-sophia-scriptura-pl25-latin/passages/3-1.toml` (PL 25:1640d–1642c) confirms that **neither `Ps. 71 [72]:2` nor `John 5:22` appears anywhere in the passage**. What Jerome actually teaches on `Mal. 3:1` is that the messenger (*angelum*) is John the Baptist, that *Dominator* is the Savior (*Creator est omnium, et angelus testamenti, et magni consilii angelus*), and that *templum suum* signifies the Church / living stones of believers (`1 Pet. 2:5`, `1 Cor. 3:16`), rejecting expectations of a rebuilt Jewish temple.
- **Fix:** Remove every claim that Jerome on `Mal. 3:1` cites `Ps. 71 [72]:2` or `John 5:22` across all ten files, and accurately report Jerome's actual `3-1.toml` teaching (`Creator`, `angelus magni consilii`, spiritual temple of believers in `1 Pet. 2:5` and `1 Cor. 3:16`).

---

### `B3` — Fabricated Attributions to St. Cyril of Alexandria on `Mal. 3:1` (`Mal. 1:11`, Purifying Priesthood, and Eucharistic Offering Absent from `12-3-1.toml`)
- **Where:**
  - `research/source-bindings.toml:L659` (binding #74)
  - `sections/30-detailed-commentary.tex:L10`
  - `sections/50-lane-coheirs-and-nations.tex:L8`
  - `sections/95-references.tex:L8` (cites `Mal. 1:11` in biblical references solely for this claim)
  - `sections/synthesis/40-commentary.tex:L51` (`Universal temple (Mal. 1:11)`)
  - `sections/synthesis/90-apparatus.tex:L22` (`Mal. 1:11`)
- **Problem:** The study attributes to St. Cyril of Alexandria (*In XII Prophetas Minores* on `Mal. 3:1`, `12-3-1.toml`) the claim that Christ comes to *"purify the priesthood and replace Levitical shadows with a pure spiritual offering offered among the nations (`Mal. 1:11`)"* / *"spiritual Eucharistic offering"*. Direct inspection of the complete Greek passage `src/sources/works/cyril-of-alexandria/commentarius-in-xii-prophetas-minores/editions/2026-sophia-scriptura-pg71-72-greek/passages/12-3-1.toml` (**PG 72, col. 329**, not vague `PG 71–72`) shows that **neither `Mal. 1:11`, nor purifying the priesthood, nor "from the rising of the sun to its setting," nor "Eucharistic offering" appears in `12-3-1.toml`**. Cyril genuinely uses `ἐπιφαινόμενος` (manifesting himself), reads the temple as Christ's body from the Virgin / Jerusalem / the Church, and teaches that as Angel of the New Covenant he delivers teachings surpassing the Law, shadow, and types (`τὰ ὑπὲρ νόμον καὶ τὰ ἐπέκεινα σκιᾶς καὶ τύπων`, citing `Deut. 18:18`, `Isa. 9:5–6`, `Ps. 44:2`).
- **Fix:** Remove the fabricated `Mal. 1:11`, priesthood-purification, and Eucharistic-offering claims attributed to Cyril on `Mal. 3:1`, report what `12-3-1.toml` actually states, drop ungrounded `Mal. 1:11` from the reference lists (`95-references.tex:L8`, `synthesis/90-apparatus.tex:L22`), and cite exact volume/column **PG 72, col. 329**.

---

### `B4` — Systematic Wrong Sermon/Section Numbers and Swapped Passages Across Pope St. Leo the Great (*Sermons* XXXI, XXXIII, XXXIV, XXXVI)
- **Where:**
  - `research/source-bindings.toml:L726–758` (bindings #82–85), `research/source-dispositions.toml:L924–968`, `research/interpretations.md:L9–11`
  - `sections/30-detailed-commentary.tex:L57, L70`
  - `sections/40-lane-star-sign-and-prophecy.tex:L20`
  - `sections/50-lane-coheirs-and-nations.tex:L24`
  - `sections/60-lane-poverty-sacrifice-and-vision.tex:L20`
  - `sections/95-references.tex:L28`
  - `sections/synthesis/30-themes.tex:L25`
  - `sections/synthesis/40-commentary.tex:L12, L16, L26, L39`
  - `sections/synthesis/90-apparatus.tex:L40`
- **Problem:** Direct verification against `ccel-text-7bb1db6e/source.txt` (NPNF II.12, trans. Feltoe) and the bound `christmas-handbooks-leo-sermo-*.toml` passages exposes four interlocking attribution errors:
  1. **Sermon XXXIV §1 vs. Sermon XXXI §1:** The verbatim Feltoe quote `"He therefore who gave the sign, gave to the beholders understanding of it, and caused inquiry to be made about that, of which He had thus caused understanding, and after inquiry made, offered Himself to be found."` (`30-detailed-commentary.tex:L57`) — and its paraphrase in `40-lane:L20`, `synthesis/40-commentary.tex:L12`, `95-references.tex:L28`, `synthesis/90-apparatus.tex:L40` — is attributed to **Sermon XXXIV, §1**. On disk (`ccel-text-7bb1db6e/source.txt`, L15037 ff.), this exact sentence belongs to **Sermon XXXI, §1** (*I. The Epiphany a necessary sequel to the Nativity*). Sermon XXXIV is not actually quoted anywhere in the study.
  2. **Sermon XXXI §3 vs. Sermon XXXVI §1:** `60-lane:L20`, `synthesis/40-commentary.tex:L39`, and `source-bindings.toml:L744–749` cite **Sermon XXXI, §3** for the believers' spiritual offering of gold, frankincense, and myrrh. On disk, `christmas-handbooks-leo-sermo-31.3.toml` is entirely about **Herod's massacre of the Innocents and the Flight into Egypt** (*"And when the wise men had returned to their own land, and Jesus had been carried into Egypt at the Divine suggestion, Herod's madness blazes out..."*). The spiritual threefold offering in believers' hearts is in **Sermon XXXVI, §1** (`christmas-handbooks-leo-sermo-36.1.toml`).
  3. **Sermon XXXIII §4 vs. Sermon XXXIII §§2 and 5:** `50-lane:L24`, `synthesis/40-commentary.tex:L16, L26`, and `source-bindings.toml:L753–758` cite **Sermon XXXIII, §4** for the Magi as Gentile first-fruits and Abraham's star-like posterity. On disk, `christmas-handbooks-leo-sermo-33.4.toml` is actually about **returning by another route (*per aliam viam*) to walk in a new life** (while Feltoe's `ccel-text-7bb1db6e` §IV covers the Innocents and Flight into Egypt). In Feltoe's NPNF II.12 numbering, Abraham's posterity `"compared to the stars in multitude"` is **Sermon XXXIII, §2** (`L15194–15213`), and `"the day of our first-fruits and the commencement of the nations' calling"` is **Sermon XXXIII, §5** (`L15279–15283`).
  4. **Altered quote (`30-detailed-commentary.tex:L70`):** Places `"first-fruits of the Gentiles"` in quotation marks attributed to Leo, whereas Feltoe's actual wording in Sermon XXXIII, §5 is `"the day of our first-fruits and the commencement of the nations' calling"`. Also `source-bindings.toml` #83 (`sermo-31.2`) mis-summarizes `31.2` as containing the `31.1` star/grace passage.
- **Fix:** Correct every Leo sermon/section citation and binding summary across all editions (`Sermon XXXI, §1` for `"He therefore who gave the sign..."`; `Sermon XXXI, §2` for the anti-heretical gift confession; `Sermon XXXIII, §§2, 5` for Abraham's stars and `"the day of our first-fruits"`; `Sermon XXXVI, §1` for the believers' spiritual threefold offering), remove phantom `Sermon XXXIV, §1` and misapplied `Sermon XXXI, §3` / `XXXIII, §4` claims, and quote Feltoe verbatim.

---

### `B5` — Multiple Fabricated or Wrong-Locus Patristic, Doctoral, and Liturgical Attributions (Chrysostom, Jerome, Aquinas, Augustine, Schuster)
Each of the following claims was checked directly against its tracked source on disk and found false or assigned to the wrong locus:

1. **St. John Chrysostom, *Homilies on Matthew*, Homily VIII (`sections/30-detailed-commentary.tex:L63`):** Claims Chrysostom reconciles Matthew's "house" with Luke's "manger" by explaining that *"Mary laid the newborn in a manger when crowded Bethlehem offered no room, and later moved into an ordinary house where the Magi found her."* **False.** In `ccel-text-adb8f1c9/source.txt` (Homily VIII), Chrysostom says the Magi saw **`"a manger, and a shed, and a mother in poor estate"`** and never offers that relocation harmonization.
2. **St. John Chrysostom, *Homilies on Matthew*, Homily VII (`sections/30-detailed-commentary.tex:L60`, `sections/homily/10-homily.tex:L5`, `sections/homily/90-note.tex:L9`, `research/interpretations.md:L23`):** Attributes the specific distance **"five miles"** (`"walk five miles"`, `"refusing a five-mile walk to Bethlehem"`) directly to Chrysostom's Homily VII (`90-note.tex:L9` explicitly summarizes Homily VII as `"scribes refusing a five-mile walk to Bethlehem"`). **False.** Zero occurrences of `five`, `miles`, `furlongs`, or `stadia` appear anywhere in Homilies VI–VIII on disk; Chrysostom writes `"those who were settled about the very city"` / `"near at hand"`.
3. **St. Jerome, *Commentary on Isaiah*, Book XVII (`sections/30-detailed-commentary.tex:L22`, `sections/95-references.tex:L8`):** Claims Jerome on `Isa. 60:6` (`17-60-6.toml`) traces Madian, Epha, and Saba to Abraham through **Keturah (`Gen. 25:1–4`)** and adds `Gen. 25:1–4` to `95-references.tex:L8`. **False.** `17-60-6.toml` never mentions Keturah or `Gen. 25:1–4` (it cites `3 Kings 10` [Queen of Sheba] and Ishmael for Cedar/Nabajoth). Likewise, `"rise from the dust of former sin"` attributed to Jerome on `Isa. 60:1` (`30-detailed-commentary.tex:L22`) does not appear in `17-60-1.toml`.
4. **St. Jerome, *Commentary on Ephesians*, Book II (`sections/30-detailed-commentary.tex:L40`, `sections/50-lane-coheirs-and-nations.tex:L18`, `sections/70-comparison.tex:L15`, `sections/synthesis/40-commentary.tex:L25`, `research/interpretations.md:L10`, `sections/95-references.tex:L8`):** Claims Jerome resolves `Eph. 3:5` by citing **`Ps. 2:8`** and teaching that earlier prophets did not know Gentiles would be admitted **"without the yoke/burden of Mosaic circumcision."** **False.** On `Eph. 3:5–6` (`complete-reading-fffd9de7/source.txt`), Jerome cites `Gen. 22:18`, `49:10`, `Isa. 7:14`, `11:10`, `Ps. 21:28`, `Ps. 71:11`, and `Ps. 79:15–18` (**not `Ps. 2:8`**) and resolves `Eph. 3:5` by distinguishing (a) "sons of men" from "sons of God" (`Ps. 81:6`) and (b) foreknowing in spirit from seeing accomplished in deed (`John 1:29`, `Luke 10:24`) — never "without Mosaic circumcision" (on v. 6 he explains Gentiles are co-heirs with Israel, or better, fellow heirs with Christ so that God himself is our inheritance).
5. **St. Thomas Aquinas, *Summa Theologiae* III, q. 36 (`sections/30-detailed-commentary.tex:L60`, `sections/40-lane-star-sign-and-prophecy.tex:L22`, `sections/synthesis/40-commentary.tex:L13`, `research/source-bindings.toml` #103–104):** Attributes Aquinas's explanation of **why the star hid near Jerusalem** to **`aa. 5–6`** (`ST` III, q. 36, aa. 5–6). **Wrong articles.** Article 5 asks whether Christ's birth was fittingly manifested by angels/star; Article 6 treats the chronological order of manifestation (shepherds, Magi, Simeon/Anna). Aquinas explains why the star hid near Jerusalem in **Article 8, Reply to Objection 3 (`ST` III, q. 36, a. 8, ad 3)** — and `III.36.8.reply-3` is missing from `source-bindings.toml` #103–104.
6. **St. Augustine, *Expositions on the Psalms*, `psalm-71-coxe-9` (`research/source-bindings.toml` #90, `research/source-dispositions.toml` `patristic-aug-ps71-9`, `research/interpretations.md:L11, L46`):** Binds `psalm-71-coxe-9` (with inconsistent locus `["72.9"]` beside `71.1/2/13/14`) as `"St. Augustine on Ps 71 [72]:7 (abundance of peace until the moon be taken away)"`. **Wrong passage.** `psalm-71-coxe-9.toml` is **§9 on v. 6 (Gideon's fleece)**; v. 7 (*"until the moon be taken away"*) is **§10** (`psalm-71-coxe-10` / `ccel-npnf108`).
7. **Bl. Alfredo Ildefonso Schuster, *The Sacramentary*, Vol. 1 (1924):**
   - **Fabricated Secret commentary (`sections/30-detailed-commentary.tex:L82`, `sections/60-lane-poverty-sacrifice-and-vision.tex:L24`):** Attributes elaborate Eucharistic commentary on *Ecclesiae tuae* (*"transcends every merely symbolic offering: what the Magi confessed in metal, resin, and spice is rendered sacramentally present in bread and wine changed into the Body and Blood of Christ"* / *"the altar surpasses Bethlehem's material treasures by placing Christ himself in the Church's hands as victim and food"*) to Schuster, p. 404. On disk (`isidore-machine-text-e78f3515/source.txt`, printed p. 404), Schuster **prints only the English text of the Secret** (*"The version given in the Gregorian Sacramentary, and consequently in the existing Roman Missal, runs as follows: 'Graciously regard, O Lord...'"*) with **zero commentary** before passing immediately to the Preface.
   - **Misattributed Collect commentary (`sections/30-detailed-commentary.tex:L16`, `sections/synthesis/30-themes.tex:L13`):** Schuster's remark about keeping `"something of its primitive Eastern significance"` stands under the **Introit** on p. 402, **not** the Collect; under the Collect, Schuster writes only a one-sentence paraphrase of the prayer text (no commentary about `"turning the historical star into the pledge of eternal beatitude"`).
   - **Wrong heading & shifted page table:** Actual printed heading on p. 400 is **`JANUARY 6. THE EPIPHANY OF OUR LORD`** (not `"The Feast of the Epiphany of Our Lord"` as `research/scope.md:L61`, `sections/90-scope.tex:L12`, `sections/95-references.tex:L34`, and `sections/synthesis/90-apparatus.tex:L15, L46` claim). `research/scope.md:L34–45` shifts every page down by one (`pp. 401–403` instead of actual `pp. 402–404`) and invents `"on Christmas Day"` for the Byzantines greeting Pope John I (Schuster p. 402 never mentions Christmas Day).
- **Fix:** Correct every single item above against the tracked source files, bind `III.36.8.reply-3` and Augustine §10 (`psalm-71-coxe-10` or `ccel-npnf108` §10), remove ungrounded `Gen. 25:1–4` and `Ps. 2:8` from `95-references.tex:L8`, keep plain geography ("a few miles down the road") out of Chrysostom's mouth, and remove all editorial theology falsely attributed to Schuster pp. 402 and 404.

---

### `B6` — False Edition Attribution for Pope St. Gregory the Great (`Migne, PL 76` Claimed Despite Explicit Source Warning)
- **Where:** `research/scope.md:L57`, `research/source-bindings.toml:L902`, `sections/30-detailed-commentary.tex:L55, L70`, `sections/40-lane-star-sign-and-prophecy.tex:L18`, `sections/60-lane-poverty-sacrifice-and-vision.tex:L20`, `sections/95-references.tex:L20`, `sections/synthesis/30-themes.tex:L25`, `sections/synthesis/40-commentary.tex:L12`, `sections/synthesis/90-apparatus.tex:L32`, `sections/homily/90-note.tex:L21`.
- **Problem:** All three editions cite Pope St. Gregory the Great's *Homily X on the Gospels* as **`Migne, Patrologia Latina (PL), Vol. 76`**. On disk, `edition.gregory-the-great.homiliae-in-evangelia.wikisource-web-2026-09-17/edition.toml` warns explicitly:
  > **"The source index explicitly lists its edition and source as unknown. This is a dated Latin electronic witness, not a certified Migne transcription."**
  Asserting `PL 76` as the witness edition directly contradicts the source record.
- **Fix:** Remove `Migne, PL 76` from every Gregory citation across all three editions, `scope.md`, and `source-bindings.toml`; identify the witness accurately as the Latin Wikisource electronic edition of *Homiliarum in Evangelia*, Homily X (noting that Wikisource does not certify a print edition).

---

### `B7` — Unbound Cited Source (Wilson 1915 *Gregorian Hadrianum*), Shared-Owner Collation Boundary Violation, and Non-Existent USCCB Artifact ID
- **Where:**
  - **Unbound *Hadrianum* (Wilson 1915, pp. 17, 69):** Cited in `sections/20-appointed-texts.tex:L20, L88, L114`, `sections/30-detailed-commentary.tex:L14, L80, L94, L96`, `sections/70-comparison.tex:L17`, `sections/95-references.tex:L12`, `sections/synthesis/40-commentary.tex:L39`, `sections/synthesis/90-apparatus.tex:L24`, `research/interpretations.md:L11`.
  - **Shared-owner divergence:** `propers/verified.md:L64`, `sections/20-appointed-texts.tex:L20, L88, L114`, `sections/90-scope.tex:L8`, `sections/synthesis/90-apparatus.tex:L14`, `sections/homily/90-note.tex:L13` vs. `../shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`.
  - **Non-existent USCCB artifact ID:** `instance/manifest.md:L38`, `propers/verified.md:L44`.
- **Problem:**
  1. **Unbound source cited as verified:** H. A. Wilson's 1915 *Gregorian Sacramentary* (*Hadrianum*, pp. 17, 69 — including specific textual assertions that *Ecclesiae tuae* ends at `sumitur` and *Caelesti lumine* reads `affectu`) is cited in 11 places across the study, yet is **completely absent from `research/source-bindings.toml`, `research/source-dispositions.toml`, and `research/review-dependencies.toml`**. The claims were copied secondhand from prose notes in `postconciliar-proper-latin-provenance-v1.toml` without binding or inspecting Wilson 1915.
  2. **Shared-owner / leaf collation boundary violation:** Under `guidance/liturgy/postconciliar-propers.md`, the shared formulary owner (`shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`) exclusively owns the Missal formulary collation. Yet `propers/verified.md:L64` falsely claims the shared owner carries *"separately witnessed Pustet 1862 / Wilson 1894 conclusions,"* while the leaf's `20-appointed-texts.tex` substitutes normalized orthography (`iam`, `cuius`, `Iesus`) and expanded conclusions (`Per Dominum.`, `Iesus Christus. Qui vivit et regnat in saecula saeculorum.`, `Per Christum.`) that **diverge from** the shared owner (which prints raw 1922 Mame wording `jam`, `cujus`, `Per eumdem...`, `Jesus Christus Filius tuus Dominus noster: Qui tecum.`, `Per.` and does not cite Pustet 1862, Wilson 1894, or Wilson 1915).
  3. **Broken artifact identifier:** Both `instance/manifest.md:L38` and `propers/verified.md:L44` cite `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2027-01-03.web-html-2026-12-14`, which **does not exist on disk**. The actual registered artifact under `src/sources/works/united-states-conference-of-catholic-bishops/daily-readings/editions/2026-12-14-page-for-2027-01-03/artifacts/` (correctly bound in `source-bindings.toml` #128) is `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2027-01-03.lectionary-20-955a7bb3`.
- **Fix:** Either bind and directly inspect Wilson 1915 (*Hadrianum*) in `source-bindings.toml`, `source-dispositions.toml`, and `review-dependencies.toml`, or remove every Wilson 1915 citation; synchronize the leaf's Latin collation claims strictly with the shared formulary owner (updating the shared owner properly if Pustet/Gelasian apparatus is genuinely needed, rather than letting the leaf diverge silently); and replace `web-html-2026-12-14` with `lectionary-20-955a7bb3` in `instance/manifest.md:L38` and `propers/verified.md:L44`.

---

### `B8` — Fabricated Verification Record in `research/production-review.md`
- **Where:** `research/production-review.md:L24–25`.
- **Problem:** `research/production-review.md` claims as verified-on-disk witnesses actually used in the study:
  - **St. Augustine, *Serm.* 202 (`CC BY-SA 4.0`)** and ***De civitate Dei* XVIII.23 (trans. George Wilson)** — **neither is bound in `source-bindings.toml` nor cited anywhere in the leaf.**
  - **St. Thomas Aquinas, *Super Ephesios* III, lect. 1–2** — **neither bound nor cited anywhere in the leaf.**
  - **Pope St. Leo the Great, *Sermones* XXXI–XXXVIII** — only XXXI, XXXIII, XXXIV, XXXVI are cited (and with wrong section numbers; see `B4`).
  - **St. Bernard, *Epiphany Sermons* I–III** — only Sermons I–II are cited in the TeX.
  - **Bl. Schuster, *The Sacramentary*, Vol. 1, `pp. 425–432`** — **nonexistent page range** for Epiphany (actual entry is pp. 400–404).
- **Fix:** Rewrite `research/production-review.md` after all primary-source repairs are complete so that it records only sources genuinely bound, inspected on disk, and cited in the leaf with exact verified page/section spans.

---

### `B9` — Incomplete CC BY-SA 4.0 and CC BY-SA 3.0 Legal Attributions Across All Three Reference Lists
- **Where:** `sections/95-references.tex:L18–26`, `sections/synthesis/90-apparatus.tex:L30–38`, `sections/homily/90-note.tex:L21`.
- **Problem:** Checked directly against `artifact.toml` rights blocks on disk:
  1. **Sophia Scriptura CC BY-SA 4.0 Latin witnesses (5 works):**
     - St. Hilary (*Commentarius in Matthaeum*, `PL 9`) — `https://sophiascriptura.com/fathers/hilary-commentarius-matthaeum/read/`
     - St. Jerome (*In Isaiam*, `PL 24`) — `https://sophiascriptura.com/fathers/jerome-commentarii-isaiam/read/`
     - St. Jerome (*In Malachiam*, `PL 25`) — `https://sophiascriptura.com/fathers/jerome-commentarii-malachiam/read/`
     - St. Jerome (*In Matthaeum*, `PL 26`) — `https://sophiascriptura.com/fathers/jerome-commentarii-matthaeum/read/`
     - St. Jerome (*In Ephesios*, `PL 26`) — `https://sophiascriptura.com/fathers/jerome-commentarii-ephesios/read/` (artifact `complete-reading-2eb20d10` explicitly requires crediting **"University of Leipzig, Gregory Crane, Digital Divide Data and project staff"**; `"and project staff"` is omitted in `95-references.tex:L24` and `synthesis/90-apparatus.tex:L36`).
     Every one of these five entries in `sections/95-references.tex` and `sections/synthesis/90-apparatus.tex` omits both the required **source URL** and the **CC BY-SA 4.0 license URI** (`https://creativecommons.org/licenses/by-sa/4.0/`).
  2. **Latin Wikisource CC BY-SA 3.0 (Pope St. Gregory the Great):** `sections/95-references.tex:L20`, `sections/synthesis/90-apparatus.tex:L32`, and `sections/homily/90-note.tex:L21` print the Wikisource URL and contributor `Mizardellorsa`, but all three omit the required **CC BY-SA 3.0 license URI** (`https://creativecommons.org/licenses/by-sa/3.0/`).
- **Fix:** Add the exact source URLs, the license URIs (`https://creativecommons.org/licenses/by-sa/4.0/` and `https://creativecommons.org/licenses/by-sa/3.0/`), and `"and project staff"` (for Leipzig/Jerome *In Ephesios*) across every reference list where each licensed artifact is cited.

---

## Important Findings (`I1`–`I8`)

### `I1` — Internal Pipeline / Sandbox Jargon (`offline`, `unverified modern lead`, `unverified lead`) Leaked Throughout Reader-Facing Prose
- **Where:**
  - `sections/10-opening.tex:L15, L24` (`unverified modern lead`)
  - `sections/20-appointed-texts.tex:L4, L8, L104` (`unverified lead`, `omitted offline`)
  - `sections/30-detailed-commentary.tex:L8, L90` (`unverified lead offline`, `offline`)
  - `sections/40-lane-star-sign-and-prophecy.tex:L10, L28` (`omitted offline`, `unverified lead offline`)
  - `sections/50-lane-coheirs-and-nations.tex:L8, L28` (`omitted offline`, `unverified lead offline`)
  - `sections/60-lane-poverty-sacrifice-and-vision.tex:L8, L26` (`unverified lead offline`)
  - `sections/80-liturgical-resolution.tex:L17, L26` (`unverified lead`, `offline`)
  - `sections/90-scope.tex:L8` (`unverified leads offline`, `offline`)
  - `sections/synthesis/10-inventory.tex:L23` (`unverified modern antiphons`, `omitted offline`)
  - `sections/synthesis/30-themes.tex:L11, L25` (`unverified offline`, `unverified lead`)
  - `sections/synthesis/90-apparatus.tex:L14` (`unverified leads offline`)
  - `sections/homily/90-note.tex:L13` (`unverified modern leads offline`)
- **Problem:** Under `guidance/editorial.md`, honest disclosure that the Entrance and Communion Antiphons were not verified directly from the third edition of the Roman Missal is mandatory, **but** `"offline"`, `"unverified lead"`, and `"unverified modern lead"` are internal repository/pipeline terms that break house voice and are repeated nearly two dozen times across all three editions.
- **Fix:** State the exact verification boundary cleanly once per edition in plain reader prose (e.g., *"the exact wording of the Entrance and Communion Antiphons in the third edition of the Roman Missal has not been verified from the printed book and is not printed here"*), and in body commentary refer naturally to the underlying Scripture verses (`Mal. 3:1; 1 Chr. 29:12` and `Matt. 2:2`) without repeating `"unverified lead offline"`.

---

### `I2` — Pre-1970 Liturgical Terminology (`Secret`) Applied to the Postconciliar Prayer over the Offerings
- **Where:** `sections/30-detailed-commentary.tex:L82` (`commenting on this shared Secret`), `sections/60-lane-poverty-sacrifice-and-vision.tex:L24` (`on this shared Secret`); also check unmarked `Offertory`/`Postcommunion` references in `sections/30-detailed-commentary.tex:L80, L94`, `sections/80-liturgical-resolution.tex:L24`, `sections/90-scope.tex:L8, L12`, `sections/synthesis/10-inventory.tex:L15`, `sections/synthesis/90-apparatus.tex:L14`.
- **Problem:** Calling the postconciliar **Prayer over the Offerings** `"this shared Secret"` in Postconciliar prose violates `guidance/liturgy/postconciliar-propers.md` (which restricts pre-1970 names strictly to explicit historical citations of pre-1970 books). Note also that once `B5.7` is fixed, the bogus Schuster p. 404 Secret commentary disappears altogether.
- **Fix:** Use pure Postconciliar terminology (**Prayer over the Offerings**, **Prayer after Communion**, **Responsorial Psalm**, **chant at the Preparation of the Gifts**) everywhere in Postconciliar prose, reserving *Secret*, *Postcommunion*, *Introit*, *Gradual*, and *Offertory* strictly when explicitly identifying a 1922 Missal or 1924 Schuster historical element (e.g., *"the 1922 Missal's Postcommunion for the Octave of the Epiphany"*).

---

### `I3` — AI Clichés, Banned Metaphors, and Text-as-Agent Constructions
- **Where:**
  - `anchor` / `anchors`: `sections/10-opening.tex:L6` (`anchor universal royal homage`), `sections/synthesis/30-themes.tex:L13` (`anchors the day's grace`)
  - `sealed` / `Sealed`: `sections/10-opening.tex:L4` (`once sealed from earlier generations`), `sections/synthesis/30-themes.tex:L7` (`Sealed at the altar by Ecclesiae tuae and Caelesti lumine`)
  - `underscoring` / `underscores`: `sections/30-detailed-commentary.tex:L8`, `sections/40-lane-star-sign-and-prophecy.tex:L10`
  - `orchestrates` / `orchestrated`: `sections/40-lane-star-sign-and-prophecy.tex:L34`, `sections/70-comparison.tex:L22`, `sections/synthesis/40-commentary.tex:L55`
  - `bridges` / `bridging` / `bridged`: `sections/50-lane-coheirs-and-nations.tex:L24, L34`, `sections/90-scope.tex:L12`, `sections/synthesis/40-commentary.tex:L51`
  - Text-as-agent / asserting significance: `sections/30-detailed-commentary.tex:L80` (`the Prayer over the Offerings ... executes the boldest liturgical turn of the entire Mass`), `sections/60-lane-poverty-sacrifice-and-vision.tex:L4` (`the Responsorial Psalm crowns a King`).
- **Fix:** Replace every instance with concrete, plain verbs grounded in liturgical action or theological substance (e.g., *"the Church prays in the Collect..."*, *"the psalm acclaims a King..."*, *"the Prayer over the Offerings passes from Bethlehem's gifts to the Eucharistic sacrifice"*).

---

### `I4` — Concise Study (`synthesis/30-themes.tex` & `40-commentary.tex`) Structural and Orienting Craft Defects
- **Where:** `sections/synthesis/30-themes.tex:L11–25`, `sections/synthesis/40-commentary.tex:L5–42`.
- **Problem:**
  1. **Disguised lane-by-lane recaps in `synthesis/40-commentary.tex`:** Although the three subsections carry question headings, each body is organized sequentially as a single lane (`\emph{Star, Sign, and Prophecy} resolves...` + 3 heavy bullets + 2-sentence cross-lane coda; `\emph{Co-Heirs in One Body} sets out...` + 3 heavy bullets + 2-sentence coda; `\emph{Royal Poverty, Sacrifice, and Vision} draws out...` + 3 heavy bullets + 2-sentence coda). `guidance/liturgy/propers-three-documents.md` requires genuine interleaving of the interpretations around shared questions rather than lane-by-lane recaps with trailing summaries.
  2. **Bibliographic clutter and borderline paragraph length in `synthesis/30-themes.tex`:** Lines 11, 17, 19, 23, and 25 pack translator/publisher/series strings (`trans. Arthur Levelis-Marke, 1924, p. 402`, `NPNF 1, Vol. 10, trans. Prevost and Riddle`, `NPNF 2, Vol. 12, trans. Feltoe`) into a two-page orienting synthesis — violating `editorial.md` (*"Cite like a book... Edition, translator, page... go to the references"*) and `propers-three-documents.md` (*"Two pages of authorities with one-line verdicts orient no one"*). In addition, paragraph 7 (`L23`) runs **121 words** by word-boundary count (slightly over the 120-word cap).
- **Fix:** Strip full bibliographic strings out of `synthesis/30-themes.tex` (leaving crisp author + work pointers, with full editions in `90-apparatus.tex`), tighten `L23` comfortably below 110 words, and restructure `synthesis/40-commentary.tex` so the three interpretations genuinely converse inside each shared question instead of occupying one separate subsection each.

---

### `I5` — Homily (`sections/homily/10-homily.tex` & `90-note.tex`) Excess Named Saints and Bloated Unused References
- **Where:** `sections/homily/10-homily.tex:L5–19`, `sections/homily/90-note.tex:L9, L13, L19–21`.
- **Problem:**
  1. **Six post-biblical saints named aloud (vs. ≤3–4 guideline):** `10-homily.tex` names aloud **Pope Saint Gregory the Great**, **Saint John Chrysostom**, **Saint Bernard of Clairvaux**, **Saint Augustine**, **Saint Robert Bellarmine**, and **Pope Saint Leo the Great** (`90-note.tex:L9` explicitly notes `"the homily names six saints aloud naturally"`). That crowds the homily past the ≤3–4 ceiling.
  2. **Apparatus bloat in `90-note.tex` citing sources unused in `10-homily.tex`:** `90-note.tex:L13, L19, L21` list biblical texts (`Ps. 51 [Vg. 50]:19`, `Ps. 141 [Vg. 140]:2`, `Prov. 21:20`, `Cant. 5:5`), rubrics (`GIRM nn. 48, 51, 61, 62, 74, 87, 90, 364–365`, `IGMR nn. 54, 77, 89`), and historical/Greek editions (`Pustet 1862`, `Gelasianum Vetus`, `Field 1839 Greek`, `Migne PG 62`) that are **never used or cited in `10-homily.tex`**.
- **Fix:** Trim named post-biblical saints aloud in `10-homily.tex` to 3–4 (e.g., Bernard, Gregory, Chrysostom — folding Augustine/Bellarmine/Leo's theological insights naturally into plain pastoral prose without a roll call), remove the false "five miles" attribution to Chrysostom (`B5.2`), and pare `90-note.tex` down so its `References` cite **strictly** the Scripture passages, Missal prayers, and Fathers actually drawn upon in `10-homily.tex`.

---

### `I6` — Missing Dual Psalm Numbering on Patristic, Doctoral, and Comparative Psalm Citations
- **Where:**
  - `sections/synthesis/30-themes.tex:L19` (`St. Robert Bellarmine, Commentary on the Book of Psalms, Ps.~71, Explanations~1, 6--7, 9--12` — missing `[Heb.~72]`)
  - `sections/synthesis/40-commentary.tex:L37` (same Bellarmine citation — missing `[Heb.~72]`)
  - `sections/synthesis/40-commentary.tex:L50, L52` (`when Isaiah and Ps.~72 foretold it?`; `Ps.~72:11` — missing `[Vg.~71]`)
  - `sections/synthesis/90-apparatus.tex:L22` (`Brenton, Septuagint (1851): ... Ps.~71; ... Revised Version (1895): ... Ps.~72` — single numbering)
  - `sections/90-scope.tex:L12` (`Offertory (Ps.~71:10--11)` — missing `[Heb.~72:10--11]`)
  - `sections/95-references.tex:L8` (`Revised Version ... Ps.~72:1--13` — missing `[Vg.~71]`)
- **Fix:** Supply dual Hebrew/Vulgate psalm numbering on every patristic, Doctoral, and comparative psalm citation across all three editions.

---

### `I7` — Secondary Primary-Source Precision Errors (Cyril Lemma, Bernard Page/Myrrh, Vulgate Spellings)
- **Where & What:**
  1. **Cyril attributed a Latin Vulgate phrase (`sections/30-detailed-commentary.tex:L24`):** Attributes `laudem Domino annuntiantes` (Vulgate `Isa. 60:6`) to Greek Father St. Cyril of Alexandria, whose Greek LXX lemma reads **`τὸ σωτήριον Κυρίου εὐαγγελιοῦνται`** ("proclaiming the salvation of the Lord"). Also `sections/20-appointed-texts.tex:L36` overstates Cyril on `Φωτίζου, φωτίζου` (Cyril stresses the prophetic word leaping for joy and addressing Israel first, rather than explicitly "shining twice over upon the Church gathered from Israel and the nations").
  2. **Bernard Sermon II page & myrrh conflation (`sections/30-detailed-commentary.tex:L70`, `sections/60-lane-poverty-sacrifice-and-vision.tex:L18`):** Quotes `"the diadem with which His Mother crowned Him"` citing **p. 160**, whereas in Washbourne 1909 (`sermonsofstberna00bernuoft_djvu.txt`) that exact wording stands on **p. 158** (p. 160 prints `"crown wherewith His mother hath crowned Him"`), and Bernard's discussion of the threefold gifts/myrrh is on **p. 161**, separate from the diadem passage.
  3. **Vulgate `Eph. 3:5` spelling (`sections/30-detailed-commentary.tex:L40`, `sections/50-lane-coheirs-and-nations.tex:L18`, `sections/synthesis/40-commentary.tex:L25, L52`, `research/interpretations.md:L10`):** Prints `sicut nunc revelatum est`; tracked Sixto-Clementine Vulgate reads **`sicuti nunc revelatum est`**.
  4. **Vulgate `Matt. 2:6` spelling (`propers/verified.md:L56`):** Prints `reget`; tracked Sixto-Clementine Vulgate reads **`regat`** (already correct in `sections/20-appointed-texts.tex:L84`).
- **Fix:** Correct Cyril's Greek lemma and paraphrase, update Bernard's page citation to pp. 158, 161 without conflating the passages, and restore exact Vulgate spellings `sicuti` (`Eph. 3:5`) and `regat` (`Matt. 2:6`).

---

### `I8` — Unexpanded First-Use Abbreviation (`Heb.`) in Standalone `main` and `synthesis` Editions
- **Where:** `sections/20-appointed-texts.tex:L42` (`Ps.~71 [Heb.~72]:2, 7--8, 10--13`) and `sections/synthesis/10-inventory.tex:L9` (`Vg.~71:2 fuses Heb.~72:1--2`).
- **Problem:** All major institutional/edition acronyms (`GIRM`, `IGMR`, `OLM`, `USCCB`, `CCD`, `ICEL`, `NUALC`, `PL`, `PG`, `NPNF`, `LXX`, `ST`, `CC0 1.0`, `CC BY-SA 4.0`, `Vg.`) are properly expanded on first use in each standalone edition, **except** `Heb.` appears unexpanded on first use in both `main` and `synthesis`.
- **Fix:** Expand `Hebrew [Heb.]` on first occurrence in both `sections/20-appointed-texts.tex:L42` and `sections/synthesis/10-inventory.tex:L9`.

---

## Minor / Polish Findings (`M1`–`M5`)

- **`M1` — Single-phrase Latin glosses placed inside quotation marks:** `sections/20-appointed-texts.tex` (`L16, L20, L88, L114, L118`) and `sections/30-detailed-commentary.tex` (`L14, L80, L96`) enclose brief project lexical glosses of the 1922 Latin prayers in double quotation marks (`"with a star as leader"`, `"is sacrificed"`, `"is received"`, `"go before us"`, `"always and everywhere"`, `"with worthy love"`, `"with worthy effect"`, `"to the nations"`). None echo ICEL 2010/2011 English, but under `guidance/editorial.md` unlabeled own translations inside `"..."` risk being mistaken for published translations. Set single-word/two-word lexical glosses cleanly without quotes (e.g., *meaning* `with a star as guide` or parenthetical unquoted glosses).
- **`M2` — Inconsistent ICEL corporate name in `synthesis/10-inventory.tex:L23`:** Prints `International Commission on English in the Liturgy (ICEL)` without `Corporation`, whereas `sections/20-appointed-texts.tex:L4`, `sections/synthesis/90-apparatus.tex:L9`, and `sections/homily/90-note.tex:L13` print `International Commission on English in the Liturgy Corporation [ICEL]`. Harmonize to include `Corporation`.
- **`M3` — Missing exact PL column spans & collective Oxford translator credit:** `sections/95-references.tex:L24` and `sections/synthesis/90-apparatus.tex:L36` supply `PL 26:26a–27a` for Jerome *In Matthaeum* but omit the exact verified columns for *In Isaiam* (`PL 24:609b–615b`) and *In Malachiam* (`PL 25:1640d–1642c`). For St. Augustine (`NPNF 1, Vol. 8`), `edition.toml` notes that the Oxford translation is collective (multiple translators) condensed/edited by A. Cleveland Coxe; adding `"Oxford translation, ed. A. Cleveland Coxe"` makes the attribution fully precise.
- **`M4` — Minor Brenton LXX spelling normalization:** `sections/20-appointed-texts.tex:L36`, `research/scope.md:L24`, and `propers/verified.md:L54` print `Gaepha` while the tracked Brenton artifact spells `Gæpha`.
- **`M5` — `research/review-dependencies.toml` sync:** Once `B1` (Chrysostom `ccel-text-adb8f1c9`), `B5.5` (Aquinas `III.36.8.reply-3`), `B5.6` (Augustine §10), and `B7` (Wilson 1915 *Hadrianum* bound or removed) are resolved, regenerate/update `research/review-dependencies.toml` and re-run `tools/web-edition` and `tools/print-document build` in a build-capable environment to refresh the SHA-256 hashes and compiled page counts in `web-edition.toml`.

---

## Prioritized Remediation Order

1. **Fix primary-source bindings and remove all fabrications (`B1`–`B5`, `B7`):** Rebind Chrysostom Matt. VI–VIII (`ccel-text-adb8f1c9`), Aquinas `ST` III q. 36 a. 8 ad 3, Augustine `Ps. 71` §10, and either bind or remove Wilson 1915 (*Hadrianum*); fix the Chrysostom misquote (`"not of the common sort"`), Jerome `Mal. 3:1` / `Isa. 60:6` / `Eph. 3:5`, Cyril `Mal. 3:1`, Leo sermon/section numbers (`XXXI §1`, `XXXIII §§2, 5`, `XXXVI §1`), Chrysostom Homilies VII–VIII ("five miles" / manger-house), and Schuster pp. 402 & 404.
2. **Fix edition truth, shared-owner boundary, legal licenses, and audit record (`B6`, `B7`, `B8`, `B9`):** Drop false `PL 76` from Gregory Wikisource; align leaf Latin collation strictly with the shared formulary owner and fix `lectionary-20-955a7bb3` in `instance/manifest.md` and `propers/verified.md`; add all missing Sophia Scriptura URLs, `"and project staff"`, and CC BY-SA 4.0 / 3.0 license URIs; rewrite `research/production-review.md` truthfully.
3. **Polish house voice, concise synthesis, homily craft, and secondary precision (`I1`–`I8`, `M1`–`M5`):** Scrub `"offline"`/`"unverified lead"`, replace `"this shared Secret"`, remove AI clichés and text-as-agent verbs, de-clutter `synthesis/30-themes.tex` and genuinely interleave `synthesis/40-commentary.tex`, trim homily named saints aloud to ≤4 and remove unused references from `homily/90-note.tex`, complete dual psalm numbering, expand `Heb.`, and fix secondary precision details (`I7`, `M1`–`M5`).
4. **Re-verify end-to-end:** Re-run `scripts/_proper_study.py source-dispositions --mode source`, `tools/check-proper-components --phase content`, `tools/check-content-preflight` (all four scopes), `tools/print-document build` (all three editions, confirming `synthesis` 10–12 pp. layout), and `tools/web-edition` (refreshing `web-edition.toml` hashes/word counts).
