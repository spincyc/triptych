# Guide Map — pontifical-ceremonies (`ed-pontifical`)

- **Canonical owner:** `src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/`
- **Selection ID:** `ed-pontifical`
- **Admitted canonical objects:** 60 of 64
- **Intended audience:** Bishops' chaplains, cathedral masters of ceremonies, pontifical servers, and seminarians studying the Caeremoniale Episcoporum at the 1962 horizon

## Selection Rule

Admits the union of `audience_relevance.pontifical` in `["required", "useful"]` and category `pontifical-and-prelatial`, uniting episcopal vesture, insignia, throne/faldstool, and Pontifical Canon with every sanctuary appointment, vessel, and minister transfer around the bishop.

## Reader & Plate Order

Pontifical Vesture -> Insignia -> Furnishings & Books -> Servers, Ministers & Choir -> Ministers & Object Transfers -> Terminal Appendix, Source Notes & References.

## Audience-Specific Fields Rendered

- English and 1962 Roman Latin headwords with superscript source-note links.
- Concise identity and liturgical-use captions controlled by the canonical TOML record.
- Immediate `Care and limits` warnings beside sacred vessels, linens, open flames, charcoal, or handling boundaries.
- Edition-selected `Reader note` guidance (`audience_note` matching `ed-pontifical`).
- Brief sourced symbolism where established by primary witnesses.
- Substantive variant summaries (`var-chasuble-*`, `var-mitre-*`) where selected.

## Omissions

Omits 4 records: the 4 discontinued pre-1962 historical forms (`obj-fistula`, `obj-flabellum`, `obj-triple-reed`, `obj-folded-chasuble`).

## Derivation Guarantee

This leaf stores no copied object prose or duplicated artwork. Every plate and entry is deterministically projected from the owner's `shared/objects/**/*.toml`, `shared/schema/edition-selections.toml`, `research/artwork-manifest.toml`, and `shared/artwork/graphite/*.png`.
