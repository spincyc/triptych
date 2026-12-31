# Web Editions

This policy governs every provider branch. Its deterministic half is
implemented by `tools/tpt web-edition`, `tools/tpt check-web-edition` and the
per-leaf record `web-edition.toml`; the evaluative half is provider work that
this profile defines.

## What a web edition is

A web edition is the generated reading version of one publication output and
the normal reading surface. The publication manifest identifies the
authoritative plaintext, entrypoint, and semantic roles. Existing LaTeX under
`src/<provider>/<leaf>/` remains authoritative without a lossy conversion to a
new authoring format. A web edition is derived from it when the site is built
and never hand-authored or tracked beside it: there is no second copy of a
publication's text anywhere in Git, and a divergence between the two is a
defect in the converter, not a variant reading.

`guidance/repository.md` governs ownership, paths, and the colophon;
`guidance/editorial.md` governs content quality. A web edition weakens
neither.

## Pipeline

On 2026-11-04 the maintainer decided that the web readers are driven from the
same canonical TeX as the native PDFs, so that no document is duplicated
anywhere. Until then a reviewed conversion of each eligible leaf was installed
as tracked `web/<provider>/<leaf>.md` and `make check-web-editions-current`
proved each byte-identical to a fresh conversion; those 141 files were pure
duplicates and were deleted with that check.

1. **convert** — the `web-editions` browser-product family
   (`scripts/_browser_product_recipes.py`, delivery `site-build`) runs
   `tools/web-edition products`. It converts every reader output — each
   eligible or conditional leaf's canonical edition and its synthesis and homily
   companions, less withdrawals and holds — from that output's own entrypoint,
   with the Pandoc that `src/common/web-edition-toolchain.toml` pins (CI
   installs its exact official binary with
   `scripts/_install_web_edition_pandoc.py`). Every fidelity audit below runs
   on every conversion; one failure fails the family, every failing output is
   named, and nothing partial is adopted. The product is content-keyed like
   every family, so a warm deploy reuses its verified bytes without converting.
   When a family changes, the build can reuse individual reader files whose
   bytes match the current committed descriptor. It converts the remaining
   editions, regenerates the index and checks the complete output inventory.

   Each output converts in a process of its own. Until 2026-11-13 that was a
   fresh interpreter, which parsed the whole source library (about 115,000
   TOML files) and the chronology corpus again for every proper output. On
   2026-11-13 the maintainer decided that each output may instead convert in
   a process **forked from one parent that has already parsed the read-only,
   repository-wide state** every conversion consults: when more than one
   output converts, `share_parent_state` in `tools/web-edition` fills the
   source-library indexes, the chronology and Bible tables, and the work
   tree's revision state, and `SHARED_CACHES` names each cache it may fill.
   Each is a pure function of repository inputs, keyed by no leaf; the
   chronology caches stay valid only while their inputs' file identity, which
   each conversion's assembly checks again, is unchanged. The isolation
   guarantee is unchanged: **one leaf's macro and parse state can never reach
   another's.** The parent
   converts no leaf, it forks only while single-threaded, it refuses to fork
   while any other cache of a repository module holds anything
   (`parent_leaf_state`), and no process converts two outputs; a worker pool
   that reused processes would break this and is not allowed. A child killed
   by a signal fails the family like any other failing output.
2. **figures** — a TikZ picture becomes an image named by its source identity
   (`scripts/_web_edition_figures.py`). `make web-figures` (`tools/web-edition
   figures`) compiles each new figure twice, standalone with its leaf's own
   preamble, to SVG, and refuses one whose two compilations differ. Pages can
   reuse an SVG when its size and digest match the checkout's figure record
   for the current inputs and pinned compiler image. A missing or unrecognized
   figure takes the two-pass compilation path inside `TEXLIVE_IMAGE` with
   networking disabled.
3. **install** — the site renders the verified product and the compiled
   figures; `tools/public-alpha` refuses a reader whose product or figure set
   is missing, stale or altered.

`make browser-data-web-editions` builds web readers deterministically via
`tools/web-edition products --incremental`, converting only leaves whose inputs
changed and rewriting `web-editions/index.json` in canonical order. `make
check-web-edition-conversions` (`tools/web-edition check`) converts every
reader with every audit and writes nothing; `--leaf <provider>/<leaf>` checks
one leaf's outputs. `make web-editions` writes one provider's eligible leaves
under `build/web/` for inspection only.

## Review

Generation is not a publication decision, and with no tracked copy there is no
install step at which a reviewer could hold bytes back. "Reviewed" therefore
means three separate, stated things:

1. **Converter tests** (`tools/tests/test_web_edition*.py`) fix every construct
   the converter handles and every loss it has met.
2. **Build-time fidelity checks** run on every reader at every conversion and
   fail the build: complete text coverage in order where the converter can
   prove it (table-cell openings, title fields, payload macros, chronology
   annotations, the curriculum's word-by-word coverage), paragraph integrity,
   heading counts, anchors and internal targets, quotation and list structure
   as the site renders them, footnote counts, figure tokens, no fenced div,
   raw TeX, model metadata or unbalanced reader mark left behind, and the rights
   colophon and revision timestamp present.
3. **Inspection records.** `web-edition.toml` states the leaf's eligibility
   and, separately, when and how its conversion was last looked at:
   `inspected` (ISO date), `inspected_by` (who: a person, or the provider,
   model and lane or run), and `inspection` (how: rendered at which widths,
   compared against what), all three together; `[companions.synthesis]` and
   `[companions.homily]` record a companion reader's own inspection the same
   way. A reader without an inspection record is **converter-verified only**.
   Never record an inspection that did not happen, and never infer one from a
   neighbouring leaf, an earlier conversion or a passing build. `reviewed`
   dates the last review of the declaration itself; for a leaf whose edition
   was tracked before 2026-11-04 it is also the date that edition passed the
   former install-tier review.

In a `proper-study` run the cold reviewer of each document reads its converted
page, and the run's `publish` step records that as the reader's inspection. The
record says only what was done: the page was read as converted text, not
rendered at any width. A conversion that changes after its inspection is
converter-verified again until someone looks at it.

## Eligibility

Every publishable leaf declares its own eligibility in `web-edition.toml`
beside `publication.toml`. `make check-web-editions` validates the declaration
mechanically: a missing record is an error, so a new publication cannot
default to eligible by silence.

- **eligible** — the document's meaning survives reflow. No declared
  blocking construct, and none found by the scanner in the leaf or in the
  web-active input closure. A construct confined to the true/print arm of an
  explicit `\\ifdefined\\TriptychPrintEdition ... \\else ... \\fi` branch does
  not enter that closure; the always-included source must provide its complete
  textual equivalent, and the normal fidelity review must verify it.
- **conditional** — the meaning depends on a named print construct (wide
  matrices, diagrams, paired-column bilingual text, gated answers, write-in
  forms) that the reader sets in its own way under
  [Conditional constructs](#conditional-constructs). Since 2026-11-04 a
  conditional leaf has a reader like an eligible one. The record still names
  every construct it uses, and the scanner still holds an `eligible`
  declaration to having none.
- **ineligible** — the page itself carries the meaning (duplex cards,
  page-matched workbooks, server guides). These publications retain their
  canonical sources and native print editions and have no web reader:
  ineligibility describes layout, not quality, importance, or release status.

Every admitted output of an eligible or conditional leaf has a web reader, its
companions included; an ineligible leaf's outputs keep only their print pages.

Declaring `eligible` against a document that uses a blocking construct is a
gate failure, not a judgment call. Reclassify the leaf or remove the
construct.

The eligibility fixes the record's other fields, and `tools/check-web-edition`
refuses any other combination. An `eligible` record writes
`blocking_constructs = []` and **must not carry `basis` or `rationale`**; it
is refused if it carries either, even an empty one. A `conditional` or
`ineligible` record lists its constructs in a nonempty `blocking_constructs`
and requires both: `basis`, a lowercase kebab-case token naming the obstacle
(`diagram-dependent`, `page-size-ceiling`), and `rationale`, nonempty prose
explaining it. Reclassifying a leaf as `eligible` therefore deletes both
fields.

Withdrawal is not an eligibility, and is never written as one. A publication
the maintainer withdraws keeps its sources and its declaration, which adds
`withdrawn = "YYYY-MM-DD"`, the date of the decision; its eligibility goes on
stating what the layout allows. A withdrawn leaf has no reader:
`tools/web-edition` converts none of its outputs and `check-web-edition
--list-eligible` omits it. The decision is recorded where its collection
records scope — for the propers, [the production plan](liturgy/propers-production-plan.md).
The first was the held Claude 1962 Fourteenth Sunday after Pentecost on
2026-10-01, whose web edition no evaluation had ever reviewed.

## Conditional constructs

The maintainer decided on 2026-11-04 that the 60 conditional publications be
converted despite their obstacles. Each construct has one rendering; a new
construct, or a new use the converter cannot model, stops the conversion until
it has one.

| Construct | Reader rendering | Owner |
| --- | --- | --- |
| `rule-line` | Write-in space stays visible: a ruled answer area sized from the TeX space (`.web-response`) or an inline blank (`.web-blank`) | `scripts/_web_edition_curriculum.py` |
| `solutions-enabled` | Answer keys keep the PDF's place and order, each collapsed in its own `<details class="web-answer-key">` under its heading; never interleaved, never hidden text | `scripts/_web_edition_curriculum.py` |
| `tikzpicture` | An image compiled from the picture's own TeX, shown at its print size (a narrow screen scrolls it sideways rather than shrinking its labels); alt text is the caption, if any, followed by every label the figure carries | `scripts/_web_edition_figures.py` |
| `multicols` | One column | `scripts/web-shim.tex` |
| `landscape` | Its tables keep a readable width and scroll sideways (`.web-wide-table`) | `tools/web-edition` |
| `paired-minipage` | Side-by-side columns that stack on narrow screens (`.web-columns`); a lone minipage is plain content | `tools/web-edition` |
| `single-page-length` | Ignored: the reader is one long page, exempt from the 1 MB link-preview page limit up to 4 MB | `tools/public-alpha` |

The Ecclesiastical Latin curriculum is a TeX-programmed course. Its adapter
runs the course's own selection — units, worksheet variants, assessments,
answer switches and the memory and reader registries — as TeX does, and
refuses any construct it cannot model rather than guessing. Reader marks the
converter writes as HTML comments (answer keys, columns, wide tables) are
expanded after rendering by `scripts/_web_reader_markup.py`, which refuses an
unbalanced or unknown mark. The reader styles live in
`src/web/browser/shared/publication-reader.css`.

## Section contents

An eligible leaf may declare `contents = true` in `web-edition.toml` to place
clickable section contents immediately after its title and subtitle. The field
is optional, defaults to `false`, and accepts only a TOML boolean. The converter
generates the site's `[TOC]` marker; the renderer derives link labels and targets
from the article's top-level sections (H2), without print page numbers or a
second authored list of headings. Review the rendered links with the edition.

An omitted or false field preserves the existing conversion. Schema-2 proper
studies continue to retain their explicit source-position contents; opting in
does not add a second list or move that list. This field neither changes PDF
contents nor grants web eligibility or publication acceptance.

## Rights and provenance

A web edition reproduces the document's rights colophon
(`\TriptychRightsNotice` in `src/common/preamble.tex`) and its
reader-facing revision timestamp — the edition's derived stamp, under
`guidance/editorial/metadata.md` (§ Revision timestamp) — in readable form on the page a reader
actually reaches. Model identity, qualifiers, effort, agent/runtime details,
and contribution history remain only in tracked audit records; the audit
refuses a page that names a contributed model or carries a bold "Model:"
field, while the word itself is content (the Latin course's model answers).
A web edition that drops the timestamp or rights colophon is not publishable.
The colophon rule in
`guidance/repository.md` binds every rendering of a publication, not only
the PDF.

## Fidelity

A web edition never introduces content absent from its declared source edition,
and never silently omits content present in it. Web conversion does not require
a generated PDF and uses the canonical source as its fidelity reference.
Permitted differences are layout adaptations only: reflow, single-column
collapse, table linearization,
substitution of a described equivalent for a purely decorative rule or
frame. Any material omission — a dropped appendix, matrix, diagram, or
apparatus — is declared in the record's rationale and visibly in the web
edition itself. An undeclared omission is a defect.

The converter's job is to make omission impossible to miss, because the
reader deletes silently and exits zero. Known deletions, all now handled
in `scripts/web-shim.tex` or `tools/tpt web-edition`: a `\multicolumn`
cell loses its contents; a `>{...\arraybackslash}` column prefix
swallows the token opening every cell in that column, so dates and book
numbers vanish from a citation; `\cmidrule` leaks its span into the
following row, including from inside a leaf's own row macro, where the
postconciliar `\dossierevent` put "2-4" before every narrated event and
dossier note, so the audit now refuses a span pandoc kept without
attributes; a starred row end, `\\*[-0.06em]` in the postconciliar
`\unitphase`, set its length before the next row's first cell, and a
body row ending `\\*` set its star there; pandoc takes the number
opening a cell, or following a command in running text, as an argument of
many commands it otherwise ignores -- `\RaggedRight`, `\centering`,
`\noindent`, `\relax`, `\normalfont`, `\ttfamily`, `\newpage`, `\endfoot`
and more -- so the parish ledgers, the institute timelines, the assembling
reference, both 1962 calendars and the la Salette and Guadalupe acts lost
dates, years and ranks: a column prefix now keeps only the declarations
pandoc renders (weight, shape, size) and `\raggedright`, at any brace
depth; row-level page and spacing commands are closed with an empty group;
the rest are closed where a number or a macro parameter follows; and the
row-opening audit, reading the body as assembled before the converter
rewrites any of it, refuses an edition in which any source table cell's
opening is missing from the output's cells, so neither a variant nobody has
met yet nor the converter's own rewriting can lose one silently; pandoc
drops `\textemdash` and `\textendash` with the number after them, so they
are set as the characters, the space after them read as TeX reads it and
never across a blank line, which once joined two paragraphs; a longtable declaring `\endfirsthead` and
`\endhead` published its header twice, the continuation head as the first
body row, so only the first head is kept, each longtable read alone and in
either order of its heads, and the audit refuses a first body row that
repeats its header; a `\multicolumn` span lost the face its own spec
declares until that face was carried into it; `\cline` leaked its span as
`\cmidrule` did; a column prefix broken by a paragraph break, `\raggedright` after
`\bfseries` or a blank line after `\endfoot`, set each cell as an empty
bold paragraph with its text unbolded after it and forced the table into
HTML, so the converter's table filter now restores the cell as TeX sets
it, leaves a `\multicolumn` span its own face, split or not,
because a span replaces its column's prefix, writes bold inside bold once,
and the audit
refuses empty or nested bold; `\endnote` disappears with its citations; an `enumitem`
option list takes every `\item` label with it; a comment between a
`\newenvironment`'s groups hides the definition from the audit; an
edition conditional written inline, `\ifdefined\TriptychSynthesisEdition
… \else … \fi{}`, was spliced with the newlines that surrounded it and
so cut its sentence in two at a paragraph break, which the paragraph
audit now catches by its shape; a macro whose text opens with a
bracket, `\notread{…}` setting the unappointed half of a verse, was read by
pandoc as the optional argument of the `\nopagebreak` ending the quotation
environment before it and deleted with it, so every such macro now reaches
pandoc behind an empty group and the audit requires each call's words in
the output; two quotation environments in a row, such as a psalm's response
and its verses, were written as two blockquotes with only a blank line
between them, which the site's Python-Markdown reads as one quotation, and
forty editions of both providers set as one what the PDF sets as two until
2026-09-25, so a pandoc filter now writes `<!-- end of quotation -->` between
any two adjacent quotations and the audit, rendering every edition with two
or more quotations with the site's renderer, refuses one with more or fewer
blockquotes than the quotations pandoc read; pandoc indents what a list item
holds after its first paragraph by the width of its marker, two columns under
`- `, where the site's Python-Markdown needs four and sets a nested list so
indented as more items of the list around it, so both Claude calendar
references printed each witness's components as siblings of the witness until
2026-10-01: the converter now indents such an item's content four columns,
moving nothing in an item that holds only its first paragraph, and the audit,
rendering every edition in which an item holds more than one block with the
site's renderer, refuses one whose list items differ in depth or in block
count from those pandoc read;
and pandoc cannot expand the `\if\relax\detokenize{#n}\relax`
test with which `\propertitle` omits an empty field, so every proper title
block lost its second and third lines while their words still stood in the
opening prose. The shim now sets each field as a line of its own, and the
audit requires the non-empty fields of every title macro as consecutive
blocks in source order. When you meet a new one, add the audit
that catches it, not just the fix. A macro the shim does not define and
the audit does not know stops the conversion by design — extend the shim
rather than dropping the leaf.

A leaf's definitions reach pandoc and the row-opening audit in document order,
the last assignment to a name standing, as in TeX. A `\def` that followed a
`\newcommand` was once left behind, so the edition set the `\newcommand`'s
text where the PDF sets the `\def`'s, and the audit, reading the same
definitions, agreed with it. `\def` and `\gdef` whose parameters are plain
`#1`…`#n`, and `\let` to a macro the converter knows, are now carried and
modelled — in the body, within their groups — and `\providecommand` defines
only a name not yet defined. What cannot be modelled is refused, never
rendered, whenever the name it assigns is one the converter knows or one any
web-active text uses: `\edef` and `\xdef`, a delimited parameter text, a name
computed by `\expandafter` or `\csname`, `\let` to a primitive or built-in,
and an assignment inside a preamble group or deferred argument. Also refused
are any assignment to a name the web shim defines, since the converter cannot
tell whether the shim's web definition or the leaf's should stand; a
`\newcommand` of a name a `\def` or `\let` already holds, which stops TeX; and
any definition inside a table cell, which TeX confines to its cell and pandoc
neither confines nor sets as a table. An assignment to a name nothing uses,
such as the url package's `\UrlBreaks` in the Aquinas life, is left as it
was, and an edition switch such as `\TriptychPrintEdition` is never carried,
because the converter selects the web branch itself. An assignment a macro
makes when it runs is pandoc's to make, and the audit does not follow it: a
table cell that depends on one is audited against the earlier definition, and
so refused rather than passed.

Three differences from TeX remain. Source/content review must account for them
without assuming that normal deployment compiles a PDF:

- A second `\newcommand` of a name keeps the first definition. TeX rejects
  that duplicate; the source must be corrected before reader release.
- A `\newcommand` inside a preamble group is carried as if at top level. A
  later use outside the group is undefined to TeX and must be corrected in
  source. A use inside the group gets the same text either way.
- An unbraced `\renewcommand\name` is not carried. The one case,
  `\subsubsection` in Claude 55's `format.tex`, restyles a heading, and the
  web edition renders headings itself.

An explicit `\multicolumn` retains its source column count as an HTML
`colspan`; the converter uses an HTML table when a pipe table cannot carry
that geometry. The table filter removes only empty padding added by the
LaTeX reader, checks the resulting grid against the source column count,
and the audit checks that those spans survive the site's Markdown renderer.
Full-width notes must not collapse into the first column with empty cells
beside them: the authored chronology tables exposed that loss in visual
review on 2026-11-04.

Two other adaptations remain deliberate. In the dossier of the shared proper
format — `\dossierprose` and `\dossierevent` in a `dossiertable`, in a
leaf declaring `format_contract = "propers-format-v1"` — each note is set
as a paragraph directly beneath the row it annotates, and the table
resumes after it under its own header row, as a longtable repeats its
header on each page. The maintainer decided this on 2026-09-23: written
into the first cell of a padded row, those notes stood in the table's
narrowest column, and the Eighteenth Sunday's dossier ran about 8,900 px
tall at 1280 px wide, against about 3,900 px lifted out. Other source-declared
spans, including a leaf's own dossier notes, retain their table geometry.
And a `<` inside quoted matter is
written `\<`, which the site's Python-Markdown does not consume, so the
backslash reaches the reader; the escape set the converter emits is
pandoc's, and narrowing it to the site's is a change to every
edition that carries one.

The site presents a dossier's tables without clipping any column, as the
maintainer also decided on 2026-09-23: an ordinary four-column table at desktop
widths, and at the stylesheet's 760px breakpoint each row set as two lines of
two, unit and citation over location and date, beneath a header block of the
same shape. `release/public-alpha/assets/site.css` finds the dossier by its
section heading's id, `sec:date-location`, the plain heading's slug
`scriptural-date-and-location`, or the appendix heading's slug
`appendix-scriptural-date-and-location`, and `tools/tests/test_public_alpha.py` holds
every edition to those ids, so a converter change to that heading moves the
stylesheet with it.

## Componentized proper guides

Generated chronology annotations may be imported by a body component as well
as by the preamble. The converter expands their visible payloads, omits the
generated definitions themselves, and audits each rendered call. Only the exact
generated lookup helper is exempt from the unknown-command scan; duplicate
annotation keys across preamble and body remain an error.
The payload audit treats TeX double quotation marks and their rendered curly
forms as equivalent, as it does smart apostrophes and dashes. This changes only
the comparison: missing or changed words and missing repeated calls still fail.
Without that equivalence, Claude's Seventeenth Sunday study was refused even
though its Daniel chronology correctly rendered “seventy years”.

Since 2026-09-21, schema-2 proper studies retain an explicit `\tableofcontents`
at its source position as links to the web page's top-level headings, without
print page numbers. Their description lists, including `fourSenses`, render as
semantic definition terms and bodies; the site gives the terms bold weight and
sets `.nodecor` cues upright inside italic quotations. These resolve the
earlier proper-study navigation and label losses; the existing regression
tests cover both conversion and the site's renderer. The legacy conversion
dialect for other publications is unchanged.

When a proper profile authorizes `proper-components.toml`, the canonical
research mode is the full study's reader. The converter reads the canonical
entrypoint and every `research` component.

Since 2026-11-04 every synthesis and homily companion has a reader of its own,
converted from its own entrypoint (`synthesis.tex`, `homily.tex`) with that
edition's switches selected (`\ifdefined\TriptychSynthesisEdition`,
`\ifdefined\TriptychHomilyEdition`; the print switch is never the web's), so it
shows the companion's own concise or spoken prose, not the canonical study's.
Before that date a companion had only its print page and the canonical HTML
stood in for it. Companions share their leaf's `web-edition.toml`: the leaf's
eligibility governs them, and `[companions.synthesis]` and
`[companions.homily]` record their own inspections. A companion reader is no
second editable source; it is converted from the same tracked sections as its
print edition.

Component boundaries become semantic headings, stable element keys become
durable anchors, and relation evidence classes remain readable text rather
than styling alone. Component-scoped references accompany exactly the
components that use them. Preflight rejects a component included in one mode
when it depends on a component omitted from that mode.

For a current schema-2 proper, conversion assembles exactly the same recursive,
literal source graph accepted by the component checker. A source present only
in TeX's recorder or only in the converter is an error. Generated Markdown uses
semantic `<br>` elements where a hard break is needed and contains no trailing
spaces or tabs.

For schema 2, author one explicit `\label{proper-<element-key>}` at each
appointed text or its rights-safe locator. Put it immediately after a heading
that names only that element, or immediately before the element's paragraph
when a heading groups several texts. Optional alternatives have their own
declared keys and targets. The converter verifies exact coverage and unique
source and rendered targets; it does not infer a liturgical role from a Bible
reference or a combined heading. Label placement remains a source-review
judgment. A missing or misplaced source label belongs to the study author;
loss of a correctly placed label in conversion belongs to the converter.

The shared proper format sets `secnumdepth` to 0, so no section of a schema-2
study has a number in print, and a `\ref` to one prints none. Pandoc numbers
sections regardless, and names a label it left as a bare span by its key in
brackets, so until 2026-12-08 such references read "Appendix 8" or "section
[sec:house-for-ever]", which neither output shows, and the target audit passed
them because their targets existed (a cold web review found it on
2026-12-07). In a document whose format numbers no section, the converter now
names each `\ref` by its target's heading, as it names a `\pageref`: the
heading that carries the label, or the heading that a bare label directly
follows, as a label written after `\properlane` does, since that macro labels
its own heading `lane-<key>`. A section sign before the reference belonged to
the number and goes with it. A reference with no such heading (a missing or
repeated label, or one set within text or a list) is refused with the source
lines that write it, as is any other reference command pandoc would number,
and the audit refuses any internal link still named by a bare number or a
bracketed label. Refusing every such `\ref` instead would have stopped the
site build on published studies that name the date appendix this way. A
numbered document keeps pandoc's numbers. An author still does better to name
a section in words.

## Publication reading interface

Provider publication readers and their print pages share a
scoped reading interface (singleton `print/` pages with no sibling documents or
companion treatments omit the empty reader wrapper and stand directly in the
shared reading shell). Proper-study actions are named **Full Study Guide**,
**Synthesis** and **Homily** according to their declared output roles, and each
leads to that output's own reader; an output without a reader (an ineligible
leaf's) links directly to native PDF generation (`?print=1`) from catalogues
and `/texts/`, keeping its `print/` page as the manifest source and
new-tab/no-JS fallback. **Generate PDF** remains the separate native
printing action, first among the page actions at the end of the reader's
one-line toolbar, before **Copy section link**; the toolbar's composition and
the actions' look are owned by
[corpus-browser-vision.md](corpus-browser-vision.md#page-actions)
(2026-11-17). The shared
presentation uses a broad responsive reading plane, collapsible section
contents and stable section permalinks. Preserve source text, existing heading
IDs, footnote targets, revision and rights notices. Reader controls belong
outside source-owned and print-verified content.

Previous/next and selection controls expose admitted publications within their
declared collection and provider. Since 2026-12-01 liturgical series keep
reader-facing order rather than raw filenames: seasonal handbooks follow the
liturgical year (`advent` first), altar server guides group per `(provider,
directory)` in catalog progression, sanctuary pictorial dictionaries place
`comprehensive` first and trim shared leading `Prefix: ` titles (20+ chars) in
selector `<option>` text while preserving full titles in `title` attributes,
and core Missal references (`mass-ordinary`, `assembly-reference`,
`calendar-reference`) group per `(provider, rite)` in catalog order. Redundant
shell chrome is omitted: 1-item document selectors, 1-output `Treatments` bars,
and—on thin `print/` landings with no section headings—the sidebar Contents,
reading progress bar, Copy section link action, and duplicate identity line;
`aria-current="page"` on `Treatments` marks only the output matching the
current route. On screen, when the sticky sidebar Contents is present, the
in-body `[TOC]` block is suppressed via CSS while preserving sealed body HTML
and print/fallback visibility; documents with 40 or more headings and `h2`
children group subsections under collapsible per-chapter `<details>` controls
with directly clickable `h2` links and scroll-driven expansion of the active
chapter. Treatment links come from the publication's
declared outputs; unavailable outputs are never invented. Sunday names and
civil dates remain distinct: do not infer a civil occurrence from a title or
series number. Ordinary links and fragment addresses remain usable without
enhancement JavaScript. Session/history position recovery yields to explicit
section links and remains usable with storage unavailable.

**A reader in another language speaks that language (2026-12-12).** A
publication's language follows from its listed `edition-locale` segment
(`misal-romano-tercera-edicion-es-us-2018`) or its declared
`unqualified_collections` infix (`liturgy/roman-rite/1962/es-us/...`,
`theology/es-us/...`), as settled in
[language paths](repository.md#language-paths). A Spanish reader is wrapped
in the same layout with `es-US` chrome: `<html lang="es-US">`, the Spanish
header, footer and breadcrumbs, and breadcrumbs leading to the Spanish
catalog. The reader's own words (Previous and Next, the selector, Contents,
Treatments, **Estudio completo**, **Síntesis**, **Homilía**, **Generar PDF**,
Copy section link) come from that language's `reader_*` and `treatment_*`
strings in `release/site-languages.toml`. The words `publication-reader.js`
shows travel in the shell's `data-reader-strings` attribute, which only a
non-default language's reader carries, so English readers are byte-identical
to before. The reader body's own rights colophon and revision label are the
print edition's words, not the site table's: a leaf in another language calls
`\TriptychSetLanguage{<tag>}` (from `common/language-<tag>.tex` or
`common/propers-language-<tag>.tex`), and
`tools/web-edition` restates the shim's notices and localized environment
labels in that language from `common/preamble.tex`'s
`TriptychRightsNoticeText@<tag>` and `TriptychRevisedLabel@<tag>`, then audits
for that language's labels. So both editions share one source of those words.
Release catalog discovery also reads `release/site-languages.toml` through the
document schema, and the `documents` and `web-editions` browser-product recipes
declare that table alongside `src/` so a language change invalidates the
affected products.
A Spanish reader's Previous and Next stay within Spanish publications:
siblings are grouped by publication language and collection. The header's
language switch opens the counterpart edition when it is published and is
marked planned when it is not.

Keep this interface opt-in. It does not restyle the Missal or other browser
apps, and screen layout does not alter the native print edition's source or
physical geometry. Verify wide tables, narrow-screen reflow, keyboard focus,
history and the Print action on actual generated documents before accepting a
reader presentation change.

## Browser printing

The complete-edition **Generate PDF** action renders the selected canonical
TeX output with its original engine, templates and fonts. It lives on the
output's print page, `print/<provider>/<output>.html`. Each document page
carries one **Generate PDF** action at its top that links there with
`?print=1` (`_native_print.reader_action_link`): first among the page actions
at the end of a publication reader's toolbar, and at the end of the breadcrumb
row on a source reader without that toolbar (2026-11-17, superseding "at the
head of the content", where it stood in a row of its own). Every **Generate
PDF** control, the print page's own button included, is a page action with the
one shared look in [`site.css`](../release/public-alpha/assets/site.css)
([Page actions](corpus-browser-vision.md#page-actions)); since 2026-11-17
[`native-print.css`](../src/web/browser/shared/native-print.css) keeps only
the print page's layout and states. Catalogue tables do not carry **Generate PDF** beside a web reader: since
2026-11-16 web-readable documents link their reader page, where **Generate PDF**
lives in the toolbar. Since the maintainer's 2026-12-09 refinement, PDF-only
outputs with no web reader (such as altar server guides, 1962 sanctuary
pictorial dictionaries, quick-reference matrices, and workbooks) carry `?print=1`
directly on their main catalogue and `/texts/` links so a plain click generates
the PDF in place instead of landing on a stub page with only a **Generate PDF**
button ([repository](repository.md#public-navigation-and-catalog)). The same
distinction holds for an instrument's table: Encyclicals links each source
reader as `Read source` (carrying **Generate PDF** on the reader page), while
the Texts listing links PDF-only publications directly as **Generate PDF** and
the Sources reader's complete-Bible print requests the PDF directly from its
page. Since the maintainer's 2026-11-06 request such a link
does not leave the page. On a plain click
[`native-print.js`](../src/web/browser/shared/native-print.js) reads the
edition's selection from its print page and generates the PDF in place, under
a small progress popover beside the link: stage, progress bar, cancel, then the
finished PDF, or on failure a link to the print page. A new-tab or modified
click, or a page without JavaScript, still opens the print page. The
publisher loads the controller on every page whose content carries such a
link. The selected source includes its
declared body, notes, appendices, references, revision, and rights notices.
Existing rights and hold/withdrawal rules still govern admission. The print
page and its route rule are owned by [web data](web-data.md#native-print-pages-and-source-bundles).

The maintainer's 2026-11-03 clarification requires generation on demand from
canonical sections and current shared styles, without a maintained PDF corpus
in Git or elsewhere. The current implementation uses native WebAssembly TeX in
the browser. Source and style changes do not require a corpus PDF rebuild before
deployment. Disposable browser results may be reused only under the current
input identities. Neither a historical PDF nor a browser's own print dialog
substitutes for current native generation. Show progress and errors; never
silently change the typesetting engine or fonts. The
[repository contract](repository.md) owns this output and cache boundary.

The site no longer lays HTML editions out for the browser's own Print or Save
as PDF; that reflow system was removed on 2026-11-04 by maintainer decision,
superseded by native generation. A browser print of a reader page prints that
page as shown; it is not a print edition.

Use `tools/print-document` for the corresponding local native recipe and its exact-artifact
review, as described in [printing](../docs/printing.md). Neither mechanical
source coverage nor a successful print dialog confers editorial or physical
printer approval. Print controls must name the format they produce; an HTML
route is not a prebuilt PDF download.
