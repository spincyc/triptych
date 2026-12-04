# Rights Audit — 1962 Roman Sanctuary Pictorial Dictionary (Gemini)

## Text and Data Rights

- **Original dictionary prose, structured TOML records, research documents, and TeX templates:** Project-owned original writing created for Triptych and licensed under CC BY 4.0.
- **Liturgical and canonical quotations:** Restricted to short Latin incipits and headwords (*Impone, Domine*, *Dealba me*, *Lumen Christi*, *tabellae secretarum*) taken from official public liturgical books, identified in source notes; no copyrighted modern liturgical translations (such as ICEL) are quoted.
- **Historical scholarship cited:** Fortescue–O'Connell (1962) and Braun (1907, 1912) are cited by reference and concise factual paraphrase only; no extended copyrighted excerpts are reproduced.

## Artwork Rights

- **All 16 raster PNGs under `shared/artwork/graphite/`:** Original project-owned monochrome graphite illustrations generated via Antigravity (`gemini-3.1-flash-image`) without third-party reference photographs, museum scans, or copyrighted illustrations. Released under CC BY 4.0 as project-owned artwork.
- **Machine verification:** Exact SHA-256 hashes, pixel dimensions, stripped 8-bit grayscale mode (`color_type = 0`), and `page-ground` perimeter status are recorded in `research/artwork-manifest.toml` and verified by `tools/artwork-library check` and `tools/check-roman-sanctuary-artwork`.
