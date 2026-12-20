# Independent Cold Review & Remediation Log

- **Document:** `liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent` (`en-US`, Google Gemini)
- **Liturgical occasion:** Fourth Sunday of Advent (*Dominica quarta Adventus*, I classis), Sunday, 20 December 2026 (1962 *Missale Romanum*)
- **Review date:** 2026-12-14
- **Initial cold-review verdict:** `BLOCKING REMEDIATIONS REQUIRED` (6 blocking findings `B1`–`B6`, 11 minor polish items)
- **Remediation date:** 2026-12-14
- **Post-remediation disposition:** All 6 blocking findings (`B1`–`B6`) and all 11 minor polish items resolved cleanly; all three PDFs rebuilt and all preflight, schema, component, metadata, identity, and web-edition checks re-verified at exit 0.

---

## Blocking Findings (`B1`–`B6`) and Dispositions

### B1 — Missing CC BY-SA 3.0 / CC BY-SA 4.0 and CC0 1.0 electronic-edition attributions in `References`
- **Finding:** Six bound electronic witnesses carrying Creative Commons or CC0 attribution/license metadata lacked explicit electronic-edition credits, URLs, and license strings in reader-facing `References` lists (`sections/10-references.tex`, `sections/15-concise-apparatus.tex`, and `sections/21-homily-note.tex`).
- **Resolution:** Added concise book-style electronic-edition credits using `\sourceurl{...}{...}` and exact license strings across every edition citing each witness:
  - St. Gregory the Great, *Homiliae in Evangelia*: Latin Wikisource (`https://la.wikisource.org/wiki/Homiliarum_in_Evangelia`), contributor Mizardellorsa, **CC BY-SA 3.0** (`https://creativecommons.org/licenses/by-sa/3.0/`) — updated in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex`.
  - St. Augustine, *In Ioannis Evangelium Tractatus*: Sophia Scriptura (`https://sophiascriptura.com/fathers/augustine-tractatus-ioannem/`), **CC BY-SA 4.0** (`https://creativecommons.org/licenses/by-sa/4.0/`) — updated in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex`.
  - St. Jerome, *Commentarii in Isaiam*: Book III credited to Latin Wikisource contributors (after Corpus Corporum and Migne 1845, rev. 229788; **CC BY-SA 4.0**) in `10-references.tex` and `15-concise-apparatus.tex`; Books XI and XIII credited via Sophia Scriptura (`https://sophiascriptura.com/fathers/jerome-commentarii-isaiam/`, **CC BY-SA 4.0**) in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex`.
  - St. John Chrysostom, PG 61 Greek: Sophia Scriptura (`https://sophiascriptura.com/fathers/chrysostom-hom-1-corinthios/`), **CC0 1.0** (`https://creativecommons.org/publicdomain/zero/1.0/`) — updated in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex`.
  - St. Cyril of Alexandria, PG 70 Greek: Sophia Scriptura (`https://sophiascriptura.com/fathers/cyril-alexandria-commentarius-isaiam/`), **CC0 1.0** — updated in `10-references.tex` and `15-concise-apparatus.tex` (not cited in homily).
  - Cornelius a Lapide, *Commentarius in Isaiam*: `farant/lapide` (`https://github.com/farant/lapide`), **CC0 1.0** — updated in `10-references.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex`.

### B2 — Inline biblical date contradicting `research/chronology.toml`
- **Finding:** `sections/03-detailed-commentary.tex:62` printed `ca. 735--734 B.C.` for Isaiah 7:14, contradicting the corpus chronology (`735–732 B.C.`) in `research/chronology.toml` and `generated/scriptural-date-location.tex`.
- **Resolution:** Removed the hardcoded inline date in `sections/03-detailed-commentary.tex` and linked directly to `\hyperref[sec:date-location]{\work{Scriptural Date and Location}}`.

### B3 — Textual-fidelity alterations in quoted Latin and Douay–Rheims Scripture
- **Finding:** (a) `sections/05-lane-faithful-stewardship.tex:30` printed `etsi suspiciones cohibere non possumus` where bound Migne PL 35 Tractate XC § 2 reads `etsi suspiciones intelligere non possumus` (and St. Thomas *ST* II-II, q. 60, a. 3 quotes the variant `evitare`, "avoid"); (b) `sections/03-detailed-commentary.tex:12` paraphrased/altered Ps. 18 [19]:6 instead of quoting Challoner Douay–Rheims verbatim.
- **Resolution:** (a) Updated `sections/05-lane-faithful-stewardship.tex` to quote the exact bound PL 35 Latin (`etsi suspiciones intelligere non possumus, quia homines sumus` and `judicia tamen, id est, definitas firmasque sententias cohibere debemus`), explicitly noting St. Thomas's *ST* II-II, q. 60, a. 3 variant `evitare` ("we cannot avoid suspicions"); (b) Updated `sections/03-detailed-commentary.tex` to quote Ps. 18 [19]:6 verbatim from Challoner Douay–Rheims (`21-psalms.tsv`): `"He hath set his tabernacle in the sun: and he as a bridegroom coming out of his bridechamber, Hath rejoiced as a giant to run the way:"`.

### B4 — Unsupported compiler-intent claim
- **Finding:** `sections/03-detailed-commentary.tex:50` stated `"That liturgical join is deeply intentional in its theological effect."`
- **Resolution:** Removed the claim of compiler intent and stated directly what the united Offertory chant does at the altar.

### B5 — Internal audit, pipeline, digitization, and manifest vocabulary leaking into reader prose
- **Finding:** Audit/pipeline phrasing appeared in `sections/07-lane-vacant-sunday-sacrament.tex` (`checked Migne heading`), `sections/15-concise-apparatus.tex` (`carried by`, `element-by-element commentary`), `sections/09-scope.tex` (`local page-image facsimile`, `fresh visual re-inspection`, `1962 liturgical inventories`), `sections/21-homily-note.tex` (`registered`, `page-image collation`, unexpanded `U.S.C.`), and `sections/02-appointed-text.tex` (`prints the Clementine Vulgate text word-for-word`, `normalized to 1962 consonantal i`).
- **Resolution:** Replaced every instance with plain book-language descriptions (`title in Migne`, `rest primarily on`, `proper-by-proper commentary`, `follows the Clementine Vulgate without textual change`, `printed with 1962 consonantal i`, `U.S. copyright law (17 U.S.C. § 103(b))`, and clean edition-level provenance prose in `09-scope.tex` and `21-homily-note.tex`).

### B6 — Plain-prose register, closing element roll-calls, AI jargon, and homily craft
- **Finding:** Closing proper roll-calls in `06` and `05` (and lighter sweeps in `04` and `07`); banned text-as-agent `answers`/`answering` (`03:36`, `04:18`, `05:40`); lectern imperatives `Notice` and `Mark how` (`03:10`, `20:3`, `20:11`); second-wave AI jargon (`horizon(s)`, `weaves`/`braids`, `luminous`, `with surgical precision`, `with matchless tenderness`, `radiant`); and ten-proper guided-tour cues plus four stacked closing assignments in `sections/20-homily.tex`.
- **Resolution:**
  - Deleted the closing roll-call paragraphs in `sections/05-lane-faithful-stewardship.tex` and `sections/06-lane-virginal-dew-emmanuel.tex` (ending each on its strongest patristic/scholastic conclusion) and tightened the closings of `sections/04-lane-straightening-the-way.tex` and `sections/07-lane-vacant-sunday-sacrament.tex`.
  - Replaced all text-as-agent `answers`/`answering`, all lectern imperatives (`Notice`, `Mark how`), and every flagged AI cliché across `01`, `03`, `04`, `05`, `06`, `13`, `14`, and `20`.
  - Revised `sections/20-homily.tex` to remove every guided-tour liturgical cue, integrate the Gradual, Offertory, Secret, Communion, and Postcommunion organically into the preaching arc, and conclude with **one** concrete, text-earned pastoral invitation (stepping down from rash judgment, bringing hindering sins to confession, and receiving Emmanuel with a quiet, lowly heart). Verified spoken length: **1,468 spoken words** (10.9–11.7 min at 125–135 wpm), updated in `sections/21-homily-note.tex`.

---

## Minor Polish Items (1–11) and Dispositions

1. **Gregory *Homilia XX* range (`21-homily-note.tex`):** Aligned to `§§ 1--7, PL 76, cols. 1159--1165`.
2. **Jerome Book XIII PL 24 column:** Added `col. 534` in `10-references.tex`, `14-concise-commentary.tex`, `15-concise-apparatus.tex`, and `21-homily-note.tex`.
3. **Augustine Ps. 144 citations (`07`, `10-references.tex`):** Narrowed to `§§ 16--18` (and `§ 16` at `07:40`), matching bound `144.16-18`.
4. **Bernard *Super Missus Est* Homily III range (`06`, `10`, `21`):** Narrowed to `§§ 1--5` consistently across all three editions.
5. **`research/context.md:43, 45` Latin word order:** Corrected Secret and Postcommunion incipits to `quǽsumus, Dómine` matching the 1962 typical Missal.
6. **`research/source-bindings.toml:23` Secret column:** Corrected `p. 15 R / PDF p. 96 R` to `p. 15 L / PDF p. 96 L` and resynced `binding_sha256` in `research/source-dispositions.toml`.
7. **Postcommunion `Jesum` / `Iesum` consistency:** Harmonized `sections/02-appointed-text.tex:115` and `propers/verified.md:107` to the exact 1962 typical page-image reading `Jesum` with an explicit note in `propers/verified.md`.
8. **Stray comma in Is. 7:14 quotes (`01`, `03`, `06`, `13`):** Removed comma after `bear a son` across all four locations to match Challoner `27-isaias.tsv` verbatim (`bear a son and his name shall be called Emmanuel`).
9. **Homily Offertory quote (`20-homily.tex`):** Replaced the spliced `"Hail, Mary..."` quotation with two distinct verbatim Douay–Rheims quotations of Gabriel (Luke 1:28) and Elizabeth (Luke 1:42), updated in `21-homily-note.tex`.
10. **Negative search bound in Concise apparatus (`15-concise-apparatus.tex`):** Dropped the negative bound sentence on St. Thomas's unconsulted 1 Corinthians lectures from the Concise apparatus while retaining it in `09-scope.tex` and `research/scope.md`.
11. **Concise Study tightening (`13`–`15`):** Tightened repetition across `14-concise-commentary.tex` and `15-concise-apparatus.tex` to accommodate the full CC BY-SA / CC0 reference attributions cleanly while maintaining exact `interpretive-pagination-v1` page assignments (pp. 1, 2, 3–4, 5+) and target total length (10–12 pages).
