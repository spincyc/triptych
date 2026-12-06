# Presentation & Visual Pedagogy Research — 1962 Roman Rite Altar Server Guides

## Design Philosophy

An altar server guide fails if a ten-year-old boy or a busy parish trainer cannot read the next posture, location, and Latin response in half a second. This Gemini edition unites four classical editorial traditions into one monochrome print-first architecture:

1. **Classical Roman Missal Typography:** Libertinus Serif body text paired with restrained small-caps stage headers (`\MissalDisplay`), authentic accessible versicle/response glyphs (`℣`/`℟` via `accsupp`), generous leading, and crisp hairline rules rather than heavy boxed chrome.
2. **ISOTYPE / Otto Neurath Monochrome Pictographic Grammar (`shared/pictograms.tex`):** Twenty-three pure-TikZ vector silhouettes drawn to a shared baseline and optical weight, encoding every physical posture and liturgical object at a glance:
   - **Postures:** Stand (`\PictoStand`), Kneel (`\PictoKneel`), Sit (`\PictoSit`), Hands Joined (`\PictoHandsJoined`), Walk (`\PictoWalk`), Strike Breast (`\PictoStrikeBreast`), Sign of the Cross (`\PictoCrossSign`), Triple Cross on Forehead/Lips/Breast (`\PictoTripleCross`), and *Osculum* / Customary Kiss (`\PictoKiss`).
   - **Three Exact 1962 Bow Grades:** Head Bow (`\PictoBowHead`, ~15°), Moderate Bow (`\PictoBowModerate`, ~35°), and Profound Bow (`\PictoBowProfound`, ~70°), visually distinct by torso inclination and dashed plumb line so servers never conflate them.
   - **Genuflections:** Single Genuflection (`\PictoGenuflect`) and Double Genuflection (`\PictoDoubleGenuflect`) before the exposed Blessed Sacrament.
   - **Objects & Instruments:** Bell (`\PictoBell`), Missal (`\PictoMissal`), Cruets (`\PictoCruets`), Lavabo (`\PictoLavabo`), Paten (`\PictoPaten`), Candle/Torch (`\PictoCandle`), Thurible (`\PictoThurible`), Incense Boat (`\PictoBoat`), and Biretta (`\PictoBiretta`).
3. **Bespoke Monochrome Graphite Sanctuary Illustrations + Bird's-Eye Floor Plans:** Fourteen fine monochrome graphite pencil plates (`shared/artwork/pencil/tlm-01` through `tlm-14`) on pure white page ground, paired with crisp TikZ numbered callout badges (`1`/`2`/`3`), role capsules, and pure-TikZ overhead sanctuary traffic maps showing exact paths, crossing rules, and stations (Epistle side, Gospel side, Foot of the Altar, Credence Table, Sedilia).
4. **Progressive Level 1–3 Pedagogical Ladder:** Every guide and role sheet carries explicit skill badges (`LEVEL 1 · APPRENTICE`, `LEVEL 2 · CORE SERVER`, `LEVEL 3 · SENIOR / MC`) so a parish can train an 8-year-old newcomer and a 14-year-old Master of Ceremonies from one coherent family:
   - **Page-Matched Low Mass Pairing:** `01-low-mass` (child) and `01-low-mass-trainer-manual` (trainer) share identical physical page numbers from one source (`low-mass-ceremony.tex`), with the trainer manual adding a left-hand `0.215\textwidth` coaching rail while preserving 1-to-1 visual alignment.
   - **First-Appearance vs. Repeat Scaffolding:** Each Latin response prints full syllables, stressed capitals, plain-English sound respelling, and literal meaning on its first occurrence, then shifts to clean recall cues on repeats.
   - **Duplex Cut-Out Cards:** Zero-margin 8-up Low Mass flash cards (fixed 11.5pt reading type) and 6-up sung cue cards guarantee clean long-edge duplex registration without trimming drift.
