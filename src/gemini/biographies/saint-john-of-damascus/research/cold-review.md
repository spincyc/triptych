# Saint John of Damascus — Blind-Reader Cold Review and Remediation Record

Date: 2026-12-03. Subject leaf: `biographies/saint-john-of-damascus` (Gemini
edition). An independent blind-reader cold review evaluated the initial complete
draft across source verification, verbatim quotation accuracy, theological
fidelity, historical precision, editorial voice, appendix presentation, and
audit synchronization, returning **REVISE (BLOCKING FINDINGS)** with **8
blocking findings (`BLK-001`–`BLK-008`)** and **10 advisories
(`ADV-001`–`ADV-010`)**. Every blocking finding and every advisory was
remediated in full and re-verified against primary sources on disk and across
all publication gates.

## Blocking Findings and Remediations

- **`BLK-001` — Altered/distorted blockquote from *De Fide Orthodoxa* III.19 (`sections/60-christ-mary-sacraments.tex`):**
  - *Finding:* The flaming-sword quotation silently dropped Salmond's crucial
    anti-Monoenergist clause (*"but still hold that the cut and the burn have
    different energies and different natures"*) and substituted a closing
    clause reversing Damascene's distinction of two natural energies.
  - *Remediation:* Inspected `NPNF2-09` lines 35163–35170 directly and restored
    Salmond's exact verbatim text retaining the concluding confession of *"two
    distinct energies of His two natures, a divine energy belonging to His
    divinity, and a human energy belonging to His humanity."*

- **`BLK-002` — Inverted reading of Saint Thomas Aquinas, *Summa Theologiae* I, q. 36, a. 2, ad 3 (`sections/50-trinity-creation-man.tex`, `sections/90-scholastic-and-ecclesial-reception.tex`):**
  - *Finding:* The draft claimed Aquinas "refused to dismiss" Damascene's *"not
    from the Son"* and offered a false harmonization, whereas Aquinas actually
    wrote *"Hence, in that point his opinion is not to be held,"* adding only a
    secondary remark that some assert Damascene did not confess rather than
    explicitly denied the *Filioque*.
  - *Remediation:* Re-verified English Dominican *Summa Theologiae* Part I lines
    17385–17392 verbatim and rewrote both sections to report Aquinas's plain
    judgment (*"Hence, in that point his opinion is not to be held"*) alongside
    his brief secondary notice accurately.

- **`BLK-003` — Composite verbatim quote from *Catechism of the Council of Trent* (`sections/90-scholastic-and-ecclesial-reception.tex`):**
  - *Finding:* A single quoted string spliced two separate passages ~240 lines
    apart in Jeremiah Donovan's 1829 translation (Part III, Ch. 2 on saints and
    `IV.16` at lines 15707–15709, and on sacred images and Nicaea II at lines
    15950–15952).
  - *Remediation:* Re-verified both Donovan passages verbatim and separated them
    into two accurate, distinct inline quotations (*"the fourth book, sixteenth
    chapter of Damascene on the orthodox faith"* for honoring and invoking the
    saints, and *"the work of Damascene, on images, and in the seventh General
    Council, which is the second of Nice"* for sacred images).

- **`BLK-004` — Reversed-order splice in *De Fide Orthodoxa* IV.13 (`sections/60`) and silent alterations in I.3 (`sections/20`) and I.14/I.8 (`sections/50`):**
  - *Finding:* `IV.13` spliced two sentences in reverse textual order; `I.3`
    omitted *"on this subject"* and *"calling on the Father, the Son, and the
    Holy Spirit"* and changed *"expounders"* to *"expositors"*; `I.14` (cited as
    `I.8`) inserted an initial *"For"*.
  - *Remediation:* Verified all three passages against `NPNF2-09` verbatim:
    restored true textual order in `IV.13` (lines 36643–36644 before lines
    36684–36687); restored exact Salmond wording in `I.3` (lines 28244–28249);
    removed the inserted *"For"* and corrected the chapter citation to `I.14`
    (lines 29921–29924), keeping the *"three suns"* simile cited at `I.8`.

- **`BLK-005` — Misreading of `cujus jussu` in 1902 *Roman Martyrology* for 6 May (`sections/100-tradition-audit.tex`, `research/tradition-audit.md`):**
  - *Finding:* The draft read `cujus jussu` as referring to the caliph, whereas
    the 1902 *Roman Martyrology* (lines 11559–11563) never mentions the caliph
    and attributes the amputation directly to Emperor Leo the Isaurian
    (*`Leonem Isauricum ... cujus jussu`*).
  - *Remediation:* Corrected `sections/100-tradition-audit.tex`,
    `sections/120-scope-chronology-evidence.tex`, `sections/130-references.tex`,
    `research/tradition-audit.md`, `research/source-audit.md`, and
    `research/source-bindings.toml` to state accurately that the 1902 Western
    entry condenses the tale onto Emperor Leo the Isaurian, quoting the complete
    grammatical Latin clause with inline English translation.

- **`BLK-006` — Misquotation of *ST* II-II q. 83 a. 1, false "twelve words" count, and imprecise Aquinas loci (`sections/50`, `sections/60`, `sections/90`):**
  - *Finding:* Quoted *"ascent of the intellect to God"* instead of the English
    Dominican text, miscounted an 18-word sentence as *"twelve words,"* misread
    `ST` I q. 2 a. 2 (which cites `I.4` on unknowability of essence rather than
    `I.3` on mutability), conflated `ST` III q. 18 a. 1 (two wills, `III.14`)
    with `a. 3` (*thelesis*/*boulesis*, `II.22`), and oversimplified `ST` III
    q. 75 a. 2.
  - *Remediation:* Re-verified every cited Aquinas article verbatim on disk:
    removed *"twelve words"* / *"twelve-word formula"*; quoted exact English
    Dominican phrasing at `II-II q. 83 a. 1` (*"to pray is to ask becoming
    things of God"* [corpus] and *"prayer is the raising up of the mind to God"*
    [reply 2]); distinguished `I q. 2 a. 1` (`I.1, 3` innate knowledge) from
    `a. 2` (`I.4` unknowability of essence); distinguished `III q. 18 a. 1`
    (`III.14`) from `a. 3` (`II.22`); and described `III q. 75 a. 2` (`Obj. 1`
    and `ad 1`) accurately.

- **`BLK-007` — False sanctification *"Saint Leontius of Byzantium"* (`sections/20`) and inconsistent *De Haeresibus* chapter account (`sections/40`, `sections/120`, `research/scope.md`, `research/chronology.md`):**
  - *Finding:* Prefixed `Saint` to Leontius of Byzantium; described ch. 101 as
    the "closing chapter" in earlier printings even though Le Quien/PG 94 prints
    Iconoclasts (ch. 102) and Aposchists (ch. 103) after ch. 101.
  - *Remediation:* Removed `Saint` before `Leontius of Byzantium` in
    `sections/20-palestine-and-monasticism.tex`, and reconciled *De Haeresibus*
    uniformly across body, appendix, references, and research files (80
    Epiphanian chapters + 20 authentic additions culminating in ch. 100 on Islam
    in Kotter's critical edition; ch. 101 in Le Quien/PG 94 followed by two
    shorter later notices, ch. 102 and ch. 103).

- **`BLK-008` — Internal verification and repository chatter in Appendix A (`sections/120`) and References (`sections/130`):**
  - *Finding:* Phrases such as *"verified at 332 citations,"* *"structural
    index,"* *"not available in standalone full editions ... without printing
    unverified verbatim quotations,"* *"inspected directly,"* *"verified in
    Roman calendar propers,"* and *"unrevised printing"* leaked internal
    verification mechanics into reader-facing pages.
  - *Remediation:* Rewrote Appendix A (`sections/120`) and References
    (`sections/130`) in calm, ordinary scholarly book prose, eliminating every
    instance of internal verification chatter.

## Advisories and Remediations

- **`ADV-001` (`DFO` II.30 physician analogy):** Removed the unattested
  physician/relapse comparison from `sections/50-trinity-creation-man.tex` and
  quoted Damascene's actual `II.30` argument (*"For it is not His will that
  there should be wickedness nor does He choose to compel virtue"*).
- **`ADV-002` (`sections/30` post-quote maxim):** Moved *"Apostles, pastors, and
  teachers govern the Church's faith, not emperors"* cleanly before the Pius IX
  blockquote so `\end{quote}` closes the paragraph cleanly without trailing
  restatement.
- **`ADV-003` (`sections/50` EOL em-dash):** Joined `creation---yet` without a
  line break after the em-dash so Pandoc emits clean `creation—yet`.
- **`ADV-004` (Cross-section deduplication):** Assigned one canonical home to
  each major scene or debate—Hiereia's verbatim curse in Section 1, the
  Iconoclast Christological dilemma in Section 4, Burgundio/Lombard in Section
  10, and full audits of Cosmas, Mar Saba, the *Oktoechos*, and *Barlaam and
  Joasaph* in Section 11—replacing duplicated narrative paragraphs with brief
  cross-references.
- **`ADV-005` (Editorial voice polish):** Removed residual essayistic or modern
  phrases (*"bloodstream,"* *"extraordinary arc lies a stark historical
  paradox,"* *"academic freelancer,"* *"pulsing center,"* *"golden crest,"*
  *"pure lyric fire,"* *"supposedly,"* *"gripping,"* and preachy framing in
  Section 11).
- **`ADV-006` (Historical nuances):** Corrected Hiereia's exact chronology
  (10 Feb–8 Aug at Hiereia, 8 Aug assembly at Blachernae, 27 Aug decree
  promulgation) per Hefele/Theophanes (`NPNF2-14` L41034–41039); qualified Greek
  manuscript unity of *De Fide Orthodoxa* (`"nearly every"`, noting Codex Regius
  3445); framed `IV.13` accurately as predating Hiereia 754; reported *Catholic
  Encyclopedia* vol. 7's exact note that the fifth-century Mar Saba *Typicon*
  was interpolated by the Damascene himself, Sophronius, and 9th–12th c. monks;
  and reconciled *"six centuries of Greek Fathers"* uniformly across Sections 1,
  5, 12, and `research/scope.md`.
- **`ADV-007` (Term & abbreviation expansions):** Explained *apophatic* inline
  (`sections/50`), explained *terminus ante quem* (`sections/120`), spelled out
  *Creative Commons Attribution 4.0 (CC BY 4.0)* (`sections/120`), and expanded
  `NPNF2` on first use inside `sections/130-references.tex`.
- **`ADV-008` (Luminous primary lines):** Integrated directly verified lines
  from `De Fide Orthodoxa` IV.12 (Christ facing West on the Cross, *"so we
  worship, striving after Him"*), IV.14 (*"the joy of the resurrection
  transforms the pain, proclaiming Him, Who died in the flesh, to be God"*), and
  IV.17 (*"that very fair garden of the Scriptures, so fragrant and sweet and
  blooming"*) into `sections/60-christ-mary-sacraments.tex`.
- **`ADV-009` (Audit synchronization):** Corrected `ASS 23` (`lines
  10221-10284`) and `ASS 24` (`lines 5049-5067`, `29658-29692`) line ranges in
  `research/source-bindings.toml` and `research/source-audit.md`; removed unused
  `I.2` and `II-II.4.1.corpus` loci; added `I.14`, `II.22`, `II.26`, `II.28`,
  `I.2.1.objection-1`, `III.18.1.objection-4`, and Clementine Vulgate +
  Douay-Rheims `Psalm 72:24` bindings (31 total bindings); aligned `scope.md`
  and `source-audit.md` on 1922 public-domain antecedent vs. 1962 Vatican
  collation rights; and updated the `scope.md` cold-review note.
- **`ADV-010` (Table A.5 page break):** Tightened Appendix A prose and verified
  visually via rendered PNG inspection after rebuilding the print PDF.

## Post-Remediation Verification Summary

All gates re-run cleanly after remediation:
- `tools/tpt document-types refresh --leaf gemini/biographies/saint-john-of-damascus`
- `tools/document-schema check --phase content --leaf gemini/biographies/saint-john-of-damascus`
- `tools/check-content-preflight --provider gemini --document biographies/saint-john-of-damascus`
- `tools/tpt check-web-edition` and pinned-venv `tools/web-edition` conversion
- `tools/print-document build`, 3-pass `pdflatex` 0-overfull check, and 150 DPI
  PNG visual inspection of updated pages.
