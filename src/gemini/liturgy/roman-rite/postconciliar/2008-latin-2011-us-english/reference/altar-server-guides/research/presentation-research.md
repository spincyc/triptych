# Presentation & Visual Pedagogy Research — Postconciliar Roman Rite Altar Server Guides

## Visual Parity & Rite Distinction

While sharing the same clean monochrome book-craft standard (Libertinus Serif typography, crisp hairline rules, white-ground graphite illustration plates, bird's-eye floor plans, and ISOTYPE-inspired pictograms) as the 1962 Gemini suite, the Postconciliar visual grammar intentionally encodes the architectural and rubrical reality of the Postconciliar sanctuary so servers never confuse the two rites:

1. **Freestanding Sanctuary Geometry:** All 12 monochrome graphite plates (`shared/artwork/graphite/pc-01` through `pc-12`) and all pure-TikZ bird's-eye floor plans depict a freestanding altar, prominent ambo, presidential chair, credence table, and clear circulation aisles for both *versus populum* and *ad orientem* celebration.
2. **Exact GIRM 274–275 Pictogram Grammar (`shared/pictograms.tex`):**
   - **Strictly Two Bow Grades:** Head Bow (`\PictoBowHead`, GIRM 275a) and Profound Bow from the waist (`\PictoBowProfound`, GIRM 275b) — intentionally omitting the 1962 third "moderate" bow grade.
   - **Single Genuflection (`\PictoGenuflect`):** Marked explicitly for entrance and exit before a sanctuary tabernacle (GIRM 274); no double genuflection and zero *osculum* icons.
   - **Postconciliar Ministry & Objects:** Dedicated Deacon handoff badge (`\PictoDeacon`), Processional Cross (`\PictoProcCross`), Missal at the Chair (`\PictoMissal`), Lectionary/Gospel Book (`\PictoGospelBook`), Cruets (`\PictoCruets`), Lavabo (`\PictoLavabo`), Communion Paten (`\PictoPaten`), Sanctuary Bell (`\PictoBell`), Candle/Torch (`\PictoCandle`), Thurible (`\PictoThurible`), and Boat (`\PictoBoat`).
3. **Progressive Level 1–3 Formation:**
   - **Ages 8–10 Page-Matched Booklets:** `01-simple-mass` and `01-simple-mass-trainer-manual` lock physical pages 1-to-1 from one source (`simple-mass-ceremony.tex`), placing a left-hand `0.215\textwidth` GIRM coaching rail beside every illustrated child spread.
   - **Ages 8–14 Progressive Role Guides:** `02-sung-parish-mass` and `03-solemn-mass-with-deacon` badge every role sheet (`LEVEL 1 · APPRENTICE`, `LEVEL 2 · CORE SERVER`, `LEVEL 3 · SENIOR / MC`), clearly marking Deacon handoffs and the absolute ministerial boundary against lay vessel purification.
   - **Duplex Cut-Out Cards:** Zero-margin 8-up Simple Mass flash cards (24 cards, 6pp) and 6-up Sung/Solemn cue cards (30 cards, 10pp) maintain exact long-edge duplex mirroring without reproducing any copyrighted ICEL wording.
