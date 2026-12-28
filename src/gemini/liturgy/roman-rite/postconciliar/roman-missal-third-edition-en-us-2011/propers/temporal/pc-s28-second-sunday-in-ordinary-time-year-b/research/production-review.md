# Production Self-Review — Second Sunday in Ordinary Time (Year B) (`PC-S28-B`)

- **Document:** `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s28-second-sunday-in-ordinary-time-year-b`
- **Provider / Language:** `gemini` / `en-US`
- **Occurrence:** Sunday, 17 January 2027 (Liturgical Year 2026–2027, Sunday Cycle B, Weekday Cycle I, U.S. Lectionary No. 65; omits Obligatory Memorial of St. Anthony, Abbot [17 Jan.] without commemoration)
- **Canonical shared Missal owner:** `../shared/ordinary-time/weeks/02/propers/verified.md` (cited and registered in `research/review-dependencies.toml` and `publication.toml` `evidence_inputs`; all Missal-level collation evidence, edition/artifact locators, and verbatim Latin bodies owned exclusively by `weeks/02`)
- **Review date:** 2026-12-28 (post-cold-review remediation pass; see `research/cold-review.md` for the full blind cold-review audit and resolution of `B1`–`B10` and `A1`–`A6`)

---

## 1. Content, Source, and Rights Verification

1. **Isolation & independence:** Grounded strictly in provider-neutral `src/sources/` and Gemini's own postconciliar records (`weeks/02`, `registry/`, `pc-s10` structural exemplar). Zero reads outside this boundary.
2. **Rights compliance (`appointed_text_completeness = "rights-limited"`):**
   - Zero ICEL 2010/2011 English Missal text and zero NABRE/CCD U.S. Lectionary text reproduced, reconstructed, or closely paraphrased (`restricted-not-reproduced`: 27 restricted bound sources, 0 reproduced).
   - Public-domain Challoner Douay–Rheims study English printed with standing non-proclaimed notices and link to USCCB Daily Readings (`https://bible.usccb.org/bible/readings/011727.cfm`).
   - Collated public-domain Latin witnesses owned by `weeks/02` printed in the study for Entrance Antiphon, Collect, Prayer over Offerings, and Prayer after Communion, explained plainly in original prose; unverified 2008 reprint correspondence, uncollated Communion Antiphon wordings beyond incipits, withheld Ordinary Time Prefaces I–VIII, and unconsulted GIRM 346 disclosed honestly.
3. **Ordinary Time dual-track discipline:** `1 Sam 3:3b–10, 19` + `Jn 1:35–42` classified as officially correlated; `Ps 40 (39)` responsorial; `Jn 1:41, 17b` acclamatory; `1 Cor 6:13c–15a, 17–20` explicitly classified as semi-continuous; shared Missal prayers (`weeks/02`) explicitly classified as an independent annual course; no unsupported compiler-intent claims or compliance self-narration.
4. **Primary-source fidelity & author standing:** Every patristic and doctoral citation was re-verified directly against `src/sources/` during cold-review remediation (`B2`–`B7`, `A5`), removing Clement of Alexandria (*Adumbrationes* on `1 John 4:18`), St. Augustine *De Consensu Evangelistarum* `4.11–12`, and Bl. Schuster Vol. 1 p. 410, binding Augustine *Enarr. Ps. 65* `§§2–3, 8` (and PL 36 `§§9–10`), correcting Augustine *Homily 9 on 1 John* (`dwell` / `Sit tibi domus Deus...`), St. Bede's `qui continet et qui continetur` (`PL 93 col. 110D`), Bede's Christological allegories on `1 Sam 3` (`PL 91`), Rabanus's literal `v. 7` (`PL 109`), Theodoret `1.8–9` (`PG 80`), Augustine *Enarr. Ps. 39 §14* (`Ps. 1:2`), Ambrose (`De Abraham 1.25`, `De Cain 1.20`, `Expl. Ps. 39.10–11` citing `v. 15`), and Bellarmine (`Ps. 22 Expl. 5`, `Ps. 39 Expl. 6`, `Ps. 65 Expl. 4–5`). Each lane is carried by 6 eligible canonized Fathers, Doctors, and Saints (`author-standing-v1.toml`); Theodoret, Ambrosiaster, and Bl. Schuster (Vol. 3, p. 120 on *Concede nobis*) serve in support only; PG 27 Athanasian *Expositiones* is qualified as a catena; zero AI translations admitted.
5. **Source bindings & dispositions:** **124 bindings** validated by `tools/source-library validate --bindings` (exit 0: 77 `direct-witness`, 23 `official-control`, 14 `textual-control`, 5 `translation-control`, 5 `lead`) and **124 dispositions** validated by `scripts/_proper_study.py source-dispositions --mode source` (exit 0): 62 `admitted`, 46 `not-commentary`, 11 `deferred`, 5 `lead`.

---

## 2. Three-Document Quality, Pagination, and Word-Count Audit

- **Expansive Study (`main.tex`):**
  - **33 physical pages**, **0 undefined references**, **0 overfull hboxes (max 0.00pt)**.
  - **13,422 plain body prose words** (`pandoc -f latex -t plain`; 14,540 incl. references; 18,394 `pdftotext` total words including generated chronology appendix).
  - Canonical `tools/web-edition` Markdown (`Markdown==3.11.4`): **18,228 rendered words**, SHA-256 `c5bd14918c54d724c0f723ef86be2f8e6db1e61158dc6ab7ed8ce38bb49151a0` (`0` raw markers, `0` raw TeX macros, `0` empty `<th>`, `59/59` fragment links resolved).
- **Concise Comparative Study (`synthesis.tex`):**
  - **10 physical pages** (within 10–12 pp.), **0 undefined references**, **0 overfull hboxes (max 0.00pt)**.
  - **3,804 plain body prose words** (`pandoc -f latex -t plain`; 4,761 incl. apparatus/refs; 5,621 `pdftotext` total words).
  - **Exact `interpretive-pagination-v1` page placement verified via `synthesis.aux` and full visual inspection of ALL 10 rendered PNG pages (`syn-01.png`–`syn-10.png`):**
    - Page 1: `inventory:start..end` + `overview:start..end` (all 4 senses strictly on p. 1)
    - Page 2: `chronology:start..end` (strictly p. 2 alone)
    - Pages 3–4: `themes:start` on p. 3, `themes:end` on p. 4
    - Pages 5–8: `commentary:start` on p. 5 (unbulleted interleaved comparative prose; Comparative Summary heading and table united cleanly at top of p. 8)
    - Pages 9–10: Apparatus + References with 7 full reference entries filling the top half of p. 10 and the `Reuse and rights` colophon seated cleanly on physical page 10 (**zero rights-only spill page**).
  - Canonical `tools/web-edition` Markdown (`Markdown==3.11.4`): **5,794 rendered words**, SHA-256 `80842a9209a22dd3d03ab4271b9b6bcc32043a2441fdf3d5a94335c1b668bf34` (`0` raw markers, `0` raw TeX macros, `0` empty `<th>`, `2/2` footnote fragment links resolved).
- **Spoken Homily (`homily.tex`):**
  - **4 physical pages**, **0 undefined references**, **0 overfull hboxes (max 0.00pt)**.
  - **1,442 spoken words** (`pandoc -f latex -t plain`) across 14 paragraphs (~10.7–11.5 min at 125–135 wpm), **2,329 plain words** incl. terminal note & references, **2,591 `pdftotext` total words**.
  - **Full visual inspection of ALL 4 rendered PNG pages (`hom-1.png`–`hom-4.png`):** spoken homily fills pp. 1–2 cleanly in two balanced columns (**zero page-3 orphan spill**); Note on Sources and Delivery + References + `Reuse and rights` colophon fill pp. 3–4 cleanly.
  - Canonical `tools/web-edition` Markdown (`Markdown==3.11.4`): **2,587 rendered words**, SHA-256 `b85540db5f126983aaaeb2490a8a497ae8d1184d0fd065be5d3b2f841a7164a7` (`0` raw markers, `0` raw TeX macros, `0` empty `<th>`, `0` unresolved links).

---

## 3. Environment & Verification Notes

- `pdflatex` print builds inside the standard sandbox used a writable `TEXMFVAR`/`TEXMFCONFIG` in `/tmp/triptych-texmf-var` (outside the repo so `Makefile` undeclared-input checks pass); all three PDFs built via `tools/print-document build` with exit code 0 and passed `check-proper-components --aux`.
- Canonical `tools/web-edition` conversion and site-rendered anchor audits executed cleanly with exit code 0 using the pinned workspace venv (`/home/ksh/git/worktrees/gemini/triptych/propers/.scratch/venv/bin`, `Markdown==3.11.4`, `deflate==0.9.0`).
