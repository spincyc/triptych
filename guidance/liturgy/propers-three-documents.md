# Three documents from one Sunday's propers

## Scope and authority

On 17 September 2026 the maintainer requested a new propers production
contract: an expansive study containing two to five coherent interpretations,
a concise comparison of those interpretations, and a homily ready to speak.
This profile governs new and substantially revised proper studies in both
Roman Rite collections. It is the successor to the two-document presentation,
implemented by `proper-study` and `proper-components.toml` schema 2.

The [1962 profile](roman-1962-propers.md) and
[postconciliar profile](postconciliar-propers.md) continue to own identities,
governing editions, occurrence, source control, rights, language, and
form-specific branches. This profile owns schema 2's reader-facing sequence
and extent. The maintainer subsequently specified a 20–50-page expansive study
and an approximately 10–12-page concise study retaining the established first
four pages. The concise opening below adopts those pages without reinstating
the old mandatory cultural gallery or exploratory-proposal quotas. The older
two-document requirements remain
in force for schema-1 publications, which the legacy `proper` and
`proper-finish` workflows produced; both workflows are retired and seed no new
run (`workflows/OPERATOR.md`), so new and revised guides use `proper-study`. A new contract does not silently invalidate previously reviewed
documents or reopen the collection's production boundary.

Each canonical leaf declares its document type and places its components in
`publication.toml` under [document schemas](../document-schemas.md); its three
outputs and contract versions are derived from its `proper-components.toml`. Existing TeX and typed records remain
the lossless canonical sources; the publication manifest references
`proper-components.toml` rather than replacing its semantics. Source migration
does not promote schema-1 or pre-component leaves to schema 2, restamp research,
or erase declared legacy order, authority, format, or chronology exceptions.

The three reading experiences are source deliverables. Physical pagination
mechanics, typography, auxiliary-file page-placement evidence, and PDF visual
inspection below apply when a print edition is exported with
`tools/print-document` under [printing](../../docs/printing.md). **Substantive
depth and extent targets apply to every published edition across every language
— web-primary and print alike:** 20–50 pages (roughly 6,000–10,000 words of
substantive exposition) for the expansive study, approximately 10–12 pages
(roughly 3,200–4,500 words) for the concise study, and 1,300–1,700 spoken words
(~10–12 minutes) for the homily. Ordinary source/HTML publication validates the
source and evidence closure and reviewed web output without compiling PDFs,
never by waiving those substantive depth floors: a skeletal 14–18-page
expansive study or 6–8-page concise abstract fails study or synthesis review
even when no PDF is exported.

[Editorial](../editorial.md), [repository](../repository.md),
[sources](../sources.md), and [calendar computation](calendar-computation.md)
standards continue to govern. A homily is newly authorized authored preaching
prose; it is not a newly composed prayer or a substitute liturgical text.

## Separate liturgical paths

The maintainer explicitly required the 1962 and postconciliar production paths
never to cross. Each run resolves exactly one calendar family and one proper
identity. Its context, appointed texts, optional branches, research judgments,
interpretive lanes, three documents, review evidence, and publication records
belong exclusively to that family. The same civil Sunday does not supply a
correspondence between the two calendars or authorize a combined interpretation.

The workflow selects the family from the canonical identity before resolving
the date. It uses only that family's profile, calendar, Missal, Lectionary
where applicable, source owner, and reader catalog. It rejects a liturgical
owner or authored proper component imported from the other family. Shared
engine, typesetting, and review code may serve both paths; provider-neutral
Scripture and patristic sources may be independently cited where pertinent.
Those shared facilities never transfer an appointment, a cycle, a rubrical
choice, or another proper guide's editorial interpretation across the boundary.

The separation is physical as well as editorial. Every 1962 document family
is rooted at `src/<provider>/liturgy/roman-rite/1962/propers/`; every
postconciliar family is rooted at
`src/<provider>/liturgy/roman-rite/postconciliar/<edition-locale>/propers/`.
Keep context, evidence judgments, all three authored documents, and durable
reviews beneath the owning leaf. A postconciliar shared Missal formulary stays
beneath that same postconciliar edition tree. The edition's formula-dispositions
row names its exact canonical shared owner; the research dependency must equal
that directory or descend from it. A provider-neutral or similarly named
`propers/.../shared/` path does not satisfy this requirement. Source, web, and
optional print-export paths preserve the respective canonical identity. There is
no common Sunday leaf above these roots. Check indirect dependencies as well as direct
imports: this boundary covers every oration, chant, reading, and optional
branch, not only the Gospel or the final document title.

A second site language never shares a leaf with English: Spanish (`es-US`)
postconciliar studies stand under `misal-romano-tercera-edicion-es-us-2018`,
and Spanish 1962 studies stand under `liturgy/roman-rite/1962/es-us/propers/`
([language paths](../repository.md#language-paths)), each with its own owner,
research, `research/renderings.toml`, and reviews. What a Spanish edition may
take from the same provider's English counterpart — its research as leads and
its section architecture, never its prose — and its quotation, citation, voice,
and rights standards are owned by
[Natural, authentically Catholic Spanish prose (es-US)](../editorial.md#natural-authentically-catholic-spanish-prose-es-us),
the postconciliar profile's
[Published text in Spanish (es-US)](postconciliar-propers.md#published-text-in-spanish-es-us),
and the 1962 profile's
[Published text in Spanish (es-US)](roman-1962-propers.md#published-text-in-spanish-es-us).

## One owner, three reading experiences

One canonical leaf owns its research, exact source loci, interpretation audit,
prose components, and generation record. It produces:

| Output | Entrypoint | Purpose |
| --- | --- | --- |
| Research study, bare document ID | `main.tex` | Develop two to five complete and distinguishable interpretations. |
| Concise study, `-synthesis` | `synthesis.tex` | Interleave those interpretations around the questions an educated reader will ask. |
| Homily, `-homily` | `homily.tex` | Speak one intelligible, exegetical, pastorally fruitful argument. |

The companions are deliberately authored condensations and applications within
the same owner, not independently researched leaves. Each has its own declared
components and title, is separately source-validated and reviewed, and receives
its own release record. A selected print export is separately built and reviewed.
Each output has its own web reader under the
[web-edition profile](../web-editions.md), converted from its own entrypoint;
the canonical study's carries the appointed-text anchors.
Shared evidence and exact quotations have one owner; a prose passage belongs to the
output whose reader it serves. Do not pad a short work with the full study's
appendices or duplicate the full study verbatim to make a companion.

### Appointed-text publication mode

Schema 2 declares `appointed_text_completeness`: `complete` uses the canonical
label `Full PDF`; `rights-limited` uses `Research PDF` when an actual rights
limit prevents complete reproduction. From `proper-study` version 13,
`reference-only` also uses `Research PDF`: all three documents contain original
commentary with precise citations and source links, without reproduced full
Latin or English propers. It requires the exact provider-and-identity
authorization and source-record exception in the
[1962 profile](roman-1962-propers.md#authorized-reference-only-studies).
It does not change the postconciliar or schema-1 contract.

For reference-only work, begin `research/context.md` and `research/scope.md`
with exactly one bare, unfenced first-line declaration
`appointed_text_completeness = "reference-only"`; the two appointed-source
records carry the same declaration. The study manifest must agree with this
reviewed research. Retain exactly one research-only `appointed-text` component
covering every element: it contains element-specific source locators instead
of full texts, with the usual unique web anchors. State the omission of full
liturgical texts in the terminal scope appendix. The reader can follow each
element to its identified edition and locus; a generic missal link is not
enough. No translation or close paraphrase may replace the omitted text.

This mode changes retained text and publication scope, never the complete
appointment inventory, source verification, reception research, analytical
depth, chronology, page ranges, three outputs or cold review. Research review
checks authorization and the declared source-record mode; study review checks
agreement with the manifest and actual prose. Reviewers still verify the
evidence at its exact loci. Rights findings remain independent of operational
limits. Earlier accepted and blocked runs keep their original records and
dispositions; adopt this mode only through a fresh version-13-or-later run.

## Research before interpretation

Resolve the celebration, edition, territory, civil date, and applicable branches
before drafting. Record a complete ordered inventory of appointed texts and
the role of optional texts. Study each biblical unit in its literary context,
then direct ancient exegesis and later saintly reception. The older profiles'
passage-by-passage reception and lawful-text controls remain mandatory.

`research/scope.md` records the bounded reception sweep, checked sources and
loci, direct exegesis versus doctrinal illumination, unresolved evidence and
rights. `research/interpretations.md` records each interpretation's claim,
authors, exact supporting loci, the reasoning connecting the whole formulary,
its four senses, differences within and between interpretations, and which
connections are editorial synthesis. An author need not comment on every
proper; do not attribute the editor's complete Mass synthesis to an author who
only explained one passage. A catena supplies leads, not proof that its named
author or underlying work has been checked.

From `proper-study` version 15, research is followed by reusable source
registration before cold review. Every source actually read or used receives
an exact registered witness and an honest publication-local binding; restricted
rights can forbid retained bytes without excusing identity registration. Each
checked commentary witness also has an explicit admission, deferral, rejection
or non-commentary disposition. Uninspected leads remain separate. The
[source-registration fragment](../../workflows/fragments/proper-study/source-registration.md)
owns the machine-checked handoff format and commands; the source and Catena
contracts continue to own evidence states, rights and fragment admission.
Historical workflows and research seals keep their original contracts and
bibliographic fallback; a substantive new version-15 run independently checks
reused evidence under this handoff rather than restamping old acceptance.

Every lane's declared `sources` path belongs beneath the same leaf's
`research/` directory. Its bytes are research evidence and are also included
in the immutable study-review input seal. Moving the record outside that owner
or changing it after either acceptance invalidates the applicable review.

### The formulary is a compilation

This is settled for every proper and is not re-established Sunday by Sunday.
A Mass formulary is a liturgical compilation. Its chants, orations and
lessons have separate origins and were assigned to the day, and sometimes
reassigned, over a long history; the assembled Mass is a different object
from any of its parts. Patristic and later exegesis comments on the
constituent texts, such as a psalm, a prophecy or a Gospel pericope. It is
reception of that text, not of the Mass. A reading of the whole formulary is
therefore the editor's synthesis. Where a named liturgical commentator
expounds the Mass of the day as his books gave it, that is a distinct witness:
documented reception of the compilation as he received it, which may differ
from the governing edition's assignment.

Research therefore does not investigate a formulary's compilation history to
show that a whole-Mass reading lacks compositional warrant, and no review asks
for that demonstration. Record compilation history only where a specific fact
changes a claim. Examples are a documented deliberate pairing, a commentator
whose Mass had another Gospel or chant, or a textual form that only the
compilation explains. The distinction lives in the records.
`research/interpretations.md` labels cross-element connections as editorial
synthesis, and the studies attribute to each Father only what he said of his
own passage. Reader-facing prose does not disclaim a compiler's intention: the
[1962 profile's evidence rule](roman-1962-propers.md#evidence-and-claim-discipline)
is satisfied by not asserting one. In postconciliar Ordinary Time the premise
holds with added force, because the semi-continuous readings and shared Missal
prayers follow independent courses.

The history of this formulary's own texts in early lectionary and sacramentary
lists may appear only in the expansive study, where it can replace an
unsupported claim about a pairing's age. It never appears in the concise study
or the homily. What another Sunday's Mass contained stays in the research
records. This extends to lectionary history the principle that
[Liturgical commentators](#liturgical-commentators) applies to a commentator's
other Mass. The maintainer decided this on 2026-09-23 (D12 in
[the plan of 2026-09-22](liturgical-commentators-plan-2026-09-22.md)).
Research and documents first submitted for review before that date are not
reopened for this paragraph alone.

Declare controlling external source owners in
`research/review-dependencies.toml`; its paths must remain beneath `src/`.
Registered bindings already seal their source ancestry and available payloads.
Global guidance, `THIRD_PARTY.md`, and workflow review receipts remain governing
controls or audit references; do not list them as external source owners.
Explicitly declare controlling rights inventories, permission evidence, and
collation records beneath `src/` unless registered binding ancestry already
reaches them. A prose link in a source record does not add a sealed dependency.
For v3 research review, the engine separately seals the chronology computation
code and applicable identity registry. These are computation inputs, not entries
in the source-owner declaration; historical review contracts retain their
original seal shape.

At initial submission and after a research repair, audit the complete chain of
adopted authorities in the context, instance, formulary, source and rights
records. Include calendar and rubric authorities used to select permitted
branches. For each controlling authority, verify that its exact source owner
appears in the compiled research seal, following a summary inventory through
to any underlying records that govern its conclusion. Keep excluded leads
distinct from adopted evidence when determining this boundary.

Group compatible *arguments*, not reputations, periods, nationalities, or
quotations sharing a word. An author may contribute to several interpretations
when different checked passages support them. Each interpretation draws
substantively on at least two distinct patristic or saintly authors, as
[Liturgical commentators](#liturgical-commentators) defines them. A second
name without a developed contribution does not meet this requirement. The authors
must agree on its controlling claims; preserve any narrower disagreement
beside the relevant claim. Where an opening, overview or summary names a
reading's authors beside its thesis, credit each only with the clause he
states; a sentence of the form "these Fathers carry it: <thesis>" credits each
with the whole synthesis, which none of them may hold. If a central
disagreement would undo the argument,
separate the readings or revise the argument. Do not invent a historical school,
unanimity, conflict, or a second interpretation merely to meet the numerical
minimum. Return to research if fewer than two defensible interpretations exist.

An interpretation can differ by governing emphasis, exegetical identification,
movement, or theological consequence. Complementary readings need not be rival
doctrines. Explain that relationship concretely. Neither smooth incompatible
identifications into one account nor dramatize complementary emphases as a
dispute. A coherent whole-Mass reading is editorial synthesis over a
compilation, as [above](#the-formulary-is-a-compilation).

In `research/interpretations.md`, identify the particular exegetical question
each reading answers, the checked reasoning that answers it, and the consequence
that distinguishes it from the other readings. Compare those answers before
drafting. Different titles or groups of authors do not make distinct arguments
when their explanations repeatedly end at the same general application.
Test whether the selected evidence develops the appointed texts' most demanding
or theologically consequential feature, rather than passing over it because a
more familiar theme is easier to write. These are judgments about the text and
sources, not a quota of doctrines, authors or pages.

Before drafting, identify a consequential textual difficulty on which each
interpretation turns and follow the principal witnesses' reasoning through it:
what words prompt the question,
what inference each witness makes, and what changes if his answer is accepted.
A thematic resemblance or a correct quotation without that reasoning does not
carry an interpretation. Apply the editorial standard's proportionate second
search to a promising but inaccessible witness, including the source family's
other lawful editions; record the actual limit if the search fails. Retained
searchable text is a research opportunity, not proof that the pertinent passage
was read.

### Liturgical commentators

A liturgical commentator expounds a Mass or office as a whole, as Rupert of
Deutz, Honorius, Sicard, Durandus, Schuster and *The Liturgical Year* do, or
preaches the Sunday's readings as a cycle, as Anthony of Padua and Alphonsus
Liguori did. His witness is reception of the compilation as his books gave it,
and it is used in that role.

Identify his Mass by its elements, never by its Sunday number. Compare the
Introit, Collect, Epistle, Gospel and other elements he names with the
governing edition's; `commentary-work-index formulary` reports that comparison
from `src/sources/commentary/formulary-loci.yaml`. Record in
`research/scope.md` his own heading beside the elements that match and those
that differ. A commentator's "eighteenth Sunday" is evidence only for the
elements it shares with this formulary.

Where his Mass had another Gospel or another chant, record the difference in
`research/scope.md`, where it keeps the studies from asserting anything about
the formulary's history, and in at most one clause of the expansive study's
scope appendix. In reader-facing prose, cite him only for what he says of an
element this formulary shares. Never cite him in support of a connection
between that element and this formulary's Gospel, which his Mass did not set
beside it. The readings, the concise study and the homily do not mention his
other Gospel, his other chants or the Mass they belonged to: a 1962 guide is
not the place for other Masses. Where his books place this formulary's Gospel
on another Sunday, what he says of it there is reception of that Gospel. Cite
it at that locus, without narrating the Sunday on which he read it.

Standing decides what a commentator may carry.
`src/sources/inventories/author-standing-v1.toml` records each author's
standing and its basis. The two authors an interpretation requires are
Fathers of the Church, canonized saints (Doctors among them) and the Blessed,
provided that at least one of the two is a Father or a canonized saint. A
Venerable, a Servant of God or any other orthodox ecclesiastical writer is
never one of the two. He may be a reading's principal witness to the Mass as a
Mass, and may support any claim his checked locus makes, provided two eligible
authors carry the reading. A censured writer, and a writer outside Catholic
communion, supplies structural and contextual evidence only. Record the
censure, and never cite a writer for the point on which he was censured.

Attribute words to the writer the locus inventory names. A posthumous
continuation published under a founder's series name is the continuator's and
is cited as the continuation. Research first submitted for review before
2026-09-22 is not reopened for this subsection alone. The maintainer's
decisions behind this subsection, and their reasoning, are recorded in
[the plan of 2026-09-22](liturgical-commentators-plan-2026-09-22.md).

## The expansive study

Open with substantive prose introducing the Sunday's question and a compact
map of its appointed elements. Give the lawful study texts or element-specific
locators under the declared publication mode in a convenient reading position.
Clearly identify historical English
and, in postconciliar work, the public-domain study translation rather than the
approved proclaimed wording. Titles name the Missal and Sunday precisely.

Develop two to five substantial interpretations in sequence, with descriptive
titles that say what each interpretation finds. Each must:

- state a unifying interpretation of the whole formulary;
- explain the literal contexts and the actual reasoning of its principal
  witnesses, with exact usable citations;
- let every appointed element contribute, including orations and minor chants,
  without forcing each into an implausibly identical theme;
- address the strongest relevant difficulty or alternative; and
- conclude with its own distinct distillation of the literal, allegorical,
  moral, and anagogical senses.

An element's contribution is shown where the argument uses it: what the text
says, keeps or omits, and which Father's reasoning bears on it. A text the
interpretation touches lightly gets a clause, not a manufactured role. Do not
open or close an interpretation by declaring that every element takes its
place in one movement, and do not certify coverage with a closing roll call
that gives each text a part. All three interpretations of the Claude 1962
Christ the King study ended in such a roll call ("The **Offertory** is the
reading's centre", "The **Preface** gives the reading its order"), and those
pages carried most of the study's asserted significance and texts credited
with its own inferences. In reader prose these are interpretations: "the
first reading" already names the Epistle. The register of every sentence is
governed by [Say what the texts say, plainly](../editorial.md#say-what-the-texts-say-plainly).

The literal sense concerns what the texts assert in context; the allegorical
sense their fulfillment in Christ and his body; the moral sense the life of
conversion and charity; the anagogical sense their final fulfillment. A list
of virtues is not four senses. The spiritual senses remain anchored in the
literal text and checked reception. No single global table substitutes for the
four senses of each interpretation. Stable lane keys in the manifest and audit
make the correspondence inspectable; technical keys need not appear in prose.

Conclude with a short comparison showing what the interpretations share and
where their answers differ. Give each substantial argument one fullest home.
Depth means explaining why an author reads the text as he does and what that
reading changes, not accumulating names or repeating the same application.
Teach the difficulty before resolving it. Identify the speaker and situation,
explain an unfamiliar image or term when it first matters, and let the reader
follow the inference from the appointed words to the interpretation. A compact
quotation, concrete example or comparison earns its place by making that
inference clearer. Repeated abstract conclusions cannot substitute for this
development. These are reader outcomes, not compulsory paragraph labels or a
fixed rhetorical template.

For an ordinary Sunday, roughly 6,000–10,000 words of substantive exposition
(with direct primary-source quotations and developed patristic reasoning) is
the baseline planning floor across every language and across web-primary and
print releases alike, not a quota. The finished expansive PDF occupies 20–50
physical pages, including its terminal apparatus. Evidence and reader value
determine the treatment within that range; reviewers must reject a thin
14–18-page outline masquerading as expansive — even when no PDF is exported —
as well as repetition used to reach the minimum.

Historical orientation can accompany the passage in the study's prose. A date
asserted for Scripture still comes from the shared chronology corpus under
[its profile](../scripture-chronology.md). The expansive study has no fixed
page-2 dossier; its terminal Scriptural Date and Location appendix is
generated by its document type, as described for the concise page below, and
is the home of every date the concise opening prints. Neither study invents a
date to fill a position.
Terminal scope,
used references, generation timestamp, and compact rights colophon remain.

## The concise study

Write only after the expansive study passes cold review. Organize around a
small number of cross-proper questions or movements. Within each, place the
relevant authors and alternative answers beside one another, so the reader
can follow an actual comparison. Successive miniature summaries headed
"Lane 1", "Lane 2", and "Lane 3" do not interleave the alternatives.

Preserve every interpretation's controlling claim, the important agreements
and differences, and the four-sense distinctions where they materially change
understanding. Use brief attribution and precise source notes. A reader should
understand the alternatives without opening the long work, while the full
argument remains available there. Qualifications that affect truth survive
compression. Introduce no new source-dependent claim: a needed new claim goes
back through research and review of the expansive study.

The finished concise PDF targets 10–12 physical pages, including the opening
four pages and terminal apparatus, and web-primary / HTML-only runs are held to
the same substantive extent across every language: roughly 3,200–4,500 words
integrating the interpretations' actual patristic and exegetical reasoning
rather than bulleted theme recaps. The earlier 1,500–2,500-word and one-third
planning limits are superseded. Concision means selecting and integrating the
long study's strongest explanations; reviewers must reject a skeletal 6–8-page
abstract even when no PDF is exported. After the opening, develop the
interpretive differences through the actual exegetical reasoning and pertinent
whole-formulary connections. Do not reach the target through enlarged type,
repeated summaries or copied appendices.

### The first four pages

Physical page 1 contains the complete propers map in liturgical order, followed
immediately by exactly four overview rows: **Literal**, **Allegorical**,
**Moral**, and **Anagogical**. Include every appointed element and identify
options as options. This brief orientation does not replace each expansive
interpretation's own four senses or erase differences developed in the concise
argument. No preceding cover shifts the physical page positions.

Physical page 2 contains only **Scriptural Date and Location**, and no one
writes it. The three documents start from the `proper-study-v1`
[document type](../document-schemas.md#document-types): the type places the
generated page between page boundaries after the opening region, and the
expansive study's generated appendix before its terminal apparatus. Both are
the `scriptural-date-location` projection whose content is fixed by
[Scripture chronology §14.1](../scripture-chronology.md#141-the-propers-wired):
every distinct directly appointed passage once, in canonical then verse order,
with composition, attributed setting, narrated event and their alternatives,
relation labels and unresolved states kept apart, from the leaf's own record.
Authors write no date prose, setting notes or date footnotes on either page or
about it elsewhere. A study may name the appendix in words, as Scriptural Date
and Location, or link it with `\hyperref[sec:date-location]{Scriptural Date
and Location}`. The propers format leaves every section unnumbered, so no
section is named by `\ref` or by a number: print sets an empty number and the
web page a heading count or the bare label. The `section-references` preflight
refuses it from `proper-study` v21.
The owning family's evidence rules -- the
[1962 page-2 rules](roman-1962-propers.md#page-2-scriptural-date-and-location) and
the [postconciliar reader sequence](postconciliar-propers.md#reader-facing-order)
-- are carried by the record and the corpus, not by authored cells.
When the study needs to place another evidence profile beside the default
answer, declare that exact element/profile/relation/subject selection in
`research/chronology-profile-comparisons.toml` before regenerating. The
generated comparison remains visibly distinct from the default cascade; prose
must not splice a separately queried date into the default Date cell or its
explanation.
Postconciliar query inputs identify that edition's own verified appointments
through the adapter specified in the [chronology profile](../scripture-chronology.md).
Research review must inspect the new chronology and its controlling sources;
a formerly date-free study's approval does not cover newly added dates.

### A table that locates the passage

The page answers three connected questions: which appointed passage is this,
what happens or is written and where, and when does that particular thing
belong? Declare `chronology_presentation = "orientation-v4"` and import the
complete generated table defined in [Scripture chronology
§14.1](../scripture-chronology.md#141-the-propers-wired), in the shared
`chronologysharedtable`. Its columns are **Passage**, **Context**, and **Date**.
The generator supplies every cell and row, including concise source-owned
subject and episode labels. Each psalm citation names its numbering explicitly;
the table explains `Vg.` and `Heb.` once. The expansive study's generated appendix
carries each row's sources and fuller evidence, and the concise page points to
it; sites already named in shared subjects remain in the table.
Providers must not author separate table wording or silently omit alternatives.
Leaves published under `orientation-v1` or `orientation-v2` retain their
declarations until explicitly migrated. A row must never pair one passage's label with
an entire composite element's unrelated dates.

Keep narrated events, remembered historical settings, traditional attribution
or an author's ministry, and composition visibly distinct. Name the action:
Israel leaves Egypt; Paul writes from captivity; Jesus tells a parable. A
parable's setting is not a historical date for its fictional characters.
Distinguish the writer's place from the recipients' and the event's place;
say when a location is unknown. Do not replace the occurrence with an abstract
theme. An author's reign or ministry dates that author, never every work
attributed to him.

Retain the generated material alternatives and uncertainty in short form.
Consolidate identical answers within each appointed passage. Keep distinct
passages and their appointed component identities separate even when their
dates match; name long and short forms and response roles explicitly. Full source names,
profile explanations, derivation details and verification detail belong in the
generated expansive appendix and the research record. Short reader-facing comparison
labels and `(derived)` remain visible beside the affected date. A source
qualification that changes a displayed answer remains beside it concisely, with a precise note
to its fuller explanation. Internal profile keys, research statuses, and
sentences explaining what a date does not prove are not table content.

Read the rendered page at ordinary size. A reader must be able to find an
appointed passage and pair its occurrence, place and date without traversing a
paragraph in another column. Group related rows and use white space to make
that pairing visible. Repair excessive wording or duplicated answers before
changing type size; fitting on one page proves only fit. Keep the complete
historical evidence in the expansive study, not in microscopic table cells.

Physical pages 3 and 4 contain **The Propers: Themes and Movement**, a substantive
two-page source-grounded argument. Open with a direct thesis and develop the
Mass's movement through its texts. Both pages must earn their extent through readable
argument rather than decorative space or displaced apparatus. Fill them with
textual detail and the Fathers' reasoning — what each text says, keeps and
omits, and who reads it how — not with connecting sentences that say a text
turns, sharpens, measures or orders the Mass. Orient the reader: follow the
Mass in an order the reader can track, translate Latin, give a Father's point
plainly where his exact words are not needed, and keep one argument to a
sentence. Two pages of authorities with one-line verdicts orient no one. Physical page 5
begins the developed interleaved commentary. Its cross-proper questions deepen
and compare the earlier movement instead of repeating it. This restores only
the opening sequence; the remaining pages follow this three-document contract.

### Declared presentation and physical-page evidence

New `proper-study` runs require schema 2's
`presentation_contract = "interpretive-pagination-v1"`. Its `[presentation]`
table names distinct component keys for `inventory`, `overview`, `chronology`,
`themes`, and `commentary`. The first four are `front-matter` components
available in synthesis mode; the last is its synthesis-only
`integrated-commentary`. An opening component may also be used within the
same owner's research study. The inventory binds every appointed element key.
The chronology component is the generated page
(`generated/scriptural-date-location-page.tex`); its manifest entry declares
`research/chronology-annotations.tex` and `research/chronology-table.tex` as
references, and the page imports each once and carries its own page-two
markers.
The authored `\chronodate{element-key}{\chronologyannotation{element-key}}`
cells of earlier manifests are historical: every proper now prints the
generated page.

Use `zref-user` and `zref-abspage` in the concise entrypoint so settled auxiliary
evidence records physical pages, independent of printed page counters. Place
`\zlabel{triptych:concise:<role>:start}` and the corresponding `:end` around
the actual inventory, overview, chronology and themes content. Mark each
overview row with `triptych:concise:sense:literal`, `:allegorical`, `:moral`,
or `:anagogical`, respectively; each complete marker includes that same prefix.
Use `triptych:concise:commentary:start` at the beginning of the developed
commentary. The component checker owns the exact marker validation.

The print-export gates require inventory and overview on physical page 1,
chronology on page 2, themes beginning on 3 and ending on 4, and commentary
beginning on 5, together with the two PDF length ranges. They also require
settled references. These checks prove placement and declared coverage; cold
review must still judge the actual map, dates, four senses, argument and beauty.
Historical schema-1 and schema-2 publications without this explicit contract
retain their original validation rules. A new run cannot omit the contract to
evade the revised requirement, and old accepted results are not restamped.

## The homily

Write after both studies pass cold review. Address an adult parish assembly
unless the task names another audience. Default to approximately 10–12 minutes
at an unhurried speaking pace — roughly **1,300–1,700 spoken words** across
all published editions and languages (including `es-US`), web-primary and print
alike; record the spoken word count and estimated pace in the production audit.
A timed human delivery is a distinct event and must never be claimed merely
from that estimate.

The spoken body must be ready to read verbatim. It is continuous preaching,
not an outline, commentary about preaching, stage directions, a lesson plan,
or a string of quotations. It need not rehearse every scholarly alternative.
Choose one coherent argument, or a demonstrably compatible combination, and
preserve any difference that matters to that argument. Explain what the
appointed texts say and why, including a meaningful relation between Gospel,
other Scripture, and the Mass's prayer. Let the larger research inform the
whole without reciting an inventory of every minor proper.

Teach plainly. Tell the scene, explain a difficult word, set side by side the
texts the Mass sets side by side, and give the Fathers' arguments in the
preacher's own plain speech. The preacher's voice carries the argument:
quotations are few and short, chosen where the listener needs the words
themselves; a Latin word appears only when the speech explains it; dates and
credentials of authorities belong in the note. Speak to the assembly and end
on the conclusion the argument has reached; a speech that hands every point to
an authority is a lecture assembled from quotations, however plain its
sentences. Write for one hearing: a sentence carries one idea a listener can
hold, and a paragraph one step. Gloss only what a congregation that hears this
Mass every year would not know; explaining the Gradual to it is condescension.
The response grows out of the argument already made: if introducing it needs a
subject the speech has not been about, it is the wrong response. It is spoken
to the people present, in the second person, not described in the third
("anyone who holds authority can…"). Move from attention through understanding toward conversion and
hope. One practicable response may close the application; it comes from the
text and is said once, in ordinary words. A device the text supplies, such as
the Gospel's own question or the Introit's acclamation recalled at the end, may
be used once. Rhetorical devices are not requirements to collect. Until
21 October 2026 this paragraph listed them (a well-formed question, contrast,
measured repetition, a return to the opening image, a specific practicable
response); both providers' Christ the King homilies worked through that list
as a checklist and closed on the same "This week, choose one place…" formula.
The speech uses no maxim closers, recurring tag or motif, relatable inventory
of the listeners' lives, slogan, or stock call such as "take one thing out of
this church", and the universal register rule,
[Say what the texts say, plainly](../editorial.md#say-what-the-texts-say-plainly),
governs every sentence of it. Do not manufacture anecdotes, quotations,
personal experiences, miraculous events, clerical identity, or a Father's
approval of the editor's application.

Separate a brief source-and-delivery note from the spoken body. Keep inline
scholarly apparatus and reader instructions out of the speech; name a Father
naturally when useful. Put exact loci, connection to reviewed interpretations,
audience, word count, and rehearsal findings in the terminal note or audit.
Conclude as preaching; any actual recited prayer must be an exact received
human witness under the universal prayer rule.

The [Homiletic Directory](https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20140629_direttorio-omiletico_en.html),
nos. 6–15 and 25 (checked 17 September 2026), supplies the liturgical
orientation: exegesis and catechesis serve proclamation; the readings and
prayers lead through Christ's Paschal mystery to Eucharistic participation and
daily life. This governs the homily's movement without turning it into a
scholarly lecture. It supplies no claim that an AI has prayed, heard this
congregation, or exercised the ordained ministry.

The homily's governing question and image should grow from the appointed
texts. A familiar pastoral problem may open it, but the exegesis must change
how that problem is understood and answered; the speech states that change as
what the text says, not as a staged turn. In the production audit,
identify that change and the textual detail that makes it possible. Review
whether the argument would substantially survive replacing this Sunday's
readings with unrelated ones; merely naming the proper or adding a verse does
not make a generic sequence specific. Ordinary applications remain welcome
when the text earns them.

## Revise the three texts for their readers

Before submitting a draft, read the words on either side of a sentence
such as “the warning makes attachment concrete.” In the GPT concise study for
22 November 2026, Jesus tells a man in the field to flee without going
home for his coat. Jeremiah tells the exiles to build houses where they
are. In the Secret the people ask God to free them from earthly desires.
If you bring the two commands to that prayer, explain in your own voice
how obedience can require leaving in one place and staying in the other.

In the expansive study, read a paragraph about a Father straight through.
Can a reader tell what puzzled him, which words he noticed, and how he
reached his conclusion? Keep a term such as *propitiation* when the
argument needs it, and explain what it means there. In the concise study,
cover the names of the interpretations and read their answers at the verse
where they differ. If the difference disappears, restore the words or
reasoning that made it intelligible. Say who supplied an illustration.
Paul tells the Romans to wake and put on the armour of light. Chrysostom
describes neighbors stirring and dressing before dawn.

Read the homily through as a parishioner who hears it once. Compare its
invitation with those in recent homilies in the series. A recurring prayer
may warrant a recurring application. Find the particular words that earn
it here. After a scene or a difficult choice, try stopping one sentence
earlier. Keep a short line when it supplies a reason. “Lightning needs no
herald, because it shows itself everywhere at once” explains why Christ's
disciples can disregard a false prophet's directions.

The cold reviewer reads independently, identifies the sentence where the
reasoning becomes clear or goes missing, and returns recurring problems
for revision. On repair, check the wording, attribution and qualifications
against the source. When retelling an illustration, check what the
characters do and why the preacher chose them. Chrysostom's runners make
a greater effort as the prize draws near. Their example gives him a
reason to urge on Christians whose first eagerness has cooled.

See the [plain-prose standard](../editorial.md#say-what-the-texts-say-plainly),
the [guidance on teaching from the sources](../editorial.md#write-to-the-reader-with-gravity-and-wonder)
and the [survey and Advent trial](../../workflows/reviews/gpt-1962-01-advent-2026-11-29/CYCLES.md).

## Composition and review

The maintainer restored the established house typography on 21 September 2026:
Latin Modern, an 11-point article, 0.75-inch margins and monochrome printing.
`src/common/propers-format.tex` owns proper-specific presentation; it is imported
immediately after `common/preamble` and does not change unrelated publications.
Leaf files supply title and running-head fields and substantive components,
not font packages, geometry, title implementations or local table environments.
Discretionary Palatino/Pagella and enlarged single-column homilies are
superseded. New runs declare `format_contract = "propers-format-v1"`.
Historical manifests remain valid until explicitly migrated.

Use `\propertitle{title}{subtitle}{edition}{occasion}` for the full-width
opening. The first field is the liturgical Sunday or formulary name, the
second is an optional upright descriptive subtitle, and the last two fields
give edition/date/use metadata. The macro owns the title page's plain style
and spacing; leaf files do not add page-style commands around it. Use the
shared map/overview/dossier environments for tabular content,
`\properlane{stable-key}{descriptive title}` for each expansive interpretation,
ordinary subsections for its arguments, and one `fourSenses` description
block with Literal, Allegorical, Moral and Anagogical items. Citations remain
in ordinary footnotes or precise prose references with shared type treatment.
Each lane develops its own argument; it does not repeat the concise work's
four-page opening.

The homily alone also imports `common/propers-homily`. Its one
`properhomily` environment encloses only the literal spoken-component import,
after the title and before the terminal apparatus. It sets two columns in the
same Latin Modern body type and ends with a page break. Keep this import out of
both study entrypoints and their web input graph.

The homily environment owns the semantic `Homily` running head. Leaf files use
`\runninghead{...}` for any other short interior head; they do not call
`\markright`, `\fancyhead` or page-style primitives directly.

Import the spoken component exactly once, inside `properhomily`, and each
homily terminal-apparatus component exactly once after it. Do not duplicate
either component elsewhere to influence pagination. Leaf entrypoints and
components must not reset shared page dimensions such as text width, text
height, margins, paper size or column measure; make pagination repairs by
editing real content boundaries and ordinary page-break hints.

Entrypoints contain literal unconditional `\input{...}` commands in reading
order. The template formats content; it must not hide imports behind macros,
conditionals or computed paths. Concise components retain their literal zref
markers and named presentation roles. Page positions and extent remain governed
above, not inferred from a template call. Existing source prose is preserved
in a formatting migration; new chronology still requires a fresh source review.

The component gate, content-review seal, TeX recorder audit, and canonical web
conversion use one recursively resolved semantic source graph. A computed or
otherwise executable file-input mechanism outside its literal graph fails
before review, and recorder-only or converter-only sources fail the downstream
gate. Leaf sources may configure only the documented title/running-head fields;
they must not define, alias, redefine, or undefine shared format commands or
either control sequence of a shared environment. Generated chronology helpers
are the sole narrowly checked definition exception.

For every exported print edition, full-page inspection, log and extraction
checks, embedded-font checks, metadata, substantive-text preservation, and exact
identity of the reviewed artifact remain mandatory. A PDF is a disposable export,
never a tracked publication input. Source/HTML publication does not require an
export or a historical PDF's byte identity.
Do not enlarge type, pad pages or suppress evidence to meet page targets.
No ornamental image is required.

`proper-study` runs source resolution, research and reusable source registration,
cold research review,
study authoring and cold review, concise authoring and cold review, homily
authoring and cold review, source/schema validation, then canonical web
conversion, review, installation and publication gates. A requested print export
adds its selected build and cold full-page visual review. Each substantive
deliverable receives a fresh reviewer with no authoring conversation history.
Give the reviewer the task contract, artifact, evidence, and exact criteria,
not the author's defense or a desired verdict. Review each output on its own
terms as well as against its upstream source.

Findings identify a location, concrete defect, required result, and the owner
that can fix it. Missing evidence returns to research; an invalid whole-proper
argument returns to the study; compression returns to the concise document;
oral clarity returns to the homily. An upstream source, schema, or evidence
change invalidates the affected dependency closure and requires its regeneration
or explicit re-review. A presentation-only change follows the separate
print-template review scope; it does not restamp research acceptance. Changes to
a print artifact invalidate that artifact's visual acceptance. Never edit an
accepted run's state or submit a manufactured pass to advance it.

Record substantial defects exposed by a real run and promote repeatable
lessons into a gate, fragment, or this profile. Keep run-specific review
dispositions in `research/production-review.md`, including iterations, source
limits, substantive word counts, rendered page counts, checked artifacts and
hashes, and remaining limitations. If a workflow change invalidates its pinned
digest, seed a new run from the corrected contract and independently inspect
reused evidence; a rerun may reuse verified research, never an unearned verdict.

## Mechanical and judgment gates

Schema 2 declares `calendar = "roman-1962"` or `calendar = "postconciliar"`,
matching the canonical document path, and rejects cross-family imports.
It names exactly three authored outputs, their local entrypoints, the
canonical web owner, stable element keys, and ordered components with mode
membership. The homily component's `element_keys` declare the elements whose
research informs the speech, which the checker requires to be all of them; they
do not claim the speech recites each, since the homily lets the larger research
inform the whole without an inventory of every minor proper. The manifest's
two to five `[[lanes]]` records name stable keys, authors, existing
source-audit paths, component keys, all four senses, and coverage of every
appointed element. The checker verifies records and include reachability;
it does not prove theological agreement or quality merely from declared keys.

New `proper-study` runs, from version 7, also declare
`authority_contract = "authority-standing-v1"`. Each lane then names in
`carrying_authors` the members of its `authors` who carry the reading. The
checker resolves them through `src/sources/inventories/author-standing-v1.toml`
and requires two distinct persons whose standing lets them carry it, at least
one a Father or a canonized saint, as
[Liturgical commentators](#liturgical-commentators) defines them. It proves
standing, not that both make a developed contribution; reviewers judge that.
Manifests accepted without the declaration keep their original validation.

Cold reviewers decide those semantic questions. Acceptance requires real
source support, coherent and distinct interpretations, truthful comparisons,
four senses for each interpretation, meaningful whole-formulary coverage,
genuine concision, a speakable exegetical homily, prose that meets
[Say what the texts say, plainly](../editorial.md#say-what-the-texts-say-plainly),
and satisfactory composition.
The research and study reviewers must test a consequential textual difficulty
on which an interpretation turns against the actual cited witness, including
the reasoning that makes the
answer persuasive. The concise reviewer must recover each reading's distinct
answer from the concise prose alone before comparing it with the full study.
The concise reviewer must perform the passage-to-occurrence/place/date lookup
on the generated date table. Record the concrete locus and outcome in the review;
a manifest declaration, a source count, physical page markers or the absence
of overflow does not answer these questions.
From `proper-study` version 12, the preflight `references-used` check also
holds every locus a References entry names, in the expansive and concise
studies of a schema-2 leaf. A Bible-list verse or chapter, and a Hebrew-letter
division of Psalm 118, must be cited somewhere in that document. A
commentary's divisions and psalms must be cited as that entry's citation, in
any document that cites the entry by locus at all. Homily, leaf-union and
schema-1 scopes keep the work-level test. Repair a refusal by citing the
locus where the prose relies on it, or by removing the locus from the entry.
The concise References of the Claude Twenty-ninth Sunday listed four loci its
prose never used, and the work-level test had passed them.

The terminal source-publication gate verifies all three declared source outputs,
their current source/evidence review closure, provenance, canonical reviewed web
edition, correct family catalog, release records, and available publication
checks. Requested print exports additionally require exact-artifact inspection
and the physical gates above. Three existing files or a successful build do not
establish the three-document deliverable.
