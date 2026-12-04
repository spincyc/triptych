# Cold Review & Remediation Record — 1962 Roman Sanctuary Pictorial Dictionary (Gemini)

- **Review date:** 2026-12-03
- **Scope:** Full blind cold review of the canonical owner (`src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/`) and all 6 derived PDF editions (`comprehensive`, `altar-server`, `sacristan`, `mc-trainer`, `general-reader`, `pontifical-ceremonies`).
- **Initial disposition:** REVISE (6 blocking findings, 4 advisories)
- **Remediation disposition:** ALL 6 blocking findings (`BLK-001`–`BLK-006`) and ALL 4 advisories (`ADV-001`–`ADV-004`) remediated and re-verified across all automated gates and direct visual inspection of regenerated plates and rendered PDF pages.

---

## Blocking Findings & Remediations

### BLK-001 — Discarded `liturgical-use` and `chronology` claims in TeX renderer
- **Finding:** `shared/generated-record-renderer.tex` stored both `liturgical-use` and `ceremonial-presence` in `\RSDUseText`, and `\RSDDisplayCaption` overwrote `\RSDUseText` with `ceremonial-presence`, silently dropping all 64 `liturgical-use` claims and all 4 historical `chronology` claims from every PDF.
- **Remediation:** Refactored `\RSDClaim`, `\RSDDisplayCaption`, `\RSDEndObjectRecord`, and `\RSDTypesetEntry` in `shared/generated-record-renderer.tex` to store `identity`, `liturgical-use`, `ceremonial-presence`, `chronology`, and `symbolism` in distinct macros and typeset `identity`, `liturgical-use`, `ceremonial-presence`, and labeled `History.` (`chronology`) claims cleanly on every entry.
- **Verification:** Confirmed visually on rendered pages of `comprehensive`, `altar-server`, `sacristan`, `general-reader`, and `pontifical-ceremonies` (including all 4 historical entries printing their `History.` blocks).

### BLK-002 — Seven 1962 rubrical and bibliographic errors in canonical TOML records
- **Finding:** Seven factual/rubrical misstatements were identified across canonical object records:
  1. `ciborium-and-pyx.toml`: `"consecrated ciborium or pyx"` (blessed, not consecrated) and `"1962 Rituale Romanum"` (typical edition is 1952; also in `aspersorium-aspergillum.toml`).
  2. `biretta-and-zucchetto.toml`: `"solely"` on bishop's zucchetto removal (omitted solemn Exposition/Benediction, Good Friday Adoration of the Cross, and presence of the Pope).
  3. `maniple.toml` (`pontifical` note): stated the bishop vests `"in the sacristy"` at Solemn Pontifical Mass rather than at the throne or faldstool.
  4. `cope.toml`: garbled parenthetical `"(except in purple/black exceptions as provided)"` on Sunday *Asperges*.
  5. `chalice-veil.toml` (`mc-trainer` note): attributed removal of the chalice veil at Solemn Mass to the subdeacon at the credence rather than to the deacon at the altar.
  6. `triple-reed.toml`: stated the deacon lit each branch rather than an acolyte bearing a taper kindled from the new fire lighting each branch of the deacon's triple reed.
  7. `altar-cards.toml` (`appearance`): listed `"Communion prayers"` on the central altar card rather than `"the closing Placeat tibi prayer"`; `acolyte-candlesticks-and-torch.toml` conflated ordinary Solemn Mass torch retirement (after the Elevation when Communion is not distributed to the faithful) with Communion/Requiem/fast-day ferial practice.
- **Remediation:** Corrected every item in the respective canonical TOML files under `shared/objects/` and re-validated all 64 records via `shared/schema/validate_inventory.py`.
- **Verification:** Re-rendered all 6 editions and confirmed corrected wording visually in the compiled PDFs.

### BLK-003 — Four liturgical-morphology errors in monochrome graphite plates
- **Finding:** Direct visual inspection of the plates caught four morphological defects:
  1. `rsd-art-04-altar-appointments.png`: altar cards drawn hinged together as a folding triptych instead of three separate standalone cards.
  2. `rsd-art-05-sacred-vessels.png`: sunburst monstrance missing the small Latin cross at its summit.
  3. `rsd-art-10-outer-vestments.png`: clerical biretta drawn with four peaks (doctoral) rather than three peaks (Roman liturgical).
  4. `rsd-art-14-servers-and-processions.png`: processional canopy drawn with five asymmetric poles instead of four symmetrical corner poles.
- **Remediation:** Regenerated all four plates (plus `rsd-art-15-requiem-and-holy-week.png` for BLK-006/ADV-003), visually inspected each at full resolution, cleaned white-margin noise, normalized all five via `tools/artwork-library normalize` (opaque 8-bit grayscale, `perimeter_min = 255`), and recorded updated byte counts and SHA-256 hashes in `research/artwork-manifest.toml` and `research/artwork-manifest.md`.
- **Verification:** `tools/artwork-library check`, `tools/check-roman-sanctuary-artwork`, `tools/artwork-library check-pdf` (0 errors, 0 review triggers), and visual inspection of the final normalized plates and rendered PDF pages confirmed all five morphological fixes.

### BLK-004 — Misattributed narrow `passage.*` bindings & out-of-sync per-leaf `source-bindings.toml`
- **Finding:** Several object TOMLs bound broad or out-of-range loci to narrow `passage.*` records (`book-1.chapter-12`, `book-1.chapter-20`, `book-2.chapter-8.pontifical-vesting`, `book-1.chapter-11.sections-5-6`, `ritus-servandus-sacristy-preparation-and-reverence`, `ritus-servandus-chalice-and-paten-preparation`, `ritus-servandus-acolyte-candlesticks`, `ritus-servandus-canon`, `ritus-servandus-offertory-lavabo`, `rubricae-generales-communio-fidelium`); `antependium.toml` cited `Tit. XVIII` instead of `Chapter XVIII, nn. 117-132`; and per-leaf `research/source-bindings.toml` files omitted 13–17 cited `passage.*` bindings, retained unused pontifical bindings in `altar-server`, and overstated `book-1.chapter-17` as `verified` instead of `inspected`.
- **Remediation:** Audited every cited `passage.*` record's exact scope and verification state in `src/sources/works/`, rebound out-of-range loci cleanly to exact `edition.*` records or split multi-section citations (`acolyte-candlesticks-and-torch.toml`, `altar-bells-and-crotalus.toml`, `cruets-and-lavabo-dish.toml`), removed `rubricae-generales-communio-fidelium` from `communion-paten.toml`, fixed `antependium.toml` to `Chapter XVIII, nn. 117-132 (De coloribus)`, and mechanically regenerated all 6 `<leaf>/research/source-bindings.toml` files directly from each leaf's admitted objects' exact sources with canonical `tools/source-library` fingerprints and true `states` (capping `book-1.chapter-17`, `book-1.chapter-12`, `book-1.chapter-13`, `book-1.chapter-20`, and `pages-265-266-gremiale` at `inspected`).
- **Verification:** `tools/check-content-preflight --check bindings-valid` passed with 0 errors (`36 bindings, every id registered and every reviewed state fingerprinted as the library computes it`).

### BLK-005 — Reader-facing jargon, unexpanded `MC`, and raw bibliography artifacts
- **Finding:** Reader-facing text contained banned terms (`Handling Boundaries`, `horizon`, `Sourced Symbolism`, `sacristy workflow`, `fixed spatial relation` / `spatial relationships`), unexpanded `MC's` / `MC`, and raw digitization notes (`Title and imprint read on PDF artifact page 3`, archive/Gutenberg item slugs) in `References`.
- **Remediation:** Replaced all flagged phrasing across `shared/dictionary-format.tex`, `shared/publication-shell.tex`, all 6 `publication.toml` files (and refreshed all 6 `main.tex` files via `tools/tpt document-types refresh`), and `canon-missae-pontifical.toml`, `graduale-romanum.toml`, `rituale-romanum.toml`, `chasuble.toml`. Re-rendered all 6 editions through the updated `tools/render-sanctuary-dictionary` clean book-style bibliography (`clean_references=True`).
- **Verification:** Verified clean author/imprint `References` visually on rendered PDF pages; `tools/check-content-preflight --check house-voice` passed with 0 defects on all 6 leaves; programmatic prose grep confirmed 0 remaining jargon hits.

### BLK-006 — Sparse 1-entry plates, orphaned Prepared Chalice cutaway, unexplained omitted figures, and incomplete `altar-server` bold cues
- **Finding:** `comprehensive` had a 1-entry plate for `Communion Rail` and three ~65%-blank 1-entry plates for `Requiem`/`Holy Week`/`Related Ceremonies`; `rsd-art-15` contained an uncaptioned Prepared Chalice cutaway; derived editions displayed composite plates containing omitted items without explanation; and `altar-server` failed to print bold handling cues for `carries`, `presents`, `handles`, and `prepares`.
- **Remediation:**
  1. Re-rendered with the updated `tools/render-sanctuary-dictionary` `(4, 3)` split and grouped `Requiem, Holy Week, and Related Ceremonies` section (and pontifical vesture routing in `ed-pontifical`), eliminating all sparse 1-entry plates.
  2. Regenerated `rsd-art-15-requiem-and-holy-week.png` showing strictly the full-length black-palled catafalque (left) and Paschal candle (right) with open white space between them.
  3. Admitted `Credence Table`, `Sedilia`, `Missal Stand and Cushion`, and `Lavabo Finger Towel` to `general-reader` (`58` admitted objects) and implemented an automatic page-aware companion-figure caption (`\RSDPrintPlateCompanions`) in `shared/generated-record-renderer.tex` so any depicted object on a composite plate not entered on the current page is explicitly named beneath the plate.
  4. Hooked `\RSDObjectHandling` in `shared/generated-record-renderer.tex` (gated via `\RSDAltarServerEdition` in `shared/publication-shell.tex`) to emit bold cues for all 7 `server_relation` values (`Server carries.`, `Server presents.`, `Server handles.`, `Server prepares.`, `Move only as directed.`, `Recognize; do not handle.`, `Recognize only.`).
- **Verification:** Visually confirmed clean grouped spreads, bold cues on all 7 `server_relation` types in `altar-server`, companion-figure legends on multi-object plates, and 0 sparse/orphan pages across all 90 rendered PDF pages.

---

## Advisories & Remediations

- **ADV-001 (Research manifest hygiene):** Added `source_audit_status`, `rights_status`, `safety_status`, `production_status`, `alpha_status`, and verified PDF SHA-256 digests to `research/production-manifest.md`; corrected `"ten"` -> `"fifteen"` functional ensembles in `research/completeness-matrix.md`; updated `comprehensive/research/guide-map.md`; corrected `"5 ribbons"` -> `"4 ribbons"` in `research/artwork-manifest.md`; updated `research/plate-manifest.md` and `general-reader/research/guide-map.md`.
- **ADV-002 (Audience depth, edition-aware pronunciation, unused TeX cleanup):** Authored concise, nave-centered `general-reader` audience notes across all 60 live 1962 object records; refactored the pronunciation guide in `shared/dictionary-format.tex` to render strictly terms admitted in the active edition via `\RSDPronItem` + `\RSDAdmitted@<id>` (verified visually that `altar-server` omits `faldistorium`, `gremiale`, and `mitra`); deleted unused `shared/comprehensive-sections.tex` and `shared/historical-pre-1962.tex`.
- **ADV-003 (Secondary rubrical & terminological precision):** Cited *Dominus Salvator Noster* (`AAS 21 [1929]: 631-642`) and surfaced Latin *patina* in `communion-paten.toml`; distinguished Low Mass *solita oscula* from Solemn/*Missa Cantata* presentation in `cruets-and-lavabo-dish.toml`; specified exact uncovering points in `chalice-pall.toml`; bound the crosier-bearer's *vimpa* to Fortescue–O'Connell (Part III) rather than `CE I, c. 11, n. 5` in `crosier.toml`; ensured the black funeral pall covers the catafalque base cleanly in regenerated `rsd-art-15`.
- **ADV-004 (Opening page balance & unbounded fallback loops):** Balanced `comprehensive` opening composition page (`RSDOpeningComposition`) with a crisp 3-column orientation guide (`Gospel and Epistle sides`, `Zones of reverence`, `From ordinary Mass to solemn rites`); implemented general `\loop...\repeat` fallbacks in `shared/generated-record-renderer.tex` for `>7` entries and `>4` images so no record or plate can ever truncate silently; verified 0 overfull warnings, 0 `check-pdf` DPI errors/triggers, and 0 sparse/orphan pages across all 6 PDFs.
