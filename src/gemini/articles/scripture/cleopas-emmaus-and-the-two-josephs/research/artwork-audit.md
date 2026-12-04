# Artwork Audit — Cleopas, Emmaus, and the Two Josephs

This record audits the two monochrome graphite plates authored for `src/gemini/articles/scripture/cleopas-emmaus-and-the-two-josephs/`, recording their technical properties, exact SHA-256 digests, scriptural anchors, visual inspection status, and web-edition textual equivalents.

## Visual and Editorial Contract

1. **Medium and ground:** Pure 8-bit monochrome grayscale (`mode=L`) PNGs (`1264 x 848`) on pure flat white (`#FFFFFF`, verified `255` across all four corners and every border pixel). No color, sepia tint, drop shadows, paper-grain rectangles, or outer bounding frames.
2. **Text separation:** Zero embedded text, letters, hieroglyphs, numerals, banners, or labels inside either raster image. Captions are typeset live in TeX.
3. **Native print bundle compatibility:** Both plates are invoked via literal `\includegraphics[width=0.92\linewidth]{articles/scripture/cleopas-emmaus-and-the-two-josephs/artwork/...}` calls inside explicit `\ifdefined\TriptychPrintEdition ... \else ... \fi` blocks in `sections/02-moses-the-prophets-and-the-breaking-of-bread.tex` and `sections/06-the-hidden-recognition-genesis-and-emmaus.tex`, with no macro-argument indirection.
4. **Web-edition accessibility:** Each print plate is paired with an explicit `\else` branch containing a complete authored textual equivalent inside `studybox`, ensuring zero loss of iconographic or typological context in reflowed HTML editions.
5. **Evidentiary boundary:** Both plates provide dignified classical visual orientation echoing one another across the table of bread (Luke 24:30--31 and Genesis 43--45); they make no claim of historical eyewitness reconstruction.

## Plate Inventory and Visual Inspection Log

| Plate | File | Size (px) | Mode | Bytes | SHA-256 | Scriptural & Typological Anchor | Visual Audit Pass |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| I | `artwork/plate-01-emmaus-breaking-of-bread.png` | 1264 x 848 | L | 587,583 | `74aae6f948fe53ece8ec7dbf4bae7c1191c8ce1091fe08e94d379096f243d989` | Luke 24:28--31. Centered behind a simple rough-hewn wooden table inside a stone-walled village room sits the risen Christ breaking a round loaf of bread cleanly in two, surrounded by soft reserve radiance. Flanking him sit Cleopas (left, bearded elder traveler leaning forward with parted astonished hands) and his companion (right, younger traveler pressing his hand to his chest), their walking staffs propped against the stone walls beside a small arched window looking onto dusk Judean hills. Two plain cups and a lit clay oil lamp rest on the table. | **PASS.** Pure 8-bit monochrome graphite (`mode=L`, `edge_min=255`) on flat `#FFFFFF` ground; organic feathered edges dissolving seamlessly into white; anatomically sound hands and faces; zero text, zero borders, quiet Old-Master restraint. Verified via direct image inspection (`read_file`). |
| II | `artwork/plate-02-joseph-revealed-to-brothers.png` | 1264 x 848 | L | 549,242 | `aa16c747b4821f7ca399cc715294f84c092c8f6060510c918e4a952dfabfa22f` | Gen 43:31--34; 45:1--15. Compositional mirror of Plate I across a long wooden banquet table inside a plain stone-columned Egyptian hall after the attendants have withdrawn. Joseph stands upright centered behind the table in simple linen tunic and mantle, weeping visibly with arms outstretched in reconciliation before his startled Hebrew brothers, while young Benjamin rises eagerly beside the heaped platter of bread and grain. Two woven baskets brimming with wheat grain and a tall clay jar holding upright sheaves of wheat stand on a ledge behind Joseph. | **PASS.** Pure 8-bit monochrome graphite (`mode=L`, `edge_min=255`) on flat `#FFFFFF` ground; organic feathered edges dissolving seamlessly into white; clean classical hands, faces, drapery, and table perspective; zero text, zero hieroglyphs, zero borders. Verified via direct image inspection. |

## Post-Build Print Verification

Rendered PDF pages carrying Plates I and II (alongside title, contents, and terminal pages) are converted via `/usr/bin/pdftoppm -png -r 150` and inspected directly after `pdflatex` compilation to verify centering, edge integration on white ground, caption pairing, and absence of clipping or overfull boxes.
