# Cold Review and Remediation Record — The Dwelling of the Living God

- **Publication leaf:** `src/gemini/theology/mariology/ark-of-the-covenant/`
- **Review date:** 2026-11-28
- **Standards applied:** `guidance/editorial.md`, `guidance/theology/mariology.md`, `research/scope.md`, `research/source-audit.md`, `research/artwork-audit.md`

## Independent Cold Review Findings (2026-11-28)

An independent cold review evaluated all thirteen section files (`01`–`11`, `90`, `99`), `publication.toml`, `format.tex`, `web-edition.toml`, and the supporting research records across four editorial axes plus technical fidelity, issuing an initial **FAIL** verdict with 138 catalogued findings across five clusters:

1. **Production-audit leakage, apparatus clutter, and plate liability disclaimers:** Inline translation-control naming (`Brenton` 28 times in body prose, `Swete`, `World English Bible`, `Revised Version`, `King James Version`, `Alexandrian`/`Byzantine` micro-variants), a leaked MorphGNT corpus token count (`137,554 words`) inside the Visitation (`06`), repeated drafting/archaeological disclaimers beneath all six graphite plates, and machine-register idioms (`ordered subordination`, `ordered without remainder`, `versional split`, `manuscript crux`, `conceptual key`, `unifying dramatic hinge`, `horizon`, `register`).
2. **Defensive compliance recitation and apologetic anxiety:** Verbatim profile-rule caveats pasted into body prose (`08` on Aquinas's principles not proving 1950 and on Mary never being an independent fountain/rival advocate/shield; `09` on Joseph not being a second Uzzah; `10` calling the Rosary a contemplative pious exercise distinct from the sacred liturgy), spurious-text debunking (`07`, pseudo-Athanasius / pseudo-Gregory Thaumaturgus), negative-search narration (`07`, Ambrose and Lapide on Luke 1:56), fourfold repetition of St.~Ambrose *De Spiritu Sancto* III.11.80, and scolding lexical disclaimers around Luke 1 and 2 Samuel 6.
3. **Macro-structural misordering and cross-chapter duplication:** Revelation 11:19–12:6 placed at the end of Section 04 before the Annunciation; heavy overlap between Section 07 (Patristic/Liturgical) and Section 08 (Four Marian Dogmas); three redundant layers of chronological station tables (`02`–`04`, `05`, `11`); and 16 motifs/authorities re-explained across 2 to 5 chapters.
4. **Read-aloud prose bloat and whole-volume styling drift:** 107 prose sentences of 55+ words (reaching 120–155 words in `06` and `07`), 152 em-dashes, duplicate Latin/English blocks, mixed `St.\ ` / `St. ` spacing, and mixed Roman/Arabic patristic locus numbering.
5. **Technical preflight bugs:** All 38 `\item` lines in `99-references.tex` indented by two spaces instead of starting at column 0 (preventing `references-used` from parsing any entry), missing `\textnormal{...}` around `(Matt 1:18--25)` in `09`, missing `\Needspace`/`\nopagebreak[4]` around Plate IV in `04`, and unused `\usetikzlibrary{decorations.pathmorphing}` in `format.tex`.

## Remediation Dispositions (2026-11-28)

Every finding from the 2026-11-28 cold review was remediated while preserving all verified Douay–Rheims Scripture quotations, tracked primary patristic/conciliar/papal quotations, received *Raccolta* prayers (No. 75 and No. 189), literal `\includegraphics` plate paths, TikZ overlays, web-edition `studybox` equivalents, and doctrinal boundaries:

1. **Macro-order restored:**
   - Moved **The Heavenly Temple Opened (Revelation 11:19–12:6)** out of Section 04 into the scriptural climax at the end of Section 06 (after the Annunciation, Visitation, and *Magnificat*).
   - Closed Section 04 cleanly on the five silent centuries of the empty Second Temple (`2 Macc 2:7–8`), followed directly by the Cartographic Study (Section 05) as the geographic bridge from Sinai and Judah into Nazareth (Section 06).
   - Retitled Section 04 (*The House of Cedar and the Hidden Promise*), Section 06 (*The Overshadowed Virgin, the Hill Country, and the Open Temple*), and Section 07 (*The Fathers, the Doctors, and the Liturgy*).
2. **Whole-volume harmonization and deduplication:**
   - Removed the redundant end-of-chapter recap tables in Sections `02`, `03`, and `04` and the redundant chronological Table 11.3 in Section `11`, retaining Section `05`'s 16-station itinerary as the single master geographic/historical spine.
   - Separated ownership cleanly between Section `07` (living-Ark patristic, monastic, and liturgical tradition) and Section `08` (conciliar definitions, Jerome vs. Helvidius, Aquinas's four-dogma arguments and hesitation, Bl.~John Duns Scotus, Trent, *Ineffabilis Deus*, and *Munificentissimus Deus*), cutting all self-narration section pointers (`As documented in Section...`).
   - Assigned every repeated motif and Father one canonical home (`episkiazo` and `Mansit ... tribus mensibus` in `06`; Ambrose III.11.80 in `07` and III.11.79 in `10`; Gregory of Nyssa in `01`; Bellarmine on Ps 131 in `04`; Bede on Rev 11:19 in `06`; Augustine on Ps 131:8 in `07` and *On Nature and Grace* in `08`; Ambrose *In Lucam* II.6 in `09` and II.26 in `10`; Aquinas *ST* III, q. 28, a. 3 and q. 27, a. 2 + Scotus in `08`).
   - Removed the uncertain `non occ.` *In Diem Natalem* shadow extract from Section `06` and synchronized `99-references.tex` accordingly.
3. **Apparatus cleanup, Catholic voice, and read-aloud cadence:**
   - Purged `137,554`, `Brenton`, `Swete`, `World English Bible`, `Revised Version`, `King James Version`, and `Alexandrian`/`Byzantine` manuscript-variant clutter from body prose (`01`–`11`), keeping complete translation and textual controls cleanly in `90-scope-and-qualifications.tex` and `99-references.tex`.
   - Removed boilerplate artwork/map liability disclaimers from all six plate captions (`01`–`06`), consolidating illustration and cartographic conventions once in `90-scope-and-qualifications.tex`.
   - Rewrote defensive profile-rule recitations (`08`, `09`, `10`, `90`), removed spurious-text debunking (`07`) and negative-search narration (`07`) from body prose while retaining those factual boundaries in `90-scope-and-qualifications.tex`, and cut duplicate inline Latin blocks in `06`, `09`, and `10`.
   - Broke long run-on prose sentences, reduced em-dashes substantially, and standardized `St.~` spacing, Roman patristic locus notation, and capitalized divine pronouns uniformly across all sections.
4. **Technical fixes verified:**
   - Unindented all 38 `\item` entries in `99-references.tex` to column 0 (verified `references-used: 38 entries, every one used in the body`).
   - Wrapped `(Matt 1:18--25)` in `\textnormal{...}` in `09-joseph-and-virginal-marriage.tex`.
   - Added `\Needspace{28\baselineskip}` and `\nopagebreak[4]` to Plate IV in `04-house-of-cedar-and-hidden-promise.tex`.
   - Removed unused `\usetikzlibrary{decorations.pathmorphing}` from `format.tex`.
   - Verified `tpt document-types refresh`, `document-schema check --phase content`, `check-web-edition`, `check-content-preflight`, and `print-document build` with zero fatal errors and zero undefined references.
