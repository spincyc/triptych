# La historia de la salvación

## Independent reading, 16 December 2026

A reader independent of the translation read the three levels, omissions,
precedents, twelve periods, 365 titles and 155 notes in
[`es-US/narrative-spine.yaml`](../../../src/sources/reading-plans/es-US/narrative-spine.yaml).
The review also covered both pages under `src/web/browser/es/scripture/`
and the calendar instructions in `tools/public-alpha`. The reader compared
the English plan and consulted the
[Torres Amat text](../../../src/sources/bibles/torres-amat/chapters/).
The line numbers below refer to the Spanish draft before corrections.
The independent review covered the copy. Build and browser checks were
conducted separately.

## Corrections to the Spanish text

| Draft line | Finding and resolution |
| --- | --- |
| 65 | The returning exiles completed the Temple before Ezra arrived. The summary now distinguishes that work, Nehemiah's walls and Ezra's reading of the Law (Ezra 6:14–16 and 7:6). |
| 68 | Judas sent the collection to Jerusalem for a sacrifice to be offered there (2 Maccabees 12:43). |
| 111 | The Roman Canon recalls the offering of Melchizedek. Hebrews explains his priesthood (Hebrews 7:1–3, 15–17). |
| 130 | Abraham acquired the field with the cave (Genesis 23:17–20). |
| 171 | Judah offered to stay behind as a slave in Benjamin's place (Genesis 44:33). |
| 407 | The note now cites Mark 2:25–27 for the saying about the Sabbath alongside Luke 6:3–4 on the bread. |
| 780 | The note follows the Holy Family back from Egypt to complete the Exodus parallel (Matthew 2:15, 19–21). |

The corresponding English notes retain their earlier wording. These
corrections do not change the readings or their dates.

## Voice and teaching

- **Jargon and internal language.** The reader found the plan free of
  production language. The label at `src/web/browser/scripture/track.js`
  line 975 became «Nota de lectura» because some notes explain names and
  numbering. The calendar table now says «Aplicación» (`tools/public-alpha`
  line 8462).
- **Defensive hedging.** The reader found no staged objections or apologetic
  qualifications to remove.
- **Catholic voice.** The revised notes identify John leaping for joy at
  the Visitation and Mary as the ark (428), name the canticles of Zechariah
  and Simeon (768, 777) and connect blood and water with the Eucharist
  and baptism (875).
- **Teaching and cadence.** Each psalm in the pair at 301 has its own
  sentence. The notes distinguish the two men called Tobías (625, Tobit 1:9),
  explain the mother's appeal to creation and resurrection (752, 2 Maccabees
  7:22–23, 28–29), give the decision on circumcision (918, Acts 15:1–29)
  and connect Peter's preaching of the Resurrection with Psalm 15 and
  the cornerstone with Psalm 117 (958, Acts 2:25–32 and Psalm 117:22).
  Separate paragraphs now preserve the divisions in the omissions
  (17–31) on screen and in print. The explanation allows for parallel
  Gospel readings such as 333 and 335.

## Print spot checks

`tools/tpt print-document build` compiled the three Torres Amat volumes
with pdfTeX 1.40.29. Chromium 159 displayed the cover, a two-column reading
at a period boundary and the closing appendix with its colophon. Those
pages showed no visible clipping, collisions or missing accents.
`tools/tpt pdf-review` could not determine available memory in this
environment. The visual inspection extends only to the pages listed.

| Volume | Page inspected | PDF SHA-256 |
| --- | --- | --- |
| Hitos | 1 of 41 | `753abdb709aab830f0398d313f646f04b1631944662411aba5b8d49e30b52f9a` |
| La historia | 45 of 100 | `2ae9751b8d20cd1ec43b10e4f4594396eb27b546a0cad79b9626a6461f8a2544` |
| El relato completo | 322 of 322 | `e999b23551f6697ea306fe37e4881fef0b4024fe3a50716250e4606f412fce52` |

SHA-256 identities for the shared inputs are
`9329c4001c35db35ec1dba6b9933e7f46079ef73a121040d5cd3182f40cca2e7`
for the template in `tools/typeset-bible`,
`baba7003c8e6cb3e7191a803ec038fd4cafc2c2620ee721a6b8ce570ab349f47`
for the plan and
`9bbc0b88b7a062de1e4e64cdaab9c638f773b63530f24d70b6bddfd13f482727`
for the Spanish text. The verses come from the Torres Amat chapters in
the same revision.
