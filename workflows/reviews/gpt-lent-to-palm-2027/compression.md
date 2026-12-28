# Native TeX delivery, 27 December 2026

## Comparing the same editions

The comparison used the local site from `8346b4ae31`. The two samples
held the same 955 publication bundles, their source packs and separate
binary files, 115 runtime packs, four compressed engine files and
`runtime.json`. The tar streams used sorted paths below `native-tex/`
and fixed header metadata. Level 6 gzip compressed each stream.

| Measure | Previous | Revised | Reduction |
| --- | ---: | ---: | ---: |
| Files | 2,218 | 2,157 | 61 |
| Bytes on disk | 85,034,262 | 78,307,239 | 6,727,023 |
| Compressed bytes | 82,979,837 | 76,576,556 | 6,403,281 |

The comparison recovered all 156,034 virtual file entries, the 955 render
identities and 5,489 runtime lookups. Of the 2,956 distinct package bodies,
138 retained their deferred loading. The engines and font groups matched.

## What changed

Each edition used 55 requests for common packs. Grouping files under
`src/common/` by path across subdirectories reduced that count to five
and included eleven more files that previously needed separate requests.
The catalog reuses compression results for identical ordered sets of
contents. Packages needed at startup are grouped by lookup format, byte
length and digest. Each lookup retains its path. The source packs and
runtime now use the [same pinned encoder](../../../scripts/_gzip_packs.py).

The source packaging trial for 100 editions used 4.02–4.08 CPU seconds,
up from 3.24–3.27. The runtime compressor buffers one uncompressed group
or engine at a time, at most 28,566,176 bytes in this sample.

The focused checks passed 76 Python tests and 57 JavaScript tests.
They include reconstruction, damaged or missing package data and the
[existing rule for delivery of raw files](../../../guidance/web-data.md#native-print-pages-and-source-bundles).

## Whole site on 28 December

The local Pages artifact at `4aae214ddb` includes the new publications
and the work integrated from the main branch. The [previous local
site](../gpt-winter-handbooks-2026-12-26/maintenance.md) was built
at `8346b4ae31`. The two sites differ in content. The comparison of
the same 955 editions above isolates the effect of the packaging change.

| Measure | Previous site | Current site | Hard limit | Remaining |
| --- | ---: | ---: | ---: | ---: |
| Uncompressed bytes | 840,950,015 | 850,883,180 | 900,000,000 | 49,116,820 |
| Compressed archive in bytes | 570,328,053 | 573,251,582 | 600,000,000 | 26,748,418 |
| Files | 13,716 | 14,052 | 20,000 | 5,948 |
| Largest file in bytes | 11,344,835 | 10,689,968 | 20,000,000 | 9,310,032 |

The [Pages budget check](../../../.github/scripts/check-pages-artifact-budget.py)
passed with four warnings. All four measures exceed the advisory
thresholds. The largest file is a native TeX transport. The manifest
and checksum file occupy 1,890,836 and 1,962,638 bytes respectively,
each below five million bytes. The 14,051 entries in `SHA256SUMS`
matched the files on disk. No threshold changed for this comparison.
