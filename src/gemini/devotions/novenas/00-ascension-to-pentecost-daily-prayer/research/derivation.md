# Derivation Audit: The First Novena: From Ascension to Pentecost — Daily Prayer Book

- **Companion leaf:** `src/gemini/devotions/novenas/00-ascension-to-pentecost-daily-prayer/`
- **Canonical owner:** `src/gemini/devotions/novenas/00-ascension-to-pentecost/`
- **Document kind and type:** `novena-companion` / `novena-v1` (`title-page = "companion"`)
- **Generation provenance:** Inherited (`\AIInheritedGenerationMetadata{devotions/novenas/00-ascension-to-pentecost}`)
- **Reviewed date:** `2026-11-28`

## Single-Owner Mechanical Derivation Proof

This Daily Prayer Book holds zero local `prayers/` directory and defines zero adapted, condensed, or alternate prayer texts. Every single vocal prayer rendered in the companion is imported verbatim by LaTeX `\input` directly from the canonical prayer fragments owned by `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/`. All biblical, historical, patristic, theological, calendar, indulgence, and bibliographic exposition remains solely in the full guide; the companion carries only minimal executable recitation cues and a terminal `Scope and Status` notice pointing back to the full guide.

## Exact 1-to-1 Mapping Table

| Companion Location | Rendered Role | Exact Canonical Source Imported | Text Identity |
| --- | --- | --- | --- |
| Title page | Companion title block (`\recitationcompaniontitle`) | `src/gemini/devotions/novenas/shared/recitation-companion-format.tex` + `src/common/document-types/novena-v1/title-page/companion.tex` | Shared mechanical template |
| `sections/01-order-and-common-prayers.tex` | Common order notice & 6-step recitation rubric | Companion minimal executable rubric (`\recitationcompanionnotice`) | No independent exposition |
| `sections/01-order-and-common-prayers.tex` | Common prayers (Sign of Cross, Invocation, Versicle, `Gloria Patri`) printed once | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/daily-invocation.tex` | Exact `\input` verbatim identity |
| `sections/01-order-and-common-prayers.tex` | Daily Hymn (`Veni, Creator Spiritus`) printed once | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/veni-creator.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{1}`) | Day 1 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-01-ascension-promise.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{2}`) | Day 2 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-02-upper-room-mary.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{3}`) | Day 3 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-03-sincere-service.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{4}`) | Day 4 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-04-purification-protection.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{5}`) | Day 5 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-05-inspiration-guidance.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{6}`) | Day 6 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-06-wisdom-providence.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{7}`) | Day 7 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-07-inward-dew-fruits.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{8}`) | Day 8 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-08-unity-church.tex` | Exact `\input` verbatim identity |
| `sections/02-nine-days.tex` (`\recitationday{9}`) | Day 9 proper prayer | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-09-vigil-splendor.tex` | Exact `\input` verbatim identity |
| `sections/03-pentecost-sequence-and-feast-collect.tex` | Pentecost Sequence (`Veni, Sancte Spiritus`) | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/veni-sancte.tex` | Exact `\input` verbatim identity |
| `sections/03-pentecost-sequence-and-feast-collect.tex` | Collect of Pentecost Sunday | `src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/pentecost-sunday-collect.tex` | Exact `\input` verbatim identity |
| `appendices/90-scope-and-status.tex` | Terminal scope and non-approval notice | Points to `00-ascension-to-pentecost` for Scripture, meditation, calendar, indulgences, and bibliography | No independent theology or calendar essay |

## Dependencies and Validation

- **Manifest dependencies (`publication.toml`):** Declares `source-bindings` (`research/source-bindings.toml`), `daily-prayers` (`src/gemini/devotions/novenas/00-ascension-to-pentecost/prayers/day-*.tex`), and `common-prayers` (`daily-invocation.tex`, `veni-creator.tex`, `veni-sancte.tex`, `pentecost-sunday-collect.tex`).
- **Schema and structural verification:** Checked by `tools/document-schema check --phase content --document gemini/devotions/novenas/00-ascension-to-pentecost-daily-prayer`, verifying exact 1–9 `\recitationday` order, once-only import of all nine canonical proper prayers, zero local prayer fragments, and inherited generation provenance.
- **Cold-review disposition (`2026-11-28`):** Following the independent cold review recorded in `00-ascension-to-pentecost/research/cold-review.md`, this companion mechanically inherits the updated single-witness `daily-invocation.tex`, the harmonized `: Qui tecum` Latin conclusion punctuation and `Rubricae generales XVII, nn. 115–116 (p. XIX)` captions on the canonical Missal prayer fragments, updates `appendices/90-scope-and-status.tex` (`"source citations"`), and adds the corresponding verified vocal-prayer bindings (Lasance Ordinary pp. 756–757, Lasance Pentecost acclamation p. 599, Mame 1922 Ordinary p. 278, 1962 *Rubricae generales* nn. 115–116, and 1910 *Raccolta* no. 42 p. 32) to `research/source-bindings.toml`.
