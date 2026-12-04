# Presentation Research — 1962 Roman Sanctuary Pictorial Dictionary (Gemini)

## Visual Design Objectives

1. **Image-dominant US Letter monochrome pages:** Avoid repetitive uniform card grids that shrink multi-object drawings into unreadable thumbnails or repeat the same group drawing across adjacent boxes on one page.
2. **Smart plate deduplication (`shared/generated-record-renderer.tex`):** Because each of our 16 bespoke graphite plates depicts a coherent liturgical comparison set (3–6 related objects), the Gemini renderer collects all records belonging to a generated plate, deduplicates their artwork paths (1 to 4 unique plates per page), and typesets each unique plate **once** at full diagnostic scale (`3.88 in` wide for 1-plate pages = `309 dpi`; `3.50 in` wide side-by-side for 2-plate pages = `341 dpi`), keying entries cleanly with `[A]`/`[B]` badges whenever multiple plates appear on one page.
3. **Zero embedded artwork text:** All English headwords, Latin headwords, superscript source-note hyperlinks, handling warnings, audience notes, and scale notices are owned exclusively by TeX.
4. **Seamless white page ground:** All 16 graphite PNGs are opaque 8-bit grayscale (`color_type = 0`, zero ICC/sRGB/cHRM chunks) with pure `#FFFFFF` outer perimeters (`border_min = 255`), integrating seamlessly onto US Letter white stock without crop borders or gray paper boxes.
5. **Browser-native TeX (`wasmtex`) compatibility:** No external TikZ libraries, no `amssymb` `msam10` glyphs, no fragile macro-argument `\includegraphics` indirection in title/opening matter; compiles cleanly with standard `pdflatex` and `wasmtex`.
6. **Clean print margins and zero overflow:** Tested across all six derived editions (`comprehensive`, `altar-server`, `sacristan`, `mc-trainer`, `general-reader`, `pontifical-ceremonies`) via full `pdflatex` runs and `pdftoppm` visual inspection.
