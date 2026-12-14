# Formula Dispositions — Misal Romano, Tercera Edición, Spanish (United States, 2018)

**Established:** 2026-12-13 · **Provider:** Google Gemini
**Specific additions:** `PC-S01-B`, `PC-S02-B`, and `PC-S03-B` evaluated 2026-12-13.

This record states, target by target, how Gemini's `es-US` edition-locale disposes of the stable registry's Proper-of-Time formulas. It may qualify a target but may not add, rename, renumber, or split a key. Dispositions are added as targets are evaluated; the absence of a row means the target is **unassessed**.

## Adopted stable-registry structure

The stable registry's 184 baseline Proper-of-Time targets, its three conditional Scrutiny Ritual Mass keys, its `PC-R` replacement matrix, and its six deterministic weekday fallbacks are adopted without alteration. `PC-T01` Evening Mass of the Lord's Supper and `PC-T02` Celebration of the Lord's Passion are adopted as two additional, not-yet-evaluated targets. `PC-T03` Easter Vigil is adopted as an identity alias for the existing `PC-S17-A-VIGIL`, `PC-S17-B-VIGIL`, and `PC-S17-C-VIGIL` targets and adds no target or owner. The three `PC-G` General Calendar solemnity targets, `PC-G01-ABC`, `PC-G02-ABC` and `PC-G03-ABC`, are adopted as identities and none is evaluated. The registry's English celebration names identify the targets; a Spanish leaf's reader-facing name follows the [registry README](README.md#celebration-names). The registry's Lectionary arithmetic for `PC-S28`–`PC-S59` has not been checked against this edition's Leccionario; each evaluated row must check its own number.

## Evaluated targets

Each evaluated row names the target's one canonical owner under this edition-locale, at the stable registry's fixed path `../temporal/shared/formularies/<required-slug-stem>/propers/verified.md`.

| Formula key | Full publication slug | Lectionary | Disposition | Qualification |
| --- | --- | ---: | --- | --- |
| `PC-S01-B` | `pc-s01-first-sunday-of-advent-year-b` | 2 | Adopted (`2026-12-13`); canonical owner [`pc-s01-first-sunday-of-advent`](../temporal/shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md) | U.S. Spanish *Misal Romano* altar-book collation and liturgical-text reproduction permission outstanding; Mexican *Leccionario* responsorial psalm caveat retained; Isaías 64:2b (OLM / USCCB Spanish) vs. 64:2 (U.S. English) recorded. |
| `PC-S02-B` | `pc-s02-second-sunday-of-advent-year-b` | 5 | Adopted (`2026-12-13`); canonical owner [`pc-s02-second-sunday-of-advent`](../temporal/shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md) | U.S. Spanish *Misal Romano* altar-book collation and liturgical-text reproduction permission outstanding; Mexican *Leccionario* responsorial psalm caveat retained. |
| `PC-S03-B` | `pc-s03-third-sunday-of-advent-year-b` | 8 | Adopted (`2026-12-13`); canonical owner [`pc-s03-third-sunday-of-advent`](../temporal/shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md) | U.S. Spanish *Misal Romano* altar-book collation and liturgical-text reproduction permission outstanding; Mexican *Leccionario* responsorial psalm (Magnificat, Lc 1, 46-54) caveat retained. |

## Edition-level notes affecting future dispositions

- **Misal Romano not held.** No copy of the altar book is held or registered (acquisition audit row `misal-romano-spanish-us-2018`). A disposition can therefore rest on the Latin base, the national calendar and the *Ordo lectionum Missae*, but never on collated Spanish wording. Each row states that the Spanish altar-book collation and liturgical-text permission are outstanding.
- **Reported edition differences, not collated.** The USCCB's January–February 2018 Newsletter reports that the United States Proper-of-Time adaptations remain those already confirmed. It also reports that the Spanish book adds a Ritual Mass for First Communion, and two appendices the English edition lacks: Masses for the patronal feasts of Spanish-speaking countries, and the Blessing of Oils. None of these has been collated, so none adds or changes a target here. Any that would change a target's shape stops publication until this record lists the exact keys, slugs, positions and counts.
- **Leccionario.** Readings follow the Mexican *Leccionarios* I–III as the USCCB publishes them in Spanish, without their text (see the [registry README](README.md)). The USCCB's Spanish pages warn that their responsorial psalms are Mexico's and that a parish may use another text. A row records the psalm by locus and keeps that caution. Each run checks the USCCB Spanish readings page for its target date and records any pericope-boundary divergence against the *Ordo* or English Lectionary (such as Isaiah 64:2b vs. 64:2 on `PC-S01-B`) rather than silently harmonizing them.
- `PC-R08` (All Souls) is **unresolved** in this edition, as in the English one. No `PC-R08` key is instantiated and none is inferred.
- No `PC-W` identity may be assigned until the stable registry publishes a weekday inventory and slug grammar.

## Unassessed classes

All Proper-of-Time targets; `PC-T01` and `PC-T02`; all three conditional Scrutiny Ritual Mass targets; the complete `PC-R` replacement matrix; `PC-G01-ABC`, `PC-G02-ABC` and `PC-G03-ABC`; and all six weekday fallback targets. Each remains open, and none is recorded as absent from the edition. `PC-T03` is assessed only as the stable alias described above.
