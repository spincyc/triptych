# Production Manifest — 1962 Roman Rite Altar Server Guides (Gemini)

Final production verification record for all 7 Gemini 1962 Roman Rite altar server publications under `src/gemini/liturgy/roman-rite/1962/reference/altar-server-guides/`.

## Verified PDF Builds & Page Parity

| Publication Leaf | Document Type | Pages | Layout / Duplex Parity | Native-Print Browser Bundle |
| --- | --- | ---: | --- | --- |
| `01-low-mass` | `server-booklet-v1` | 28 | US Letter portrait, 1-to-1 matched to Trainer Manual | Pass (`pdftex`, 2 passes) |
| `01-low-mass-trainer-manual` | `server-booklet-v1` | 28 | US Letter portrait, exact 28-to-28 parity with Child Booklet | Pass (`pdftex`, 2 passes) |
| `01-low-mass-flash-cards` | `server-flash-cards-v1` | 6 | 8-up zero-margin duplex (3 sheets, fixed 11.5pt, cards `01`–`22`, row-mirrored backs) | Pass (`pdftex`, 2 passes) |
| `02-missa-cantata` | `server-sung-guide-v1` | 21 | US Letter portrait, progressive Level 1–3 + incense branch | Pass (`pdftex`, 2 passes) |
| `02-missa-cantata-cue-cards` | `server-cue-cards-v1` | 12 | 6-up duplex (6 sheets: 24 response cards `R01`–`R22`/`R08A–C` + 12 action cards `MC-A01`–`MC-A12`) | Pass (`pdftex`, 2 passes) |
| `03-solemn-mass` | `server-sung-guide-v1` | 21 | US Letter portrait, progressive Level 1–3 + Sacred Minister boundaries | Pass (`pdftex`, 2 passes) |
| `03-solemn-mass-cue-cards` | `server-cue-cards-v1` | 12 | 6-up duplex (6 sheets: 24 response cards `R01`–`R22`/`R08A–C` + 12 action cards `SO-A01`–`SO-A12`) | Pass (`pdftex`, 2 passes) |

## Verification Gates Passed

- **Generation metadata:** `python3 tools/tpt check-generation-metadata --provider gemini` — 0 errors.
- **Artwork library:** `python3 tools/artwork-library check src/gemini/liturgy/roman-rite/1962/reference/altar-server-guides/research/artwork-manifest.toml` — valid across all 14 grayscale monochrome graphite plates (`tlm-01`–`tlm-14`).
- **Content schema & gates:** `python3 tools/tpt document-schema check --phase content --run-gates --provider gemini` — 7/7 passed.
- **Web-edition eligibility:** `python3 tools/tpt check-web-edition --provider gemini` — 7/7 valid (`ineligible` print-native editions).
- **Generated LaTeX freshness:** `make check-generated-documents-current` — 7/7 tests OK.
- **Native-print browser compilation:** `python3 tools/tpt native-print-compile prepare` + `compile` — 7/7 passed (`failed: []`, zero external runtime font escapes after aligning IPA table to bundled 9pt `tipa9`).
- **Visual inspection:** 120-dpi rasterized PDF pages inspected via `pdftoppm` across Low Mass booklet/trainer, 8-up flash cards, *Missa Cantata* guide/cards, and Solemn Mass guide/cards; zero overlapping badges, zero caption glitches, clean bulleted terminal references, and crisp monochrome graphite plates with numbered pins.
- **Independent blind-reader audit:** Completed and recorded in `research/cold-review.md`; all Must-Fix and Should-Fix items resolved prior to final PDF build.
