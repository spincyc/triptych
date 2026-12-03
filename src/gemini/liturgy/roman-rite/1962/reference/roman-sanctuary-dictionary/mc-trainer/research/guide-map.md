# Guide Map — mc-trainer (`ed-mc-trainer`)

- **Canonical owner:** `src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/`
- **Selection ID:** `ed-mc-trainer`
- **Admitted canonical objects:** 57 of 64
- **Intended audience:** Masters of ceremonies and server trainers coordinating Low Mass, Missa Cantata, Solemn Mass, Holy Week, Requiem, and adjacent rites

## Selection Rule

Admits all objects with `audience_relevance.mc_trainer` in `["required", "useful"]`, emphasizing sanctuary stations, minister distinctions, giver/receiver transfers, and ceremonial branches.

## Reader & Plate Order

People, Roles & Stations -> Objects & Handoffs -> Servers, Ministers & Choir -> Branches & Special Ceremonies -> Terminal Appendix, Source Notes & References.

## Audience-Specific Fields Rendered

- English and 1962 Roman Latin headwords with superscript source-note links.
- Concise identity and liturgical-use captions controlled by the canonical TOML record.
- Immediate `Care and limits` warnings beside sacred vessels, linens, open flames, charcoal, or handling boundaries.
- Edition-selected `Reader note` guidance (`audience_note` matching `ed-mc-trainer`).
- Brief sourced symbolism where established by primary witnesses.
- Substantive variant summaries (`var-chasuble-*`, `var-mitre-*`) where selected.

## Omissions

Omits 7 records: the 4 discontinued pre-1962 historical forms and 3 private episcopal dressing items (`obj-pontifical-buskins-and-sandals`, `obj-pontifical-gloves`, `obj-gremial`).

## Derivation Guarantee

This leaf stores no copied object prose or duplicated artwork. Every plate and entry is deterministically projected from the owner's `shared/objects/**/*.toml`, `shared/schema/edition-selections.toml`, `research/artwork-manifest.toml`, and `shared/artwork/graphite/*.png`.
