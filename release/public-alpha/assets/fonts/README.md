# Triptych Site Editorial Webfonts

Self-hosted, subsetted SIL Open Font License 1.1 WOFF2 fonts served across every
public Triptych page through `release/public-alpha/assets/site.css` and
explicitly enumerated in `SITE_FONT_ASSETS` in `tools/public-alpha`. This
`README.md` is source provenance documentation and is not published as a site
asset.

## Families and Licences

1. **Libertinus Serif** (`libertinus-serif-{regular,italic,semibold,bold}-{latin,ext}.woff2`)
   - Upstream: The Libertinus Project (`LibertinusSerif-{Regular,Italic,Semibold,Bold}.otf`, Version 7.051;RELEASE).
   - Copyright: © 2012–2024 The Libertinus Project Authors.
   - Licence: SIL Open Font License 1.1 (`OFL-Libertinus.txt`, SHA-256 `9aeecc8107c489ec1ec0068b0313e531a760edf3493705b32ab8ab8215a8794e`). Reserved Font Names are "Linux Libertine", "Biolinum", and "STIX Fonts" only; "Libertinus Serif" is not a Reserved Font Name.
   - OpenType features retained: `kern`, `liga`, `clig`, `smcp`, `c2sc`, `tnum`, `lnum`, `onum`, `sups`.
   - Split by `unicode-range` into core Latin (`U+0020-007E, U+00A0-017F, U+2010-2027, U+2030-2044, U+2190-2193`) and lazy extended Latin + Polytonic Greek (`U+0180-024F, U+0300-03FF, U+1E00-1FFF, U+2070-209F, U+2100-214F, U+2627`).

2. **Triptych Sans** (`triptych-sans-vf-{latin,ext}.woff2`)
   - Upstream: Adwaita Sans / Inter Variable (`AdwaitaSans-Regular.ttf`, Version 4.001;git-9221beed3, `wght` axis pinned to `400..700`).
   - Copyright: © 2016 The Inter Project Authors; © 2015–2025 Renzhi Li; © 2025 Jamie Gravendeel; © 2025 Florian Müllner.
   - Licence: SIL Open Font License 1.1 (`OFL-Inter.txt`, SHA-256 `459687971d21c53923c1d1c9c062ec273a7ea03226b36195b79ec6af7d98dc81`). No Reserved Font Names are specified.
   - OpenType features retained: `kern`, `liga`, `clig`, `tnum`, `lnum`.

3. **Triptych Marks** (`triptych-marks.woff2`)
   - Upstream: Junicode (`Junicode-Regular.otf`, TeX Live distribution).
   - Copyright: © 1998–2023 Peter S. Baker (font metadata name table); verbatim `OFL-Junicode.txt` header `Copyright 2025 by Peter S. Baker`.
   - Licence: SIL Open Font License 1.1 (`OFL-Junicode.txt`, SHA-256 `6078ed582d53a416f761fd2fdeb384320b69191bf316234c21aabe71e2416822`). No Reserved Font Names are specified.
   - Retained glyphs only: `U+211F` (℟), `U+2123` (℣), `U+2627` (☧), `U+2720` (✠), `U+2766` (❦).

## Subsetting Recipe

All eleven WOFF2 files are generated deterministically with `libharfbuzz-subset`
(HarfBuzz `15.2.0`) followed by `woff2_compress`:

- Retained OpenType `name` IDs: `0, 1, 2, 3, 4, 5, 6, 10, 13, 14, 16, 17` (preserving copyright, family, style, version, and licence strings).
- Core Latin `unicode-range`: `U+0020-007E, U+00A0-017F, U+2010-2027, U+2030-2044, U+2190-2193`.
- Extended Latin + Polytonic Greek `unicode-range`: `U+0180-024F, U+0300-03FF, U+1E00-1FFF, U+2070-209F, U+2100-214F, U+2627`.
- Liturgical marks `unicode-range`: `U+211F, U+2123, U+2627, U+2720, U+2766`.
- `Triptych Sans` pins the variable `wght` axis to `400..700` (default `400`).

## Upstream Source Font Digests

| Upstream File | SHA-256 |
| --- | --- |
| `LibertinusSerif-Regular.otf` (7.051) | `eaca0213ab907e36524aa61130ed5b8faa8c0b0f54e74bf84b7c87e85ba25df7` |
| `LibertinusSerif-Italic.otf` (7.051) | `6b91c901e9a843f5c011a81d0ee07c4af23895c2e78d4a8a1cee094e81bedac2` |
| `LibertinusSerif-Semibold.otf` (7.051) | `27985deb13136c759dfc5079fb2dd1487c789096c3dce03b096a06fd137d1b9d` |
| `LibertinusSerif-Bold.otf` (7.051) | `cec426e3a1a8029d9525355208c8daaf00d82df7e89aa8ec5ce0ad1a91b77f74` |
| `AdwaitaSans-Regular.ttf` (Inter 4.001) | `8381c33b9a44f066f2b99dba3d416a2342891e28c956a35dfd8d16ee2987e6d4` |
| `Junicode-Regular.otf` (TeX Live) | `23345b5412788d27b4b5f1995d46c1a45e54004741cb1fd2504dc0d04562f10e` |

## Verified Output Digests (HarfBuzz 15.2.0 + woff2_compress)

| File | Bytes | SHA-256 |
| --- | --: | --- |
| `libertinus-serif-regular-latin.woff2` | 45,664 | `af1317422997be2c5a7d9883c01c9d70684b6c1c87df378ab3b8cb6a51d649f5` |
| `libertinus-serif-regular-ext.woff2` | 68,944 | `ddc29c458c66b0489cdc0222ef3e566aaed6f2da5e6c779174eb19b7deb70b99` |
| `libertinus-serif-italic-latin.woff2` | 50,336 | `4f1cc1151ebc18a184967c430d8cd8e1bb2a7588f80e99325210e0f6741523a6` |
| `libertinus-serif-italic-ext.woff2` | 85,076 | `dd8b0cb64426677f706da0c4042d86721e80b680fd3ba9bc444b36f895c77d60` |
| `libertinus-serif-semibold-latin.woff2` | 43,796 | `e357ddc1a20d65f095719cd2e68dc10400a9945b5777391d2187907f8da2b759` |
| `libertinus-serif-semibold-ext.woff2` | 65,196 | `d8c76e1e7a6602e2900f769d9d59c2050d14b2f21f21f29ab330a8241a25a14f` |
| `libertinus-serif-bold-latin.woff2` | 43,136 | `22d9a97e20db75fff1c475361b0832c6068e50c7859b90da5a0e1501504199cc` |
| `libertinus-serif-bold-ext.woff2` | 69,928 | `e9376ecf4fc915e4a2f4f68e501faa8c07f286745c5a6df4d139d709eceffd34` |
| `triptych-sans-vf-latin.woff2` | 51,496 | `6a079eecc0a82398f5dc3f214628ba4265ed311e11b6dcfe06e22c3106adecec` |
| `triptych-sans-vf-ext.woff2` | 88,040 | `1367ee00c247d7dc9bf353751c03b385bcbbb1bdd0c82756a6ca1c5db4a38b23` |
| `triptych-marks.woff2` | 2,068 | `da07b45d0eac8c5c131b57edcad5c35339c093e11c2c09336e23f10c75fd2215` |
