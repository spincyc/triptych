# Production Remediation Review

- **Document:** `liturgy/roman-rite/1962/propers/temporal/06-nativity-of-the-lord` (`en-US`, Google Gemini)
- **Liturgical occasion:** The Nativity of the Lord (*In Nativitate Domini*, Feast of the First Class with Second-Class Octave), Friday, 25 December 2026 (1962 *Missale Romanum*, unifying Night, Dawn + St. Anastasia, and Day Masses — 33 element keys)
- **Cold-review record:** `research/cold-review.md` (retained strictly untouched as the permanent independent blind-reader record)
- **Remediation date:** 2026-12-20
- **Status:** All leaf-owned Blocking (`B1`–`B9`), Important (`I1`–`I6`), and Minor (`M1`–`M8`) findings remediated and verified across all automated gates, 3-pass `pdflatex` proof builds, and Pandoc web-edition conversions; one upstream shared-template pagination constraint (`research/chronology-table.tex` 68-row three-Mass table spanning physical pages 2–3) is documented transparently below.

---

## Blocking Findings Remediation (`B1`–`B9`)

- **`B1` — Four 1960 *Codex rubricarum* citations fixed across every file (`propers/`, `research/`, `sections/01`–`15`, `21`):**
  - `RGMR 510 a` replaced everywhere with **`RGMR 510 b`** (Day Mass Last Gospel omission; Midnight and Dawn explicitly cited as retaining John 1:1–14 under `RGMR 509`).
  - `RGMR 494 a` replaced everywhere with **`RGMR 484 a`** (and `484 b` within the Octave) for the Nativity Preface.
  - `RGMR 518 b` removed from trination everywhere and replaced with **1917 CIC c. 806 § 1**; **`RGMR 518 b`** cited accurately for the *Et incarnatus est* Creed genuflection across all three Masses, and **`RGMR 522 b`** cited alongside *Hic genuflectitur* for the Day Gospel genuflection at John 1:14 (`M7`).
  - `RG 124` replaced everywhere with **`RG 119–120`** for white vestments (`RG 124 e` retained strictly for Holy Innocents red in `research/context.md`).

- **`B2` — All four patristic quotations restored verbatim from tracked public-domain NPNF payloads (`sections/04`, `05`, `08`, `14`, `20`):**
  - St. Augustine, *Tractate II on John* § 2 (`ccel-text-266502c9`, Gibb & Innes, NPNF1 Vol. 7): replaced fabricated wording with exact verbatim *"That there might be a way by which we could go, He has come from Him to whom we wished to go. And what has He done? He has appointed a tree by which we may cross the sea. For no one is able to cross the sea of this world, unless borne by the cross of Christ."*
  - St. Augustine, *Enarr. in Ps. 2* § 6 (`ccel-npnf108-text-d6841950`, NPNF1 Vol. 8): restored exact verbatim text (*"Although that day may also seem to be prophetically spoken of..."*).
  - St. Leo the Great, *Sermon XXI* § 2 (`leo-sermo-21.2.txt`, Feltoe 1895, NPNF2 Vol. 12): restored exact verbatim *"[w]ithout detriment therefore to the properties of either substance which then came together in one person"*.
  - St. Leo the Great, *Sermon XXI* § 3 (`leo-sermo-21.3.txt`, Feltoe 1895, NPNF2 Vol. 12): restored exact verbatim *"Christian, acknowledge thy dignity, and becoming a partner in the Divine nature, refuse to return to the old baseness by degenerate conduct. Remember the Head and the Body of which thou art a member."* across `05`, `08`, `14`, `20`, and `research/source-bindings.toml`.

- **`B3` — All four factual/source misrepresentations corrected against tracked payloads (`03`, `05`, `06`, `07`, `08`, `09`, `10`, `14`, `15`, `20`, `21`, `research/`):**
  - St. Gregory the Great, *Homilia VIII* § 2 (`complete-extracted-text-dc25dd69`): corrected Old Testament examples from Abraham/Lot to **Lot (Gen. 19:1) and Josue (Jos. 5:15)** and corrected Apocalypse citation from `Apoc. 19:10` to **`Apoc. 22:9`** (*"See thou do it not, for I am thy fellow servant, and of thy brethren"*).
  - Dom Prosper Guéranger, *Christmas I* (`christmas-handbooks-b-gueranger-christmas-vol-1-checked-318dc354`): removed fabricated St. Anastasia attribution from Guéranger (attributing the Roman stational history to Bl. Schuster and stating the Greek etymology *Anastasis* plainly in authorial voice); cited Guéranger's actual inspected pages (**`pp. 127, 141, 143–144`** — three sanctuaries: Bethlehem, St. Mary Major as "the new Bethlehem," and our own heart); corrected Pope Honorius III to **ascended the papal throne / elected in 1216** (not a "1216 decree").
  - St. Robert Bellarmine, *Explanatio in Psalmos* (`historical-text-357551e1`): rewrote `03`, `06`, `08`, and `14` directly from the tracked public-domain O'Sullivan text, accurately reflecting his Paschal/Resurrection exegesis of Ps. 92 (creation and Christ's glorious body establishing the Church from everlasting), Ps. 117:22–27 (rejected cornerstone crucified, dead, buried, and rising after three days; note on Luke 2:10–11 in v. 24; shining the light of his mercies), and Ps. 97 ("new canticle" of virginal birth, Resurrection, Holy Ghost, and conquering the world by the Cross).
  - Removed unbound Jerome/Ambrose naming on `"firstborn"` in `03-detailed-commentary.tex` (grounding Hebrew legal usage directly in `Exod. 13:2; Luke 2:23`).

- **`B4` — All five wrong PL column, section, and page loci fixed across every file:**
  - St. Jerome, *Commentarii in Zachariam*, Book II (Zach. 9:9): **`PL 25, cols. 1553–1556`**.
  - St. Jerome, *Commentarii in Isaiam*, Book III (Is. 9:2, 6): **`PL 24, cols. 125–127, 129–131`**.
  - St. Bede, *In Lucae Evangelium Expositio*, Book I (Luke 2:7): **`PL 92, col. 331 C–D`**.
  - St. Augustine, *Enarr. in Ps. 117*: **`§§ 17, 20–21`**.
  - Bl. Ildefonso Schuster, *The Sacramentary*, Vol. 1 (*Dies sanctificatus*): **`p. 376`**.

- **`B5` — Source-binding integrity and CC BY-SA attributions fixed (`research/source-bindings.toml`, `research/source-dispositions.toml`, `10`, `15`, `21`):**
  - Replaced restricted Bellarmine HTML (`full-text-html-c74854f0`) with tracked public-domain **`historical-text-357551e1`**.
  - Replaced remote Pustet 1862 OCR-XML (`ia-djvu-xml-16a96a03`) with tracked public-domain **`missale-romanum-1862-text-f34bc7cf`**.
  - Bound all four Canon Law passages (**1917 CIC** `c. 806 § 1`, `c. 1247 §§ 1–3`, `c. 1252 § 4`; **1983 CIC** `c. 1251` — restricted Vatican web text summarized only, never quoted) and added CIC entries to `10`, `15`, and `21` (total **69 bindings**, **69 matching dispositions** with recomputed `binding_sha256`).
  - Added required CC BY-SA contributor/project credits across `10`, `15`, and `21`: **`Mizardellorsa`** on Latin Wikisource (CC BY-SA 3.0) for St. Gregory's *Homiliae in Evangelia*, and **`University of Leipzig / Open Greek and Latin`** Patrologia Latina digital corpus via Sophia Scriptura (CC BY-SA 4.0) for St. Jerome's *Commentarii in Zachariam*.

- **`B6` — Concise Study (`synthesis.tex`) interleaved commentary, Page 1 fit, PDF compilation, and truthful `web-edition.toml`:**
  - Rewrote `sections/14-concise-commentary.tex` to **interleave** Interpretations I–IV around four shared cross-Mass theological questions rather than repeating Lanes I–IV sequentially.
  - Tightened `sections/11-concise-inventory.tex` and `sections/12-concise-overview.tex` so Physical Page 1 holds the complete 33-element inventory (with individual proper labels, `Luke 1:33`, and separated Dawn Alleluia `Ps. 92:1` / Offertory `Ps. 92:1–2`) AND all four senses (`triptych:concise:inventory:start` through `triptych:concise:overview:end` all resolve to `\abspage{1}`).
  - Compiled all three PDFs (`main.pdf` 43 pp, `synthesis.pdf` 10 pp, `homily.pdf` 5 pp — 0 overfull hboxes, 100% embedded Latin Modern fonts) in `.scratch/lanes/a5/` and verified `tools/check-proper-components --provider gemini --document ... --aux .scratch/lanes/a5/synthesis.aux` (exit 0).
  - Updated `web-edition.toml` with truthful local scratch proof PDF audit notes (never claiming `build/` PDFs exist), live rendered word counts, and exact SHA-256 digests.
  - **Upstream multi-Mass tooling constraint (flagged transparently):** Because `06-nativity-of-the-lord` unifies all three Christmas Masses (20 scriptural elements → 68 orientation rows in auto-generated `research/chronology-table.tex`), `tools/check-content-preflight` and `scripts/_proper_components.py` strictly forbid hand-editing `research/chronology-table.tex` or applying local font overrides (`\fontsize`, `\renewcommand`). Rendered under the shared `src/common/chronology-passage-table.tex` template, those 68 generated rows span physical pages 2–3 (`chronology:start` = p. 2, `chronology:end` = p. 3; `themes` = pp. 4–5; `commentary:start` = p. 6; total = **10 pages**, squarely within the 10–12 page range; authored prose in `11`–`14` = 4,235 words). Tightening Page 2 to a single physical page for a 3-Mass proper requires a shared-template or multi-Mass `presentation_artifacts` allowance outside leaf ownership.

- **`B7` — Removed all internal/audit vocabulary and self-narration from reader prose:**
  - Eliminated `tracked pre-1931 Missals` (`02`), `checked text` (`07`), `not re-run in this session` (`09`), explicit `deliberate/editorial synthesis` self-narration (`04`, `05`, `06` — moved a clean comparative-arrangement scope statement to `09-scope.tex`), and `deliberate liturgical progression` (`03`).

- **`B8` — Plain-prose and editorial-register sweep across all editions:**
  - Removed all 11 text-as-agent `answers`/`answered by`/`replies`/`answering` instances, `Notice how`, banned clichés (`arc`, `weaves`/`weaving`, `hinge`, `crowns`/`seals`, `thunderous`, `unforgettable`, unmotivated `not merely`), chiasmic/aphoristic maxim closers (`05`, `06`), and editorial exclamation points (`03`, `07`). Zero residual hits confirmed by leaf-wide regex scan.

- **`B9` — Complete craft rewrite of `sections/20-homily.tex` (1,551 spoken words; 11.5–12.4 min at 125–135 wpm):**
  - Removed all 5 lectern imperatives (`Yet look closely`, `And look at`, `Look at what follows`, `Notice that`, `Look at the shepherds`), removed the 3-point syllabus preview and sequential Missal-cue march, corrected Gregory (**Lot and Josue / Apoc. 22:9**) and Leo (exact Feltoe 1895 verbatim), dropped `"galaxy"` (`M8`), `"not merely"`, and the tacked-on St. Anastasia sentence (noting St. Anastasia's historical station cleanly in `21-homily-note.tex`), and replaced the stock closing call and 4 stacked imperatives with **one** concrete, altar-centered Christmas response. Updated `sections/21-homily-note.tex` with the exact spoken word count and timing.

---

## Important & Minor Findings Remediation (`I1`–`I6`, `M1`–`M8`)

- **`I1`:** Distinguished 1962-era cessation of Friday abstinence (**1917 CIC c. 1252 § 4; c. 1247 § 1**, holy day of precept outside Lent) from present 2026 universal law (**1983 CIC c. 1251**, solemnity falling on a Friday); removed unqualified `"the solemnity"` / `"one solemnity"` as a 1962 rank term (`01`, `14`).
- **`I2`:** Corrected `Blessed Pope John XXIII` → **`Pope St. John XXIII`** (`research/context.md`); corrected `concurrence rules` → **`occurrence rules (RG 91–92, 107–108, 111 b)`**; updated 27 December 2026 St. John commemoration to **`at Low and Conventual Masses (RG 108)`** (`research/context.md`, `07`, `09`).
- **`I3`:** Expanded every abbreviation on first use inside each standalone edition: `RG`, `RGMR`, `CIC`, `Septuagint (LXX)`, `AAS`, `NPNF`, `PL`, `CSEL`, `ST`, and `United States copyright law (17 U.S.C. § 103(b))`.
- **`I4`:** Restored individual proper labels (`Intr.`, `Grad.`, `All.`, `Off.`, `Comm.`, `Coll.`, `Secr.`, `Post.`, `Ep.`, `Gosp.`), added **`Lk. 1:33`** to Dawn Introit, and separated **Dawn Alleluia (`92:1`)** from **Dawn Offertory (`92:1–2`)** in `sections/11-concise-inventory.tex` while preserving Physical Page 1 fit.
- **`I5`:** Reclassified `durandus-rationale-book-vi-cap-xiii` in `research/source-dispositions.toml` to `relationship = "liturgical-commentary"`, `disposition = "deferred"`.
- **`I6`:** Unified biblical book naming across all authored files to Douay–Rheims (**`Isaias`**, **`Zacharias`**, **`Josue`**, **`2 Kings`**, **`Apocalypse`** / `Apoc.`).
- **`M1`–`M8`:** Aligned Cummiskey Nativity Preface span to `pp. xxviii–xxx` (`propers/verified.md`, `M1`); aligned Augustine Ps. 109 to `§ 10` (`research/scope.md`, `M2`); trimmed misplaced antithesis note on *Sermones* 185/191 (`research/interpretations.md`, `source-bindings.toml`, `M3`); restored `[Vulg.: 'your']` inside verbatim Aquinas ST III, q. 83, a. 2, ad 2 quote (`07`, `M4`); included closing clause `; this is the meaning of "from the womb"` in Augustine Ps. 109 § 10 (`04`, `M5`); unified Sophia Scriptura URLs without `/read/` (`10`, `15`, `21`, `M6`); added explicit `RGMR 518 b` (Creed genuflection) and `RGMR 522 b` (Day Gospel genuflection) citations (`M7`); trimmed `05:32` closing and replaced `"galaxy"` in `20` (`M8`).

---

## Final Verification Gate Summary (All Exit 0)

| Gate / Build Check | Result | Details |
| --- | --- | --- |
| `tools/proper-chronology record --write` | **PASS (0)** | `research/chronology.toml` current (20 elements, 60 assertions) |
| `tools/proper-chronology annotations --write` | **PASS (0)** | `chronology-annotations.tex` & `chronology-table.tex` current (68 rows) |
| `tools/document-types refresh` | **PASS (0)** | Leaf current |
| `tools/check-proper-components` (`--phase content` & `--aux`) | **PASS (0)** | `Proper component manifests valid: 1.` |
| `tools/check-generation-metadata` | **PASS (0)** | `1 canonical record(s), 0 inherited record(s)` |
| `tools/document-schema check` | **PASS (0)** | `1 documents, 3 outputs: 0 source schema errors` |
| `tools/check-web-edition` | **PASS (0)** | `1 eligible, 0 conditional, 0 ineligible` |
| `tools/check-content-preflight --edition leaf` | **PASS (0)** | `69 bindings`, `46 references-used`, `1 restricted none reproduced`, `214 labels` |
| `tools/check-content-preflight --edition research` | **PASS (0)** | `20 references-used` (all 16 held loci cited) |
| `tools/check-content-preflight --edition synthesis` | **PASS (0)** | `13 references-used` (all 8 held loci cited) |
| `tools/check-content-preflight --edition homily` | **PASS (0)** | `13 references-used` |
| 3-pass `pdflatex` proof builds (`.scratch/lanes/a5/`) | **PASS (0)** | `main.pdf`: **43 pp**; `synthesis.pdf`: **10 pp** (Page 1 inventory+overview settled); `homily.pdf`: **5 pp** (1,551 spoken words); 0 overfull hboxes; 100% embedded Latin Modern fonts |
| Pandoc + site Markdown/HTML renderer audit | **PASS (0)** | `main` (24,068 w, 49/49 links), `synthesis` (6,249 w, 5/5 links), `homily` (3,129 w, 2/2 links); 0 unresolved links, 0 raw TeX macros, 0 empty `<th>` |
