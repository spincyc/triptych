# Guide Map — general-reader (`ed-general-reader`)

- **Canonical owner:** `src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/`
- **Selection ID:** `ed-general-reader`
- **Admitted canonical objects:** 58 of 64
- **Intended audience:** Catholic laity, catechumens, and general readers attending or studying the 1962 Roman Mass

## Selection Rule

Admits all objects with `audience_relevance.general_reader == "required"`, including visible furnishings, vessels, linens, vestments, major episcopal insignia, sourced symbolism, and the 4 chronologically ordered pre-1962 historical forms.

## Reader & Plate Order

Sanctuary -> Objects & Linens -> Vestments & Insignia -> Servers, Ministers & Choir -> Historical Perspective (chronological) -> Terminal Appendix, Source Notes & References.

## Audience-Specific Fields Rendered

- English and 1962 Roman Latin headwords with superscript source-note links.
- Concise identity and liturgical-use captions controlled by the canonical TOML record.
- Immediate `Care and limits` warnings beside sacred vessels, linens, open flames, charcoal, or handling boundaries.
- Edition-selected `Reader note` guidance (`audience_note` matching `ed-general-reader`).
- Brief sourced symbolism where established by primary witnesses.
- Substantive variant summaries (`var-chasuble-*`, `var-mitre-*`) where selected.

## Omissions

Omits 6 specialist pastoral-manual or minor pontifical items marked `useful` rather than `required` for general faithful orientation (Roman Ritual, Pontifical Canon of the Mass, pontifical buskins and sandals, pontifical gloves, gremial, and bugia). Where any omitted item appears on a shared comparison plate, a plate companion note identifies it explicitly.

## Derivation Guarantee

This leaf stores no copied object prose or duplicated artwork. Every plate and entry is deterministically projected from the owner's `shared/objects/**/*.toml`, `shared/schema/edition-selections.toml`, `research/artwork-manifest.toml`, and `shared/artwork/graphite/*.png`.
