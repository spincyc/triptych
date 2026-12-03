# Edition Manifest — 1962 Roman Sanctuary Pictorial Dictionary (Gemini)

All six publishable leaves under `src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/` are deterministic projections from one canonical owner (`shared/objects/**/*.toml`, `shared/schema/edition-selections.toml`, `research/artwork-manifest.toml`, and `shared/artwork/graphite/*.png`). No derived edition copies or edits object prose independently.

| Leaf | Selection ID | Reader Audience | Selection Rule | Emphasis |
| --- | --- | --- | --- | --- |
| `comprehensive` | `ed-comprehensive` | Adult general, clergy, liturgical students | All 64 `publication-ready` canonical objects (including all 4 chronological pre-1962 historical forms) | Full sanctuary composition opening plate, complete 1962 inventory, related ceremonies, and pre-1962 historical development |
| `altar-server` | `ed-altar-server` | Altar servers (Low, Sung, Solemn Mass) | `audience_relevance.altar_server in ["required", "useful"]`, excluding pre-1962 historical objects | Recognition of every object around the server, explicit `must-not-handle` / `recognizes-only` boundaries, confusables, fire/wax/sacred-vessel safety |
| `sacristan` | `ed-sacristan` | Sacristans and altar-society stewards | `audience_relevance.sacristan in ["required", "useful"]`, excluding pre-1962 historical objects | Altar dressing, credence readiness, consecrated vessel care, sacrarium first-rinse rules for linens, liturgical color changes, and storage |
| `mc-trainer` | `ed-mc-trainer` | Masters of ceremonies and server trainers | `audience_relevance.mc_trainer in ["required", "useful"]`, excluding pre-1962 historical objects | Stations, minister roles, object handoffs across Low Mass, *Missa Cantata*, and Solemn Mass, and seasonal branch changes |
| `general-reader` | `ed-general-reader` | Catholic laity and catechumens | `audience_relevance.general_reader == "required"` (includes chronological pre-1962 historical forms) | Visual identity of sanctuary furnishings, vessels, linens, vestments, episcopal insignia, sourced symbolism, and historical perspective |
| `pontifical-ceremonies` | `ed-pontifical` | Bishops' chaplains, cathedral MCs, and seminarians | `audience_relevance.pontifical in ["required", "useful"]` union category `pontifical-and-prelatial`, excluding pre-1962 historical objects | *Caeremoniale Episcoporum* vesture, three grades of mitre, crosier, pectoral cross, ring, buskins, sandals, gloves, gremial, bugia, faldstool, throne, and supporting ministers |

## Shared Print & Shell Architecture

- **Document type:** `sanctuary-dictionary-v1` (`src/common/document-types/sanctuary-dictionary-v1/`).
- **Page format:** US Letter portrait (`8.5 in x 11.0 in`), pure monochrome grayscale typography and graphite artwork.
- **Plate deduplication:** `shared/generated-record-renderer.tex` collects each generated plate's records and renders every shared bespoke graphite plate once at full diagnostic scale (`>= 300 dpi`) above or beside keyed entries rather than repeating miniature thumbnails across uniform cards.
- **Terminal apparatus:** Reader's appendix (plate key, representative-drawing notice, Roman Latin pronunciation guide, scope and reliance), numbered source notes keyed by superscript hyperlinks, bibliography of cited primary editions, derived UTC revision timestamp, and common reuse-and-rights colophon.
