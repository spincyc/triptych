# Production Manifest — Gemini 1962 Roman Sanctuary Pictorial Dictionary Family

## Publication Gate Status

- `source_audit_status`: `passed` (64/64 canonical object records verified against primary 1962 Roman liturgical books and ceremonial authorities; all 6 derived leaves' `research/source-bindings.toml` files regenerated directly from admitted records' exact `edition.*` and `passage.*` bindings with canonical SHA-256 fingerprints and accurate `inspected`/`verified` states)
- `rights_status`: `passed` (100% project-owned monochrome graphite illustrations released under CC BY 4.0; zero third-party images copied; zero restricted textual material reproduced)
- `safety_status`: `passed` (explicit `Care and limits` handling, sacrarium, fire/wax, and sacred-vessel warnings beside every applicable entry; full bold `altar-server` handling cues across all 7 server relations)
- `production_status`: `passed` (all 6 US Letter monochrome PDFs compiled cleanly with 0 errors, 0 overfull `\hbox`/`\vbox` warnings, 0 undefined references/citations, 0 `check-pdf` DPI errors or review triggers, and 0 sparse/orphan pages across all 90 rendered pages)
- `alpha_status`: `canonical-alpha-ready` (all 64 canonical records `publication-ready`, 100% illustrated, 0 held; all 6 derived leaves registered under `sanctuary-dictionary-v1` with bounded-PDF `web-edition.toml` declarations)

## Canonical Owner

- **Owner path:** `src/gemini/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary`
- **Document type:** `sanctuary-dictionary-v1` (`kind = "pictorial-dictionary"`)
- **Governing scope:** Universal 1962 Roman Rite (*Missale Romanum* 1962 typical edition, *Codex Rubricarum* 1960, *Ordo Hebdomadae Sanctae instauratus* 1956, *Rituale Romanum* 1952, *Caeremoniale Episcoporum* Leonine typical recension, and 1917 *Codex Iuris Canonici*), plus 4 chronologically ordered pre-1962 historical forms.
- **Canonical object records:** 64 (`workflow_state = "publication-ready"`, 100% illustrated, 0 held).
- **Bespoke monochrome graphite plates:** 16 (`shared/artwork/graphite/rsd-art-01` through `rsd-art-16`), normalized via `tools/artwork-library normalize` to stripped opaque 8-bit grayscale on flat `#FFFFFF` ground (`perimeter_min = 255`), visually audited for liturgical morphology and zero baked lettering/borders/seams, and SHA-256 verified in `research/artwork-manifest.toml`.

## Derived Editions & Verified Print Output

| Leaf | Edition ID | Admitted / Omitted | Bindings | Pages | Overfull h/v | `check-pdf` | Sparse Pages | Verified PDF SHA-256 |
|---|---|---:|---:|---:|---:|---|---:|---|
| `comprehensive` | `ed-comprehensive` | 64 / 0 | 36 | 18 | 0 / 0 | Pass (0 errors, 0 triggers) | 0 | `4e7975dc98d77f7bd761f435e3684a0c289265e2453288fdfd088e0cd5ff73ad` |
| `altar-server` | `ed-altar-server` | 50 / 14 | 26 | 14 | 0 / 0 | Pass (0 errors, 0 triggers) | 0 | `c44be629a99c4b4485fefb11acf47113b0a235f14d8ae26316e239a04094197b` |
| `sacristan` | `ed-sacristan` | 59 / 5 | 32 | 14 | 0 / 0 | Pass (0 errors, 0 triggers) | 0 | `0b90d9ecd34221f9ecf2afdc1d6299a6af586085f60217460c686486cc588e66` |
| `mc-trainer` | `ed-mc-trainer` | 57 / 7 | 32 | 14 | 0 / 0 | Pass (0 errors, 0 triggers) | 0 | `922691879035bd0ce79ecfebe0e93bdc78852920302308dad7181f15dcd62cb3` |
| `general-reader` | `ed-general-reader` | 58 / 6 | 34 | 15 | 0 / 0 | Pass (0 errors, 0 triggers) | 0 | `578a19881a414241d21edf562279c948f8a8b61c026b8a6c6c2742bd215a05bf` |
| `pontifical-ceremonies` | `ed-pontifical` | 60 / 4 | 33 | 15 | 0 / 0 | Pass (0 errors, 0 triggers) | 0 | `1efb061ff95c59bf9028c5336444453891b9b7f2a345ad2f31e895263460700e` |

## Verification Record (Post Cold-Review Remediation, 2026-12-03)

- `shared/schema/validate_inventory.py shared/objects`: `validated 64 object record(s)` (0 problems).
- `tools/artwork-library check research/artwork-manifest.toml`: `artwork manifest valid`.
- `tools/check-roman-sanctuary-artwork --root ...`: `Roman sanctuary artwork manifest valid; 0 held object-link notice(s).`
- `tools/render-sanctuary-dictionary`: generated all 6 editions with clean book-style author/imprint bibliography, `(4, 3)` seven-item splitting, grouped `Requiem, Holy Week, and Related Ceremonies`, pontifical vesture routing, and clean English section labels.
- `tools/tpt document-types refresh`: refreshed all 6 `main.tex` files cleanly.
- `tools/document-schema check --phase content` (including `--run-gates`): `0 content schema errors` on all 6 leaves.
- `scripts/_native_print_artwork.dictionary_artworks`: resolved all 6 Gemini leaves cleanly (`13`–`16` PNGs, `105`–`115` inputs).
- `tools/check-web-edition`: all 6 leaves valid (`0 eligible, 0 conditional, 1 ineligible`).
- `tools/check-content-preflight`: `bindings-valid` (`36 bindings, every id registered and every reviewed state fingerprinted as the library computes it`) and `house-voice` (0 defects on all 6 leaves) passed.
- Direct visual audit: all 5 regenerated plates (`04`, `05`, `10`, `14`, `15`) and representative rendered pages across all 6 PDFs visually inspected at 150 DPI; programmatic density audit confirmed 0 sparse/orphan pages across all 90 pages.
