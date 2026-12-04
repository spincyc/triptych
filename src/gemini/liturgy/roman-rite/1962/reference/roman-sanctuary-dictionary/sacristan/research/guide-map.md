# Guide Map — sacristan (`ed-sacristan`)

- **Canonical owner:** `src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/`
- **Selection ID:** `ed-sacristan`
- **Admitted canonical objects:** 59 of 64
- **Intended audience:** Sacristans and altar-society stewards responsible for sanctuary preparation, vessel/linen care, vestments, and seasonal transitions

## Selection Rule

Admits all objects with `audience_relevance.sacristan` in `["required", "useful"]`, emphasizing altar dressing, credence staging, sacrarium first-rinse discipline, liturgical colors, and storage.

## Reader & Plate Order

Sanctuary & Altar Preparation -> Vessels, Linens & Books -> Vestments & Insignia -> Servers, Ministers & Choir -> Special Ceremony Equipment -> Terminal Appendix, Source Notes & References.

## Audience-Specific Fields Rendered

- English and 1962 Roman Latin headwords with superscript source-note links.
- Concise identity and liturgical-use captions controlled by the canonical TOML record.
- Immediate `Care and limits` warnings beside sacred vessels, linens, open flames, charcoal, or handling boundaries.
- Edition-selected `Reader note` guidance (`audience_note` matching `ed-sacristan`).
- Brief sourced symbolism where established by primary witnesses.
- Substantive variant summaries (`var-chasuble-*`, `var-mitre-*`) where selected.

## Omissions

Omits 5 records: the 4 discontinued pre-1962 historical forms and the bishop's personal pectoral cross & ring (`obj-pectoral-cross-and-ring`).

## Derivation Guarantee

This leaf stores no copied object prose or duplicated artwork. Every plate and entry is deterministically projected from the owner's `shared/objects/**/*.toml`, `shared/schema/edition-selections.toml`, `research/artwork-manifest.toml`, and `shared/artwork/graphite/*.png`.
