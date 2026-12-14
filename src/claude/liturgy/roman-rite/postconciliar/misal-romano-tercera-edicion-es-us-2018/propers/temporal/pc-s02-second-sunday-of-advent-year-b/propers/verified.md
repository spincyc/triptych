# `PC-S02-B` — Target Composition Audit (Claude edition, es-US)

**Formula:** `PC-S02-B`, II Domingo de Adviento, ciclo B
**Canonical Missal owner:** [Second Sunday of Advent (es-US)](../../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-12, research stage (iteration 0) of the `proper-study` v22 production, run `d021b7e0f3afa090`; the study-text rows re-read on 2026-12-13 (research iteration 2 of that run, and research iteration 0 of run `afcf740e1cc0fab3`)
**Provider:** Anthropic Claude

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions.
The Missal formulary's witnesses, locators, incipits and variation check
belong to the owner and are not restated. The Lectionary witnesses, with their
hashes and page locators, are in [`research/context.md`](../research/context.md);
this record states what the research stage re-checked and found.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Sunday, cycle, occurrence, Lectionary no. 5 and every reading boundary | `research/context.md` (the 2026 and 2027 national calendars, the 1981 *Ordo lectionum Missae*, the *Notitiae* issue), not re-fetched at this stage except the 2002 Missal |
| Missal elements, order, rubrics | The owner. The research stage re-read the 2002 Latin in a fresh copy matched to `0b458944…` (physical pp. 87–88, 311, 370–371); nothing differs from the owner's table |
| Lectionary Latin | The *Nova Vulgata* (*Praenotanda* 119), re-fetched from the Holy See's site on 12 December 2026, each page byte-identical to its registered state: Isaiah (204,149 bytes), Psalms (269,126), 2 Peter (13,359), Mark (82,944), Luke (140,188), Baruch (31,177) |
| Older Latin and Greek | The tracked Clementine Vulgate at the same loci and Malachi 3:1; Swete's Septuagint at Psalm 84 |
| Spanish study text | The Torres Amat verse files, checked against six scan leaves fetched by IIIF on 12 December 2026 and against all nine leaves that carry a keyed extent, fetched again and read for italic type on 13 December 2026 (AI158 0050, 0190, 0191, 0196, 0281; AI159 0050, 0076, 0339, 0342), each matching the edition's scan-collation hash (`research/scope.md` section 6). Finding 6 rests on the nine. At Is 40, 10 the transcription omits «que» («Hé aquí que viene» in the print), found on 13 December 2026 |
| The Spanish *Leccionario* and *Misal* | The USCCB Spanish readings page for 6 December 2026 (`https://bible.usccb.org/es/bible/lecturas/120626.cfm`, SHA-256 `ea549b7471252933a0ab4f85bb2f88b9f90da95edb32ba2ff72770213adb0c69`) was subsequently verified during reconciliation: it prints CEM *Leccionarios I–III* (© 1987, 5.ª ed., 2004), n. 5, with the USCCB psalter copyright notice (Mexican psalter printed online; parishes may sing another authorized U.S. Spanish translation/antiphon of Sal 84 (85)). The printed territorial *Misal Romano* (confirmed 1 July 2016, `Prot. n. 170/14`; mandatory 2 December 2018) and printed *Leccionarios* remain unheld (`research/scope.md` sections 6 and 8) |

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Populus Sion, ecce Dominus veniet*; Cf. Is 30, 19. 30; its gladness of heart from 30, 29 (owner finding 4; finding 4 below) | required | Latin incipit and Spanish description only. The Torres Amat at Is 30, 19. 29-30 may stand as its identified source, labelled, never as the antiphon |
| 2 | `collect` | *Omnipotens et misericors Deus, in tui occursum Filii festinantes* | required | Latin incipit and Spanish description only |
| 3 | `first-reading` | Is 40, 1-5. 9-11; vv. 6-8 omitted | required | Torres Amat, labelled as study text; no *Leccionario* text |
| 4 | `responsorial-psalm` | Sal 84 (85), 9ab-10. 11-12. 13-14; R. (8) | required | Torres Amat at Sal 84, both numberings; the unsung lines marked; no Spanish composed for the response |
| 5 | `second-reading` | 2 Pe 3, 8-14 | required | Torres Amat |
| 6 | `acclamation` | Lc 3, 4. 6 | required | Torres Amat Lc 3, 4 and 3, 6 |
| 7 | `gospel` | Mc 1, 1-8 | required | Torres Amat |
| 8 | `prayer-over-offerings` | *Placare, Domine, quaesumus, nostrae precibus humilitatis et hostiis* | required | Latin incipit and Spanish description only |
| 9 | `preface` | *Praefatio I de Adventu*, *De duobus adventibus Christi* | required | Latin incipit and Spanish description only |
| 10 | `communion-antiphon` | *Ierusalem, surge et sta in excelso*; Bar 5, 5; 4, 36, printed without *Cf.*, adapted | required | Latin incipit and Spanish description only; Torres Amat Bar 5, 5 and 4, 36 as identified source |
| 11 | `prayer-after-communion` | *Repleti cibo spiritalis alimoniae* | required | Latin incipit and Spanish description only |
| 12 | `solemn-blessing` | *In Adventu*: three invocations and the Trinitarian blessing | optional | Latin incipit and Spanish description only |

No Spanish of the *Misal* or the *Leccionario* is reproduced anywhere in this
leaf (`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).

## Findings of this stage

1. **First reading against the *Nova Vulgata*.** The *Ordo*'s Latin of Is 40
   differs from the older Latin, which the Fathers and the Torres Amat follow,
   at points a study may lean on: *populum meum* (v. 1) for *popule meus*;
   *completa est militia eius, expiata est iniquitas* (v. 2) for *malitia …
   dimissa* (the Torres Amat's own note gives the Hebrew sense «milicia»);
   the desert placed in the command (v. 3); jussives (v. 4); the feminine
   herald (v. 9); present tenses (vv. 10–11). Verse 5 has no "salvation of
   God" in either Latin edition. Numbers agree in every witness.
2. **Psalm verse division.** In the *Nova Vulgata*, v. 9 has three lines and
   9ab ends with *et sanctos suos*; it has no *in me*. The Torres Amat's
   printed dash falls before «y á sus santos», so its first two members
   are not the *Ordo*'s 9ab. The Mexican psalter's division is unread. v. 14
   reads *ambulabit* in both Latin editions (Augustine's *praeibit* is the
   Septuagint's verb).
3. **Second reading.** The *Nova Vulgata* has *invenientur* at v. 10 and
   *properantes adventum diei Dei* at v. 12; the Clementine (and Augustine,
   and the Torres Amat) *exurentur* and *in adventum diei Domini*.
4. **The antiphons against the *Nova Vulgata*** (adds to owner finding 4,
   which compared the Clementine). Entrance: the antiphon's *Populus Sion* is
   the older Latin's nominative; the *Nova Vulgata* reads the vocative
   *popule Sion, qui habitas*. Communion: the antiphon's *surge* is the *Nova
   Vulgata*'s verb (the Clementine has *exsurge*) but its order (*Ierusalem*
   first) is not; its relative clause *quae veniet tibi a Deo tuo* matches
   neither edition (*quae a Deo tibi superventura est*; *a Deo tibi
   venientem*). Both remain adaptations.
5. **Gospel and acclamation.** Both Latin editions read *in Isaia propheta*
   at Mk 1, 2; the verse joins Mal 3, 1 to Is 40, 3. The *Nova Vulgata* has
   John *in deserto praedicans* (v. 4) where the Clementine has *baptizans, et
   praedicans*. The acclamation is Lc 3, 4 and 3, 6 without v. 5; its *salutare
   Dei* is Luke's (the Septuagint's), not the first reading's Latin.
6. **Study-text glosses.** The Torres Amat supplies italic words at every
   reading; those that carry interpretation (Is 30, 29 «de la Pascua»;
   Is 40, 5 «Dios … por los profetas»; Is 40, 10 «de la Redencion del
   mundo»; 2 Pe 3, 9 «el venir como Juez»; Mc 1, 4 «de la Judéa»; Lc 3, 6
   «enviado») must be omitted or marked when quoted. The complete
   verse-by-verse inventory of the italic additions, read on the scan
   leaves, is in the notes of the `ta-*` keys of `research/renderings.toml`;
   Is 30, 30 «majestuosa» is roman and is not an addition. At Is 40, 10 the
   transcription drops a word of the print, «que» («Hé aquí que viene»); a
   quotation follows the print.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| The three readings to the season | seasonal or ritual | *Praenotanda* 67 and 93 (`research/context.md`) |
| Gospel and acclamation to first reading | textual observation | Mk 1, 3 and Lc 3, 4-6 cite Is 40, 3-5 |
| Psalm to first reading | responsorial | GIRM 61; the shared *via* of Sal 84, 14 and Is 40, 3 is a textual observation |
| Psalm to Gospel | documented reception | Augustine, *En. in Ps.* 84.16, joins v. 14 to John's *Parate viam* |
| Acclamation to the day of 2 Pe 3 | documented reception | Gregory, Hom. 20.7, reads Lc 3, 6 of the judgment; Jerome on Is 40, 5 reads it of the Jordan |
| Second reading to Gospel | seasonal or ritual | No witness read joins them |
| Entrance antiphon to the patience of 2 Pe 3 | source-grounded synthesis | Through Jerome on Is 30, 18, the verse before the antiphon's source; the join is the study's |
| Collect to 2 Pe 3, 12 | editorial or AI proposal | Different verbs of haste (*festinantes*, *properantes*); no witness joins them |
| Every other join between the Missal's shared texts and the Year B readings | source-grounded synthesis or editorial or AI proposal | `research/interpretations.md` labels each |

## Branches

The reconciled liturgical-resolution table in `sections/85-resolucion-liturgica.tex` uses ten Spanish semantic branch IDs inside `\begin{branchtable}` (no unofficial English `Book of Blessings` / Advent-wreath proxy is carried in the reader-facing editions): `precedencia-calendario` (required; St. Nicholas optional memorial omitted), `acto-penitencial` (permitted; Sunday sprinkling rite), `gloria` (omitted), `lecturas-ciclo-b` (required; Year B Lectionary n. 5, full form only), `salmo-y-aclamacion` (permitted; Sal 84 (85), distinguishing the USCCB Mexican-psalter notice from OLM n. 93 common Advent psalms), `credo` (required), `cantos-propios` (permitted; Entrance, Offertory, Communion), `prefacio-y-plegaria` (required *Praefatio I de Adventu* with EP I, II, or III; EP IV excluded per IGMR 365d), `bendicion-solemne` (permitted; *In Adventu*), and `misas-excluidas` (not applicable; ritual/various-needs Masses and proper calendars excluded).

## Chronology

`research/chronology-inputs.toml` gives the twelve keys in order with the
es-US owner as `shared_owner`. The rows of `research/chronology.toml` and
`research/chronology-table.tex` (generated by `tools/tpt proper-chronology
record --write` and `annotations --presentation orientation-v4 --write` on
12 December 2026) were checked at this stage: Is 30, 19. 30 as adaptation
with 30, 29 as identified basis; Is 40, 1-5. 9-11; Sal 84, 9ab-10. 11-12.
13-14 (Vulgate numbering) with the response v. 8; 2 Pe 3, 8-14; Mc 1, 1-8
with its narrated-event row (John preaches at the Jordan); Bar 5, 5; 4, 36 as
adaptation; and the five composed texts each with a `non_scriptural_reason`
and no row.

The acclamation is keyed `acclamation`, which is not a Gospel-pericope key,
yet it receives a narrated-event row of its own (John preaches repentance at
the Jordan, A.D. 27–29). It is not produced by the Gospel-pericope rule. The
corpus's binding of `life-of-christ.john-begins-preaching` in
`src/sources/chronology/bindings.yaml` covers Luke 3:1-6 as well as Mark
1:1-8, so Luke 3:4 and 3:6 reach the event directly. The row is the corpus's
answer, and this stage did not change it. Whether an acclamation that quotes
the prophet inside Luke's narrative should carry that event row is a question
for the corpus's owners. The study should present the row as dating John's
preaching, which Luke's verses narrate, and not as dating the acclamation.

## Outstanding

The printed Mexican *Leccionario* and the printed U.S. Spanish *Misal Romano*
(confirmed 1 July 2016, `Prot. n. 170/14`; mandatory 2 December 2018) remain
unheld, and no copyrighted Spanish text of either book is reproduced. During
reconciliation the USCCB Spanish readings page for 6 December 2026
(`120626.cfm`, SHA-256 `ea549b7471252933a0ab4f85bb2f88b9f90da95edb32ba2ff72770213adb0c69`)
was verified for *Leccionario* n. 5, the Mexican responsorial psalter notice,
and proclaimed vocabulary alignment (*arrepentimiento*, *nos dé al Salvador*);
the documents cite the psalm and acclamation by *Leccionario* n. 5 and the
1981 *Ordo lectionum Missae* boundaries (Sal 84 (85), 9ab-10. 11-12. 13-14,
R. 8; Lc 3, 4. 6) and note that the printed territorial books were not held.
