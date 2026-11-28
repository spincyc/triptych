# Cold Review and Remediation Record — Pope Saint Gregory the Great

## 2026-11-28 Cold Review and Full Remediation

An independent cold review evaluated all fourteen `.tex` sections, shared biography macros, manifests, and research records against `guidance/editorial.md` and `guidance/biographies.md`.

### Findings addressed

1. **Authentic Catholic voice and removal of secular-apologetic framing:**
   - Removed `"a vast curtain of memory"` / `"crowd out"` and the three-question syllabus from `sections/00-question.tex`, replacing them with a warm transition and a single concise governing question.
   - Retitled `sections/50-shepherd-and-statesman.tex` subsection 3 from `"Jews, schismatics, and the limits of sixth-century tolerance"` to `"Jews, Schismatics, and Imperial Law"`, removing the meta-balance opening sentence and presenting Gregory's defense of Petrine primacy and brotherly episcopal dignity affirmatively.
   - Corrected `sections/110-conclusion.tex` so Gregory's vigilant expectation of Christ's return is no longer grouped among his `"genuine limits"` alongside irritability or Phocas, showing instead how his Gospel watchfulness drove his urgency for souls and care for the poor.
   - Removed arm's-length and debunking phrasing (`"embroidered"`, `"stripped of later legend"`, `"Modern historians have stripped away the legendary varnish"`, `"terrifying prodigies"`, `"refutes any early attestation"`, `"Read in its proper register"`, `"the Catholic devotional custom"`).

2. **Book-style citation and removal of inline apparatus leaks:**
   - Removed all 94 inline apparatus strings (`Barmby`, `Prolegomena`, `Fortescue 1922`, `Wilson 1915`, `Migne PL 76/77/78`, `NPNF2-12`, raw page/column numbers, and the body footnote in `sections/50`) from running narrative prose (`sections/00`–`110`), keeping edition, translation, numbering, and reporting-ceiling controls cleanly in `sections/120-scope-chronology-evidence.tex` and `sections/130-references.tex`.
   - Fixed the `house-voice` preflight defect in `sections/120-scope-chronology-evidence.tex` (`"not held in full among the editions consulted for this study"`) and stripped repository-internal plumbing (`"tracked"`, `"retained in the source library"`).

3. **Pedagogy, pacing, narrative craft, and structural consolidation:**
   - Retired the body `\witnesslimit{...}` box in `sections/10-rome-and-family.tex` (folding the *gens Anicia* note cleanly into prose), eliminating the web-edition collision with primary block quotations.
   - Replaced bureaucratic bullet and numbered checklists in `sections/50` (Sicilian agrarian justice, *Ep.* I.44) and `sections/80` (Gregory's liturgical reforms, centering on the *Hanc igitur* peace petition added amid Lombard armies) with clear, speakable narrative prose.
   - Broke long, em-dash-heavy sentences across all chapters into read-aloud rhythm, cut redundant restatements after block quotations (`sections/20`), and eliminated Section 10.6 (which duplicated Section 8 on the Sacramentary and chant) along with the duplicate *Ep.* I.43 treatment in `sections/60`.
   - Switched the terminal received-tradition table in `sections/120-scope-chronology-evidence.tex` to `fourstable` with aligned print/web column headers (`Tradition`, `Earliest witness`, `Historical limit`, `Historical status`).

4. **Fidelity and markup corrections:**
   - Removed the unbound ninth-century Gregory IV translation and unverified current Clementine Chapel relic claim from `sections/90-death-and-reception.tex`, keeping strictly to the verified burial in Old Saint Peter's portico (`guidance/biographies.md`).
   - Removed unbound claims and detours absent from `research/source-bindings.toml` and `References`: Francis Clark's 1987 *Dialogi* forgery thesis (`sections/70`, giving Saint Benedict of Nursia fuller breathing room), post-1915 attribution of the *Hadrianum* Supplement to Saint Benedict of Aniane (`sections/80`), and specific unbound Aquinas (*Sentences*, *De veritate*) and Dante (*Purgatorio* X, *Paradiso* XX) citations (`sections/100`).
   - Replaced `\latin{...}` on Greek words (`Oikoumenikos`, `Dialogos`, `Kyrie eleison`, `Christe eleison`) with `\emph{...}`, and translated all retained Latin phrases smoothly in the sentence (`trabea`, `ad clivum Scauri`, `compater`, full Marian title of St. Mary Major, `modius`, `sextarii`, `burdatio`, `solidus`, `ex authentico libro bibliothecae cubiculi`, `Gregorius praesul`, `dies natalis`, `brandea`).
   - Preserved all verified primary quotations and the verified *Hadrianum* Latin *Hanc igitur* clause verbatim, Class A/N vs. E/L distinctions, open chronological ranges, and four-record concordance across `scope.md`, `chronology.md`, `tradition-audit.md`, and `source-audit.md`.
