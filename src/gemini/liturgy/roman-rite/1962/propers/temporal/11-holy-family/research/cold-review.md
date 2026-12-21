# Blind-Reader Cold Review — The Holy Family of Jesus, Mary, and Joseph (`11-holy-family`, 1962 Roman Rite)

- **Target Leaf:** `src/gemini/liturgy/roman-rite/1962/propers/temporal/11-holy-family` (`en-US`, Google Gemini)
- **Occasion:** *Sanctae Familiae Iesu, Mariae, Ioseph* (Feast of the Holy Family of Jesus, Mary, and Joseph, *II classis*), First Sunday after the Epiphany, Sunday, 10 January 2027, 1962 *Missale Romanum*
- **Review Date:** 2026-12-20
- **Review Mode:** Independent blind-reader cold audit against tracked `src/sources/` files, guidance contracts (`guidance/editorial.md`, `guidance/liturgy/roman-1962-propers.md`, `guidance/liturgy/propers-three-documents.md`), and live tool checks. Zero sibling-provider directories read; zero leaf files altered outside this report.

---

## Executive Verdict & Finding Counts

**Disposition: REVISE BEFORE RELEASE (HOLD).**

The study rests on a strong liturgical skeleton — its 1962 Latin propers, Challoner Douay–Rheims and Lasance (1945) English texts, 2027 calendar occurrence, core rubrics (`RG 91`, `RG 17 b`, `RG 112 b–c`, *Cum nostra hac aetate* `AAS 47 [1955], p. 220`, `RGMR 485 b`, `RGMR 501`, `AAS 54 [1962], p. 873`), first-use acronym expansions, and spoken homily craft (1,623 words, clean oral register) are largely sound. However, direct line-by-line verification against `src/sources/` uncovered **serious primary-source fabrications, silently altered quotations, wrong patristic loci, an unverified vestment rubric sub-range (`RG 119–122`), unlabeled own translations inside quotation marks, overstated source-binding contexts, and an unused patristic source in the homily apparatus**. All Blocking items must be resolved and re-verified before publication.

| Severity | Count | Summary |
|---|---:|---|
| **Blocking (`B1`–`B7`)** | **7** | Fabricated/misquoted Chrysostom Homily IX quotes (`B1`); fabricated Guéranger & Schuster attributions + hollow `carrying_author` status (`B2`); unverified/unextracted `RG 119–122` vestment sub-range (`B3`); altered Ambrose/Cyril quotes, Aquinas translator-footnote misattribution, and wrong Bede PL 94 homily/columns/paraphrase (`B4`); backwards `RG 115 b` rubric description, overstated `source-bindings.toml` contexts, unbound Ambrose `8-73`, and false `author-standing-v1.toml` claim for St. Epiphanius (`B5`); unlabeled own English translations inside quotation marks (`B6`); numbered `\section{References}` across all three editions + unused Bede `Homiliae Evangelii` PL 94 and unnamed Lasance 1945 in `21-homily-note.tex` (`B7`). |
| **Important (`I1`–`I6`)** | **6** | Postconciliar `"Communion antiphon"` leakage (`I1`); concise study `13-concise-themes.tex` lane-recap `"Four Interpretive Readings"` subsection + missing Hebrew psalm numbers (`I2`); house-voice leaks (`"reading"`, `"represents our synthesis"`, unsupported compiler-intent claims, AI clichés, text-as-agent verbs) (`I3`); bloated ~1,375-word `21-homily-note.tex` (`I4`); overbroad `AAS 52 (1960), pp. 597–740` page span for `RG`/`RGMR` (`I5`); inaccurate `"zero restricted artifacts"` wording in `research/scope.md` (`I6`). |
| **Minor / Polish (`M1`–`M5`)** | **5** | Swete LXX CC BY-SA 4.0 missing `University of Leipzig` (`M1`); Aquinas `ST` III Gutenberg 19950 inferring `London, 1920` contrary to `edition.toml` (`M2`); imprecise Ambrose `Book VIII` citation (`VIII.73–79` / `§ 74`) (`M3`); unused Athanasius `Ps. 26` binding locus (`M4`); minor punctuation/citation polish and post-revision `web-edition.toml` refresh (`M5`). |

---

## Verification Ledger (What Passed Direct On-Disk Checks)

- **1962 Calendar & Occurrence (`2027-01-10`):** `tools/tpt calendar-days day --calendar roman-1962 --date 2027-01-10 --format json` matches `research/context.md` verbatim (exit 0). Adjacent dates `2027-01-06`, `2027-01-11`, `2027-01-12`, and `2027-01-13` verified accurate.
- **1962 Latin Propers & Orations:** Verified against `src/sources/calendars/roman-1962/propers.yaml` (`holy-family`), `temporal-holy-family-orations.toml`, Tours Mame 1922 (`pp. 330, 341, 500, 502`), and Clementine Vulgate (`ebible-latvuc`).
- **Challoner Douay–Rheims & Lasance (1945) English Texts:** All appointed texts in `sections/02-appointed-text.tex` and Scripture quotes in `sections/20-homily.tex` match tracked Challoner TSVs and Lasance 1945 (`new-roman-missal-text.txt` + passage files) verbatim. Lasance printed page numbers (`pp. 178–182`, cross-reference `p. 196` -> `pp. 196–197` for Col. 3:12–17, and `pp. 800–801` for Epiphany Preface) verified accurate against printed headers (not PDF offsets).
- **Verified Rubrics on Disk:** `RG 91` (2nd-class Feast of the Lord row 14 over Sunday row 15), `RG 17 b` / 1962 p. 39 rubric + `RG 112 b–c` (zero commemoration of displaced Sunday), *Cum nostra hac aetate* (`AAS 47 [1955], p. 220`, tit. II, nn. 11, 15), Epiphany Preface (`p. 40`, `RGMR 485 b`), common *Communicantes* (`RGMR 501`, `p. 285 in festo tantum`), and St. Joseph in the Canon (`AAS 54 [1962], p. 873` — passage bound, verified on disk, zero restricted bytes reproduced).
- **Zero Forbidden AI-Translation Bindings:** Zero `sophia-scriptura-claude` bindings in `research/source-bindings.toml` or `research/source-dispositions.toml`; spot-check confirmed Ambrosiaster English was not copied from `sophia-scriptura-claude`.
- **Origen Standing Disclosure:** Matches `src/sources/inventories/author-standing-v1.toml` accurately across `03`, `05`, `07`, `09`, `14`, and `15`.
- **First-Use Acronym Expansions:** `RG`, `RGMR`, `AAS`, `PL`, `PG`, `CSEL`, `NPNF`, `LXX`, `ST`, `O.S.B.`, `U.S.C.`, `CC BY-SA 4.0`, `CC BY 4.0`, and `CC0 1.0` are each expanded on first use in every standalone edition (`main`, `synthesis`, `homily`) where they appear.
- **Spoken Homily Craft (`20-homily.tex`):** Exact spoken word count is **1,623 words** (matches `21-homily-note.tex:4` and target range); zero lectern imperatives (`Listen`, `Notice`, `Look at`, `Pause`), zero Q&A `Because...` fragments, zero `"modern ears"` / `"walk out of this church"`, zero demographic life-inventory lists, zero sequential Missal tour, and one unified closing invitation.
- **Mechanical Gates Verified:**
  - `scripts/_proper_study.py source-dispositions --provider gemini --document liturgy/roman-rite/1962/propers/temporal/11-holy-family --mode source`: **EXIT 0**.
  - `tools/check-proper-components --phase content`, `tools/check-web-edition`, `tools/document-schema check`: **ALL EXIT 0**.
  - `tools/check-content-preflight`: **ALL FOUR EDITIONS (`leaf`, `research`, `synthesis`, `homily`) EXIT 0** (note: `references-used` did not catch the unused Bede `Homiliae Evangelii` PL 94 in `21-homily-note.tex` only because `21-homily-note.tex:6` names it inside the note's own prose).
  - `tools/web-edition` `product_record` check (pinned Python-Markdown `3.10.3`): All three rendered HTML word counts (`24693`, `5673`, `3124`), fragment link counts (`65`, `18`, `3`), zero unresolved fragments, zero raw TeX macros, and zero empty `<th>` match `web-edition.toml` to the exact integer. (Markdown SHA-256 hashes differ solely because `web-edition` embeds the current UTC timestamp in `**Last revised (UTC):** ... (uncommitted sources)` on uncommitted leaves.)

---

## Blocking Findings (`B1`–`B7`)

### `B1` — Fabricated and Misquoted Verbatim Quotations Attributed to St. John Chrysostom (Homily IX on Colossians)

**Locations:**
- `sections/06-lane-household-of-charity-peace-and-the-name.tex:35`
- `sections/03-detailed-commentary.tex:30`
- `sections/14-concise-commentary.tex:42`
- `sections/20-homily.tex:19`
- `research/interpretations.md:44`
- `research/source-bindings.toml:378`

**Primary Source Checked on Disk:**
- `src/sources/works/john-chrysostom/homilies-on-colossians/editions/ccel-web-2026-09-05/passages/9.col-3.16-17.toml` (NPNF I, Vol. 13, trans. J. Ashworth, rev. John A. Broadus)
- `src/sources/works/jacques-paul-migne/patrologia-graeca-volume-62/editions/1860-paris/artifacts/colossians-reading-abed21b3/source.txt` (PG 62, cols. 361–366)

**Defects:**
1. **Fabricated `"monk"` excuse conflated from another work:**
   - `06-lane:35` places inside quotation marks: `"I am not one of the monks; I have a wife and children, and the care of a household"`.
   - `03-detailed-commentary.tex:30` and `research/source-bindings.toml:378` quote: `"I am not a monk, I have a wife and children"`.
   - `research/interpretations.md:44` quotes: `"Do not tell me, 'I have a wife and children'"`; `14-concise-commentary.tex:42` quotes `"I have a wife and children"`; `20-homily.tex:19` paraphrases: `"Some in his congregation protested that they were not monks in the desert — they had wives, children, and households to run"`.
   - **On disk:** Neither `monk` (*monachos*) nor any protest `"I am not one of the monks"` appears anywhere in Homily IX on Colossians (`9.col-3.16-17.toml` / PG 62). That famous lay excuse occurs in other Chrysostom sermons (e.g., *Hom. in Matth.* II / *De Lazaro* III) and was conflated from memory. Homily IX actually opens its lay address directly:
     > *"Hearken ye, as many as are worldly, and have the charge of wife and children; how to you too he commits especially the reading of the Scriptures; and that not to be done lightly, nor in any sort of way, but with much earnestness."*
2. **Altered verbatim quotation (`"Hear"` vs `"Hearken"`):**
   - `06-lane:35` prints: `"Hear, I entreat you, all ye that are careful for this life, and procure books that will be medicines for the soul,"`.
   - **On disk (`9.col-3.16-17.toml`):** Actual NPNF I.13 text reads `"Hearken, I entreat you, all ye that are careful for this life, and procure books that will be medicines for the soul."`
3. **Fabricated Name-of-Jesus quotation:**
   - `06-lane:35` prints inside quotation marks: `"if thou doest all things in the Name of the Lord, no demon will dare approach."`
   - **On disk (`9.col-3.16-17.toml`):** That sentence does not appear in Homily IX. Actual NPNF I.13 text reads: *"Do all in the Name of the Lord, and all shall be prospered to thee... If it casts out devils, if it drives away diseases, much more does it render business easy"* and *"If thou chant this incantation with faith, thou wilt drive away both diseases and demons"*.

**Concrete Fix:**
- Replace every fabricated/altered Chrysostom string across `03:30`, `06:35`, `14:42`, `interpretations.md:44`, and `source-bindings.toml:378` with verbatim NPNF I.13 quotations directly from `9.col-3.16-17.toml` (`"Hearken ye, as many as are worldly, and have the charge of wife and children..."`; `"Hearken, I entreat you, all ye that are careful for this life, and procure books that will be medicines for the soul"`; `"Do all in the Name of the Lord, and all shall be prospered to thee"` / `"If thou chant this incantation with faith, thou wilt drive away both diseases and demons"`).
- In `20-homily.tex:19`, remove the conflated `"protested that they were not monks in the desert"` and follow Homily IX faithfully (Chrysostom addressing worldly householders with the charge of wife and children who need the medicine of Scripture most of all). Recount `20-homily.tex` spoken words and update `21-homily-note.tex:4` to match.

---

### `B2` — Fabricated Content Attributed to Dom Prosper Guéranger and Bl. Alfredo Ildefonso Schuster (Plus Hollow `carrying_author` Status)

**Locations:**
- `sections/04-lane-hidden-king-and-subjection-of-piety.tex:35`
- `sections/05-lane-fathers-house-and-eternal-tabernacles.tex:28`
- `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:38`
- `sections/14-concise-commentary.tex:24,51,63`
- `sections/13-concise-themes.tex:35,38`
- `proper-components.toml:386,397,501,512`
- `research/source-bindings.toml:483,491`

**Primary Sources Checked on Disk:**
- Dom Prosper Guéranger, *The Liturgical Year*, Vol. 3 (*Christmas, Vol. II*, Dublin, 1868), `liturgicalyear03gura_djvu.txt`, printed pp. 156–163 (First Sunday after the Epiphany Gospel commentary on pp. 159–161).
- Bl. Alfredo Ildefonso Schuster, *The Sacramentary*, Vol. 1 (London, 1924), `source.txt`, printed pp. 405–407.

**Defects:**
1. **Dom Prosper Guéranger (`pp. 159–161`) — four fabricated attributions:**
   - Guéranger's entire reflection on Luke 2:42–52 (`pp. 160–161`) is a single lyrical paragraph addressed directly to Jesus on instructing the doctors and preparing Mary's heart for the sword of sorrow at Calvary.
   - `05-lane:28` claims Guéranger applies the three-day loss to `"spiritual dryness: when the soul loses sensible consolation, it will never recover Jesus among worldly 'kinsfolks and acquaintance' — only by retracing its steps to Jerusalem and the Temple of the Church."` **Not in Guéranger pp. 159–161.**
   - `07-lane:38` claims Guéranger teaches `"that the eighteen unrecorded years of Nazareth prepared the three years of public ministry and Calvary itself."` **Not in Guéranger pp. 159–161.**
   - `14-concise-commentary.tex:24` claims Guéranger echoes Bede on Mary as `"scholar or disciple of the Child"` nursing Jesus's sayings in her heart. **Not in Guéranger pp. 159–161.**
   - `research/source-bindings.toml:491` describes Guéranger pp. 159–161 as expounding `"Nazareth's silent obedience"`. **Absent from pp. 159–161.**
2. **Bl. Alfredo Ildefonso Schuster (`pp. 405–407`) — three fabricated/wrong-page attributions + hollow `carrying_author` status:**
   - `04-lane:35` cites **`The Sacramentary, Vol. 1, p. 407`** as echoing St. Basil's realism on daily manual labor and eighteen silent years. **False:** p. 407 treats solely *Et ipsi nihil horum intellexerunt*, the Suffering Servant, and the foot of the Cross. Page 406 has only one brief sentence on *Et erat subditus illis* (Jesus's life from twelve to thirty), with zero mention of Basil or manual labor; Schuster's earlier Nazareth allusion on p. 406 occurs inside his commentary on the non-shared Epistle `Rom. 12:1–5`.
   - `07-lane:38` inflates Schuster `pp. 406–407` into teaching that `"the eighteen unrecorded years of Nazareth prepared the three years of public ministry and Calvary itself."`
   - `14-concise-commentary.tex:24` falsely claims Schuster echoes Bede on Mary nursing Jesus's sayings in her heart.
   - `proper-components.toml:397,512` designates Schuster a `carrying_author` in Interpretation I and Interpretation IV even though he makes no developed, accurate exegetical contribution to either lane (both lanes already stand on 6 genuine Fathers and Doctors).

**Concrete Fix:**
- Delete all fabricated claims attributed to Guéranger and Schuster in `04-lane:35`, `05-lane:28`, `07-lane:38`, `14-concise-commentary.tex:24`, and `source-bindings.toml:483,491`.
- Cite Guéranger (`pp. 160–161`) and Schuster (`pp. 406–407`) strictly for what stands on those printed pages: Mary's pierced heart and non-comprehension anticipating Calvary (both witnesses) and Schuster's single sentence (`p. 406`) noting that *Et erat subditus illis* summarizes Christ's life from twelve to thirty.
- Remove Schuster from `carrying_authors` in `proper-components.toml:397,512` (keeping him at most as a supporting liturgical witness if retained accurately) and update `13-concise-themes.tex`, `14-concise-commentary.tex`, `09-scope.tex`, `15-concise-apparatus.tex`, and `research/interpretations.md` to match.

---

### `B3` — Unverified and Unextracted Vestment Rubric Sub-Range `RG 119–122` Asserted Across All Three Editions

**Locations (10 occurrences):**
- `sections/01-opening.tex:17`
- `sections/09-scope.tex:8`
- `sections/10-references.tex:6`
- `sections/15-concise-apparatus.tex:6,15`
- `sections/21-homily-note.tex:4,17`
- `propers/verified.md:10`
- `research/context.md:30`
- `research/production-review.md:14`

**Primary Source Checked on Disk:**
- `src/sources/works/catholic-church/acta-apostolicae-sedis/editions/volume-52-1960/artifacts/acta-extracted-2fd7829c/artifact.toml` (`storage = "restricted"`, zero tracked text bytes).
- `src/sources/calendars/roman-1962/rubrics.yaml:1451` (records Caput XVIII *De coloribus paramentorum* only as the chapter span `RG 117–132`).
- `src/sources/works/catholic-church/acta-apostolicae-sedis/editions/volume-52-1960/passages/rubricae-generales-n-131.toml` (only `RG 131` — rose vestments — is extracted on disk).

**Defect:**
Every edition and research record cites **`specifically RG 119–122`** (or `(119–122 white)`) as the verified 1960 rubric numbers for white vestments, yet **no tracked or bound source on disk extracts or verifies `RG 119–122`** (in fact, `RG 119`–`122` covers multiple liturgical colors in the 1960 *Codex rubricarum*, not solely white — only `RG 118` covers white!). Asserting unverified rubric numbers from memory violates the repository's primary-source verification discipline.

**Concrete Fix:**
- Remove `specifically RG 119--122` and `(119--122 white)` from all 10 locations across `01`, `09`, `10`, `15`, `21`, `verified.md`, `context.md`, and `production-review.md`.
- Cite only the verified chapter span `RG 117--132` (*De coloribus paramentorum*) alongside `RG 72 b` (*Tempus Epiphaniae*) and the 1962 calendar appointment, unless the exact white-vestment rubric number is first extracted and verified on disk.

---

### `B4` — Silently Altered Quotations, Cross-Attributed Witnesses, Translator-Footnote Misattribution to Aquinas, and Wrong Bede PL 94 Loci

**Locations & On-Disk Comparisons:**

1. **St. Ambrose (`sections/04-lane-hidden-king-and-subjection-of-piety.tex:33`):**
   - **Draft:** Quotes `"He was obedient to a handmaid, He was obedient to His reputed father, and do you wonder whether He obeyed God? Or is it a mark of duty to obey man, of weakness to obey God?"` citing only `Expositio in Lucam II.65, CSEL 32.4` (a Latin-only witness!).
   - **On disk (`Catena Aurea in Lucam`, Oxford 1843, p. 103, trans. Ryder):** Reads `"He was obedient to His pretended father"` — NOT `"reputed father"`. Silently altering a verbatim word inside quotation marks while omitting the English translator's source (`Catena Aurea`, p. 103) is a quotation integrity failure.

2. **St. Cyril of Alexandria, Sermon V (`sections/04-lane-hidden-king-and-subjection-of-piety.tex:43`):**
   - **Draft:** Quotes `"in proportion to the measure of bodily growth, the Divine nature developed its own wisdom,"` citing `Commentary on Luke, Sermon V, Payne Smith, 1859`.
   - **On disk (`cyril-on-luke-01-sermons-01-11.txt`, Sermon V):** Reads `"because the divine nature revealed its own wisdom in proportion to the measure of the bodily growth."`

3. **St. Cyril of Alexandria, Sermon III / `Catena Aurea` conflation (`sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:14`, `sections/03-detailed-commentary.tex:61`):**
   - **Draft:** Quotes `"Oh the depth of the riches of the wisdom and knowledge of God! He offers victims, Who in each victim is honoured equally with the Father. The Truth preserves the figures of the law. He who as God is the Maker of the law, as man has kept the law."` citing `Commentary on Luke, Sermon III, Payne Smith, 1859; Catena Aurea, pp. 81--82`.
   - **On disk:** That exact quotation appears **only** in Aquinas's `Catena Aurea in Lucam`, pp. 81–82 (trans. Ryder), NOT in Payne Smith's Sermon III (which translates a different Aubert Greek sermon reading `"we have seen Him Who as God is the Legislator, subject to His own decrees"`).

4. **St. Thomas Aquinas, `ST` III, q. 12, a. 2 (`sections/04-lane-hidden-king-and-subjection-of-piety.tex:47`):**
   - **Draft:** Writes that Aquinas `"candidly notes that while earlier theologians (Bl. Albert the Great, Alexander of Hales, St. Bonaventure) denied that Christ grew in acquired knowledge..."`
   - **On disk (`pg19950-body-4597132e/source.txt`):** Aquinas wrote only `"as appears to some"` (*ut quibusdam videtur*). The bracketed parenthetical `[*Blessed Albert the Great, Alexander of Hales, St. Bonaventure]` is a **1920 English Dominican translator's footnote**, not Aquinas's text! Moreover, copying `"Bl. Albert the Great"` into 2026 prose is anachronistic (St. Albert the Great was canonized and declared Doctor of the Church in 1931 per `author-standing-v1.toml:716`), and St. Albert (d. 1280) and St. Bonaventure (d. 1274) were Aquinas's contemporaries, not `"earlier theologians"`.

5. **St. Bede, `Homiliae Evangelii` PL 94 (`research/source-bindings.toml:426`, `research/source-dispositions.toml:574`, `research/scope.md:21`, `sections/03-detailed-commentary.tex:73`):**
   - `source-bindings.toml:426` and `source-dispositions.toml:574` cite `Homiliae Evangelii, Book I, Hom. 19 (on Luke 2:42-52), PL 94`. That mixes David Hurst / CCL 122 numbering (`Hom. I.19`) with Migne PL 94. In tracked `patrologiaecursu0094mign_djvu.txt`, the homily is **`HOMILIA XII. IN DOMINICA PRIMA POST EPIPHANIAM`**, **PL 94, cols. 63–68** (with *Descendit cum eis* at **cols. 66–67**).
   - `research/scope.md:21` cites wrong columns **`PL 94, col. 106–108`**.
   - `sections/03-detailed-commentary.tex:73` paraphrases Bede PL 94 as contrasting `"Jerusalem stands high on the mountain of Temple worship... into the valley of ordinary Galilean obedience"`. In tracked PL 94 Hom. XII, cols. 66–67, Bede actually says Christ descended from `"the citadel of so great a mystery"` (*arcem tanti mysterii*) `"to the lower plane of their way of life"` (*ad inferiora conversationis eorum*) — no mountain-versus-valley geography appears there.

**Concrete Fix:**
- Restore exact verbatim English strings: `"His pretended father"` (credited to `Catena Aurea`, p. 103, alongside `Expositio in Lucam` II.65); `"because the divine nature revealed its own wisdom in proportion to the measure of the bodily growth"` (Cyril Sermon V, Payne Smith 1859).
- Credit the `07-lane:14` / `03:61` Cyril quotation exclusively to `Catena Aurea in Lucam`, pp. 81–82 (or cite Payne Smith Sermon III separately with its actual wording).
- Rewrite `04-lane:47` so Aquinas writes `"as appears to some"`, noting clearly that the English Dominican translators identify St. Albert the Great, Alexander of Hales, and St. Bonaventure as the contemporary/older thirteenth-century masters in view.
- Correct Bede's PL 94 locus across `source-bindings.toml:426`, `source-dispositions.toml:574`, `scope.md:21`, `10-references.tex:15`, and `15-concise-apparatus.tex:24` to `Homilia XII (In Dominica prima post Epiphaniam), PL 94, cols. 63–68 (specifically cols. 66–67)`, and revise `03-detailed-commentary.tex:73` to reflect *arcem tanti mysterii* / *ad inferiora conversationis eorum*.

---

### `B5` — Backwards `RG 115 b` Description, Overstated `source-bindings.toml` Contexts, Unbound Ambrose Book VIII (`8-73`), and False `author-standing-v1.toml` Claim for St. Epiphanius

**Locations & On-Disk Evidence:**
1. **`RG 115 b` stated backwards (`research/context.md:27`):**
   - **Draft:** Claims the Secret `"addresses the Father without naming the Son before the end and closes Per eundem... (RG 115 b)"`.
   - **On disk (`christmas-handbook-1962-rg-115-a-c.toml`):** `RG 115 a` governs prayers addressed to the Father with no prior mention of the Son (`Per Dominum`); **`RG 115 b`** governs prayers addressed to the Father **in which mention of the Son IS made in the prayer** (*sed in eius principio fit mentio Filii*, here *Placationis hostiam* / *Deiparae*), hence requiring `Per eundem`.
2. **Five overstated `research/source-bindings.toml` contexts:**
   - `christmas-handbook-1962-rg-17` (`source-bindings.toml:60–65`): transcribes only clause `(a)` (Holy Name) and the closing sentence — it **omits clause `(b)`** (Holy Family). The 1962 p. 39 rubric and `RG 17 b` are carried by `propers.yaml:2335–2339` and `rubrics.yaml:572–575`.
   - `praefationes` (`source-bindings.toml:34`): enumerates only the 15 preface titles from OCR running heads (`pp. 223–298`); it does **not** verify the Epiphany Preface text or `in festo tantum` at p. 285 (verified in `roman-1962-ordo-missae-v1.toml:448`).
   - `rubricae-generales-missalis` (`source-bindings.toml:20`): skips from `nn. 480–481` to `n. 500` and does **not** contain `n. 485` (`RGMR 485 b` is verified in `roman-1962-ordo-missae-v1.toml:398`).
   - `temporal-holy-family-orations` (`source-bindings.toml:13`, `source-dispositions.toml:12`): states `printed pp. 38-40` instead of `pp. 39-40` (p. 38 is Epiphany).
   - `christmas-handbook-1962-hist-cum-nostra-christmas` (`source-bindings.toml:55`): stops at `n. 15` (`7–12 Jan`) and does **not** contain `n. 16` (13 January Baptism).
3. **Unbound Ambrose Book VIII (`8-73`) passage:**
   - `sections/06-lane:39`, `10-references.tex:11`, `14-concise-commentary.tex:42`, `15-concise-apparatus.tex:20`, and `research/scope.md:18` cite St. Ambrose's `Expositio in Lucam`, Book VIII (CSEL 32.4), yet `research/source-bindings.toml:343` binds only `II.63–65` (`2-63`) and `research/source-dispositions.toml:420` omits the preexisting tracked passage `passage.ambrose.expositio-evangelii-secundum-lucam.2026-sophia-scriptura-csel32-latin.8-73` (`VIII.73–79`, CSEL 32.4:428–433).
4. **False `author-standing-v1.toml` claim for St. Epiphanius of Salamis (`research/scope.md:25`, `research/interpretations.md:11`):**
   - `research/scope.md:25` asserts that `"Every carrying author across all four interpretive lanes holds verified father..."` in `src/sources/inventories/author-standing-v1.toml` and lists Epiphanius among them, while `research/interpretations.md:11` lists Epiphanius as a carrying author of Lane I.
   - **On disk (`src/sources/inventories/author-standing-v1.toml`):** St. Epiphanius of Salamis has **no entry** in `author-standing-v1.toml` (which is why `proper-components.toml:385,397` rightly omitted him from `carrying_authors`).

**Concrete Fix:**
- Fix `RG 115 b` in `research/context.md:27` to explain that mention of the Son in the Secret triggers `Per eundem`.
- Narrow the five overstated `source-bindings.toml` contexts to what each passage genuinely contains, and point `RG 17 b`, `RGMR 485 b`, and `p. 285 in festo tantum` to the verified inventories (`roman-1962-ordo-missae-v1.toml`, `propers.yaml`, `rubrics.yaml`).
- Bind `passage.ambrose.expositio-evangelii-secundum-lucam.2026-sophia-scriptura-csel32-latin.8-73` in `source-bindings.toml` and `source-dispositions.toml`, and re-run `scripts/_proper_study.py source-dispositions --mode source`.
- Remove St. Epiphanius from the `author-standing-v1.toml` carrying-author claim in `research/scope.md:25` and `research/interpretations.md:11`, aligning both with `proper-components.toml`.

---

### `B6` — Unlabeled Own English Translations of Original-Language Latin/Greek Witnesses Placed Inside Quotation Marks

**Locations:** Across `sections/03-detailed-commentary.tex`, `04-lane` through `08-comparison`, `13-concise-themes.tex`, and `14-concise-commentary.tex`.

**Defect:**
Both `sections/09-scope.tex:27` and `sections/15-concise-apparatus.tex:8` state that `"direct Latin and Greek originals are paraphrased or marked as this study's own translation."` In the prose, however, numerous original-language Greek and Latin witnesses — and adapted Latin propers departing from Lasance (1945) — are placed inside double quotation marks (```...''`) with **no inline own-translation label**, reading identically to published English translations:

- **Swete LXX Prov. 23:24 (Greek):** `"a righteous father brings up well"` (`03:10`, `06:12`, `13:9`, `14:9`).
- **Swete LXX Is. 45:15 (Greek):** `"For thou art God, and we knew it not, the God of Israel"` / `", Saviour"` (`03:42`, `04:16`, `08:31`, `14:15`).
- **St. Jerome, `In Isaiam` XIII PL 24 (Latin):** `"on account of the mystery of his assumed body"` (`03:42`, `04:12`, `14:13`).
- **St. Cyril of Alexandria, `In Isaiam` PG 70 (Greek):** `"the mind seeing God"` (`03:42`, `04:16`, `14:15`).
- **Cornelius a Lapide, `In Isaiam` 45:15 (Latin):** `"secondly and genuinely"` (`03:42`, `04:14`).
- **St. Athanasius, `Expositiones in Psalmos` Ps. 83 PG 27 (Greek):** `"the holy churches of God established in every place, to which every God-loving soul hastens,"` and `"clearly, the heavenly house."` (`05:16`).
- **Origen, `Homiliae in Lucam` PL 26 (Latin):** `"the possession of God the Father"` (`05:30`, `14:24`).
- **Ambrosiaster, `In Colossenses` PL 17 (Latin):** `"Fear makes a man abstain from sins, because he dreads punishment; but what the Apostle now commands belongs to the growth of merits, for it proceeds from free will, not necessity"` (`06:19`); `"peace may be spoken without charity, whereas charity always carries peace with itself"` (`03:28`); `"There can be a peace in name that has no charity, whereas charity always carries peace with itself"` (`06:29`). *(Verified faithful to bound PL 17 Latin and confirmed NOT copied from `sophia-scriptura-claude`, but still unlabeled inside quotation marks.)*
- **Adapted Latin propers / orations departing from Lasance (1945):** Secret `"firmly establish our households in thy peace and grace"` (`03:65`, `06:29`; Lasance p. 181 reads `"establish our households in Thy peace and favor"`); `"the Virgin Mother of God with blessed Joseph"` (`03:65`, `07:6`; Lasance reads `"the Virgin Mother of God and of St. Joseph"`); Postcommunion `"continually [to] imitate the examples of thy Holy Family"` (`03:75`, `07:40`; Lasance p. 181 reads `"to imitate the example of Thy holy Family"`); adapted Offertory/Communion (`03:59,73`, `07:6,34`).

**Concrete Fix:**
- For every Greek/Latin original above, either remove the quotation marks and paraphrase cleanly in indirect prose (retaining key Latin/Greek terms in `\latin{...}`/`\emph{...}`), or add an explicit inline marker (`our translation` / `this study's translation`) right at the quote.
- Wherever quoting the Collect, Secret, Postcommunion, or Preface inside quotation marks, use Lasance (1945) verbatim (or explicitly mark a literal translation of the Latin).

---

### `B7` — Numbered `\section{References}` Across All Three Editions, Plus Unused Bede `Homiliae Evangelii` and Unnamed Lasance in `21-homily-note.tex`

**Locations:**
- `sections/10-references.tex:1`
- `sections/15-concise-apparatus.tex:11`
- `sections/21-homily-note.tex:6,10,13,20,23`

**Defects:**
1. **Numbered `\section{References}` instead of `\section*{References}`:** All three editions use `\section{References}` (`10-references.tex:1`, `15-concise-apparatus.tex:11`, `21-homily-note.tex:13`) rather than unnumbered `\section*{References}` (the house standard across the corpus, noted in `tools/check-content-preflight:485`).
2. **Unused patristic source in `21-homily-note.tex`:** `sections/21-homily-note.tex:6` and `:23` cite `Bede, St., Homiliae Evangelii, PL 94`, yet **`sections/20-homily.tex` NEVER uses `Homiliae Evangelii` PL 94**. Both Bede mentions in `20-homily.tex` (line 3: separate companies of men and women; line 7: Mary's awe / non-comprehension) come from `Catena Aurea in Lucam`, pp. 98 and 103. (`references-used` preflight missed this only because `21-homily-note.tex:6` named `Homiliae Evangelii` inside the note's own prose.)
3. **Uncited Lasance entry in `21-homily-note.tex`:** `21-homily-note.tex:20` lists `Lasance and Walsh (1945), pp. 179, 181–182, 800–801`, yet `21-homily-note.tex:10` never names Lasance and claims the Preface, Secret, and Postcommunion `"are summarized in indirect prose"` — while `20-homily.tex:1,25` actually borrows Lasance's diction (`"appearing in our mortal nature"`, `"immortal light"`, `"at the hour of our death"`, `"everlasting home"`).

**Concrete Fix:**
- Change `\section{References}` to `\section*{References}` in `10-references.tex:1`, `15-concise-apparatus.tex:11`, and `21-homily-note.tex:13`.
- Delete `Bede, St., Homiliae Evangelii, PL 94` from `21-homily-note.tex:6` and `:23`.
- In `21-homily-note.tex:10`, explicitly credit Lasance and Walsh (1945, pp. 181–182, 800–801) for the English phrasing echoed in the Preface and Postcommunion paraphrases, and drop unused `p. 179` (the Collect is not paraphrased from Lasance in `20-homily.tex`).

---

## Important Findings (`I1`–`I6`)

### `I1` — Postconciliar Terminology Leakage (`Communion antiphon`)

**Locations:**
- `sections/03-detailed-commentary.tex:73` (`"For the Communion antiphon, the Church returns..."`)
- `sections/07-lane-altar-presentation-and-descent-to-nazareth.tex:34` (`"the Communion antiphon sends the assembly..."`)
- `sections/21-homily-note.tex:10` (`"Secret, Communion antiphon, and Postcommunion"`)

**Issue:** `"Communion antiphon"` is postconciliar terminology; the 1962 *Missale Romanum* calls this proper simply **Communion** (*Communio*) or **Communion verse**. *(Zero occurrences of `"solemnity"` were found — clean.)*

**Fix:** Replace all three occurrences with `Communion` or `Communion verse`.

---

### `I2` — Concise Study (`synthesis.tex`) Structural & Dual-Psalm Defects (`13-concise-themes.tex`, `12-concise-overview.tex`)

**Locations:**
- `sections/13-concise-themes.tex:15,23,31–39`
- `sections/12-concise-overview.tex:5`
- `sections/02-appointed-text.tex:13,16,48,49,51`
- `sections/09-scope.tex:16`

**Issues:**
1. **`13-concise-themes.tex:31–39` (`\subsection*{Four Interpretive Readings}`):**
   - Uses the forbidden label `"Readings"` for interpretive lanes (`guidance/editorial.md`).
   - Appends a 4-bullet **lane-by-lane recap** rather than closing pp. 3–4 along the Mass's own liturgical movement (`guidance/liturgy/propers-three-documents.md`).
   - Runs to **130 words** as a single block (>120-word budget) and stacks 6–8 author names per bullet (lines 15 and 23 also crowd multiple patristic verdicts into dense single paragraphs).
2. **Missing Hebrew psalm numbers:** `12-concise-overview.tex:5` prints `Psalms~26 and~83` without Hebrew numbers; `02-appointed-text.tex:13,16,48,49,51` (`Ps.~83:2--3`, `Ps.~26:4`, `Ps.~83:5` inside the English witness boxes) and `09-scope.tex:16` (`Ps.~83:2--3`) likewise omit Hebrew numbers. *(All patristic psalm citations in body prose DO include dual numbering.)*

**Fix:**
- Delete `\subsection*{Four Interpretive Readings}` in `13-concise-themes.tex:31–39`; close the section with one crisp paragraph (≤100 words) following the Mass from Communion (*Descendit cum eis*) to the Postcommunion's *aeterna tabernacula*, trimming name-stacking in lines 15 and 23.
- Add Hebrew psalm numbers in `12-concise-overview.tex:5` (`Psalms~26~(27) and~83~(84)`), `09-scope.tex:16` (`Ps.~83~(84):2--3`), and `02-appointed-text.tex` labels.

---

### `I3` — House Voice Violations: Forbidden `"Reading"`, Self-Narration, Unsupported Compiler-Intent Claims, AI Clichés, and Text-as-Agent Verbs

**Locations:**
- **Forbidden `"reading"` for interpretations:** `05-lane:8` (`"this pilgrim reading"`), `06-lane:8` (`"This reading confronts"`), `13-concise-themes.tex:31` (`"Four Interpretive Readings"`).
- **Self-narration leak:** `07-lane:8` (`"represents our synthesis"`).
- **Unsupported compiler-intent assertions:**
  - `03-detailed-commentary.tex:4`: `"allowing its liturgical framers to choose every chant verse, trim every awkward clause, and place a single doctrinal accent on every movement of the Mass"` — claims inner deliberations of the 1893/1921 compilers unsupported by any bound historical source.
  - `06-lane:6`: `"is anything but accidental... deliberately stops the lesson at verse 17"` — historically misleading as well as speculative: `Col. 3:12–17` is the traditional Roman Epistle of the Fifth Sunday after the Epiphany (already stopping at v. 17 centuries before 1893), adopted wholesale into the Holy Family Mass rather than newly trimmed at v. 17.
- **AI clichés:** `05-lane:36` (`"second lens"`), `04-lane:43` (`"anchors"`), `08-comparison.tex:31` (`"anchors"`), `01-opening.tex:13` / `06-lane:1` / `08-comparison.tex:15` (`"Anchored in the Name"` in Interpretation III's title), `06-lane:19` (`"underscores"`), `08-comparison.tex:41` (`"concrete domestic toolkit"`).
- **Text-as-agent verbs:** `03-detailed-commentary.tex:16` (`"measures"`), `03:18` (`"turns on"`), `03:26` & `06-lane:23` (`"Verse 14 crowns"`), `06-lane:29` (`"Ambrosiaster seals"`), `07-lane:6` (`"A striking liturgical movement governs"`).

**Fix:**
- Replace `"reading"` with `"interpretation"`; delete `"represents our synthesis"`.
- Rewrite `03:4` and `06:6` to describe observable textual juxtapositions without inventing compiler psychology, accurately noting that `Col. 3:12–17` is shared with the Fifth Sunday after the Epiphany.
- Rename Interpretation III's title across `01`, `06`, `08`, `proper-components.toml`, and `interpretations.md` to drop `"Anchored"` (e.g., `Ordered in the Name` or `Offered in the Name`), and replace `lens`, `anchors`, `underscores`, `toolkit`, `crowns`, `seals`, `governs` with plain theological verbs.

---

### `I4` — Bloated Homily Source Note (`21-homily-note.tex`)

**Location:** `sections/21-homily-note.tex:1–29`

**Issue:**
At **~1,375 words**, the homily note is nearly as long as the 1,623-word spoken homily itself and pushes `homily.pdf` to 5 pages. Line 4 duplicates a 240-word full rubric/precedence treatise already in `09-scope.tex` and `15-concise-apparatus.tex`; line 6 adds a 100-word inventory of excluded Fathers and companion debates; line 8 adds a 110-word summary of all ten propers. Per `guidance/liturgy/propers-three-documents.md`, the homily note should remain compact and focused on delivery and directly used sources.

**Fix:**
- Condense `21-homily-note.tex` to ~450–650 words (so `homily.pdf` lands cleanly at 3–4 pages): retain occasion/date/word-count/pace, a terse summary of the used interpretations and named Fathers, exact translation/rights disclosures, and a strictly pruned References list (`B7`). Point to the companion studies for full rubrical apparatus and unused debates.

---

### `I5` — Overbroad `AAS 52 (1960), pp. 597–740` Citation for `RG` and `RGMR`

**Locations:** `sections/09-scope.tex:6`, `sections/10-references.tex:6`, `sections/15-concise-apparatus.tex:4,15`, `sections/21-homily-note.tex:4,17`, `research/context.md:21`.

**Evidence on Disk:** `aas-52-1960-pages-597-740.toml` documents that `pp. 597–740` spans the entire package (*Rubricarum instructum*, *Codex rubricarum*, *Variationes*, *Declaratio*, *Ordinationes*, and *Index*), while the *Codex rubricarum* (`RG` and `RGMR`) itself spans **`pp. 597–685`** (`Variationes` pp. 686–729; `Declaratio`/`Ordinationes`/`Index` pp. 730–740).

**Fix:** Cite `AAS 52 (1960), pp. 597–685` (within the complete decree span `pp. 597–740`) whenever citing `RG` and `RGMR`.

---

### `I6` — Inaccurate `"Zero restricted artifacts"` Statement in `research/scope.md`

**Location:** `research/scope.md:8,29`

**Evidence on Disk:** `research/scope.md` claims `"Zero storage = 'restricted' artifacts... bound or cited"`, whereas binding #15 (`passage.catholic-church.acta-apostolicae-sedis.volume-54-1962.p-873`) is a passage over restricted artifact `vatican-ocr-pdf-fb64f5f9` (zero restricted bytes reproduced; confirmed by `tools/check-content-preflight`: `59 bound sources, 1 of them restricted, none reproduced`).

**Fix:** Amend `research/scope.md:8,29` to state accurately that one bound passage (`AAS 54 [1962], p. 873`) rests on a `storage = "restricted"` PDF artifact with zero restricted bytes reproduced.

---

## Minor / Polish Findings (`M1`–`M5`)

### `M1` — Swete Septuagint CC BY-SA 4.0 Attribution Omits `University of Leipzig`

- **Locations:** `sections/10-references.tex:9`, `sections/15-concise-apparatus.tex:18`.
- **Evidence on Disk:** Both `first1kgreek-tei-ed91552c/edition.toml` and TEI XML header `tlg0527.tlg027.1st1K-grc1.xml` credit **University of Leipzig** alongside Harvard College Library and Digital Divide Data for Open Greek and Latin / First1KGreek.
- **Fix:** Add `University of Leipzig` alongside `Harvard College Library` and `Digital Divide Data` in both reference lists.

### `M2` — Aquinas `Summa Theologiae` (Gutenberg 19950) Infers `London, 1920` Contrary to `edition.toml`

- **Locations:** `sections/10-references.tex:23`, `sections/15-concise-apparatus.tex:30`, `sections/21-homily-note.tex:27`.
- **Evidence on Disk:** Tracked `pg19950` `edition.toml` identifies the publisher as **`Benziger Brothers, New York`**, **`ed. David McClamrock`**, and warns: `"No exact printing year is inferred from the electronic date"`.
- **Fix:** Replace `London, 1920` / `1920` with `New York: Benziger Brothers, ed. David McClamrock, Project Gutenberg 19950`.

### `M3` — Imprecise Ambrose `Book VIII` Citation (`VIII.73–79` / `§ 74`)

- **Locations:** `sections/06-lane:39`, `10-references.tex:11`, `14-concise-commentary.tex:42`, `15-concise-apparatus.tex:20`, `research/scope.md:18`.
- **Fix:** Once `passage...ambrose...8-73` is bound (`B5`), cite `Book VIII, §§ 73–79` (specifically `§ 74`, CSEL 32.4:428–429, where Ambrose cites *et erat subditus illis* and *non naturae debito, sed pietatis officio*) rather than bare `Book VIII`. Optionally note at `04-lane:33` that Bede's `Catena Aurea` p. 102 remark echoes Ambrose `II.65`.

### `M4` — Unused Athanasius `Ps. 26` Binding Locus

- **Locations:** `research/source-bindings.toml:351`, `research/source-dispositions.toml:457`.
- **Issue:** Both research files claim inspection/binding of Athanasius on `Ps. 26` and `Ps. 83`, whereas all three editions cite Athanasius only on `Ps. 83 (84)` (`05-lane:16`, `10-references.tex:12`, `15-concise-apparatus.tex:21`).
- **Fix:** Drop unused `Ps. 26` from the Athanasius binding/disposition locus or cite a verified point from `26.toml` in Interpretation II.

### `M5` — Post-Revision `web-edition.toml` & Production-Review Refresh

- **Locations:** `web-edition.toml`, `research/production-review.md`.
- **Note:** Currently `web-edition.toml`'s rendered HTML word counts (`24693`, `5673`, `3124`), fragment link counts (`65`, `18`, `3`), zero raw TeX macros, and zero empty `<th>` match live `tools/web-edition` `product_record` output exactly (with SHA-256 hashes shifting only because uncommitted leaves stamp the current UTC timestamp in `Last revised (UTC)`). After applying `B1`–`B7` and `I1`–`I6`, recompile all three PDFs, re-run `tools/check-proper-components --phase artifacts`, `tools/check-content-preflight` (all four editions), `scripts/_proper_study.py source-dispositions --mode source`, and refresh `web-edition.toml` and `research/production-review.md` to reflect the revised counts, page counts, and hashes.
