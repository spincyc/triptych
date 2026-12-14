# Ecclesiastical Latin — Source and Content Audit

## Audit object

- **Audit date:** 2026-07-22.
- **Object:** the redesigned self-paced Ecclesiastical Latin course: three
  course companions, twenty-two substantial trunk packets, eight advanced
  poetry packets, and four cumulative self-review companions.
- **Claim:** an internally audited working curriculum centered on direct
  reading of the 1962 *Missale Romanum* and broad Latin competence. It is not a
  critical edition, official liturgical book, or independently certified
  grammar.

The redesign retains the forty-six stable trunk lesson IDs and all 184 prose
worksheet IDs while changing their publication scale and instructional
context. It adds ordinary connected Latin, an authentic prose ladder, four
complete Missal formularies, a controlled 598-lexeme memory system, thirty-two
poetry worksheets, and a separate eight-packet poetry branch. Prompts,
passages, glosses, memory sheets, reference material, and models needed for the
ordinary course work are printed in the curriculum bundle.

## Source hierarchy

1. The 1962 Vatican typical edition controls received Missal wording,
   boundaries, headings, and printed locators.
2. Identified public-domain scholarly editions and their page images control
   the new classical, patristic, medieval, and poetic excerpts.
3. The 1914 Hetzenauer Clementine Vulgate controls biblical comparison where
   the record identifies it; Missal and Vulgate wording are never silently
   harmonized.
4. Searchable transcriptions, OCR, and indices are finding aids. A page image
   controls when the record says a text was visually checked.
5. Project-composed Latin is marked P. It may teach grammar, narrative,
   imitation, or collation method but is never attributed to an ancient,
   patristic, scholastic, or liturgical source.

The stable evidence vocabulary is U (unverified lead), L (located), T
(transcribed), and V (visually verified). P and R distinguish project from
received wording; they do not replace verification state.

## Newly verified connected corpus

The connected-reader layer now moves through ordinary P narrative and
exposition into verified R excerpts. Exact editions, page-image locators,
normalizations, and rights notes are in `authentic-source-ladder.md` and
`poetry-branch-map.md`.

| Stratum | Stable IDs and loci | State |
|---|---|---|
| Classical prose | CAES-DUPONTET1900, *Bellum Gallicum* 1.1.1; CIC-FALCONER1923, *Laelius* 6.20 | V |
| Patristic prose | HIER-CSEL54, *Epistula* 22.30.4; AUG-CSEL33, *Confessiones* 1.1.1 three complete opening sentences through *donec requiescat in te* and 10.27.38 explicitly bounded after *quaerebam*; AMB-KRAB1857, *De officiis* 1.11.38 | V |
| Scholastic prose | THOM-LEON4, *Summa theologiae* I, q.1, a.1, complete corpus opening sentence; canonical Leonine passage shared by M19, M21, M22, and EL-REVIEW-IV | V |
| Biblical prose | VULG-HETZ1914-MT8.23-27, canonical Hetzenauer 1914 Clementine Vulgate Mt. 8:23–27 complete storm narrative in M22 and EL-REVIEW-IV; bounded Mt. 8:23 phrase in M08 | V |
| Classical poetry | PHAED-POST1919, Phaedrus Book 1 Prologue 1–2 and 1.1.1–6; VERG-HEND1891, *Aeneid* 1.1–4; OVID-OWEN1885, *Tristia* 1.1.1–2; HOR-WICKGAR1912, *Carmina* 1.11 | V |
| Missal poetry | MR62-FORM-PENT, Pentecost Sequence | V |

Every English rendering in these readers is a new project translation. Prose
orders, decompressions, scansion displays, comparison sets, and imitation
models are labeled as project analysis. The branch does not quote candidate
Prudentius, Sedulius, Fortunatus, or Ambrosian hymn passages whose exact pages
have not yet been checked.

The canonical THOM-LEON4 transcription preserves the source comma after
*salutem*. The shared course macro omits that comma under its declared
punctuation normalization; it is received normalized text rather than a
diplomatic reproduction of the Leonine page.

## Complete 1962 Missal corpus

Four full Proper dossiers are transcribed from visually checked pages of the
identified 1962 Missal:

| Stable ID | Formulary | Printed pages | State |
|---|---|---:|---|
| MR62-FORM-ADV1 | First Sunday of Advent | 1–2 | V |
| MR62-FORM-PENT | Pentecost | 356–358 | V |
| MR62-FORM-XII-PENT | Twelfth Sunday after Pentecost | 392–393 | V |
| MR62-FORM-XXIII-PENT | Twenty-third Sunday after Pentecost | 416–417 | V |

The M18 packet prints all four. The first pair develops the sustained-reading
method; the second pair provides fresh cumulative transfer. The Missal-reading
and advanced self-review companions reuse these fixed complete texts, so their
answers do not depend on selecting or obtaining an outside Missal. The
Pentecost Sequence also introduces poetry in the common trunk before formal
prosody becomes its own branch.

M17 additionally prints two fresh First-Advent selections from
MR62-FORM-ADV1 and a visually checked Sanctoral/Common comparison:
MR62-SANC-POLYCARP against MR62-COM-MARTYR-BISHOP-1-POST. Their exact proper
name / `N.` difference and differing conclusion boundaries remain visible.

## Inherited source audit and corrections

The inherited teaching and worksheet corpus contained valuable comprehensive
grammar but lacked exact loci for most rules and many short received phrases.
The owner passage inventory therefore preserves each stable occurrence and its
actual state instead of treating familiarity as verification. Much of that
legacy short-passage bank remains L pending page-image collation.

High-confidence internal corrections retained in the redesigned sources
include:

| Family | Correction retained |
|---|---|
| morphology | completed or qualified comparative, pronoun, vocative, perfect-ending, participle, gerundive, gender, tense, and voice statements |
| syntax | replaced `ex +` ablative as a genitive example; separated subject from actor; corrected locative, impersonal, finite-clause, and relative-clause diagnostics |
| late and liturgical usage | identifies the received construction before making a diachronic or source-language claim |
| Missal text | corrected the Common-of-a-Martyr source and restored *atque Pontificis*; restored *advenientis* in the Pentecost text |
| Canon boundary | visually verifies MR62-CANON-TEIGITUR through *cultoribus* at local evidence PDF p. 382 and distinguishes that complete prayer sentence from adapted III.31.1, which omits the mediator phrase and stops after *illibata* |
| Augustine excerpt boundaries | M12 now marks its stopping point after *quaerebam* with an editorial ellipsis instead of false terminal punctuation; M20 now prints three complete opening sentences through *donec requiescat in te* and analyzes their linkage without calling the sequence one Augustine period |
| poetic analysis | supplies the complete iambic-senarius frame and substitutions from Bennett §370.1–2; treats *conflixere* as an alternative inherited perfect ending rather than syncope; corrects the greater-Asclepiadean working scheme to three choriambic sequences from visually checked Allen–Greenough §§625.6 and 626.8; replaces unsupported lexical-stress ledgers with quantity, grammar, syllable-count, line-grouping, and written-ending records; and restores all sixteen forms in the P6 imperative chain, including four occurrences each of *veni* and *da* |
| verbal nouns | identifies *praeveniendo* as an inflected ablative gerund |
| source and allusion work | requires exact comparison, allows a negative result, and distinguishes project collation simulations from historical witnesses |

These corrections are internal philological review, not proof that every rule
has been independently locus-audited. Bennett, Allen–Greenough, Lewis–Short,
and Du Cange remain appropriate comparison layers under the edition manifest,
but the inherited manuscript did not record a rule-by-rule chain to them.

## Memory and self-contained boundary

The memory registry has 598 controlled lexemes, 81 grammar facts, and thirty
packet sets. It prints citation form, working gloss, morphology, usage or
government, reading strand, recurrence lists, reconstruction, composition,
and answer models. Project lexical glosses whose exact external dictionary
locus remains open are identified as such; the course does not convert an
internal working lexicon into a critical lexicon claim.

The reference companion renders the complete controlled Reading Lexicon as an
internal lookup source. Every packet prints its own new and returning memory
material. Cumulative reviews print their Latin, comparison sets, and relevant
reader sources. Ordinary progress through the course therefore does not
depend on a separate hand missal, commercial dictionary, parser, anthology,
classroom handout, or source-selection procedure.

The poetry packets likewise print the evidence their tasks require. P1 now
prints the verified Phaedrus prologue locus behind *versibus senariis*; P4
prints the complete working scheme; P6 prints its complete Sequence and
Virgil comparison; and P7 reprints Phaedrus, Virgil, Horace, and the complete
Sequence. The Sequence's analytical three-member lineation is declared as
course apparatus, not received typography or a pronunciation claim.

“Self-contained” does not mean source-independent. Edition and passage records
remain necessary to verify received wording, attribution, and the distinction
between source and project Latin.

## Provenance and rights boundary

The shared grammar and worksheet manuscript derives from the Telos project
identified in `scope.md` and `edition-manifest.md`. It arrived without a local
project-specific license or passage-level source audit. Prior authorizations
applied to named exact PDF bytes of earlier publication sets; at this audit's
22 July cutoff they did not authorize the substantively redesigned source
edition or its new PDF hashes. The separate 23 July 2026 exact-byte exception
now release-clears only the exact 37 installed hashes recorded in the
production manifest; it does not license the donor source or extracted
received wording.

The listed classical, patristic, scholastic, and poetry editions are
public-domain print editions in the United States as recorded. Focused Latin
excerpts and new project translations are used; scan files are verification
witnesses and are not vendored. The Missal wording, rubrics, chants, hymns, and
formularies are not relicensed by Triptych. `edition-manifest.md` records the
known work-specific distribution boundary.

## Production and review boundary

The source and rendered structure gates confirm the exact thirty-packet
registry, all 216 worksheet IDs, the three course companions, four cumulative
self-reviews with nine forms, selector and shell order, and Makefile discovery.
All thirty-seven installed PDFs built cleanly; the metadata, source, and
rendered-structure gates passed; the final logs were clean; and all 2,068 pages
were accounted for in exact raster review. The exact installed counts, hashes,
mirror verification, and page-review method belong in `production-manifest.md`.

That completed internal production review does not prove every Latin judgment,
received wording, source relationship, pedagogical decision, or rights basis,
and it is not independent specialist or ecclesiastical review. This audit did
not itself authorize installation, commit, distribution, integration, push,
deployment, or publication. The separate 23 July 2026 instruction
release-clears only the exact installed PDF bytes and reserves its distinct
integration and publication authority to the primary session after the
recorded gates; it supplies no missing rights analysis or review.

## Foundations grammar checks

On 13 December 2026 the first four lessons were checked against the
[editions recorded for this review](edition-manifest.md#foundations-witnesses-checked-on-13-december-2026).

- Bennett §§10–19 and 20–25 distinguish inflection, gender, noun types,
  stems and endings. Section 17.3 matters for the learner's shortcut.
  The **working stem** here is what remains when the course ending is
  removed from a genitive singular. It is a way to form the paradigm,
  with no claim about a historical stem vowel. Only the third of the
  first three declensions uses *-is* for this step.
- Bennett §§28–29, 32, 34–41 cover third-declension stems, neuters and
  variation. Compare the mixed pattern in §40.1e for *civitas* with
  the ablative variation for *navis* in §41.4. The packet records
  alternative forms when several answers are defensible in its spelling.
- Bennett §25.3–4 and Allen–Greenough §49 anchor the exceptional second
  declension forms. Bennett's classical limit on singular address for
  *deus* cannot settle the use at Mass. The Gloria on Missal PDF p. 300
  supplies the actual address *Domine Deus*. The Sanctus on PDF p. 365
  supplies plural *cæli* with *pleni*.
- Bennett §§63, 84, 89, 93–100, 112 and 121 supply adjective, pronoun
  and verb comparisons. The course lists the supine *visum* as the
  fourth principal part of *video*. Bennett's *visus* supplies the same
  base. The unmarked vowel lengths in the packets make the conjugation
  information in a verb entry important.
- For the clause and case work compare Bennett §§141–143, 163–175,
  182, 187, 198, 203, 222, 228, 234, 250 and 254–255. The reader gives
  *domum* as a destination and supplies the meaning of *sub vesperum*
  before asking for the retelling. No general treatment of the fourth
  declension or the syntax of time is assumed.

The two ordinary readers retain their original Latin and class P. The
[page checks](passage-inventory.md#foundations-page-checks) cover the
received excerpts separately. No later worksheet or parallel biblical
witness inherits a page check merely by sharing a phrase.
