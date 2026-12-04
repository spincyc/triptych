# Guide Map — altar-server (`ed-altar-server`)

- **Canonical owner:** `src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/`
- **Selection ID:** `ed-altar-server`
- **Admitted canonical objects:** 50 of 64
- **Intended audience:** Altar servers preparing for Low Mass, Missa Cantata, Solemn Mass, Holy Week, Requiem, Asperges, and Benediction

## Selection Rule

Admits all objects with `audience_relevance.altar_server` in `["required", "useful"]`, preserving every consecrated vessel and sacred linen around the server with bold `must-not-handle` or `recognizes-only` handling captions.

## Reader & Plate Order

Sanctuary Orientation -> Objects Around the Server (vessels, linens, books, service, incense) -> Vestments, Ministers & Insignia -> Servers, Ministers & Choir -> Special Masses & Related Ceremonies -> Terminal Appendix, Source Notes & References.

## Audience-Specific Fields Rendered

- English and 1962 Roman Latin headwords with superscript source-note links.
- Concise identity and liturgical-use captions controlled by the canonical TOML record.
- Immediate `Care and limits` warnings beside sacred vessels, linens, open flames, charcoal, or handling boundaries.
- Edition-selected `Reader note` guidance (`audience_note` matching `ed-altar-server`).
- Brief sourced symbolism where established by primary witnesses.
- Substantive variant summaries (`var-chasuble-*`, `var-mitre-*`) where selected.

## Omissions

Omits 14 records: the 4 discontinued pre-1962 historical forms and 10 pontifical-only episcopal items (Pontifical Canon, mitre, crosier, pectoral cross & ring, buskins & sandals, gloves, gremial, bugia, faldstool, throne).

## Derivation Guarantee

This leaf stores no copied object prose or duplicated artwork. Every plate and entry is deterministically projected from the owner's `shared/objects/**/*.toml`, `shared/schema/edition-selections.toml`, `research/artwork-manifest.toml`, and `shared/artwork/graphite/*.png`.
