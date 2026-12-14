# Postconciliar Proper Guides

This delta profile governs source-first guides to the textual variable parts of an identified postconciliar Roman-rite celebration. Follow [the universal editorial standard](../editorial.md) and [repository rules](../repository.md) first. Use [the stable proper registry](postconciliar-propers-registry.md) for permanent identities, keys, slugs, ordering, counts, owners, and occurrence grammar; use the selected edition-locale's `propers/registry/` records for adoption, dispositions, and dated occurrence results; use [calendar computation](calendar-computation.md) for every cycle letter, weekday numeral, Ordinary Time week number, and movable date. The Missal, Lectionary, ritual books, calendar, and approved chant sources identified by the manifest control the actual target.

## Governing priorities

New and substantially revised guides use the
[three-document contract](propers-three-documents.md) and `proper-study`
workflow. It owns schema 2's presentation and pagination, including the restored
first four pages of its 10–12-page concise study, and replaces the older
two-document membership. The edition, identity, occurrence,
branch, source-owner, language, and rights rules below still apply; schema-1
guides retain the older presentation.

The per-leaf `publication.toml` follows
[document schemas](../document-schemas.md), which derives the leaf's component or
legacy contract from its `proper-components.toml` without converting it. Existing TeX, source owners, and typed
records remain canonical. Physical-page and PDF requirements below govern
[optional print exports](../../docs/printing.md); source/HTML publication uses
the declared source and evidence review closure. PDF labels below name print
variants, not required site artifacts.

Apply these priorities in order:

1. **Identify the instance.** Fix the edition, language, territory, calendar, date when needed, formula key or other governing identity, source owner, cycle, form, ritual context, and branch universe before drafting.
2. **Collate the complete target.** Verify every appointed and permitted textual unit against the identified books; never combine editions, territories, cycles, calendars, or option paths into a synthetic formulary.
3. **Preserve source roles.** Keep the reusable Missal or Ritual Mass owner distinct from the cycle- or occurrence-specific leaf; keep verified text, documented history and reception, source-grounded synthesis, and editorial proposal distinct.
4. **Serve the reader's flow.** Open with the textual inventory and synthesis, in the [reader-facing order](#reader-facing-order). Put resolution mechanics and all work-wide edition, jurisdiction, chronology, geography, search, rights, limitation, currentness, and review apparatus in the terminal appendices.
5. **Fail closed.** Do not infer a key, slug, cycle split, edition disposition, occurrence, textual option, or local enactment. Record unresolved states in the tracked records and qualify only the claims they affect.

## Identity, registry, and ownership

**This collection is closed.** The maintainer bounded it at the set already
published on 2026-07-25; the registry's identities stay complete and permanent,
but an identity with no guide is the normal state and not a target. See
[the production plan](propers-production-plan.md) for the boundary and for how
to derive what each provider has actually published.

Under a provider branch, a publishable leaf lives at:

`src/<provider>/liturgy/roman-rite/postconciliar/<edition-locale>/propers/<calendar-family>/<full-publication-slug>/`

Use `temporal` for `PC-S` and `PC-T` leaves and `general-calendar` for `PC-R` and `PC-G` leaves. The stable registry controls the fixed source-owner paths, the `PC-T03` Easter Vigil alias, and reserved `PC-W` namespace. Each edition-locale owns a non-publishable `propers/registry/` directory containing:

- an index naming the governing editions, territory, records, and currentness;
- formula dispositions that adopt, qualify, or leave unresolved the stable registry targets; and
- dated occurrence records when a civil date is resolved.

An edition record may add only a directly collated, expressly documented edition delta. If an `ABC` target proves materially cycle-dependent, or another approved adaptation changes the target shape, stop publication until the edition record lists the exact replacement keys, slugs, positions, and adjusted counts. An unresolved edition expansion contributes no invented key or count.

The shared owner keeps the reusable edition-specific Missal or Ritual Mass audit, provenance, rights status, and any lawful fragment. The leaf keeps the formula composition, Lectionary and branch audit, research, generation metadata, and declared output entrypoints. It references or imports exactly one canonical formulary owner, names that owner in the manifest and in its own audit, and never becomes a second owner: it must not duplicate protected owner wording, and it must not restate the owner's edition evidence, locators, checksums, variation audit, element boundaries, or analytic summaries in its own words. The stable registry fixes the owner path for every parent and makes the Ordinary Time owner computable from the parent number; create the owner before the leaf that consumes it, and let all three cycle leaves under one parent share it.

Every external owner, shared fragment, and edition registry record that controls an output is an explicit source dependency. Declare it in the publication source graph and preserve the corresponding print-build dependency. A source change requires validation and review of every affected consumer; a format-only change follows the separate print-template review scope. An undeclared owner is a dependency defect even where the leaf reads correctly.

### Commons recovery evidence

`src/sources/inventories/postconciliar-sanctoral-commons-v1.toml` is the
durable recovery of Common directions already present on dated calendar
records. It is an inventory, not a resolver input: no row creates a
`takes_from` or `common_from` edge, chooses among alternatives, or establishes
the target Missal's formulary body. An *Ordo lectionum Missae* heading governs
the reading provision only. A direction recovered from the ICEL Antiphonary
governs antiphons only, because that excerpt carries no orations and is not a
ritual edition. A historical antecedent flagged as wrong-edition evidence
never becomes evidence for the target postconciliar Missal.

Keep one row per singular dated Mass key, including same-date celebrations as
separate rows. Preserve the exact heading, artifact and printed-page locator,
entry number, alternatives, and sub-selection stated by the owning evidence;
do not derive a Common from the saint's title. Refresh the inventory whenever
those calendar notes or directions change, and leave every row fail-closed
until a source with authority for the exact target-Missal relation has been
read. The inventory is deliberately absent from public projections.

## Required tracked records

Every publishable leaf contains:

```text
<full-publication-slug>/
  main.tex
  generation-metadata.tex
  instance/
    manifest.md
  propers/
    verified.md
  research/
    scope.md
```

Each shared owner named by the registry is a non-publishable source directory:

```text
<owner>/
  propers/
    verified.md
```

Add a focused finding aid beside it only where the evidence rules require one. An owner has no `main.tex`, `generation-metadata.tex`, `web-edition.toml`, PDF mirror, or catalog entry, and no reader-facing apparatus; it is a source of record, not a publication.

`instance/manifest.md` is the authoritative identity and resolution record. It names the stable and edition registries, permanent parent and formula key when assigned, full slug, canonical owner, editions, language, territory, calendars, as-of date, rank, cycle, form, occurrence, ritual context, branch universe, resolved selections, and unresolved choices.

The owner's `propers/verified.md` verifies the reusable formulary, rubrics, elements, editions, locators, provenance, rights, variants, discrepancies, and collation date. The leaf's `propers/verified.md` verifies the target composition: registry identity, owner, complete ordered textual-unit inventory, Lectionary boundaries, chant layers, semantic branches, source locators, rights dispositions, resolutions, discrepancies, and collation date.

`research/scope.md` preserves the operational scholarship audit displaced from the publication: biblical and liturgical contexts, historical judgments, direct and illuminating reception, languages and corpora searched, material disagreement, negative results, material rejected and unresolved leads, claim and branch limits, source roles, rights boundaries, and review performed or outstanding. It is not a diary or chain-of-thought record.

## Published text and English

### Component architecture

The component architecture here supersedes the older two-leaf packaging
language below while existing pilots are migrated. New and substantially
revised guides use one canonical leaf and provider-neutral
`proper-components.toml`. The bare ID produces the complete research source output and
sole full HTML edition. A mechanical `-synthesis` companion uses the same
source and owns no prose, audit record, or web declaration.

The manifest assigns stable lowercase kebab-case keys to every textual unit
and records ordered components, mode membership, dependencies, element
bindings, and component-scoped references. Each synthesis relation joins at
least two element keys and declares controlled evidence classes. No component
included in one mode may depend on a component omitted from that mode.

The two editions differ in which components they contain, never in the order
those components appear. Sequence is stated once, in [Reader-facing
order](#reader-facing-order) below; this paragraph states membership only and
lists components in that order rather than establishing one.

The research edition contains every component: pages 1 and 2; exactly two
pages of `The Propers: Themes and Movement`; the element-by-element `The
Propers: Detailed Commentary`, carrying the bounded reception sweep for each
textual unit; every lawfully reproducible appointed text; the unbounded
`Source-Grounded Synthesis Across the Propers`; `The Propers: Notable and
Quotable`; the unbounded `The Propers: Interpretive Possibilities`; and
terminal apparatus. The synthesis companion omits exactly two of them — the
element-by-element commentary and the appointed text — and puts nothing in
their place. It remains subject to the copyright limits below.

Because rights prevent this canonical edition from reproducing every
controlling appointed text in full, its catalog label is `Research PDF`;
the companion is `Synthesis PDF`. `Full PDF` is reserved for a canonical
edition whose texts are actually complete.

Mark the brief synthesis with
`triptych:brief-synthesis:start`,
`triptych:brief-synthesis:end`, and
`triptych:brief-synthesis:next`. After the build settles,
`tools/tpt check-proper-components --aux` must find those markers on pages N,
N+1, and N+2. Page breaks without that validation do not meet the exact
two-page requirement.

The rights position for optional print-export PDFs is narrower than it is for the
site's live display. The ICEL English of the Roman Missal is under copyright;
ICEL's standing permission is limited to a qualifying no-fee noncommercial
Internet site and expressly grants no license for another form of publication.
It therefore is not reproduced in these PDFs. Lectionary text is controlled
separately by CCD and is not reproduced either. Nor is any Bible translation
under copyright — the Knox, Jerusalem and New Jerusalem, RSV and NRSV, NABRE,
and the Grail psalms are all excluded.
A guide may cite a locus, describe what a text says, and quote the short
phrase an argument actually turns on; it may not stand in for the book.

Within that bound:

- Scriptural pericopes and antiphons are given in the Douay–Rheims
  (Challoner), which is public domain. Because the reader will hear a
  different translation at Mass, every leaf carries a standing notice —
  in the terminal scope appendix and again where scripture first appears
  — stating plainly that the English printed is a public-domain study
  translation and is **not** the text proclaimed in the celebration, and
  naming the Lectionary as the controlling English.
- Orations get their Latin incipit from the *editio typica* and a
  description of what the prayer asks. Do not supply a rendering of the
  project's own, and do not paraphrase the ICEL text closely enough to
  reconstruct it.

Do not copy a live-page acknowledgement into the PDF and infer that it expands
the permission. For a future qualifying web display of excerpts, ICEL currently
prescribes `Excerpts from the English translation of The Roman Missal © 2010,
International Commission on English in the Liturgy Corporation. All rights
reserved.` That notice is necessary where applicable but does not clear a PDF,
a public data bundle, USCCB-specific material, or CCD/Lectionary text.

Where this leaves an element without English, say so in that element's
own place rather than in a general disclaimer. An honest gap is a
finding; a quiet substitution is a defect.

## Published text in Spanish (es-US)

The maintainer's decision of 12 December 2026 (recorded with its
authorizations in [the production plan](propers-production-plan.md)) opened the
first editions in a language other than English. This section owns the
postconciliar Spanish (`es-US`) conventions and the shared Spanish quotation
and preflight mechanics; universal Spanish prose, anti-AI-jargon, and
anti-secular-apologetics rules live in
[Natural, authentically Catholic Spanish prose (es-US)](../editorial.md#natural-authentically-catholic-spanish-prose-es-us),
and 1962-specific Spanish conventions live in
[Published text in Spanish (es-US)](roman-1962-propers.md#published-text-in-spanish-es-us).
The rest of this profile and the
[three-document contract](propers-three-documents.md) — including its
full substantive depth and extent floors across web-primary and print editions
alike — apply unchanged. A leaf's
language is never inferred here: `release/site-languages.toml`, read through
`scripts/_site_languages.py`, decides it from the edition-locale (or declared
`unqualified_collections` infix), and
`proper-study` v22 derives it into the run (`workflows/OPERATOR.md`).

**The books and the assembly.** The edition-locale
`misal-romano-tercera-edicion-es-us-2018` governs a leaf by the *Misal Romano,
tercera edición* for the dioceses of the United States (© 2014 USCCB–CEM;
mandatory from 2 December 2018), the Mexican *Leccionario* as it is used in
the United States (no United States Spanish *Leccionario* exists), and the
United States calendar. The reader is a U.S. Hispanic Catholic; the homily
speaks to a U.S. Hispanic adult parish assembly, and every document addresses
its readers as *ustedes*, never in *vosotros* forms.

**The relation to the English edition.** A Spanish leaf is the same
provider's study of the same identity as its counterpart under
`roman-missal-third-edition-en-us-2011` (`scripts/_site_languages.py
counterpart`). That is its only relation to another leaf:

- its research may read the counterpart's research records as leads, each
  locus re-verified, through a tracked handoff dossier whose generated part
  `python3 scripts/_proper_study.py handoff` derives (the counterpart's
  records pinned by digest, its section architecture, and a claim skeleton of
  interpretation keys, claims, loci and quotation slots);
- it keeps the counterpart's section architecture — the same component keys
  and kinds in the same regions and order, the same interpretations and
  element keys — so that the two languages share one layout. The content,
  artifact and publication gates refuse a departure; file names, headings and
  every sentence are the Spanish edition's own;
- its three documents are written natively in Spanish from the research and
  from Spanish or original-language sources. Its authors never read or
  paraphrase the counterpart's sections, and nothing in it is a translation of
  the English prose.

**Text control and rights.** Orations of the *Misal Romano* are given by
their Latin incipit from the *editio typica* and a Spanish description of what
they ask; no Spanish text of the *Misal* is printed or closely paraphrased
(the USCCB states that permission to post the liturgical texts online is
typically not granted). The *Leccionario* text is not reproduced. Readings are
cited by their *Leccionario* number and boundaries, with a link to the USCCB's
Spanish readings page for the date
(`https://bible.usccb.org/es/bible/lecturas/MMDDYY.cfm`). The Scripture study
text is the Torres Amat Bible (the 1883–84 Barcelona printing, through the
registered Emendatio CC0 transcription); where Scripture first appears and in
the scope appendix a standing notice says that it is a public-domain study
text, not the text proclaimed at Mass, and names the *Leccionario* as the
controlling Spanish. No text for vocal prayer is composed or translated
([editorial standard](../editorial.md#rights-quotation-and-received-prayer)).

**Quotations.** Every quotation is from an identified Spanish witness or is
the study's own labelled rendering from the original language, under the
[editorial standard's rendering rule](../editorial.md#rights-quotation-and-received-prayer)
(never an English-mediated translation of a Father, saint, or council, and
never omitted in favor of thin summary).
Seek the published Spanish translation first: for magisterial texts the Holy
See's and USCCB's Spanish (the *Catecismo de la Iglesia Católica*, the Second
Vatican Council, encyclicals, the *Instrucción General del Misal Romano*
[IGMR — USCCB U.S. Spanish title, headed *Ordenación General del Misal Romano*
(OGMR) on the Holy See's 2003 Spanish web page; see
`src/sources/inventories/liturgical-terms-es-us-v1.toml`], the *Directorio
homilético*); for
the Fathers, Aquinas and other authors, an identified published Spanish
translation that research has registered, else the study's own rendering from
the registered Latin, Greek or Hebrew witness. `research/renderings.toml`
records every quotation's key, witness, locus, language and voice
(`published-translation`, `own-rendering` with its original witness and
language, or `scripture-study-text`), and every block quotation is a
`spanishwitness` environment naming its key. An own rendering is the study's
Spanish: where its original addresses hearers in the plural it says
*ustedes*, and `spanish-verb-forms` reads it. A published translation and
Scripture keep their own forms, Torres Amat's *vosotros* included. Prefer
Spanish or original-language primary URLs and editions for Spanish readers,
and preserve every required third-party or CC BY-SA attribution.

**Style.** These defaults are recorded for the maintainer to change: RAE
orthography; « » quotation marks, with “ ” nested and ‘ ’ inside those;
Spanish book names and abbreviations and the Spanish liturgical citation
style (*Is 63, 16b-17. 19b; 64, 2b-7*); psalms cited with both numberings and
the system named, as *Sal 79 (80)*; the Sunday's title as the *Títulos
litúrgicos* list appended to the USCCB calendar for that liturgical year prints
it; the Spanish names of
the parts of the Mass in `src/sources/inventories/liturgical-terms-es-us-v1.toml`;
`\section*{Referencias}` for the used-reference list; and the four senses
labelled, in order, `Literal`, `Alegórico`, `Moral` and `Anagógico`, as the
Spanish text of the Catechism names them (CEC 115-117), which the component
check requires of an es-US leaf.

**Gates and review.** The content preflights add `spanish-verb-forms`,
`english-leakage`, `citation-format` and `quotation-sources` for a Spanish
leaf, and the English-only screens either test the Spanish form or say that
they do not apply. Every cold review adds native-Spanish criteria
([Natural, authentically Catholic Spanish prose (es-US)](../editorial.md#natural-authentically-catholic-spanish-prose-es-us)
and `workflows/fragments/proper-study/review-es.md`): doctrine,
authentically Catholic insider voice (zero secular-audience apologetics), zero
Spanish AI jargon or audit/process leaks, quotation and attribution integrity,
U.S. Hispanic register, whether the prose sounds translated, *vosotros* forms,
English leakage, false friends, citation style, and full depth/extent parity
across web-primary and print releases alike. A native Spanish-speaking priest
reads the published pages; his reading is not a gate of any kind, and what he
finds enters a later revision run. The family catalog of a Spanish leaf is
`es/library/novus-ordo-liturgy.md`, whose cycle cell reads
`Año B: [Estudio completo](…) · [Síntesis](…) · [Homilía](…)`.

**Print.** The document type derives the publication language from the
identity. For es-US it inputs `common/propers-language-es-us` after the shared
formats, and that file sets the following in Spanish:

- the table heads and the contents title;
- the rights colophon (`\TriptychSetLanguage{es-US}`, defined in
  `common/preamble`);
- the revision label.

The label reads `Última revisión · Last revised (UTC):`. It keeps the English
phrase because the rendered-PDF revision check finds the derived stamp by
that phrase.

The generated Scriptural Date and Location page prints its own fixed text in
Spanish and says that the table rows and their evidence stay in English. The
rows, the chronology table's heads and the evidence come from the shared
chronology corpus, which has no Spanish labels yet.

The web edition's language-switched chrome, shared Spanish rights notice, and
bilingual revision label follow
[web-editions.md](../web-editions.md#publication-reading-interface).

pdfLaTeX sets the Spanish under T1 and UTF-8. It does not use babel, because
babel is not established in all three pinned toolchains, so the Spanish is
hyphenated with the format's default patterns. A Spanish hyphenation choice is
a recorded follow-up.

## Research and claim discipline

New `proper-study` runs follow the [three-document profile's version-15
reusable-source handoff](propers-three-documents.md#research-before-interpretation),
including its historical compatibility boundary.

Read every selected passage in its complete literary context. Distinguish composition, first audience, and narrated event; preserve traditional attribution, modern judgment, disagreement, and uncertainty without silent harmonization. Seek direct patristic or saintly exegesis before later doctrinal or liturgical illumination, and record material negative results rather than inventing a witness.

Maintain a passage-by-passage reception matrix in `research/scope.md` for every reading, psalm, scriptural acclamation, and book-identified antiphon or adaptation in every authorized branch. Consolidate repeated passages while naming all uses. Each row records direct ancient exegesis checked; medieval, Doctoral, or later saintly reception checked; works, loci, languages, and corpora searched; the role of every retained witness; and material negative results. Search direct commentaries, homilies, and psalm expositions first; then major relevant Greek and Latin Fathers; then medieval Doctors and later canonized exegetes or spiritual writers; and only then illuminating doctrinal or liturgical reuse. Use a catena as a lead map only and verify the underlying work and locus.

Breadth requires a documented search for every appointed passage across the major reasonably accessible patristic and saintly corpora relevant to it. Depth requires the commentary to explain and, where useful, compare the witnesses' arguments rather than stack names or isolated sayings. Retain a direct checked witness wherever one is found and multiple voices where they materially differ, converge by distinct reasoning, or show development. If no direct witness is located, identify the corpora checked and label any broader reuse as illuminating rather than direct. Never claim universal exhaustiveness; define the bounded search so later omissions remain correctable.

Classify every cross-element relation before drafting:

- `officially correlated`;
- `responsorial`;
- `acclamatory`;
- `semi-continuous`;
- `seasonal or ritual`;
- `textual observation`;
- `documented reception`;
- `source-grounded synthesis`; or
- `editorial or AI proposal`.

The General Introduction to the Lectionary controls these classifications. In Ordinary Time, the Old Testament reading is normally correlated with the Gospel while the apostolic and Gospel courses remain semi-continuous; do not impose a whole-formulary thematic design. Shared orations and antiphons likewise are not historically designed for one cycle's readings without direct evidence.

Use these controlled branch statuses in the tracked records: `required`, `appointed alternative`, `conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted`, and `not applicable`. Do not collapse omission into inapplicability or narrate mutually exclusive alternatives as one enactment.

## Reader-facing order

This list is the profile's single statement of reader sequence. No other
passage here, in a manifest, in a workflow, or in a leaf restates it; where
another passage needs the order, it links here. Use this macro-order:

1. compact title block naming only the celebration and the formula, cycle, or form needed to identify the object;
2. unheaded two-column textual-variable-parts inventory in actual liturgical order;
3. unheaded four-senses table;
4. physical page 2 alone: `Scriptural Date and Location`;
5. exactly two pages of `The Propers: Themes and Movement`;
6. unbounded `The Propers: Detailed Commentary`, the element-by-element sweep, research edition only;
7. every lawfully reproducible appointed text, research edition only;
8. unbounded `Source-Grounded Synthesis Across the Propers`;
9. required `The Propers: Notable and Quotable`;
10. required `The Propers: Interpretive Possibilities`, with one global editorial or AI disclosure;
11. any required `Sacramental Appendix`;
12. fresh-page `Appendix: Liturgical Resolution`;
13. `Appendix: Scope and Qualifications`;
14. `References`; and
15. terminal imported `Generation Metadata`.

Positions 6 and 7 follow the thematic movement and never precede it: a guide
that front-loads either ahead of it is non-conforming. The thematic movement has
come before the commentary in this list since 2026-07-16, and it has held pages
3 and 4 since 2026-07-18. The component list that [Component
architecture](#component-architecture) used to carry put the appointed text and
the sweep first. On 2026-07-27, 5988f9dfd followed that list and moved the
thematic movement of both pc-s43 leaves to pages 17 and 7. On 2026-09-23,
604c636fa and e1dec510f moved it back to pages 3 and 4. Every leaf that
carries positions 6 and 7 prints them in that order. Positions 7 and 8 are
absent from leaves authored before the component architecture, which remain
valid until their next substantive revision.

Position 9 comes before position 10. Both profiles' order lists have put the
gallery before the exploratory proposals since the gallery was added on
2026-07-18 (a94191985). The component list of 2026-07-26 reversed the two,
and both pc-s43 leaves printed them that way from 5988f9dfd until 2026-09-23.
That reversal was an error in the component list and never an allowed
alternative. `tools/check-proper-components` refuses a built edition that
prints position 10 first, unless its manifest is legacy under that tool's
`legacy_reader_order`.

For an ordinary Sunday or solemnity, the title, complete inventory, and four-senses table occupy page 1. The date/location sheet begins and ends at forced page boundaries and is the only content on physical page 2. `Themes and Movement` begins on page 3 and fills exactly two substantive, readable pages without a repeated heading or continuation label. The edition's next position begins on page 5. In the research edition that is `Detailed Commentary`, which has no upper limit. The synthesis companion omits positions 6 and 7, so there it is `Source-Grounded Synthesis Across the Propers`. Do not use padding, artificial whitespace, omitted material, or hidden qualifications to meet a page boundary; use compact but readable tabular design only where the complete page-2 inventory requires it.

The page-2 sheet is the sole exception to terminal historical apparatus. It carries passage-specific composition and narrated-event orientation, not edition verification, jurisdiction, rights, source status, search method, currentness, review state, or other global qualification. Liturgical resolution and scope remain terminal before `References`. Keep only a claim-local qualification beside the claim it changes.

## Page-one inventory and four senses

The textual inventory has exactly two conceptual columns:

| Column | Content |
| --- | --- |
| `Textual unit` | One text-bearing variable unit in its actual ritual position. |
| `Text / citation` | Minimal prayer or antiphon identifier, exact biblical citation and boundary, and ordinary-language labels for all closed alternatives of that unit. |

Use one row per actual unit, not per branch. Group rows with visible phase labels appropriate to the form and omit empty phases. Keep semantic branch IDs and authority in the resolution appendix and tracked records. Include every appointed unit and every concretely documented local selection; keep an unresolved open selection class in the records unless it materially identifies or limits the guide.

Inspect, as applicable, entrance rites and chants; Collect; readings; Responsorial Psalm; Sequence; acclamation; Gospel; concretely appointed or selected Preparation chant; Prayer over the Offerings; proper, narrowly appointed, or concretely selected Preface; proper Eucharistic Prayer insert; Communion antiphon or selected chant; Prayer after Communion; and distinctive concluding text. Special vigils and rituals follow their actual repeated or substituted units.

The following unheaded table has columns `Sense` and `Synthesis` and exactly four rows: `Literal`, `Allegorical`, `Moral`, and `Anagogical`. Ground every row in the appointed texts or documented reception, preserve branch limits and relationship classifications, and exclude original proposals.

## Page-two scriptural date and location

The page is generated, never authored, as the
[1962 page-2 rule](roman-1962-propers.md#page-2-scriptural-date-and-location)
states for both families: a leaf on a document type receives it from the
`scriptural-date-location` projection over its own record, which this family
builds from the reviewed appointment input described in
[Scripture chronology §14.1](../scripture-chronology.md#141-the-propers-wired).
A leaf without that input prints the generated page's research-pending state
until the input is reviewed. The dossier layout below is historical: every
postconciliar proper is on a document type since 2026-11-04.

`Scriptural Date and Location` inventories every distinct directly appointed biblical passage and book-identified scriptural adaptation: readings, psalms, scriptural acclamations, and scriptural Missal or ritual texts. Label `Cf.` and equivalent wording as adaptation or allusion; exclude loose echoes in composed orations. Order dossiers by Catholic canonical book order and then chapter and verse. Consolidate repeated passages while naming every unit and branch. Use these conceptual columns:

| `Textual unit / alternative` | `Citation` | `Location` | `Date` |
| --- | --- | --- | --- |

For each dossier, distinguish inherited attribution from historical judgment and state, as evidence permits, authorship, composition date and place, first audience, horizon, and salvation-historical setting. Add a separate `Narrated event` row when event and composition differ. Keep writer, audience, and event locations distinct. The sheet contains orientation, not copyrighted biblical text. Keep source-role disputes and operational research detail in `research/scope.md`, and keep global edition, branch, jurisdiction, rights, search, currentness, and review qualifications in the terminal scope appendix. The complete sheet always occupies exactly one physical page; if it does not fit legibly, redesign its dossiers or table rather than spill, omit evidence, or introduce unrelated apparatus.

Present each passage as a compact two-tier dossier, following the established temporal-propers hierarchy rather than a flat run of unrelated rows. The first tier is a concise four-field summary in `Textual unit / alternative`, `Citation`, `Location`, and `Date`; when composition and narrated event differ, place an italic `Narrated event` row immediately beneath that summary and bound it with partial rules. The second tier is one full-width explanatory row that distinguishes inherited attribution from historical judgment and records audience, life-setting, uncertainty, and claim-local source anchors. Separate complete dossiers with full rules only. The table's measurements, their owner, and the condition for changing them are stated once, in [the 1962 profile's dossier rules](roman-1962-propers.md#page-2-scriptural-date-and-location).

## Synthesis, commentary, and proposals

`The Propers: Themes and Movement` gives the source-grounded architecture of the complete target. Begin with a concise governing account and a scan-first form of no more than four primary stages. Use three to five relationship-titled units for an ordinary formula and only the extra units demanded by a complex vigil or ritual. Every inventoried unit belongs to a functional grouping or is identified as an independent, semi-continuous, or optional strand. No prose paragraph exceeds 120 words and no unstructured prose run exceeds two paragraphs.

`The Propers: Detailed Commentary` supplies the evidence and claim-local qualifications behind the synthesis. Treat every inventoried prayer, antiphon, reading, psalm, acclamation, sequence, Preface, insert, blessing, dismissal, or other variable unit in full. For every appointed Scripture passage, move from complete canonical context through direct patristic exegesis to medieval and later saintly reception, explaining the interpretive reasoning and comparing material differences or developments. Do not let liturgical synthesis substitute for passage-level exegesis, and do not use a list of authorities as depth. Organize by the strongest evidenced relationships and ritual movement rather than mechanically repeating the inventory. Each substantial claim has one fullest home.

**`The Propers: Notable and Quotable` and `The Propers: Interpretive
Possibilities` are governed by [the 1962 proper-guide profile](roman-1962-propers.md),
"Themes, commentary, and exploration",** which owns both contracts for every
proper guide in either collection: what qualifies as an afterlife and what does
not, the `Notable-and-quotable audit`, the four-to-six proposal shape, the
targeted precedent search, the `Interpretive-proposal audit`, and the three
novelty classifications. The two profiles carried that text verbatim until
2026-08-01, when the copies were found identical and one owner was named.

Four deltas apply here, all of them consequences of the postconciliar rite's
option branches:

- A gallery entry may draw its phrase from an appointed biblical text **or an
  authorized branch**, and it identifies the branch as well as the proper.
- The `Notable-and-quotable audit` records the **branch** alongside the other
  fields that entry names.
- A proposal keeps **optional branches distinct** unless it explicitly compares
  them as alternatives.
- A surviving proposal is controlled additionally by **official correlations,
  independent or semi-continuous strands, and authorized branches**. Attribute no
  proposal to a cited authority and claim no historical compositional intent;
  the formulary is a compilation, as settled in
  [the three-document profile](propers-three-documents.md#the-formulary-is-a-compilation).

## Terminal appendices

### Appendix: Liturgical Resolution

Give the reader only the identity and resolution needed to interpret the textual record:

- celebration, rank, season, color, parent and formula key or other governing identity, form, and occurrence;
- governing edition-locale, calendar, territory, owner, Lectionary locator, and other controlling books;
- production coverage, actual Sunday cycle, independent weekday cycle when applicable, and source-owner relationship; and
- treated branches and any selection established by the evidence.

When reader-relevant branches exist, use:

| Branch ID | Authority and trigger | Status | Units affected | Resolution |
| --- | --- | --- | --- | --- |

Use one stable semantic branch ID unchanged in the appendix, manifest, and leaf audit. A branch never creates a formula key unless the stable or edition registry expressly does so. Model dependent Preface and Eucharistic Prayer selections as coupled branches under the governing rubric.

### Appendix: Scope and Qualifications

Consolidate the work-wide edition and formulary scope, branch universe, governing calendar and jurisdiction, chronological and geographic bounds, source and verification scope, search method, rights and use limits, currentness, unresolved global questions, and review state. Point to the manifest, leaf and owner audits, edition registry records, and research scope instead of reproducing them. `References` contains only sources actually used and does not repeat this apparatus.

## Form-specific modules

Use the target's actual order:

| Target | Required delta |
| --- | --- |
| Ordinary Sunday or solemnity | Actual Introductory Rites, Liturgy of the Word, Liturgy of the Eucharist, Communion, and any distinctive conclusion. |
| Palm Sunday | Separate Entrance commemoration and Mass; procession, solemn, and simple entrances; cycle Gospel; Passion lengths; admitted pre-Gospel reduction. |
| Evening Mass of the Lord's Supper | Introductory Rites, Liturgy of the Word, washing of feet where carried out, Liturgy of the Eucharist, transfer of the Most Blessed Sacrament, and the prescribed conclusion. |
| Celebration of the Lord's Passion | Liturgy of the Word, Solemn Intercessions, Adoration of the Holy Cross, and Holy Communion; preserve every appointed option and branch. |
| Easter Vigil | Service of Light, repeated Word modules, Baptismal Liturgy, Eucharist; reduction rule and required Exodus; initiation and reception paths. This is the `PC-T03` identity resolved through the existing `PC-S17-*-VIGIL` targets, never a duplicate leaf. |
| Easter Day | Second-reading alternatives, Sequence, Gospel paths, and authorized baptismal renewal. |
| Pentecost Vigil | Separate simple and extended targets; preserve each reading–psalm–collect module. |
| Pentecost Day | Sequence and every edition-appointed cycle-dependent alternative. |
| Scrutiny target | Ritual Mass owner, Year A initiation readings, proper prayers and Preface, intercessions, exorcism, and dismissal or retention. |
| Sunday replacement or weekday fallback | Same Missal owner, independently resolved Lectionary structure and every cycle-specific alternative. |
| Other Ritual Mass | Actual sacramental order and every Mass-changing ritual text; add the sacramental appendix when required. |

This table creates no key. The registries and selected books decide whether material is a target, branch, conditional Ritual Mass, or occurrence.

## Workflow and completion gate

For each new or substantially revised guide:

1. confirm or create the registry-fixed shared owner, then complete the manifest and edition-registry disposition;
2. collate the owner and target, including every branch and rights-safe locator, and declare the owner's build edge;
3. study Scripture, reception, liturgical function, and material negative results;
4. classify relationships and claims;
5. draft detailed commentary before compressing the synthesis and four senses;
6. assemble the page-2 date/location sheet and terminal apparatus and refresh structured metadata; and
7. validate the declared source and evidence closure, review the canonical HTML
   output and branch tables, and publish only reviewed source/web outputs. For a
   requested print export, build and inspect every page and apply its physical gates.

A guide's source edition is profile-final only when its registry identity,
slug, path, owner, edition disposition, and occurrence are resolved; its shared
owner exists at the registry-fixed path, alone carries the formulary evidence,
and is an explicit dependency, while the leaf restates none of it; its cycle
letter and any weekday numeral were resolved independently under
[calendar computation](calendar-computation.md) and confirmed against a dated
official witness; its owner and leaf audits are complete; all authorized branches
and textual units are accounted for; its claims and relationships are classified;
and its passage-by-passage matrix documents bounded searches of the major relevant
Greek and Latin patristic and later saintly corpora, checked loci, witness roles,
and negative results. Its detailed commentary must prove breadth and depth for
every appointed passage. Under the older presentation governed here, its
notable-and-quotable section has three to five source- and locus-identified,
non-obvious cultural, humorous, ironic, idiomatic, literary, political,
institutional, visual, scientific, commercial, or comparable reuses of wording
from the scriptural propers, with every verbal relation, contextual turn, branch,
right, payoff, limit, and material negative result audited and no patristic
excerpt or bare title, motto, artwork, or musical setting used as padding. Its
interpretive section contains four to six non-recapitulatory, multi-element
proposals, each stating its connecting mechanism, fruit, what the ordinary
element-by-element reading misses, and strongest material limit; its research
scope records each proposal's anchors, mechanism, nearest located precedent or
analogue, search boundary, and controlling limit without claiming universal
novelty. Work-wide qualifications appear only in the terminal scope appendix;
rights and source records conform; every shared dependency is explicit and its
affected closure validated; and source, schema, metadata, and web-review checks
pass. Schema 2 substitutes the three-document profile's content contract.

For a print edition to pass, page 2 contains only the complete one-page
date/location sheet, pages 3--4 contain the thematic movement, the edition's next
reader-order position begins on page 5, and every later boundary conforms.
Build, log, PDF, metadata, and full-page visual checks must pass for that exact
export under its declared contract.

Do not call an edition-locale collection complete until every stable-registry target has a sourced disposition, all edition splits and conditional targets are evaluated, all weekday fallbacks are evaluated, and the replacement and local-overlay matrix is resolved. Absence in one civil year is an occurrence result, not a target disposition.

Exact-snapshot source/HTML release approval authorizes only its named source and output identity. A separate print review covers only its exact exported artifact. Neither makes a guide profile-final, certifies missing collation or review, or authorizes changed inputs. Keep any accepted limitation in the terminal scope appendix, catalog, and tracked records.

The structural schema is grounded in the Holy See's [General Instruction of the Roman Missal](https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_en.html), the approved [General Introduction to the Lectionary](https://www.liturgyoffice.org.uk/Resources/GIRM/Documents/Lectionary.pdf), the official [Roman Missal, Third Edition contents](https://www.liturgyoffice.org.uk/Missal/Information/RM3-contents.pdf), the bishops' [Missal Antiphonary](https://www.liturgyoffice.org.uk/Missal/Music/Antiphonary.pdf), official matrices for special forms, and the approved initiation rite. Exact editions, later decrees, territorial adaptations, and the competent calendar control each leaf.
