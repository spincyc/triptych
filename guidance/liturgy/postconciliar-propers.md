# Postconciliar Proper Guides

This profile holds what is particular to a guide for a postconciliar Roman-rite
Mass: which celebration and formula it is, which books and territory govern it,
which texts and options they appoint, what may be printed, and what this form asks
of the research.

Everything the guides share is elsewhere. Read
[Three documents from one Sunday's propers](propers-three-documents.md) for the
study, concise study and homily, and the file under `guidance/liturgy/propers/`
for the work in hand. [Editorial](../editorial.md), [sources](../sources.md) and
[repository](../repository.md) guidance apply throughout. Two other owners matter
from the first hour:

- [the proper registry](postconciliar-propers-registry.md) owns permanent IDs,
  formula keys, slugs, order, counts, source-owner paths and occurrence grammar;
- [calendar computation](calendar-computation.md) owns every cycle letter, weekday
  numeral, Ordinary Time week and movable date.

No appointment, text, rubric or interpretation comes from a 1962 guide, even for
the same civil Sunday.

A good postconciliar guide studies one Mass that could actually be celebrated. The
reader can see which texts are appointed, which are options and who appoints them;
learns why the readings stand together, or that they simply run side by side; and
is never led to think that a study translation is what will be heard at Mass.

## Settle first

Before any drafting, in this order:

1. **Identify the instance**: edition, language, territory, calendar, date if any,
   formula key, source owner, cycle, form, ritual context and every branch.
2. **Collate the whole target** against the books it names. Never combine
   editions, territories, cycles, calendars or option paths into a Mass no book
   prints.
3. **Keep the owners apart**: the reusable Missal or Ritual Mass formulary has one
   owner, and the cycle or occurrence leaf uses it.
4. **Stop at what is unresolved.** Do not infer a key, slug, cycle split, edition
   disposition, occurrence, option or local choice. Record it as unresolved, and
   qualify only the claims it touches.

An identity in the registry is permanent, but it is not permission to write. The
collection is closed except for the provider and identity pairs authorized in [the
production plan](propers-production-plan.md).

## Identity, registry and ownership

A leaf lives at
`src/<provider>/liturgy/roman-rite/postconciliar/<edition-locale>/propers/<calendar-family>/<full-publication-slug>/`,
with `temporal` for `PC-S` and `PC-T` and `general-calendar` for `PC-R` and
`PC-G`. The registry fixes the owner paths, the `PC-T03` Easter Vigil alias and the
reserved `PC-W` namespace.

Each edition-locale keeps a non-publishable `propers/registry/`: an index of the
governing editions, territory, records and currentness; the formula dispositions,
which adopt, qualify or leave unresolved the registry's targets; and dated
occurrence records. It may add only an edition difference that was directly
collated and documented. If an `ABC` target proves to depend on the cycle, or an
approved adaptation changes a target's shape, stop publication until the edition
record lists the exact replacement keys, slugs, positions and counts. An
unresolved expansion adds no key and no count.

**The shared owner** is a source directory, not a publication: `propers/verified.md`
and, where the evidence needs one, a focused finding aid. It has no `main.tex`,
generation metadata, web edition or catalog entry. It holds the reusable
formulary, rubrics, element boundaries, editions, locators, provenance, rights,
variants, discrepancies and collation date. Create it before the first leaf that
uses it; the three cycle leaves of one parent share it.

**The leaf** names exactly one owner, in its manifest and in its own audit, and
never becomes a second one. It does not copy the owner's protected wording, and it
does not restate the owner's evidence, locators, checksums, variants, boundaries or
summaries in other words. Declare every external owner, shared fragment and edition
record that controls an output as a source dependency, so that a change reaches
every leaf it affects. An undeclared owner is a defect even where the leaf reads
correctly.

Do not call an edition-locale collection complete until every registry target has a
sourced disposition and all its splits, conditional targets, weekday fallbacks,
replacements and local overlays are resolved. A celebration that does not occur in
one civil year has an occurrence result, not a disposition.

### Commons recovery evidence

`src/sources/inventories/postconciliar-sanctoral-commons-v1.toml` preserves the
directions to a Common already found on dated calendar records. It is evidence, not
a resolver input: no row creates a `takes_from` or `common_from` edge, chooses among
alternatives or establishes the Missal's formulary, and its rows stay fail-closed
until a source with authority for that exact relation has been read. An *Ordo
lectionum Missae* heading governs the readings only; a direction from the ICEL
Antiphonary governs antiphons only; evidence flagged as another edition's never
becomes evidence for this Missal. Keep one row for each dated Mass key, exactly as
its source states it; never derive a Common from the saint's title. Refresh the
inventory when those calendar notes change, and keep it out of public projections.

## The leaf's own records

Besides the research records all guides share, the leaf has two:

- **`instance/manifest.md`** is the authoritative identity and resolution record:
  the stable and edition registries, parent and formula key, full slug, owner,
  editions, language, territory, calendars, as-of date, rank, cycle, form,
  occurrence, ritual context, the branches, what was resolved, and what was not.
- **`propers/verified.md`** verifies this composition: registry identity, owner,
  the complete ordered inventory of textual units, Lectionary boundaries, chant
  layers, branches, locators, rights dispositions, discrepancies and collation
  date.

### The inventory

Use one row for each textual unit in its ritual position, not one for each branch,
with its prayer or antiphon identified, its exact citation and boundary, and its
closed alternatives in ordinary language. Look, as the form requires, for entrance
rites and chants; the Collect; readings; Responsorial Psalm; Sequence; acclamation;
Gospel; a concretely appointed or selected chant at the Preparation of the Gifts;
Prayer over the Offerings; a proper, narrowly appointed or selected Preface; a
proper insert in the Eucharistic Prayer; Communion antiphon or chant; Prayer after
Communion; and any distinctive conclusion. Vigils and ritual Masses follow their
own repeated or substituted units. Keep an open, unresolved choice in the records
unless it identifies or limits the guide.

### Branches

Give each alternative one stable semantic ID, unchanged in the manifest, the audit
and the printed appendix. Its status is one of `required`, `appointed alternative`,
`conditional`, `permitted`, `ritual substitution`, `locally selected`, `omitted` or
`not applicable`. Omitted is not the same as not applicable, and mutually exclusive
alternatives are never narrated as one celebration. A branch creates no formula key
unless a registry says so. Model a Preface and a Eucharistic Prayer that depend on
each other as one coupled branch under its rubric. An interpretation keeps optional
branches distinct unless it compares them as alternatives.

### What each form adds

Follow the target's actual order. This table creates no key; the registries and the
books decide whether something is a target, a branch, a conditional Ritual Mass or
an occurrence.

| Target | Attend to |
| --- | --- |
| Ordinary Sunday or solemnity | The four parts of the Mass and any distinctive conclusion |
| Palm Sunday | Entrance commemoration and Mass kept separate; procession, solemn and simple entrances; the cycle's Gospel; long and short Passion; the permitted reduction before the Gospel |
| Evening Mass of the Lord's Supper | Washing of feet where carried out; transfer of the Most Blessed Sacrament; the prescribed conclusion |
| Celebration of the Lord's Passion | Liturgy of the Word, Solemn Intercessions, Adoration of the Holy Cross, Holy Communion, with every option |
| Easter Vigil | Service of Light, repeated Word modules, Baptismal Liturgy, Eucharist; the reduction rule and the required Exodus reading; initiation and reception. The identity `PC-T03` resolves through the existing `PC-S17-*-VIGIL` targets, never a duplicate leaf |
| Easter Day | Second-reading alternatives, Sequence, Gospel paths, authorized baptismal renewal |
| Pentecost Vigil | Simple and extended forms as separate targets; each reading, psalm and collect kept as one module |
| Pentecost Day | Sequence and every alternative the edition appoints by cycle |
| Scrutiny | Ritual Mass owner; Year A initiation readings; proper prayers and Preface; intercessions, exorcism, and dismissal or retention |
| Sunday replacement or weekday fallback | The same Missal owner; its own Lectionary structure and every cycle alternative |
| Other Ritual Mass | The sacrament's actual order and every text that changes the Mass; the sacrament's one-page summary from `src/<provider>/theology/sacraments/summaries/` as a `Sacramental Appendix` |

## Published text and English

Rights prevent this family from printing every controlling text, so the study
declares `appointed_text_completeness = "rights-limited"` and is labelled
`Research PDF`. `Full PDF` is for an edition whose texts are actually complete.

The approved English cannot be printed here:

- **The Roman Missal** (ICEL) is under copyright. ICEL's standing permission covers
  a qualifying no-fee, noncommercial Internet site and grants no licence for any
  other form of publication, so its text is not reproduced in a guide that can be
  exported to print.
- **The Lectionary** is controlled separately by CCD and is not reproduced.
- **Copyrighted Bibles** (the Knox, Jerusalem and New Jerusalem, RSV and NRSV,
  NABRE, and the Grail psalms) are not reproduced.

A guide may cite a locus, describe what a text says, and quote the short phrase an
argument turns on. It may not stand in for the book. Within that limit:

- **Readings, psalms and antiphons** are given in the Douay–Rheims (Challoner).
  Where Scripture first appears, and again in the scope appendix, a standing notice
  says plainly that this English is a public-domain study translation, is not the
  text proclaimed at Mass, and that the Lectionary is the controlling English.
- **Orations** are given by their Latin incipit from the *editio typica* and a
  description of what the prayer asks. Supply no rendering of the project's own,
  and do not paraphrase the ICEL text closely enough to reconstruct it.
- **Gaps** are stated at the element they affect, not in a general disclaimer.

A live-page acknowledgement does not widen the permission. For a qualifying web
display of excerpts ICEL prescribes `Excerpts from the English translation of The
Roman Missal © 2010, International Commission on English in the Liturgy
Corporation. All rights reserved.` Where it applies the notice is necessary, but it
does not clear a PDF, a public data bundle, USCCB material or Lectionary text. The
[liturgical text policy](../liturgical-text-publication-policy.md) owns when such a
display qualifies.

## Published text in Spanish (es-US)

This section owns the postconciliar Spanish conventions, and the rules for
quotation, citation, screens and print that both families' Spanish guides share.
What differs for the 1962 Missal is in [that
profile](roman-1962-propers.md#published-text-in-spanish-es-us). The [Spanish
standard](../editorial/spanish.md) owns the prose. Extent and depth are those of
the English guides. `release/site-languages.toml`, read through
`scripts/_site_languages.py`, decides a leaf's language, and the workflow derives
it into the run; never infer it.

**Books and assembly.** The edition-locale `misal-romano-tercera-edicion-es-us-2018`
follows the *Misal Romano, tercera edición* for the dioceses of the United States (©
2014 USCCB–CEM, mandatory from 2 December 2018), the Mexican *Leccionario* as used
in the United States, which has no Spanish *Leccionario* of its own, and the United
States calendar. The homily speaks to a U.S. Hispanic adult parish assembly.

**Relation to the English guide.** A Spanish leaf is the same provider's study of
the same identity (`scripts/_site_languages.py counterpart`). That is its only
relation to another leaf:

- Research may read the counterpart's research records as leads and re-verifies
  every locus. The leads arrive in a tracked dossier whose generated part comes from
  `python3 scripts/_proper_study.py handoff`.
- The section architecture is the counterpart's: the same component keys and kinds
  in the same regions and order, the same interpretations and element keys. The
  gates refuse a departure. File names, headings and every sentence are the Spanish
  edition's own.
- The three documents are written in Spanish from the research and from Spanish or
  original-language sources. The author never reads, translates or paraphrases the
  counterpart's sections.

**Text and rights.** Give an oration of the *Misal* by its Latin incipit and a
Spanish description. Print or closely paraphrase no Spanish text of the *Misal*
(the USCCB says permission to post it online is typically not granted), and do not
reproduce the *Leccionario*. Cite a reading by its *Leccionario* number and
boundaries, with a link to the USCCB's Spanish page for the date
(`https://bible.usccb.org/es/bible/lecturas/MMDDYY.cfm`). The Scripture study text
is the Torres Amat Bible (Barcelona 1883–84, through the registered Emendatio CC0
transcription). Where Scripture first appears and in the scope appendix, a standing
notice says that it is a public-domain study text, not the text proclaimed at Mass,
and names the *Leccionario* as the controlling Spanish. No text for vocal prayer is
composed or translated.

**Quotations.** The [Spanish standard](../editorial/spanish.md#quotations-and-links)
says which witness to quote and when the study may translate for itself. For the
magisterium, look first to the Holy See's and the USCCB's Spanish: the *Catecismo de
la Iglesia Católica*, the Council, the encyclicals, the *Instrucción General del
Misal Romano*, the *Directorio homilético*. For a Father, Aquinas or another author,
look for an identified translation that research has registered. Otherwise render
from the registered Latin, Greek or Hebrew witness.

`research/renderings.toml` records each quotation's key, witness, locus, language
and voice: `published-translation`, `own-rendering` (with its original witness and
language) or `scripture-study-text`. Every block quotation is a `spanishwitness`
environment naming its key.

**Style.** The Spanish standard owns orthography, quotation marks and the form of a
citation. These further defaults are the maintainer's to change:

- Spanish book names, and psalms with both numberings, the system named: *Sal 79
  (80)*;
- the celebration's title as printed in the *Títulos litúrgicos* of that year's
  USCCB calendar, and the names of the Mass's parts, IGMR included, from
  `src/sources/inventories/liturgical-terms-es-us-v1.toml`;
- `\section*{Referencias}`; and the four senses labelled, in order, `Literal`,
  `Alegórico`, `Moral` and `Anagógico` (CEC 115–117), which the component check
  requires.

**Review and catalog.** Every cold review adds the criteria of
`workflows/fragments/proper-study/review-es.md` to the standard's [checks and
review](../editorial/spanish.md#checks-and-review). A native Spanish-speaking priest
reads the published pages; that reading is no gate, and what it finds enters a later
revision. The catalog is `es/library/novus-ordo-liturgy.md`, whose cycle cell reads
`Año B: [Estudio](…) · [Síntesis](…) · [Homilía](…)`.

**Print and web.** For es-US the document type loads
`common/propers-language-es-us`, which sets the table heads, contents title, rights
colophon and revision label in Spanish. The label is `Última revisión · Last revised
(UTC):`; keep its English phrase, because the PDF revision check looks for it. On
the generated Scriptural Date and Location page the fixed text is Spanish and the
rows stay in English, as the page says. Spanish is set without babel, which not
every pinned toolchain has. [Web
editions](../web-editions.md#publication-reading-interface) owns the web page's
language switch, rights notice and label.

## Research and claim discipline

[Research](propers/research.md) owns the method. For this form:

- Search for direct exegesis of every reading, psalm, scriptural acclamation and
  book-identified antiphon or adaptation, in every authorized branch. Consolidate a
  repeated passage and name all its uses and branches in `research/scope.md`, with
  what was searched and what was not found.
- Label a text marked `Cf.` as an adaptation or allusion, not a quotation. A loose
  echo in an oration is neither.
- Confirm the cycle letter and any weekday numeral independently, against a dated
  official witness.

### How the texts are related

Classify every connection between elements before drafting: `officially correlated`,
`responsorial`, `acclamatory`, `semi-continuous`, `seasonal or ritual`, `textual
observation`, `documented reception`, `source-grounded synthesis`, or `editorial or
AI proposal`. The General Introduction to the Lectionary controls the first
classes. In Ordinary Time the Old Testament reading is normally chosen for the
Gospel, while the apostolic reading and the Gospel each run semi-continuously, and
the orations and antiphons were not written for one cycle's readings. An
interpretation may set such texts side by side; without direct evidence it may not
say that the books meant them to answer each other. Every interpretation respects
the official correlations, the independent strands and the authorized branches.

### Scriptural dates

The document type generates the `Scriptural Date and Location` page from the leaf's
chronology record, which this family builds from a reviewed appointment input
([Scripture chronology §14.1](../scripture-chronology.md#141-the-propers-wired)).
Until that input is reviewed the page prints a research-pending state. The input
covers every directly appointed passage and book-identified adaptation, in every
branch. Nobody writes the page, and a wrong date is corrected in the corpus.

## Appendix: Liturgical Resolution

The expansive study prints this appendix on a fresh page before `Appendix: Scope and
Qualifications`. It tells the reader only what is needed to interpret the texts:

- the celebration, rank, season, color, formula key or other identity, form and
  occurrence;
- the edition-locale, calendar, territory, Lectionary number and other controlling
  books, and the shared source owner;
- the Sunday cycle, and the weekday cycle where it applies; and
- the branches treated, with any selection the evidence establishes.

Where branches matter to the reader, print them as a table: branch ID, authority and
trigger, status, units affected, resolution. The records hold the rest.

## Guides on the older two-document contract

An existing guide with `schema = 1` in its `proper-components.toml`, or with no such
file, is corrected under [the section for older guides in the 1962
profile](roman-1962-propers.md#guides-on-the-older-two-document-contract), which
serves both collections. Four things differ here:

- the element-by-element commentary comes before the appointed texts, and the
  companion omits both and puts nothing in their place;
- `Appendix: Liturgical Resolution` stands on a fresh page before the scope
  appendix;
- a guide that prints its texts ahead of `Themes and Movement` is legacy only if its
  manifest says `reader_order = "legacy"`; and
- a gallery entry may draw on an authorized branch, which it and its audit name, and
  a proposal keeps optional branches distinct.

## Before review

Besides the shared checks, confirm for a postconciliar guide that:

- identity, slug, path, owner, edition disposition and occurrence are resolved, not
  inferred, and the cycle was confirmed against a dated official witness;
- the owner exists at the registry's path, alone holds the formulary evidence, and
  is a declared dependency;
- every textual unit and authorized branch is in the inventory, and every
  connection between texts is classified;
- no approved translation, or paraphrase close enough to rebuild one, is printed,
  and the study-translation notice stands in both its places; and
- nothing in the guide depends on a 1962 appointment or guide.

A release approval covers only the exact snapshot it names. It neither completes a
guide nor certifies missing collation or review; any limitation accepted at release
stays in the scope appendix, the catalog and the records.

The structure above rests on the [General Instruction of the Roman
Missal](https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_en.html),
the approved [General Introduction to the
Lectionary](https://www.liturgyoffice.org.uk/Resources/GIRM/Documents/Lectionary.pdf),
the [Roman Missal, Third Edition
contents](https://www.liturgyoffice.org.uk/Missal/Information/RM3-contents.pdf), the
bishops' [Missal
Antiphonary](https://www.liturgyoffice.org.uk/Missal/Music/Antiphonary.pdf), the
official matrices for special forms and the approved initiation rite. The exact
editions, later decrees, territorial adaptations and competent calendar control each
leaf.
