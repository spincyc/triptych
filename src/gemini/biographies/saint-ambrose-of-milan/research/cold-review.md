# Cold Review and Remediation Record — Saint Ambrose of Milan

## 2026-11-28 Cold Review and Full Remediation

An independent cold review evaluated all thirteen `.tex` sections, shared biography macros, manifests, and research records against `guidance/editorial.md` and `guidance/biographies.md`.

### Findings addressed

1. **Authentic Catholic voice and historical candor:**
   - Rewrote the Callinicum treatment (`sections/70-theodosius-callinicum-thessalonica.tex`) to report Ambrose's demands, his fears of eastern reprisals, Theodosius's concession, and the real moral tension of his polemic and interference with public order with candid Catholic gravity, removing modern-podium scolding (`"to modern Christian conscience, most deeply troubling"`, `"supersessionist contrast"`, `"religious triumphalism"`, `"Eucharistic leverage to shield arsonists"`).
   - Removed arm's-length and debunking labels toward hagiography and Catholic devotion (`"dramatic embroideries"`, `"credited by later devotion"`, `"theatrical disqualifications"`, `"that Catholic theology had recognized"`).
   - Removed verbatim guidance leakage (`"Viewed from Ambrose's evidentiary horizon"` in `sections/60-ambrose-and-augustine.tex`) and repository-internal plumbing (`"tracked"`, `"bound through its constituent segment"`, `"local archive"`, `"artifacts in the source library"`) from `sections/110-scope-chronology-evidence.tex` and `sections/120-references.tex`.

2. **Book-style citation and removal of inline apparatus clutter:**
   - Removed all inline translator/editor/edition apparatus strings (`de Romestin`, `Prolegomena`, `NPNF`, `CSEL 32/4`, `Migne PL`, `n. 3618`, `Swete`/`Jackson`, `Pilkington`, `Magistretti`, raw page/item numbers) from running narrative prose (`sections/00`–`100`), consolidating edition, translation, and reporting-ceiling controls cleanly in `sections/110-scope-chronology-evidence.tex` and `sections/120-references.tex`.
   - Moved H. de Romestin's 1896 Cosmas-and-Damian editorial slip out of body narrative (`sections/90-tradition-audit.tex`) into the terminal appendix, `References`, and `research/source-audit.md`.

3. **Pedagogy, pacing, read-aloud rhythm, and structural consolidation:**
   - Replaced the four-question syllabus in `sections/00-question.tex` with a concise governing question emerging directly from the 374 election scene, and eliminated the duplicate *De Officiis* I.1.4 quotation (retaining its canonical home in `sections/20-election-and-formation.tex`).
   - Retired all three body `\witnesslimit{...}` callout boxes (`sections/10`, `50`, `70`), folding claim-local limits into natural prose and removing the web-edition visual collision with primary block quotations.
   - Broke long, em-dash-heavy catalog sentences (including Easter mystagogy in `sections/40`, the healing of Severus in `sections/50`, Ambrose's deathbed in `sections/80`, and liturgical reception in `sections/80`) into clear read-aloud prose, and eliminated verbatim repetition across Sections 4, 7, 8, 9, and 10 (each major tradition and Monti's 1640 preface / the four authenticated hymns now has one canonical home).
   - Switched the terminal received-tradition table in `sections/110-scope-chronology-evidence.tex` to `fourstable` with aligned print/web column headers (`Tradition`, `Earliest witness`, `Historical limit`, `Historical status`).

4. **Fidelity and markup corrections:**
   - Removed the unverified `28 April` Roman Martyrology citation in `sections/50-victory-and-basilicas.tex` (retaining only the verified `19 June` entry).
   - Replaced `\latin{...}` on non-Latin words (`Epphatha`, `katharoi`, `topos`) with `\emph{...}` or plain English, and translated all retained Latin phrases smoothly in the sentence.
   - Preserved all verified primary quotations and received liturgical prayers verbatim (including the 7 December Roman Collect Latin and 1945 English), Class A/N vs. E/L distinctions, open chronological ranges, and four-record concordance across `scope.md`, `chronology.md`, `tradition-audit.md`, and `source-audit.md`.
