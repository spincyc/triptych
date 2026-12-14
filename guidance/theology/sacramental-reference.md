# Sacramental Reference Works

This profile governs the canonical treatise at
`src/<provider>/theology/sacraments/` (and for U.S. Spanish,
`src/<provider>/theology/es-us/sacraments/` under
[language paths](../repository.md#language-paths), cataloged in
`es/library/faith.md`), its mechanically derived at-a-glance companion
(`theology/sacraments-at-a-glance` / `theology/es-us/sacraments-at-a-glance`),
and their shared fragments.

Declare each leaf's document type and its ordered sections in
`publication.toml` under [document schemas](../document-schemas.md). One-page
summaries and physical table fit remain [print-export gates](../../docs/printing.md).
The treatise's `main.tex` is generated from the `theology-reference-v1`
[document type](../document-schemas.md#document-types); change its `[document]`
table or `format.tex`, never the entrypoint. The companion's entrypoint stays
hand-written: it has no title page, contents or study frame, and it declares
its inherited provenance before its first imported fragment.

## Governing priorities

1. Keep one authoritative theological source in the treatise.
2. Enter the continuous sacramental treatment or usable retrieval content
   immediately after title and contents.
3. Preserve sacrament-specific distinctions beside the sacrament they govern.
4. Put the work-wide corpus, metaphysical vocabulary, method, jurisdictions, and
   qualifications in terminal apparatus.
5. Validate every affected consumer after a canonical fragment changes.

## Treatise and source ownership

The treatise owns `fragments/`, `sections/`, `summaries/`,
`summary-preamble.tex`, and generation metadata. Companions and ritual-Mass
appendices import them directly and keep no editable theological copies. A
substantive correction begins in the treatise and its research record.

Every sacrament receives full ontological and teleological exposition across
Sacred Scripture, the Fathers of the Church, St.\ Thomas Aquinas (*Summa
Theologiae* III and *Supplementum*), the ecumenical councils (Fourth Lateran,
Florence, Trent, Vatican II), the modern Magisterium, Eastern and Western
liturgical rites, and Latin and Eastern canon law (`CIC` 1983 and `CCEO` 1990):
identify matter or quasi-matter, form, subject, minister, intermediate reality
(*res et sacramentum*), proper grace, effect, and the formal, relational, or
substantial change involved. Distinguish primary proper, intrinsic secondary,
contingent, and ultimate ends where applicable. Never confuse Eucharistic
transubstantiation with the determining words or with a change of accidents.

**Scholarly depth and extent floor (all languages, web-primary and print
alike):** The canonical treatise is a comprehensive theological reference —
typically **35,000–45,000 words** across every language, never a skeletal
15,000–18,000-word abridgement. Spanish (`es-US`) editions follow
[Natural, authentically Catholic Spanish prose (es-US)](../editorial.md#natural-authentically-catholic-spanish-prose-es-us),
ground exposition in direct primary-source quotations (`spanishwitness` backed
by `research/renderings.toml` or documented primary-source Spanish/Latin
witnesses — never English-mediated patristic translations), prefer Spanish or
original-language primary links and editions for Spanish readers, and preserve
all required CC BY-SA or third-party attributions.

The treatise begins with continuous theology and keeps chapter-specific tables
with their chapters. `References` (`Referencias` in Spanish) immediately
precedes the terminal appendices. Those appendices begin with `Scope, Terms,
and Qualifications`, including the corpus, source hierarchy, method, authority
and jurisdiction, lexicon, global limits, rights, and review state; then give
the master matrix, one **five-column initiation table covering all twenty-four
Catholic Churches *sui iuris*** (Tradition, Church *sui iuris*, Juridical
status, Infant/adult sequence, and Chrismation minister and liturgical
discipline — matching the full English reference depth; earlier three-column
Spanish tables are tolerated only as legacy until upgraded), and seven
structurally consistent one-page summaries in canonical order. Generation
metadata is last. Define an indispensable term briefly at first use, but do not
front-load the complete lexicon.

## At-a-glance companion

The companion contains exactly the imported master matrix, lexicon, seven
summaries, and initiation table, in that retrieval order, with no independent
theological prose. Because its fixed landscape matrices, lexicon, and
one-page-per-sacrament print sheets carry its retrieval design,
`sacraments-at-a-glance` follows the **`ineligible` fixed-layout print
discipline** in `web-edition.toml` (`eligibility = "ineligible"`,
`basis = "wide-matrix"`, `blocking_constructs = ["landscape"]`) across every
language — matching the English companion's print-only publication path rather
than reflowing the companion into a separate HTML web page. Its local metadata
contains its own timestamp followed by
`\AIInheritedGenerationMetadata{theology/sacraments}` (or
`theology/es-us/sacraments` for Spanish); it displays the local timestamp once
and no duplicate model-provenance block. Independent prose ends this exception
and requires an independent source audit and metadata record. The catalog names
the treatise and inherited provenance.

## Profile gate

The universal voice, plain-prose, pedagogical, and blind-reader cold-review
rules in `guidance/editorial.md` (including § "Natural, authentically Catholic
Spanish prose (es-US)" for Spanish leaves) apply to both the treatise and the
at-a-glance companion, including expanding or visibly keying abbreviations
(`ST`, `CCC`/`CEC`, `CIC`, `CCEO`, `OE`, `DS`) on the opening sheet
(`full-matrix`) of `sacraments-at-a-glance` so the independent print companion
is self-contained on page 1. After a shared change, validate the treatise,
at-a-glance companion, and every ritual guide importing an affected summary.
Confirm source identity, full depth and five-column 24-Church initiation table
coverage, contents and appendix destinations, readable tables, one provenance
display, `ineligible` print discipline on the companion, and agreement between
every summary and its full treatment. For a requested print export, also verify
the one-page summary boundaries and inspect every exported page.
