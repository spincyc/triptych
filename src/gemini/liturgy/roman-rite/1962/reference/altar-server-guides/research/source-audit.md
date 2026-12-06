# Source Audit — 1962 Roman Rite Altar Server Guides

## Verification Summary

| Audit Domain | Primary Sources Consulted | Status | Notes |
| --- | --- | --- | --- |
| 22 Latin Responses (`A1`–`A22`) | `vatican-typica-1962/passages/ordo-missae-*.toml`, `mame-1922`, `pustet-1862`, `desclee-1889` | Verified | Exact 1962 orthography (`i` consonantal, expanded `ae`/`oe`); `Suscipiat` carries no server `Amen`; `Pater noster` ends with `Sed libera nos a malo` (priest says `Amen` secretly). |
| Low Mass Rubrics (`LM-001`–`LM-043`) | *Ritus servandus* II–XII (`ritus-servandus-*.toml`), *Rubricae generales* 1960 (`rubricae-generales-*.toml`, esp. nn. 424–530) | Verified | Two-acolyte primary model + single-server fallback in Trainer Manual; no second *Confiteor* before Communion (RGMR 502–503); Leonine prayers kept explicitly outside the Order of Mass; Passiontide *de tempore* / Requiem omission of Ps 42 noted. |
| Missa Cantata Rubrics (`MC-001`–`MC-048`) | 1962 *Missale Romanum*, *De musica sacra* (1958) nn. 28–34, Fortescue/O'Connell (1962) traffic control | Verified | Choir vs. quiet altar team cleanly separated; no public `Deo gratias`/`Laus tibi` after chanted readings; explicit with-incense and without-incense branches. |
| Solemn Mass Rubrics (`SO-001`–`SO-056`) | 1962 *Missale Romanum* (*Ritus servandus* solemn sections), *Caeremoniale Episcoporum* (`marietti-third-after-typical-1948`), Fortescue/O'Connell (1962) | Verified | Lay servers never assume Deacon/Subdeacon duties (Gospel Book, humeral veil, Kiss of Peace, sacred vessels); three-tier incensation counts (Celebrant 3x2, Deacon/Subdeacon 2x2, Choir/People 3x1) audited. |
| Pronunciations & IPA | Roman Ecclesiastical Latin (*Liber Usualis* standard) | Verified | Syllabification, stress, plain sound guides, and broad IPA checked on all 22 responses. |
| Artwork Provenance | 14 original monochrome graphite plates generated via `gemini-3.1-flash-image` and normalized to 8-bit grayscale PNG | Verified | Visually inspected plate by plate (`tlm-09` and `tlm-10` regenerated to correct priest/server chalice roles and sanctuary orientation); all 14 pass `tools/artwork-library check`. |
| Rights & Independence | Pre-1931 PD Latin witnesses + 100% original Gemini English prose and artwork | Verified | Zero text or imagery imported from GPT or Claude directories; zero copyrighted translations. |
