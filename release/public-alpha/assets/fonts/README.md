# Triptych Site Editorial Webfonts

Self-hosted, subsetted SIL Open Font License 1.1 WOFF2 fonts served across every
public Triptych page through `release/public-alpha/assets/site.css` and
explicitly enumerated in `SITE_FONT_ASSETS` in `tools/public-alpha`. None of the
five upstream families declare a Reserved Font Name under SIL OFL 1.1. This
`README.md` is source provenance documentation and is not published as a site
asset.

## Families and Licences

1. **Cormorant** (`cormorant-{regular,italic,semibold}-latin.woff2`) — Display headings & wordmark (`--font-display`)
   - Upstream: Christian Thalmann & The Cormorant Project Authors (`Cormorant-{Regular,Italic,SemiBold}.ttf`, Version 3.609).
   - Licence: SIL Open Font License 1.1 (`OFL-Cormorant.txt`, SHA-256 `9134ca6996bd33ea2022e109f13f20e29dee1dcd8b2e8878aad576d2ca334e9f`). No Reserved Font Name.
   - OpenType features retained: `kern`, `liga`, `clig`, `smcp`, `c2sc`, `lnum`, `onum`.

2. **EB Garamond** (`ebgaramond-{regular,italic,medium,semibold,semibold-italic}-{latin,ext}.woff2`) — Reading prose, liturgy, Scripture, polytonic Greek, and native liturgical marks (`--font-text`, `--scripture`)
   - Upstream: The EB Garamond Project Authors (`EBGaramond-{Regular,Italic,Medium,SemiBold,SemiBoldItalic}.otf`, Version 1.001).
   - Licence: SIL Open Font License 1.1 (`OFL-EBGaramond.txt`, SHA-256 `c2adf027a438a2d0a2dfa16554503285b52d9bc5d2531077472d4f4b39e34751`). No Reserved Font Name.
   - OpenType features retained: `kern`, `liga`, `clig`, `smcp`, `c2sc`, `tnum`, `lnum`, `onum`, `pnum`, `sups`.
   - Core Latin slice includes `α` (`U+03B1`), `ω` (`U+03C9`), `℟` (`U+211F`), `℣` (`U+2123`), `❦` (`U+2766`), and `❧` (`U+2767`) so Home and Latin pages never fetch the lazy Greek/extended slice.

3. **Alegreya Sans** (`triptych-sans-{regular,italic,medium,bold}-{latin,ext}.woff2`, served as CSS family `"Triptych Sans"`) — Humanist interface controls, metadata, navigation, and tables (`--font-ui`)
   - Upstream: The Alegreya Sans Project Authors / Huerta Tipográfica (`AlegreyaSans-{Regular,Italic,Medium,Bold}.otf`, Version 2.007).
   - Licence: SIL Open Font License 1.1 (`OFL-AlegreyaSans.txt`, SHA-256 `29a7342ff8dd4366680afa4077c3ba730f0c7c306cdab20f9d51d272cd5705eb`). No Reserved Font Name.
   - OpenType features retained: `kern`, `liga`, `clig`, `tnum`, `lnum`, `pnum`.

4. **JuliaMono** (`triptych-mono-regular-latin.woff2` as `"Triptych Mono"`, plus `triptych-marks-ornaments.woff2` as `"Triptych Marks"`) — Monospace identifiers (`--font-mono`) and section ornaments (`✣ ✥ ✦ ✷ ❖`)
   - Upstream: The JuliaMono Project Authors (`JuliaMono-Regular.ttf`, Version 0.062).
   - Licence: SIL Open Font License 1.1 (`OFL-JuliaMono.txt`, SHA-256 `f1efb68bdfe38eaf2ad6af76900c63a2176155b593b499736e40fcd200398afc`). No Reserved Font Name.
   - Ornament marks retained: `U+2723` (✣), `U+2725` (✥), `U+2726` (✦), `U+2737` (✷), `U+2756` (❖).

5. **Junicode** (`triptych-marks-liturgical.woff2`, served as `"Triptych Marks"`) — Liturgical symbols (`☧ ✠`)
   - Upstream: Peter S. Baker (`Junicode-Regular.otf`, TeX Live distribution).
   - Licence: SIL Open Font License 1.1 (`OFL-Junicode.txt`, SHA-256 `6078ed582d53a416f761fd2fdeb384320b69191bf316234c21aabe71e2416822`). No Reserved Font Name.
   - Symbols retained: `U+2627` (☧), `U+2720` (✠).

## Subsetting Recipe

All twenty-four WOFF2 files are generated deterministically with `libharfbuzz-subset`
(HarfBuzz `15.2.0`) followed by `woff2_compress`:

- Retained OpenType `name` IDs: `0, 1, 2, 3, 4, 5, 6, 10, 13, 14, 16, 17`.
- Display / UI / Mono core Latin `unicode-range`: `U+0020-007E, U+00A0-017F, U+2010-2027, U+2030-2044, U+2190-2193`.
- EB Garamond core Latin `unicode-range`: core Latin plus `U+03B1, U+03C9, U+211F, U+2123, U+2766-2767`.
- Lazy extended Latin + Polytonic Greek `unicode-range`: `U+0180-024F, U+0300-03FF, U+1E00-1FFF, U+2070-209F, U+2100-214F` (disjoint from core glyphs in EB Garamond).

## Verified Output Digests (HarfBuzz 15.2.0 + woff2_compress)

| File | Bytes | SHA-256 |
| --- | --: | --- |
| `cormorant-regular-latin.woff2` | 45,516 | `5f9710b8c8d377089504d3df8671323cf850efedd907f511a23881a2792eb0af` |
| `cormorant-italic-latin.woff2` | 39,400 | `af245381a6fd8f3d587cd5ae949700c490d45aa6b54beede82d92f3287f7af93` |
| `cormorant-semibold-latin.woff2` | 44,704 | `617bb82dd6b6ec8c6fd0ec2405bd009909d5f9e922df552e58ed85b30e2eeeab` |
| `ebgaramond-regular-latin.woff2` | 47,688 | `e931e233d0aa73c2a1e7c6e049363c8ecc80d08230b00679fee89995a67f7931` |
| `ebgaramond-regular-ext.woff2` | 48,952 | `ce887d59cfc74b719707edd7784137b93b871b9880157e48309de1e849266314` |
| `ebgaramond-italic-latin.woff2` | 52,608 | `55e33c8b4495156640e66a4e3cae7666586ba6e24343fb1c5408a64ae30a6877` |
| `ebgaramond-italic-ext.woff2` | 51,180 | `419379deb2456f957b45503c6a6b80f1bccb588ea022346e35a8a630f23d5d0a` |
| `ebgaramond-medium-latin.woff2` | 62,204 | `b987aaad4dae2aad2c9a1d3bf2e2bb7b4a062ad1ee2b8089719dd9709693031d` |
| `ebgaramond-medium-ext.woff2` | 72,848 | `13e26c0b19f021bcb07a2917109d6f6a8ef6b15fcb231ef235ce4abbc3b02469` |
| `ebgaramond-semibold-latin.woff2` | 62,944 | `1a3ea8fdf9a13a45dcf460d4eba870687ba8f465530554923a01b455849fb9db` |
| `ebgaramond-semibold-ext.woff2` | 71,884 | `aa3199e2a59038b1b195364702a02af6ca6e1b9b8a47225c607e8f1633fd6861` |
| `ebgaramond-semibold-italic-latin.woff2` | 64,972 | `803b92aadcf18323fbc08e2b51a4d5aa66aad8c42342807cc1c8b9978bfef42c` |
| `ebgaramond-semibold-italic-ext.woff2` | 67,960 | `a09f3879f0ceeb0f3ac5b04edff987d184059e21085e535b30abaddf054508f3` |
| `triptych-sans-regular-latin.woff2` | 28,324 | `aed2df8c5652a5cb46c22910032dc5cbf551050e177ca8a37132c9cb62f546ce` |
| `triptych-sans-regular-ext.woff2` | 36,316 | `175c3c9d34b44d7dac134e7f2346f2270a0da3f76f2586051a52152a41ebb941` |
| `triptych-sans-italic-latin.woff2` | 28,312 | `2aad889d146c1f3c12a9ae35b58c5a9b998ca8adb2d8ea322ec4d7dd8a41289c` |
| `triptych-sans-italic-ext.woff2` | 36,664 | `88d21a01eb6b86dfab896f6bfcbd74eacb2d85bc8bfb2a58f28e29386e584bc7` |
| `triptych-sans-medium-latin.woff2` | 28,720 | `4a35745a4fdba54a3dc6987106ec1226f5f90e77b145fdff66db8b87e17835ca` |
| `triptych-sans-medium-ext.woff2` | 36,648 | `8aa32c5b068298c424fe87a4679b218ca50df7f8bd8f1a77805cb07f353a65a7` |
| `triptych-sans-bold-latin.woff2` | 29,064 | `97f946a85b5625f2780068a66dcfbe5344213803d1ccff497e169521d590c76f` |
| `triptych-sans-bold-ext.woff2` | 36,948 | `b52e6e0de874cfa70c562163bf0555447bed2a0a6de6685f6504f0581d2e33ee` |
| `triptych-mono-regular-latin.woff2` | 31,364 | `0861242c378ef0236f0d79dd65a73a0e395f2ad9b7f973e684972694854e7ac3` |
| `triptych-marks-liturgical.woff2` | 1,284 | `9acfd9fbe5944d3bcf3abdaf8a9be1ef284de25bcb61a4027819af753425f5a8` |
| `triptych-marks-ornaments.woff2` | 3,532 | `7c12540bc5498588fcab505e402fcb1f6d810bce160a91a966d040ea7f2ec8bc` |
