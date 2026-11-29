# Artwork Audit — Gemini Immaculate Conception Monograph

This record audits the two monochrome graphite plates authored for `src/gemini/theology/mariology/immaculate-conception/`, recording their technical properties, exact SHA-256 digests, scriptural and iconographic anchors, visual inspection status, and web-edition textual equivalents.

## Visual and Editorial Contract

1. **Medium and ground:** Pure 8-bit monochrome grayscale (`mode=L`) PNGs (`1264 x 848`) on pure flat white (`#FFFFFF`). No color, sepia tint, drop shadows, paper-grain rectangles, or outer bounding frames.
2. **Text separation:** Zero embedded text, letters, numerals, banners, or labels inside either raster image. Captions are typeset live in TeX.
3. **Native print bundle compatibility:** Both plates are invoked via literal `\includegraphics[width=0.92\linewidth]{theology/mariology/immaculate-conception/artwork/...}` calls inside explicit `\ifdefined\TriptychPrintEdition ... \else ... \fi` blocks in `sections/02-scripture-and-typology.tex` and `sections/03-patristic-witness.tex`, with no macro-argument indirection.
4. **Web-edition accessibility:** Each print plate is paired with an explicit `\else` branch containing a complete authored textual equivalent inside `studybox`, ensuring zero loss of iconographic or theological context in reflowed HTML editions.
5. **Evidentiary boundary:** Both plates provide dignified classical iconographic orientation rooted in Scripture and patristic typology; they make no claim of historical eyewitness reconstruction or independent dogmatic proof.

## Plate Inventory and Visual Inspection Log

| Plate | File | Size (px) | Mode | Bytes | SHA-256 | Scriptural & Patristic Anchor | Visual Audit Pass |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| I | `artwork/plate-01-immaculate-ark.png` | 1264 x 848 | L | 489,805 | `f8be3cf243c8ee8bc17c8ca2b51de6a31379fdd98bec0582ba848c62dcbdbdbb` | Gen 3:15; Exod 25:10--22; Song 4:7, 12; Rev 11:19--12:1. Central figure of the Blessed Virgin Mary in prayer standing upon the crescent moon above the crushed serpent, crowned with twelve stars against radiant solar rays; flanked on the left by the Ark of the Covenant with facing cherubim and permanent carrying poles, and on the right by an enclosed stone garden (*hortus conclusus*) with fountain and Madonna lilies. | **PASS.** Pure 8-bit monochrome graphite on flat `#FFFFFF` ground; crisp hatching and organic edge fade; zero text, zero frame borders, dignified classical restraint. Verified via direct image inspection (`read_file`). |
| II | `artwork/plate-02-new-eve-annunciation.png` | 1264 x 848 | L | 593,002 | `bca64ba294d19849439783fd8bbd380f98e0f48f5d4e25a9caa1484347727771` | Gen 3:15, 18; Luke 1:26--38; St. Justin Martyr (*Dial.* 100); St. Irenaeus (*Adv. haer.* III.22.4, V.19.1). Kneeling Archangel Gabriel holding a Madonna lily in his right hand and raising his left hand in salutation before the kneeling Virgin Mary at her lectern beneath a classical stone arch opening onto dawn hills and the Morning Star; on the stone floor between them lie a snapped thorn-branch and a loosened knotted cord symbolizing the knot of Eve's disobedience loosed by Mary's obedience. | **PASS.** Pure 8-bit monochrome graphite on flat `#FFFFFF` ground; clear gesture and composition; zero text, zero frame borders, subtle floor symbolism matching patristic motif. Verified via direct image inspection (`read_file`). |

## Post-Build Print Verification

Rendered PDF pages carrying Plates I and II (alongside title, contents, synopsis, and terminal pages) are converted via `pdftoppm -png -r 150` and inspected directly after `pdflatex` compilation to verify centering, edge integration on white ground, caption pairing, and absence of clipping or overfull boxes.
