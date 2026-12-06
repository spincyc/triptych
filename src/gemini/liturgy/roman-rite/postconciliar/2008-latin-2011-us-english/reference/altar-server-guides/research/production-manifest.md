# Production Manifest — Postconciliar Roman Rite Altar Server Guides (Gemini)

Final production verification record for all 7 Gemini Postconciliar Roman Rite (`2008-latin-2011-us-english`) altar server publications under `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/reference/altar-server-guides/`.

## Verified PDF Builds & Page Parity

| Publication Leaf | Document Type | Pages | Layout / Duplex Parity | Native-Print Browser Bundle |
| --- | --- | ---: | --- | --- |
| `01-simple-mass` | `server-postconciliar-booklet-v1` | 26 | US Letter portrait, 1-to-1 matched to Trainer Manual | Pass (`pdftex`, 2 passes) |
| `01-simple-mass-trainer-manual` | `server-postconciliar-booklet-v1` | 26 | US Letter portrait, exact 26-to-26 parity with Child Booklet | Pass (`pdftex`, 2 passes) |
| `01-simple-mass-flash-cards` | `server-postconciliar-flash-cards-v1` | 6 | 8-up zero-margin duplex (3 sheets, fixed 11.5pt, cards `01`–`24`, zero ICEL text, row-mirrored backs) | Pass (`pdftex`, 2 passes) |
| `02-sung-parish-mass` | `server-postconciliar-sung-guide-v1` | 20 | US Letter portrait, progressive Level 1–3 + incense branch | Pass (`pdftex`, 2 passes) |
| `02-sung-parish-mass-cue-cards` | `server-postconciliar-cue-cards-v1` | 10 | 6-up duplex (5 sheets: 18 cue cards `PC-Q01`–`PC-Q18` + 12 action cards `SP-A01`–`SP-A12`) | Pass (`pdftex`, 2 passes) |
| `03-solemn-mass-with-deacon` | `server-postconciliar-sung-guide-v1` | 23 | US Letter portrait, progressive Level 1–3 + Deacon handoffs + concelebration notes | Pass (`pdftex`, 2 passes) |
| `03-solemn-mass-with-deacon-cue-cards` | `server-postconciliar-cue-cards-v1` | 10 | 6-up duplex (5 sheets: 18 cue cards `PC-Q01`–`PC-Q18` + 12 action cards `SD-A01`–`SD-A12`) | Pass (`pdftex`, 2 passes) |

## Verification Gates Passed

- **Generation metadata:** `python3 tools/tpt check-generation-metadata --provider gemini` — 0 errors.
- **Artwork library:** `python3 tools/artwork-library check src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/reference/altar-server-guides/research/artwork-manifest.toml` — valid across all 12 grayscale monochrome graphite plates (`pc-01`–`pc-12`).
- **Content schema & ICEL copyright gates:** `python3 tools/tpt document-schema check --phase content --run-gates --provider gemini` — 7/7 passed with zero verbatim 2010/2011 ICEL English Order of Mass wording and zero withheld post-1929 Latin new matter.
- **Web-edition eligibility:** `python3 tools/tpt check-web-edition --provider gemini` — 7/7 valid (`ineligible` print-native editions).
- **Generated LaTeX freshness:** `make check-generated-documents-current` — 7/7 tests OK.
- **Native-print browser compilation:** `python3 tools/tpt native-print-compile prepare` + `compile` — 7/7 passed (`failed: []`).
- **Visual inspection:** 120-dpi rasterized PDF pages inspected via `pdftoppm` across Simple Mass booklet/trainer, 8-up flash cards, Sung Parish Mass guide/cards, and Solemn Mass with a Deacon guide/cards; zero overlapping badges, zero arrow collisions in 360-degree freestanding and Deacon floor plans, zero caption glitches, and clean bulleted terminal references.
- **Independent blind-reader audit:** Completed and recorded in `research/cold-review.md`; all Must-Fix and Should-Fix items resolved prior to final PDF build.
