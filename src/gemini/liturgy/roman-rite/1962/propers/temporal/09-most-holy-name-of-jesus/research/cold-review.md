# Blind-Reader Cold Review — The Most Holy Name of Jesus (1962 Roman Rite)

- **Target leaf:** `src/gemini/liturgy/roman-rite/1962/propers/temporal/09-most-holy-name-of-jesus`
- **Liturgical occasion:** *Sanctissimi Nominis Iesu* (The Most Holy Name of Jesus), *II classis* Feast of the Lord, Sunday, 3 January 2027 (Universal General Roman Calendar, 1962 *Missale Romanum*)
- **Scope audited cold:** All three authored editions (`main.tex` with `sections/01`–`10`, `synthesis.tex` with `sections/11`–`15`, `homily.tex` with `sections/20`–`21`), `propers/retrieved.txt`, `propers/verified.md`, `research/context.md`, `research/scope.md`, `research/interpretations.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/review-dependencies.toml`, `research/production-review.md`, `proper-components.toml`, `publication.toml`, `web-edition.toml`, and direct primary-source spot-checks against tracked witnesses under `src/sources/`.
- **Governing standards:** `guidance/editorial.md`, `guidance/liturgy/roman-1962-propers.md`, `guidance/liturgy/propers-three-documents.md`.
- **Verdict:** **REVISE (FAIL — 9 Blocking, 10 Important, 7 Minor/Polish findings).** The four interpretive lanes carry genuine patristic and doctoral substance, every major English primary source (Challoner, Cummiskey, Bernard, Cyril on Luke, Augustine, Bellarmine, Aquinas *ST* and *Catena Aurea*, Alphonsus, Schuster, Guéranger) and original-language witness (Chrysostom *Phil.* VII and *Acts* X, Ambrosiaster, Ambrose, Bede, Origen, Jerome, Cyril on Isaiah, Aquinas *In Phil.*, Lapide) is genuinely present on disk with zero `sophia-scriptura-claude` bindings, and the 1962 calendar computation and mechanical schema gates pass. However, nine concrete blocking defects — including a restricted source bound with an inflated `verified` state, a misstated 1960 rubric (`RG 111 c`, wrong rule and wrong AAS page), an unverified `RG 120 a` sub-clause, a bloated 1,379-word `21-homily-note.tex` carrying ~20 unused references (pushing `homily.pdf` to 6 pages), missing CC BY-SA 4.0 and editor/translator credits, wrong publication city (`Mechlin` for `Liège`) for Aquinas *In Philippenses*, fabricated/conflated details attributed to St. Bernard's *Homily III on Missus Est*, Postconciliar `Communion antiphon` leakage, and unlabeled own translations / silently altered Challoner quotations inside double quotes — must be repaired before release.

---

## Summary of Counts & Mechanical Gate Results

| Category | Count | IDs |
| --- | ---: | --- |
| **Blocking** | **9** | `B1`–`B9` |
| **Important** | **10** | `I1`–`I10` |
| **Minor / Polish** | **7** | `M1`–`M7` |

### Mechanical & Spot-Check Gates Verified Clean
- **`tools/tpt calendar-days day --calendar roman-1962 --date 2027-01-03 --format json`:** Exited 0; matches `research/context.md:15` character-for-character (`most-holy-name-of-jesus`, rank 2, white, 0 commemorations).
- **`scripts/_proper_study.py source-dispositions --provider gemini --document ... --mode source`:** Exited 0.
- **`tools/check-proper-components --phase content`, `tools/check-web-edition`, `tools/check-generation-metadata`, `tools/document-schema check`:** All exited 0.
- **`tools/check-content-preflight`:** Passed for `--edition leaf`, `--edition research`, and `--edition synthesis` (confirming `59 bound sources, 1 of them restricted, none reproduced` — directly exposing `B1`).
- **Zero `sophia-scriptura-claude` bindings** across all 59 entries in `research/source-bindings.toml`.
- **Zero closing ten-proper certification roll calls** and **zero templated `Scope and Limits` self-praise** on lanes.
- **Confirmed genuine patristic/doctoral quotes on disk:** Bernard's `"meek and humble of heart"` (`Luddy 1921`, p. 425, body text, not solely translator footnote), `"first instalment of His immaculate Blood"` (p. 431), `"It was called, but not given"` (p. 432), `"state of solution"` (p. 433); Chrysostom *Hom. X on Acts* (`PG 60`) genuinely recalls Caiaphas, the servant girl (`δούλην`), and Peter's bearing, voice, and gaze (`σχήματι, φωνῇ, βλέμματι`); Bede's `"after six ages of the world..."` is verbatim from *Catena Aurea: Luke* (pp. 78–79) and `PL 94` cols. 53–57 (`Homilia X`); Aquinas *ST* III, q. 37, a. 2 ad 2 (`"new"` name) and *In Phil.* ch. 2, lect. 3 (citing `Ps. 85 [86]:9`, `Ps. 96 [97]:7`, `Jas. 2:19`, `Ps. 8:2`) are verbatim on disk; Cummiskey 1861 Collect/Secret/Postcommunion (`pp. 95–97`) and Nativity Preface (`pp. xxviii–xxx`) and Lasance 1945 Nativity Preface (`p. 798`, `"with the dominions and powers"`) match disk verbatim; `15-concise-apparatus.tex` does NOT falsely claim the 20-row `chronologysharedtable` fits on p. 2.

---

## Blocking Findings (`B1`–`B9`)

### B1. Restricted source bound as `verified` with inflated state (`source-bindings.toml` #4) and unverified `RG 120 a` sub-clause
- **Locations:**
  - `research/source-bindings.toml:31-37` (Binding #4)
  - `sections/09-scope.tex:10`, `sections/15-concise-apparatus.tex:6`, `sections/21-homily-note.tex:4`
  - `propers/verified.md:12`, `research/context.md:20`, `research/production-review.md:13`
- **Observed defect:**
  1. Binding #4 binds `segment.catholic-church.rubricae-breviarii-et-missalis-romani.latin-aas-52-1960.aas-52-1960-pages-597-740` with `states = ["cataloged", "acquired", "inspected", "verified"]` and `verified_on = "2026-12-20"`.
  2. Direct inspection of the source-library record (`src/sources/works/catholic-church/rubricae-breviarii-et-missalis-romani/editions/latin-aas-52-1960/segments/aas-52-1960-pages-597-740.toml`) shows its actual library state is `states = ["cataloged", "acquired", "inspected"]` (NOT `verified`), and its underlying artifact (`src/sources/works/holy-see/acta-apostolicae-sedis/editions/volume-52-1960/artifacts/vatican-ocr-pdf-c734079d/artifact.toml`) is **`storage = "restricted"`** and **`rights_status = "restricted"`** (Vatican portal Legal Notes; furthermore, the artifact's own verification note explicitly warns it is an ABBYY FineReader 9.0 OCR re-typesetting, not a page facsimile). Binding a restricted, `inspected`-only segment as `verified` inflates its verification state and violates the prohibition on restricted-as-verified bindings.
  3. Worse, no tracked verbatim AAS 52 passage in `src/sources/` carries the text of `RG 119–122` (`src/sources/calendars/roman-1962/rubrics.yaml` cites `RG 117–132` generally). Yet all three editions (`09-scope.tex:10`, `15-concise-apparatus.tex:6`, `21-homily-note.tex:4`) and the audit records (`verified.md:12`, `context.md:20`, `production-review.md:13`) assert **`RG 119–120, specifically RG 120 a for feasts of the Lord other than the Passion`** as verified.
- **Concrete fix:**
  1. In `research/source-bindings.toml:31-37`, downgrade Binding #4 to `states = ["cataloged", "acquired", "inspected"]` (removing `"verified"` and `verified_on`), or drop it where verified tracked AAS 52 passages (`[05]`–`[13]`) already cover the rubrics.
  2. Replace the unverified sub-clause claim `RG 119–120, specifically RG 120 a` across `09-scope.tex:10`, `15-concise-apparatus.tex:6`, `21-homily-note.tex:4`, `10-references.tex:7`, `15-concise-apparatus.tex:15`, `21-homily-note.tex:19`, `propers/verified.md:12`, `research/context.md:20`, and `research/production-review.md:13` with the standard rubric range `RG 119–122` (or verify and register the exact `RG 119–122` text from a lawful, non-restricted microfilm/facsimile witness before asserting a specific lettered sub-clause).

### B2. Misstated 1960 rubric `RG 111 c` (wrong rule AND wrong AAS 52 page `p. 616` vs. `p. 615`)
- **Locations:**
  - `sections/03-detailed-commentary.tex:16`
  - `sections/09-scope.tex:8` (`zero commemoration of the Sunday (\latin{de dominica, proinde, nulla fit commemoratio}; see also RG~111~c, 112~a--c, AAS~52, p.~616)`)
  - `sections/10-references.tex:7`
  - `sections/15-concise-apparatus.tex:6, 15`
  - `sections/21-homily-note.tex:4, 19`
  - `propers/verified.md:11`, `research/context.md:8, 24`, `research/production-review.md:12`
- **Observed defect:** Checked verbatim in `src/sources/works/holy-see/acta-apostolicae-sedis/editions/volume-52-1960/artifacts/christmas-handbook-1962-rubricae-checked-text-48d2fde0/christmas-handbook-1962-rubricae.txt:33`:
  > `{AAS 52 p. 615, n. 111 c} c) in aliis diebus liturgicis II classis, una tantum admittitur commemoratio, scilicet aut una privilegiata aut una ordinaria;`
  Two errors occur simultaneously: (1) `RG 111 c` stands on **AAS 52, p. 615**, NOT p. 616 (where `RG 112` begins); and (2) `RG 111 c` **permits up to one commemoration** on second-class days — it does **not** mandate zero commemoration of the Sunday. Zero commemoration of the Sunday is governed by `RG 17` (`pp. 598–599`) and `RG 112 b–c` (`p. 616`), while zero sanctoral commemoration follows from the 1962 *Calendarium* (`p. 686`) assigning no saint to 3 January.
- **Concrete fix:** Remove `111 c` from every clause citing it as the basis for zero commemoration of the Sunday across all 11 locations listed above; cite `RG 17 a` (`AAS 52, pp. 598–599`) and `RG 112 a–c` (`AAS 52, p. 616`) for the exclusion of Sunday commemoration, and if `RG 111 c` is kept at all, cite it accurately as `AAS 52, p. 615` (permitting at most one commemoration on a second-class day, though none occurs on 3 January).

### B3. Bloated `sections/21-homily-note.tex` (1,379 words — longer than the spoken homily) carrying ~20 unused references and inflating `homily.pdf` to 6 pages
- **Locations:** `sections/21-homily-note.tex:4-36`; `web-edition.toml` (`[companions.homily]`: `6-page PDF`, `3388 rendered words (1604 spoken words)`)
- **Observed defect:** The spoken homily (`sections/20-homily.tex`) is **1,604 spoken words**, whereas `sections/21-homily-note.tex` alone runs to **1,379 prose/citation words** (~1,990 TeX tokens, ~1,784 rendered words including URLs/apparatus) — making the terminal "brief source-and-delivery note" longer than the preaching itself and inflating `homily.pdf` to **6 pages**. Worse, `21-homily-note.tex` copies nearly the entire 16-entry bibliography from `10-references.tex` (L18–34) and artificially name-drops unused authors in prose (`"inform the background silently"`, L6; `"background:"`, L12) so `references-used` preflight will pass **sources NEVER used in `20-homily.tex`**:
  - Swete LXX (`First1KGreek`, L21), SBLGNT (`Michael W. Holmes`, L22), St. Ambrose (`CSEL 32.4`, L24), St. Bede (`PL 94`, L26), St. Jerome (`PL 24`, L29), St. Cyril *In Isaiam* (`PG 70`, L28), St. Robert Bellarmine (L31), St. Thomas Aquinas (*ST*, *Catena Aurea*, *In Philippenses*, L33), Ambrosiaster (`PL 17`, L34), Cornelius a Lapide (L34), Pustet 1862 & Tournai 1889 (L19), and Cummiskey `pp. 96–97, xxviii–xxx` (L20 — only the Collect on p. 95 is quoted in `20-homily.tex`).
  This directly violates `guidance/liturgy/propers-three-documents.md` (`"Do not pad a short work with the full study's appendices... Separate a brief source-and-delivery note from the spoken body"`) and `guidance/liturgy/roman-1962-propers.md` (`"References contains only sources actually used... Do not retain unused leads"`).
- **Concrete fix:** Condense `21-homily-note.tex` to a crisp ~350–500-word source-and-delivery note (reducing `homily.pdf` to 3–4 pages): retain occasion/calendar essentials, spoken word count and delivery estimate, concise relation to the reviewed studies, and a lean `References` list containing ONLY the witnesses actually used in `20-homily.tex` (1962 *Missale Romanum* + 1960 rubrics + 1913 decree, Clementine Vulgate + Challoner DR, Cummiskey 1861 p. 95 Collect, Chrysostom *Phil.* VII and *Acts* X, Bernard *Circumcision* 1 & 2, Cyril *Luke* III, Augustine *Enarr. in Pss.* 8, 85 [86], 105 [106], Alphonsus Liguori Med. VIII, Guéranger Vol. 2 p. 260, and Bl. Schuster Vol. 3 pp. 323–327). Remove every unused "silent background" entry.

### B4. Incomplete CC BY-SA 4.0 attribution (Swete `First1KGreek`) and missing translator/editor credits across all three Reference lists (`10`, `15`, `21`)
- **Locations:**
  - Swete LXX (`First1KGreek`, CC BY-SA 4.0): `sections/10-references.tex:17`, `sections/15-concise-apparatus.tex:17`, `sections/21-homily-note.tex:21`
  - St. Augustine *Enarrationes in Psalmos* (NPNF I, Vol. 8): `sections/10-references.tex:28`, `sections/15-concise-apparatus.tex:21`, `sections/21-homily-note.tex:25`
  - St. Ambrose *Expositio Evangelii secundum Lucam* (CSEL 32.4): `sections/10-references.tex:27`, `sections/15-concise-apparatus.tex:20`, `sections/21-homily-note.tex:24`
- **Observed defect:**
  1. **Swete `First1KGreek` (CC BY-SA 4.0):** Direct inspection of `tlg0527.tlg027.1st1K-grc1.xml`, `tlg0527.tlg048.1st1K-grc1.xml`, and `edition.toml` confirms the required upstream credit names **University of Leipzig** (Open Greek and Latin) alongside **Harvard College Library** and **Digital Divide Data** (rev. `ed91552c`). All three Reference lists omit **University of Leipzig**, and `15` and `21` also omit **Open Greek and Latin**.
  2. **St. Augustine NPNF Series I, Vol. 8:** Direct inspection of the title page in `ccel-npnf108-text-d6841950/source.txt` confirms the volume is edited and annotated by **A. Cleveland Coxe** (revising the six-volume **Oxford translation**, within Philip Schaff's Series I). All three Reference lists credit only `ed. Philip Schaff`, omitting A. Cleveland Coxe and the Oxford translators.
  3. **St. Ambrose CSEL 32.4:** Direct inspection of `edition.toml` and `artifact.toml` confirms critical editor **Karl Schenkl** (*Vienna: F. Tempsky, 1902*). All three Reference lists omit Schenkl and publication details.
- **Concrete fix:**
  - Add `University of Leipzig` and `Open Greek and Latin` to the Swete `First1KGreek` attribution in `10-references.tex:17` and `15-concise-apparatus.tex:17` (and delete the unused Swete entry from `21-homily-note.tex`).
  - Credit `ed. A. Cleveland Coxe (Oxford translation, in Nicene and Post-Nicene Fathers [NPNF], Series I, Vol. 8, gen. ed. Philip Schaff)` in `10-references.tex:28`, `15-concise-apparatus.tex:21`, and `21-homily-note.tex:25`.
  - Credit `ed. Karl Schenkl, Corpus Scriptorum Ecclesiasticorum Latinorum (CSEL) 32.4 (Vienna: F. Tempsky, 1902), pp. 71–73` in `10-references.tex:27` and `15-concise-apparatus.tex:20` (and delete the unused Ambrose entry from `21-homily-note.tex`).

### B5. Wrong city of publication (`Mechlin` instead of `Liège`) for St. Thomas Aquinas *In omnes D. Pauli Apostoli epistolas commentaria* (Dessain 1857)
- **Locations:** `sections/10-references.tex:35`, `sections/15-concise-apparatus.tex:28`, `sections/21-homily-note.tex:33`
- **Observed defect:** All three Reference lists print **`Mechlin: H. Dessain, 1857`** / **`Mechlin: Dessain, 1857`**. Direct inspection of `src/sources/works/thomas-aquinas/in-omnes-pauli-epistolas-commentaria/editions/1857-dessain-volume-2/edition.toml` (verified on title page, PDF p. 10) reads:
  > `publication = "Leodii: sumptibus et typis H. Dessain, 1857; Paris distributor Lagny Fratres"`
  *Leodii* is **Liège**, not Mechlin (*Mechliniae*).
- **Concrete fix:** Change `Mechlin` to `Liège` in `sections/10-references.tex:35` and `sections/15-concise-apparatus.tex:28` (and remove the unused Aquinas entry from `21-homily-note.tex`).

### B6. Fabricated and conflated details attributed to St. Bernard's *Homily III on Missus Est*
- **Locations:** `sections/04-lane-circumcision-name-and-saving-blood.tex:27`, `research/interpretations.md:15`, `research/source-bindings.toml:438` (Binding #48)
- **Observed defect:** `04-lane:27` states:
  > `St. Bernard (Homily III on Missus Est, Luddy 1921) illustrates this concretely from Joshua son of Nun (who brought Israel into an earthly Canaan but could not free them from sin) and Joshua son of Josedech (who rebuilt a stone temple); in our Jesus alone is the Name not a shadow, but full truth.`
  Checked verbatim in `src/sources/works/bernard-of-clairvaux/st-bernards-sermons-for-the-seasons-volume-1/editions/1921-dublin-browne-and-nolan/artifacts/missus-est-checked-reading-b4145271/homilies.txt:41`:
  > *"I have read of two others who, as types of Him Whom the Angel here announces, bore the name of Jesus and ruled in Israel. One of them led the people home from Babylon, whilst the other brought them into the land of promise. Both of these did indeed defend those under them against the attacks of their enemies, but did they save them from their sins? No, it is only our Jesus Who can save His people from their sins and bring them into the land of the living."*
  Three errors are injected into Bernard's mouth: (1) Bernard never names "Joshua son of Nun" or "Joshua son of Josedech" in *Missus Est* III; (2) he says one *"led the people home from Babylon"* (NOT *"rebuilt a stone temple"*); and (3) the phrase *"not a shadow, but full truth"* does not come from *Missus Est* III at all — it belongs to **First Sermon for the Circumcision** (`Luddy 1921`, p. 426: *"He has not the shadow but the truth of a great name"*).
- **Concrete fix:** Rewrite `04-lane:27`, `research/interpretations.md:15`, and `research/source-bindings.toml:438` to report accurately what Bernard says in *Missus Est* III (two Old Testament rulers who bore the name *Jesus* — one leading the people home from Babylon, the other bringing them into the land of promise — who defended Israel from earthly foes yet could not save them from sin or lead them into the land of the living), and cite *First Sermon for the Circumcision*, p. 426, for `"not the shadow but the truth of a great name"`.

### B7. Numbered `\section{References}` instead of `\section*{References}`, plus unused entries/loci in `10-references.tex` and `15-concise-apparatus.tex`
- **Locations:**
  - `sections/10-references.tex:1, 18, 30`
  - `sections/15-concise-apparatus.tex:11, 15, 18, 23`
  - `sections/21-homily-note.tex:15`
- **Observed defect:**
  1. All three editions use `\section{References}` instead of unnumbered `\section*{References}` (the standard Triptych unnumbered reference-list heading; see `scripts/_house_voice.py:105` and the profile standard).
  2. **Unused loci/sources in `10-references.tex` and `15-concise-apparatus.tex`:**
     - **St. Bernard's *Octave Sermon for the Circumcision* (`pp. 435–436`)** is listed in `10-references.tex:30` and `15-concise-apparatus.tex:23` (`First, Second, and Octave Sermons for the Circumcision, pp. 425–436`), yet is **never cited or quoted anywhere** in `main.tex` or `synthesis.tex` (only the First and Second Sermons, `pp. 425–434`, are used).
     - **SBLGNT (`Michael W. Holmes`, 2010, Luke 2:21)** is listed in `10-references.tex:18` and `15-concise-apparatus.tex:18`, yet is **never cited in any body prose** (`01`–`08`, `11`–`14`), and in `synthesis.tex` is not even mentioned in `15-concise-apparatus.tex` prose.
     - **1862 Ratisbon (Pustet, pp. 378–379) and 1889 Tournai (Desclée)** are listed in `15-concise-apparatus.tex:15`, yet are **never mentioned anywhere** in `synthesis.tex`.
- **Concrete fix:** Change `\section{References}` to `\section*{References}` in `10-references.tex:1`, `15-concise-apparatus.tex:11`, and `21-homily-note.tex:15` (preserving `\runninghead{References}`, and adding `\phantomsection\addcontentsline{toc}{section}{References}` in `10-references.tex` if TOC inclusion is desired); narrow Bernard's locus in `10:30` and `15:23` to `First and Second Sermons for the Circumcision, pp. 425–434`; remove unused `SBLGNT` (`Holmes`) from `15:18` and `21:22` (and either cite a concrete Greek reading of Luke 2:21 in `02`/`03` or remove `SBLGNT` from `09:14` and `10:18`); remove unused `Pustet, 1862` and `Tournai: Desclée, 1889` from `15-concise-apparatus.tex:15`.

### B8. Postconciliar terminology leakage (`Communion antiphon`) in a 1962 Roman Rite study
- **Locations:**
  - `sections/03-detailed-commentary.tex:10, 64, 68`
  - `sections/05-lane-exalted-name-and-universal-confession.tex:24`
  - `sections/06-lane-covenant-gathering-and-paternal-name.tex:30`
  - `sections/08-comparison.tex:33`
  - `sections/14-concise-commentary.tex:29`
  - `research/interpretations.md:37`
- **Observed defect:** The Postconciliar GIRM English term **`Communion antiphon`** appears 8 times across `main.tex`, `synthesis.tex`, and `research/interpretations.md`. In 1962 Roman Rite English usage, this proper is the **Communion** or **Communion verse** (while the Latin rubric is correctly quoted as `\latin{Ant. ad Communionem}` in `02-appointed-text.tex:101`).
- **Concrete fix:** Replace all 8 occurrences of `Communion antiphon` with `Communion` or `Communion verse`.

### B9. Unlabeled own translations and silently altered Challoner quotations inside double quotation marks (`"..."`)
- **Locations:**
  - Unlabeled own translations in quotes:
    - `sections/03-detailed-commentary.tex:6`: ```In the name of Jesus let every knee bow''` (unlabeled own rendering of `\latin{In nomine Iesu omne genu flectatur}` — or unattributed borrowing from unbound Lasance 1945 p. 170).
    - `sections/06-lane-covenant-gathering-and-paternal-name.tex:16`: ```that we may inherit a small portion of thy holy mountain,''` (own translation of Swete LXX / Cyril Greek Is. 63:18 without `"our translation"` — Challoner reads `"They have possessed thy holy people as nothing"`).
    - `sections/01-opening.tex:13`, `03-detailed-commentary.tex:34`, `06-lane:8, 16`, `08-comparison.tex:18, 29`, `14-concise-commentary.tex:37, 70`: ```deliver us; from the beginning thy name is upon us''` and ```from the beginning thy name is upon us''` (own translation of Swete LXX Is. 63:16 inside `"..."` without `"our translation"`).
    - `sections/02-appointed-text.tex:42`, `03-detailed-commentary.tex:30`, `06-lane:6`: ```in thy glory''` (own rendering of `\latin{in gloria tua}` inside `"..."` without `"our translation"`).
  - Silently altered Challoner Douay–Rheims quotations inside `"..."`:
    - `sections/03-detailed-commentary.tex:6, 8` and `05-lane:8`: print ```For which cause God also hath exalted him, and hath given him a name which is above all names:''` and ```God hath exalted him, and hath given him a name''`. Verified verbatim in `src/sources/.../57-philippians.tsv` (`Phil 2:9`): Challoner prints `For which cause, God also hath exalted him and hath given him a name which is above all names:` (comma after `cause`, NO comma after `him`).
    - `sections/03-detailed-commentary.tex:52, 64`, `06-lane:30`, `07-lane:6`: append `, alleluia` **inside** Challoner quotation marks (`"...to all that call upon thee, alleluia"`, `"...thou art God alone, alleluia"`), although Challoner Ps. 85:5 and Ps. 85:10 contain no `, alleluia`.
- **Observed defect:** Violates `guidance/editorial.md` (`Rights, quotation, and received prayer`) and contradicts the study's own explicit guarantee in `09-scope.tex:28` and `15-concise-apparatus.tex:8` (`"direct English phrases are explicitly labeled 'our translation'"` and `"Douay–Rheims... quoted verbatim"`).
- **Concrete fix:** Mark every direct English rendering from Latin/Greek with `(our translation)` at the quote (or express it in indirect prose); restore exact Challoner punctuation on Phil. 2:9 (`"For which cause, God also hath exalted him and hath given him..."`); move `, alleluia` outside the closing quotation marks of Challoner Ps. 85:5 and Ps. 85:10 (e.g., `"...to all that call upon thee," with festive \latin{alleluia}`).

---

## Important Findings (`I1`–`I10`)

### I1. Unbound and uncited decree of 13 November 1962 (St. Joseph in the *Communicantes*)
- **Locations:** `sections/02-appointed-text.tex:123`, `sections/03-detailed-commentary.tex:60`, `sections/09-scope.tex:10`, `propers/verified.md:114`, `research/context.md:29`
- **Observed defect:** All five locations assert `(including the St. Joseph clause added by decree of 13 November 1962)`, yet no AAS 54 (1962) decree is bound in `research/source-bindings.toml` or cited in `10-references.tex`.
- **Concrete fix:** Either bind a registered AAS 54 (1962, p. 873) witness in `research/source-bindings.toml` and cite it in `10-references.tex`, or remove the unbound parenthetical assertion (the 1962 typical Missal's Canon p. 304 itself governs the common *Communicantes* on 3 January).

### I2. Three primary-source factual errors (`Valentinian` for `Valentinus`, Schuster misparaphrased on Pilate, and `Rufinus/Jerome` for Origen on Luke)
- **Locations & observed defects:**
  1. **`Valentinian` for `Valentinus`** (`sections/03-detailed-commentary.tex:46`, `04-lane:16`, `14-concise-commentary.tex:19`, `research/interpretations.md:17`, `research/source-bindings.toml:465`): Copies Thomas Dudley Ryder's 1843 typo (`Valentinian`) in *Catena Aurea: Luke* p. 77 while overlooking Ryder's own footnote *f* on the same page (`"Valentinus was a Gnostic Heretic and native of Egypt..."`) and Cornelius a Lapide's `contra Valentinum` (Luke 2:21). Valentinus was the 2nd-century Gnostic heretic; Valentinian was a 4th-century Roman Emperor.
  2. **Bl. Schuster misparaphrased on Pilate** (`sections/03-detailed-commentary.tex:6`): Reports Schuster p. 324 as saying the Name `"was also inscribed by Pilate above the Cross"`. Verified verbatim in `schuster-sacramentary-3-1927-ia-ocr.txt`, Vol. 3, p. 324: Schuster actually writes `"was also uttered by Pilate when he sentenced the Saviour to death"` (not inscribed above the Cross).
  3. **`Rufinus/Jerome` for Origen's *Homilies on Luke*** (`research/scope.md:12`): Lists Origen's *Homilia XIV in Lucam* as `"Rufinus/Jerome Latin PL 26"`. Rufinus did not translate Origen's *Homilies on Luke*; St. Jerome alone translated them (`edition.toml`: `translators = ['Jerome']`, Bethlehem ca. 389–392).
- **Concrete fix:** Correct `Valentinian` to `Valentinus` in all five files; change `inscribed by Pilate above the Cross` in `03-detailed-commentary.tex:6` to `uttered by Pilate when condemning the Saviour to death`; change `Rufinus/Jerome` to `Jerome` in `research/scope.md:12`.

### I3. Widespread missing dual psalm numbering on patristic and liturgical citations (including Vulgate `Ps. 39:13` and `2 Kings 7:27`)
- **Locations:** Over 45 single-numbered citations across all three editions, including:
  - `01-opening.tex:13` (`Psalm 105:47`, `Psalm 85:9` in sentence 2)
  - `02-appointed-text.tex:48-49, 61, 83-86, 107` (English witness headers/labels for `Ps. 105:47`, `Ps. 144:21`, `Ps. 85:12, 5, 9–10`)
  - `03-detailed-commentary.tex:30, 32, 40, 54, 68` (Bellarmine `Ps. 105`, `Ps. 144`, `Ps. 85`; Aquinas `Psalm 85:9`)
  - `05-lane:27, 47` (`Ps. 85`, `Ps. 85:9`)
  - `06-lane:8, 22, 24, 26, 42-44` (`Pss. 105, 144, and 85`; Bellarmine `Ps. 105`, `Ps. 144`; Augustine `Enarr. in Ps. 105`, `Ps. 85`)
  - `07-lane:8, 12, 14, 22, 42, 53` — especially **`Ps. 39:13`** (L14: Vulgate Ps. 39:13 = Heb. **40:13**, never dual-numbered anywhere in the study) beside **`2 Kings 7:27`** (= 2 Sam. 7:27 without clarifying Vulgate/Douay book naming), plus `Ps. 85:5`, `Psalm 85`, Bellarmine `Ps. 85`, `Ps. 144:21`, `Ps. 85:12, 5`
  - `08-comparison.tex:14, 17-18, 20-22, 33` (`Pss. 8, 85`, `Ps. 105:47`, `Ps. 85:9–10`, `Ps. 85:5`, `Ps. 85:12, 5`, `Enarr. in Ps. 85`, `Ps. 105`, `Ps. 144`)
  - `10-references.tex:17` (`Swete ... Pss. 8:2, 85:5, 9–10, 12, 105:47, 144:21`)
  - `12-concise-overview.tex:5-6` (`Ps. 105:47`, `Pss. 8, 85, 144`, `Psalm 85`)
  - `13-concise-themes.tex:23, 27` (`Ps. 85:9–10`, `Ps. 105:47`, `Ps. 144:21`, `Ps. 85:12, 5`)
  - `14-concise-commentary.tex:30, 35, 46, 48, 50, 65-73` (subsection headings `Ps. 105:47`, `Pss. 144:21, 85:9–10`, `Ps. 85:12, 5`; Bellarmine `Ps. 105`, `Ps. 85`; summary table entries)
  - `20-homily.tex:15` (bare `Psalm 85` spoken aloud!) and `21-homily-note.tex:12` (`Ps. 85:9–10, 12, 5`)
- **Concrete fix:** Add dual Vulgate/Hebrew numbering (`Ps. 85 [86]`, `Ps. 105 [106]`, `Ps. 144 [145]`, `Ps. 39 [40]:13`, and `2 Kings [2 Sam.] 7:27`) to every patristic and standalone psalm reference across all three editions. In `20-homily.tex:15`, remove the bare numeric label `"with Psalm 85"` aloud (e.g., `"at the altar rail in the psalmist's words:"`) so hearers with modern-numbered Bibles are not confused.

### I4. Unexpanded abbreviations/acronyms on first use across standalone editions
- **Locations & observed defects:** While `RG`, `RGMR`, `AAS`, `PL`, `PG`, `CSEL`, `NPNF`, `LXX`, `ST`, `CC0 1.0`, `CC BY-SA 4.0`, and `CC BY 4.0` are properly expanded in each standalone edition, the following abbreviations appear unexpanded on first (and every) use:
  - `O.Cist.` (`03:48`, `14:11`, `21:6`)
  - `C.SS.R.` (`03:26`, `14:52`, `21:6`)
  - `O.S.B.` (`10:20`, `15:31`, `21:32`)
  - `S.J.` (`10:35`, `15:28`, `21:33`)
  - `S.R.C.` (`15-concise-apparatus.tex:15`, `21-homily-note.tex:19` — `Sacred Congregation of Rites` appears earlier without registering `(S.R.C.)`)
  - `SBL` (`15-concise-apparatus.tex:18` `Atlanta: SBL`, `21-homily-note.tex:12, 22` — expanded in `main.tex` but NEVER expanded in `synthesis.tex` or `homily.tex`)
  - `U.S.C.` (`09:14`, `21:12` — never expanded as `United States Code`)
  - `IHS` (`07-lane:37`, `14-concise-commentary.tex:54` — used in prose without explaining the Greek monogram *ΙΗΣ*, the first three letters of *Iesous*)
- **Concrete fix:** Expand each abbreviation on first use inside every standalone edition (or spell out `Society of Biblical Literature`, `Sacred Congregation of Rites`, `United States Code`, and gloss the Greek monogram *IHS* once on first appearance in `07` and `14`).

### I5. Homily craft defects in `sections/20-homily.tex`
- **Locations:** `sections/20-homily.tex:1, 5, 7, 15, 17, 19, 21, 25`
- **Observed defect:** The homily (1,604 spoken words, matching `21-homily-note.tex`) cleanly avoids lectern imperatives (`Listen`, `Notice`, `Look at`, `Pause`), `"modern ears"` / `"walk out of this church"`, demographic life-inventory lists, and sequential Missal-tour structure, and closes on one unified altar invitation with verbatim Challoner and Cummiskey quotations. Four genuine craft defects still require revision:
  1. **Rhetorical Q&A answered in the next breath (`20-homily.tex:19`):** `"If God is plenteous in mercy to all who call upon him, why do some pray often and feel unheard? His reply cuts to the bone: ``Thou callest upon whatever thou lovest.''"` Violates `guidance/editorial.md` (`"no question answered in the next breath"`).
  2. **Liturgical-apparatus framing and consecutive authority hand-offs (`20-homily.tex:1, 15, 17, 25`):** Signposting `"Christmas Preface"` / `"alleluia crowns our chants"` (L1), `"Even in Christmastide, our Mass gathers up..."` / `"with Psalm 85"` (L15), `"Commenting on our Offertory ---"` (L17), and `"Our opening Collect voices..."` (L25) reads like a Missal commentary; six consecutive paragraphs hand the baton from one named authority to another (Chrysostom L5 -> Bernard L9 -> Cyril L13 -> Augustine L15, L17, L19 -> Bernard/Alphonsus L21 -> Schuster L23), edging toward `"a lecture assembled from quotations"` (`propers-three-documents.md`).
  3. **Didactic cadence (`20-homily.tex:7, 15, 21`):** L7 is a standalone 28-word punchline paragraph (`"Nothing less than the saving power of the Name of Jesus..."`), and L15 and L21 open explanatory sentences with `"Because..."` (grammatically complete sentences, not fragments, yet seminar-argumentative in oral cadence).
  4. **Blended Schuster/Chrysostom detail (`20-homily.tex:5`):** While Chrysostom *Hom. X on Acts* genuinely recalls Caiaphas, the Passion, the servant girl, and Peter's voice/bearing/gaze, the specific image `"with his hands bound"` comes from Bl. Schuster (Vol. 3, p. 324: `"his hands bound behind him"`). Placing it inside the sentence attributing the recollection to Chrysostom blends two witnesses.
- **Concrete fix:** Recast L19 as plain declarative prose (removing the Q&A); remove liturgical-rubric labels (`"Commenting on our Offertory"`, `"with Psalm 85"`, `"Our opening Collect"`) and absorb at least two of the six consecutive authority hand-offs into the preacher's own plain speech; fold L7 smoothly into L5 or L9; detach `"with his hands bound"` from Chrysostom's recollection in L5.

### I6. House-voice, AI-cliché, text-as-agent, and repository/digitization jargon leakage
- **Locations & observed defects:**
  1. **Digitization / audit jargon on reader surfaces** (violating `guidance/editorial.md`: `"Keep internal repository, digitization, pipeline, and QA vocabulary out of every reader-facing surface"`):
     - `02-appointed-text.tex:4`: `"complete edition and collation details"`
     - `09-scope.tex:14`: `"optical text"`
     - `10-references.tex:27, 31, 32, 33, 35, 41, 42, 44`: `"electronic text"` / `"electronic texts"` (8 times)
     - `10-references.tex:35`, `15-concise-apparatus.tex:28`, `21-homily-note.tex:33`: `"Project Gutenberg eBook 19950"` / `"Gutenberg 19950"`
  2. **AI clichés:**
     - `05-lane:39`: `"Seen through this lens"`
     - `03:54`, `04-lane:6`, `06-lane:12`, `14:50`: `"anchors"` / `"anchored"`
     - `03:58`, `05-lane:31`: `"underscores"`
  3. **Text-as-agent verbs** (`guidance/editorial.md`: `"A text does what texts do"` — texts do not `answer`, `translate`, `halt`, `bind`, `seal`, or `crown` as agents):
     - `01-opening.tex:24, 30` and `11-concise-inventory.tex:7, 13` (`Turns`, `Joins`)
     - `03-detailed-commentary.tex:48` (`answers`), `03:60` (`the Preface binds`)
     - `05-lane:31` (`The Epistle (Acts 4:8–12) translates St. Paul's cosmic exaltation into flesh-and-blood history`), `05-lane:37` (`seals`)
     - `06-lane:26` (`the Alleluia ... voices the answer to that gathering`)
     - `13-concise-themes.tex:9` (`binds`), `13:21` (`The Gospel (Luke 2:21) halts the liturgy`)
     - `14-concise-commentary.tex:46` (`answered by the Alleluia's call`), `14:54` (`crowns the entire Mass`)
     - `20-homily.tex:1` (`alleluia crowns our chants`)
- **Concrete fix:** Remove `"collation details"`, `"optical text"`, `"electronic text"`, `"Gutenberg 19950"` (cite the Benziger Brothers 1920 English Dominican edition cleanly); delete `"Seen through this lens"`, `"anchors"`, and `"underscores"`; recast text-as-agent sentences so the Church sings/prays and the Fathers teach.

### I7. Unedited grammatical splice around Bl. Schuster quotation in `sections/14-concise-commentary.tex:54`
- **Location:** `sections/14-concise-commentary.tex:54`
- **Observed defect:** Reads `God's creative blessing (\latin{qua omnis viget creatura}) sanctifies ``not only on the oblations\dots{} but also on those who offer it...''` — ungrammatically joining transitive `sanctifies` to the prepositional phrase `"not only on the oblations"` (which in Schuster Vol. 3, p. 326 follows `"We invoke this blessing"`).
- **Concrete fix:** Change `sanctifies` to `is invoked`: `is invoked ``not only on the oblations\dots{} but also on those who offer it...''`.

### I8. Concise study (`synthesis.tex`) assessment — strong structure overall, but closing index-like paragraph in `13-concise-themes.tex:27`
- **Locations:** `sections/11-concise-inventory.tex`–`sections/15-concise-apparatus.tex`
- **Observed status:**
  - `11` + `12` (`inventory` + `overview` + 4 senses) fit cleanly on p. 1; `15-concise-apparatus.tex` makes no false `p. 2` claim for the 20-row shared chronology table (which spills onto p. 3 and is honestly documented in `web-edition.toml` and `research/production-review.md`).
  - `13-concise-themes.tex` obeys both quantitative ceilings: every prose paragraph is **≤ 110 words** (96, 104, 60, 110, 105, 108, 108, 106 words) and no subsection exceeds **2 consecutive prose paragraphs**, following the Mass movement rather than recapping lanes.
  - `14-concise-commentary.tex` genuinely interleaves Interpretations I–IV around four cross-proper questions.
  - **Defect (`13-concise-themes.tex:27`):** The closing `\subsection*{Four Interpretations Across the Mass}` compresses all four lanes into one 106-word parenthetical catalog `(I)... (II)... (III)... (IV)...` with bare psalm numbers (`Ps. 105:47`, `Ps. 144:21`, `Ps. 85:12, 5`), reading like an index rather than Mass-movement synthesis.
- **Concrete fix:** Replace `13-concise-themes.tex:27` with two brief plain-prose sentences (or an unnumbered bulleted transition without `(I)`–`(IV)` index tags and with dual psalm numbering) leading naturally into the interleaved questions of `14-concise-commentary.tex`, and fix the unused references in `15-concise-apparatus.tex` (`B7`).

### I9. Undisclosed catena-only reliance for St. Epiphanius and St. Athanasius
- **Locations:** `sections/03-detailed-commentary.tex:46`, `sections/04-lane:16`, `sections/09-scope.tex:30`, `sections/10-references.tex:35`, `research/scope.md`
- **Observed defect:** Both St. Epiphanius and St. Athanasius are cited exclusively through St. Thomas Aquinas's *Catena Aurea: Luke* (`Oxford, 1843, pp. 76–78`), without checking their underlying Greek works in `PG`. `09-scope.tex:30` (`Unconsulted primary works`) transparently discloses Bernard's *Sermon XV*, Bernardine of Siena, and Bede's *Expositio Actuum Apostolorum*, yet omits St. Epiphanius and St. Athanasius.
- **Concrete fix:** Add one sentence in `09-scope.tex:30` and `research/scope.md` disclosing that St. Epiphanius and St. Athanasius are cited solely via St. Thomas's *Catena Aurea: Luke* (pp. 76–78), noting also that Aquinas independently adopts Epiphanius's anti-heretical list in *ST* III, q. 37, a. 1.

### I10. `web-edition.toml` and `research/production-review.md` accuracy & mandatory re-verification after repairs
- **Locations:** `web-edition.toml:1-21`, `research/production-review.md:12-13, 25-39`, `research/scope.md:10`
- **Observed status & defects:**
  - Positively, `web-edition.toml` accurately reports offline inspection (no fabricated headless browser check), matches the true rendered word counts of the current `.tex` closures (`24209` / `5986` / `3388`), and honestly records the upstream 20-row `chronologysharedtable` overflow on p. 2.
  - **Defects:**
    1. `research/production-review.md:12-13` certifies `RG 111 c` (wrong rule/page, `B2`) and `RG 120 a` (unverified on restricted Binding #4, `B1`) as `"verified on disk"`.
    2. `web-edition.toml` `[companions.homily]` (`6-page PDF`, `3388 rendered words (1604 spoken words)`) exposes the `B3` bloat in `21-homily-note.tex`. After fixing `B1`–`B9` and `I1`–`I9`, all three web editions and PDFs must be regenerated, re-inspected, and updated with fresh Markdown SHA-256 hashes, word counts, and page counts in `web-edition.toml` and `research/production-review.md`.
    3. `research/scope.md:10` notes Lasance 1945 only for the Nativity Preface (`p. 798`); for completeness, clarify that Lasance 1945's tracked OCR (`new-roman-missal-text-80b34759`) does carry the Feast of the Most Holy Name of Jesus on printed pp. 169–173, whereas the source library holds verified passages for the Holy Name Collect/Secret/Postcommunion in Cummiskey 1861 (`[17]`–`[19]`) and for the Nativity Preface in both Cummiskey 1861 (`[20]`) and Lasance 1945 (`[21]`).

---

## Minor / Polish Findings (`M1`–`M7`)

- **M1. Translator-footnote wording in `research/interpretations.md:23`:** Summarizes Bernard's threefold witness (*First Sermon for the Circumcision*, pp. 428–429) as `"conscience, community, and spiritual guidance"`. `"Conscience"` appears in Luddy's translator footnote (`p. 428`), whereas Bernard himself names `"the Angel of the great counsel"` (an `"internal Witness, Who looks rather to the heart than to the face"`), `"the community"`, and `"His minister / superiors"`. (`04-lane` itself did not propagate this slip; tighten `research/interpretations.md:23`.)
- **M2. Aquinas *In Philippenses* Dessain 1857 OCR pagination note (`research/scope.md`):** In `book-ocr-2b7b11dc/source.txt`, printed page `381` (sitting between L40231 `380` and L40448 `382`) is OCR'd as `384` at L40343. The study's printed-page citation `pp. 380–381` is **correct**; adding a one-line note in `research/scope.md` will prevent false alarms in future audits.
- **M3. `02-appointed-text.tex:101` Swete LXX reference precision:** Add dual numbering `Ps. 85 (86):10` and `Swete, Vol. 2, 1896` beside `ho megas` (`"the great"`, our translation) to match `03-detailed-commentary.tex:64`.
- **M4. Repeated full Challoner quotations in `main.tex`:** Luke 2:21 and Phil. 2:10–11 are quoted in full four times across `01`, `02`, `03`, and `04`/`05`, and Ps. 105:47 and Ps. 85:9–10, 12, 5 three to four times each. Following `guidance/editorial.md` (`"Say it once"`), keep the full text in `02-appointed-text.tex` and quote only the exact clauses under analysis in `01`, `03`, and `04`–`07`.
- **M5. Duplicated Nativity Preface / *Communicantes* rubric paragraph (`02-appointed-text.tex:123` vs. `03:60` and `09:10`):** Keep the brief operational cue at `02:123` and avoid re-arguing the full rubric rationale verbatim three times across `main.tex`.
- **M6. Lockstep update of `propers/verified.md` and `research/context.md`:** When repairing `B1` (`RG 119–122` for white vestments) and `B2` (`RG 111 c` p. 615 vs. `RG 17` / `RG 112 b–c`), update `propers/verified.md:11–12` and `research/context.md:8, 20, 24` alongside the `.tex` files so audit records and prose never drift.
- **M7. Inline publisher/translator boilerplate in `sections/14-concise-commentary.tex`:** Lines 11, 19, and 52 repeat full translator/city/year strings (`trans. Ailbe J. Luddy, O.Cist., Dublin, 1921`, `trans. Arthur Levelis-Marke, London, 1927`, `trans. Robert Payne Smith, Oxford, 1859`, `ed. Eugene Grimm, C.SS.R., New York, 1886`) already recorded in `15-concise-apparatus.tex`. Citing author, work, and locus/page cleanly in `14-concise-commentary.tex` will improve cadence and follow `guidance/editorial.md` (`"Cite like a book"`).
