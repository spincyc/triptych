# Triptych corpus browser vision

## Status, authority, and scope

This is the accepted governing product, visual, and interaction architecture
for Triptych's non-PDF public surfaces. The A2 product architecture is accepted
with the coordinator amendments D1–D20 in
[corpus-browser-master-plan.md](corpus-browser-master-plan.md). The A3
Reader/Catalogue/Instrument system and A4 shell, Jump, and contextual-navigation
work are accepted as foundation direction. That acceptance authorizes
non-liturgy foundation implementation and real-data design; it does not freeze
the synthetic prototype's pixels or accept any production route visually.

Independent review of Wave 1 at exact head `e42b928...` accepted C0 Home, C1
Publications, D0 Reader, and E0 Catena as design contracts and required bounded
corrections to F0 Sources and the shared non-Liturgy shell. Independent review
of correction head `ecbd93a0575c4b890cc814af7cd20d01f5af7beb` then recorded
**F0 Source Library — ACCEPT** and **Shared non-Liturgy shell — ACCEPT**,
closing those design-review gates. Accessibility and resilience remain
accepted production requirements with production proof outstanding; that review
accepted HTML browser print only as a non-canonical fallback. Current native
generation follows the separate printing contract below. A prototype, passing
local gate, branch push, or coherent appearance does not authorize production
cutover.

This document owns the active site-wide product and visual rules. The master
plan owns the coordinator disposition and program boundaries; the
[corpus-browser-roadmap.md](corpus-browser-roadmap.md) owns execution state,
evidence, next actions, and review disposition; and
[corpus-browser-implementation.md](corpus-browser-implementation.md) owns
generator seams, technical risks, and implementation sequencing. Surface
semantics remain with their more specific guidance.

The more specific
[liturgy-browser-vision.md](liturgy-browser-vision.md) continues to govern
liturgical identity, selection, modes, source behavior, URL state, and reader
semantics. This vision reuses its accepted calm reading, disciplined measure,
restrained chrome, useful first viewport, source honesty, responsive reflow,
and accessibility principles. It does not weaken or casually replace the
Liturgical Instrument.

Native PDFs retain the authored printable layout and are generated on demand
from canonical sections and current shared styles. [Repository guidance](repository.md)
and [printing](../docs/printing.md) own their assembly, cache and review contract.
This vision neither redesigns native typography nor makes HTML browser print a
substitute for it.

## Product promise

**The corpus is the product. Pages are typed views into it.** A reader should
be able to identify the object in view, read or inspect it without irrelevant
chrome, follow every supported relationship to its source or corpus context,
and preserve a citation-quality address. Visual polish may subordinate detail;
it may never blur work, edition, artifact, segment, passage, provider, rights,
availability, jurisdiction, recension, or uncertainty.

Triptych is not a magazine, document dump, dashboard, or set of unrelated
microsites. It is one source-first corpus with three accepted surface
archetypes:

1. **Reader** — sustained text such as a publication, Scripture chapter,
   source passage, or liturgical reading.
2. **Catalogue** — discovery and selection such as Home, the seven portals,
   Publications, and future typed search.
3. **Instrument** — data-dense research such as Commentary, Sources, History,
   Law, and the Liturgical Instrument.

These archetypes share semantic tokens, identity language, accessibility
behavior, URL discipline, and typed contextual-navigation grammar. They do not
share one universal composition. A hybrid route may combine archetypes only
when each part retains a clear task and reading order.

## Corpus information architecture

### Public places

The accepted compact global vocabulary is:

| Label | Current destination | Role |
| --- | --- | --- |
| Publications | /texts/ | all browser-readable and canonical-PDF treatments |
| Sources | /sources/ | Work → Edition ownership with Passage → Artifact/Segment evidence |
| Scripture | /scripture/ | editions, numbering, reading plans, and passages |
| Liturgy | /liturgy/ | protected Day and Propers Liturgical Instrument |
| History | /history/ | acts, stations, versions, and changes |
| Law | /law/ | code-qualified canons and act history |
| Commentary | /catena/ | passage-linked voices and support state |

**Publications** is the accepted public label for /texts/. The route does not
change, and the Publications browser is a discovery view rather than a second
canonical catalogue. Each publication keeps exactly one owning catalogue and
one canonical PDF home.

The Triptych wordmark is a Home affordance. A separate visible Home navigation
item is optional and survives only if real 1024-pixel and 200%-text evidence
shows that the masthead remains calm. The accepted information architecture
does not freeze the number or geometry of visible desktop links; lower-priority
destinations may enter Menu earlier than the foundation prototype did.

The seven editorial portals remain, in order and with their established muted
color identities: **Faith** in white, **Scripture** in gold, **Liturgy** in red,
**History** in green, **Formation** in violet, **Mary** in rose, and **Law** in
black. They organize publications and provide durable corpus orientation; they
are not another global application hierarchy. A material change to their
names, order, or color identities requires an explicit amendment to
[repository.md](repository.md), not a silent homepage redesign.

### Task entrances

Home should orient by honest tasks while retaining the seven portals:

- read a publication;
- find a text or canonical PDF;
- trace a source passage and its exact witness;
- follow Scripture and commentary;
- compare or follow a liturgical or historical change;
- look up a canon in its governing code.

These entrances are a calm orientation layer, not dashboard widgets. Counts
may appear only when generated from the same release artifact and labelled with
the counted object type. Recent and featured material require a deterministic
repository-owned rule; otherwise they are omitted.

### Object and provider identity

Source identity has five distinct record types: **Work**, **Edition**,
**Artifact**, **Segment**, and **Passage**. Work owns Edition; Artifact, Segment,
and Passage are edition-owned siblings, while a Passage is controlled by an
Artifact directly or through a Segment. Human citation, stable internal ID,
external alias, and rendered URL are related but distinct. Exact words must
name an edition; immutable research citations additionally need revision or
as-of identity.

Provider publications are not bibliographic Source Editions. GPT and Claude
outputs remain independent provider-qualified treatments even when a catalogue
groups them under one work:

- **Independent treatment** is the human-facing label when distinguishing the
  independently produced treatments.
- **Parallel treatment** is the relationship label when two treatments of the
  same work are intentionally connected.
- Provider remains explicit metadata rather than being hidden in either label.

Exact model and runtime metadata belongs in the research or provenance record,
not ordinary reader chrome.

## Global corpus shell

### Non-liturgy desktop shell

The non-liturgy shell is a static, restrained masthead with one Triptych Home
link, current-domain identity, access to the accepted top-level destinations,
and a **Jump** action. One quiet rule separates it from content. It has no hero
illustration, ornamental crest, shadowed floating bar, or permanently open side
panel.

The current domain is expressed in text and aria-current, never color alone.
The foundation does not require a sticky global bar: persistence would compete
with route-owned instruments and must earn acceptance through real collision,
reading, and first-viewport evidence.

The exact maximum width, spacing, heading scale, and number of simultaneously
visible links are real-data decisions, not frozen prototype pixels. Density is
resolved by composition and Menu, never tiny text.

### Narrow shell and overlay ownership

At the content-driven point where the global link row no longer reads calmly,
it becomes one **Menu** button exposing the same destinations in document
order. Menu and Jump retain usable touch targets and visible text names; a
hamburger glyph is not the only accessible name.

Every surface has one open overlay owner. Opening Menu, Jump, Related, or a
route-owned auxiliary surface closes the previous overlay. Escape closes it,
focus returns to the invoker, background content is inert during a modal, and
opening or closing a surface does not unexpectedly move the underlying reading
position. At 320 CSS pixels and 200% text, the shell recomposes without
horizontal page overflow.

### Protected liturgy adapter

Canonical Day and Propers remain a protected surface family. They do not
receive the literal global masthead, a fifth primary action, a second competing
modal owner, additional sticky chrome, a print redesign, or site-wide Search
inside the reader shell. Their accepted masthead structure and exactly four
actions remain the public identity and navigation adapter: Date/Browse,
Contents, Mode, and Details.

Future low-chrome corpus context may use an accepted seam such as Details or a
quiet terminal/footer treatment only after separate liturgy-specific design
and visual acceptance. The 39.75rem Read axis and frozen visual-reset oracles
(`reader-shell.css` and `reader-visual-reset-*`) remain protected. On
2026-12-02, the maintainer directed a liturgy-reader visual and typography
unification (summarized under [Semantic visual system](#semantic-visual-system))
bringing the Liturgical Instrument onto Triptych's warm parchment/rubric
palette and self-hosted editorial webfonts while preserving the four-action
navigation adapter and frozen shell/oracle invariants.

### Footer

The shared non-liturgy footer is quiet and linear: About, Contributing,
Licence, Third-party material, and Feedback. It does not duplicate the full
global navigation or present corpus statistics without a generated source.

## Semantic visual system

Triptych should feel editorial, exact, and contemporary: warm paper-neutral
surfaces, near-black text, one restrained oxblood accent, strong blue focus,
hairline rules, square quiet controls, and typography that distinguishes
sustained reading from interface metadata without ornamental historicism.

The accepted contract is a set of semantic roles, not frozen color values,
font sizes, spacing values, breakpoints, or masthead geometry:

| Family | Required roles |
| --- | --- |
| Surface | canvas, primary surface, raised surface |
| Text | primary, muted, subtle |
| Rules | subtle separator, strong boundary |
| Action | accent, accent tint, link, hover/active |
| Accessibility | focus |
| State | positive, caution, negative |
| Typography | sustained text, interface, literal identifier |
| Space | compact through major section rhythm |
| Measure | Reader, protected liturgy Read, Instrument, Catalogue, shell |
| Interaction | minimum practical control target and safe-area offsets |

Implementations may calibrate exact values after real-route screenshots, but
must preserve the role distinctions. Portal colors may orient their own
catalogues but never replace the global accent, reduce contrast, or carry
meaning alone.

Since 2026-12-02, the site ships self-hosted, unicode-range-subsetted WOFF2
editorial webfonts under `release/public-alpha/assets/fonts/` with verbatim
SIL OFL 1.1 licence files (`OFL-Cormorant.txt`, `OFL-EBGaramond.txt`,
`OFL-AlegreyaSans.txt`, `OFL-JuliaMono.txt`, `OFL-Junicode.txt`) and explicit
allowlisting in `tools/public-alpha`: **Cormorant** (regular, italic, semibold)
for display headings and the site wordmark (`--font-display`); **EB Garamond**
(regular, italic, medium, semibold, semibold italic; Latin, native liturgical
marks, and lazy extended Latin/polytonic Greek with OpenType kerning, ligatures,
and true small caps) for reading prose and Scripture (`--font-text`,
`--scripture`); **Triptych Sans** (Alegreya Sans regular, italic, medium, bold;
Latin and lazy polytonic Greek with tabular figures) for interface controls and
metadata (`--font-ui`); **Triptych Mono** (JuliaMono regular) for literal
identifiers (`--font-mono`); and **Triptych Marks** (Junicode `☧`, `✠` plus
JuliaMono `✣`, `✥`, `✦`, `✷`, `❖`, backed by EB Garamond `℣`, `℟`, `❦`, `❧`,
`α`, `ω`) for all fourteen liturgical and section symbols (`--font-mark`,
`--font-response`). Metric-adjusted local fallback stacks remain in place to
minimize layout shift, and no external font CDN or network font request is
permitted. All production stylesheets use exact CSS font weights (`400`, `500`,
`600`, `700`) and avoid faux sans-serif `small-caps`. The Liturgical Instrument
and Catena Omnia share Triptych's warm parchment/folio grammar, self-hosted
editorial typography, compact fine-pointer controls, orthogonal non-blocking
supplemental panels, and calm bidirectional cross-referencing while preserving
their protected contracts.

### Composition rules

- Use open composition and rules, not a card around every object.
- Use square or nearly square controls. Reserve shadows for modal separation
  when a border is insufficient.
- Keep sustained text at a comfortable reading measure; test rather than freeze
  the foundation prototype's exact width.
- Preserve the accepted 39.75rem liturgy Read axis unless its owning guidance
  deliberately changes it.
- Use tabular numerals for counts, dates, loci, and identifiers.
- Keep headings sentence case and labels concrete.
- Use the interface type role for controls and metadata, the sustained-text
  role for primary prose, and the identifier role only when the literal
  machine or scholarly identifier matters.
- Separate identity, status, and action. Unavailable, withheld, partial,
  unsupported, unread, and uncertain never collapse into one disabled style.

### Shared tokens and page branding

Since 2026-11-16 the roles above are declared once, as custom properties at
the head of `release/public-alpha/assets/site.css`, which every site page loads
first: `--font-text`, `--font-ui`, `--font-mono`, `--hairline`,
`--hairline-strong`, `--focus-ring`, `--radius` and `--control-min`, beside the
existing surface and ink colours (and, since 2026-11-17, `--control-compact`
for a top bar's controls; see [Page actions](#page-actions)).
`publication-reader.css` and `native-print.css` read them instead of restating values, so a change there
applies to catalogues, readers, print pages and the print controls together.
Day and Propers use the same reading, interface and identifier faces.
`browser-core.css` owns the specialized roles for biblical passages, liturgical
response signs, and the single-character historical-source fallback.
A page's own branding is only its `section-<colour>` class: the `--section-*`
accent, ink, wash, pale, row and line colours and the two section marks. No
page forks a stylesheet for its identity. Since 2026-11-16 an instrument's
title is set as a catalogue's is — small capitals in the reading face, a short
rule in the section accent beneath, and the page mark set apart at the right —
at an instrument's smaller size. Commentary is the exception: once a chapter is open
its title is the chapter, because that is what the reader came for, and the page's
name stands small beside it. The page mark is one of its section's two
marks (Commentary's is now ✦ and History's ❦, formerly § and →), and the
instrument wears its section's colour throughout: History's map and panels
take the section's green instead of the brown `history.css` once forced on
them. A print page (`print/…`) wears the section colour and breadcrumb of the
web edition or source surface it prints: a papal document (`papal-documents/`)
wears white with Library › Papal Encyclicals, a reading-plan volume
(`reading-plans/`) wears gold with Library › The Story of Salvation, and a
Bible print page (`print/bibles/`) wears white with Library › The Source Library
(`tools/public-alpha`, `SOURCE_READER_SHELVES`). Since 2026-12-09 every
reachable interior surface — library shelves, built docs, source readers,
sanctuary picture dictionaries, liturgical calendars (`page-catalog`), and
non-liturgy browser instruments — uses the shared `<nav class="breadcrumb">`
structure, shared `--shell-max` alignment across `.site-header`, `#main-content`,
and `.site-footer`, single-`banner`/`contentinfo` landmark semantics, and the
uniform sibling-reader footer navigation in `browser-core.css`. Since 2026-12-01 the two
interactive sanctuary picture dictionaries (`library/sanctuary-picture-dictionary.html`
and `library/postconciliar-sanctuary-picture-dictionary.html`) likewise wear
`page-catalog`, `section-toned section-red`, `aria-current="page"` on Home,
their rite breadcrumb (`Library › <missal designator>`), and symmetric
cross-links; comparative liturgy (`liturgy/roman-rite/comparative/`) wears
Faith's `section-white` and `Library › Faith` breadcrumb to match its owning
catalog (`library/faith.md`); print pages (`print/…`) mark Home consistently
and load `site.css`, `publication-reader.css`, then `native-print.css` in the
same cascade order as web readers; `.section-white` page actions and filled
download buttons darken `--section-ink` to `#70603a` (5.64:1 on surface, 6.20:1
with white fill); and `verify_links()` rejects duplicate HTML `id` attributes.

The browser instruments read the same roles (2026-11-16, superseding this
section's first form, which left them on `browser-core.css`'s own copies).
`site.css` also declares `--ink-soft` and the `--notice`/`--notice-bg` failure
colours; `src/web/browser/shared/browser-core.css` declares no shared value of
its own, and its older names (`--serif`, `--sans`, `--mono`, `--ink-faint`,
`--focus`, `--page`) are aliases of these roles. Its neutral values apply only
to a page opened straight from the repository, without the site layout. The
focus ring is therefore the one blue `--focus-ring` on every page, instruments
included, and the quiet grey is the site's `--muted`. Liturgy's Day and Propers load `browser-core.css`, so a role change reaches
them wherever their files read these names. Since 2026-12-02, the Instrument's
`--instrument-*` palette in `reader-instrument.css` also shares Triptych's warm
parchment/rubric colour system and self-hosted editorial font families (with
neutral fallbacks if opened standalone), while `reader-shell.css` and the
`reader-visual-reset-*` oracle files remain frozen under SHA-256 verification.

### Controls

Since 2026-11-16 every instrument's controls are one family drawn in
`browser-core.css` from the roles above: a field's name is set as a column
label is (sentence case, interface face, section ink); selects, inputs and
buttons share `--control-min`, `--radius`, a `--hairline-strong` border on the
raised surface, and the page actions' hover, a faint wash of the section
accent ([Page actions](#page-actions)). The filter
bar is an open band — the section's rule above, a hairline below — at every
width rather than a card on a desktop. Panels, notices and work cards keep
their section rule but share `--radius`. An instrument retunes a size or a
column, never these roles. The same look covers History's year controls,
Commentary's reference box and the Source Library's result pager; a
checkbox stays the platform's box in the section accent beside its name,
never a control-sized field.

### Page actions

Since 2026-11-17, at the maintainer's request that Generate PDF and Copy
section link stop floating above the reader bar, that their row fold into the
row before it, that the bar take less room, and that such links be placed and
styled alike on every page, what a page lets a reader do with it is one
component in `site.css`: `.page-action` controls inside a `.page-actions`
group. This supersedes the 2026-11-16 rule that `native-print.css` owns the
Generate PDF look; that file now keeps only the print page's layout and its
busy, ready, status and progress states.

- **Look.** A page action is a compact control (`--control-compact`, 2.25rem,
  rising to `--control-min` under a coarse pointer) in the interface face at
  one size whatever face the page reads in, on the raised surface with a
  `--hairline-strong` border, `--radius` corners, the section-accent wash on
  hover and the shared `--focus-ring`. The action that makes the page's own
  print (`page-action--pdf` for Generate PDF and the Source Library's Print
  complete edition, `page-action--print` for an instrument's browser Print)
  carries the section accent and a small drawn page glyph; Copy section link
  (`page-action--copy`) is neutral with a drawn copy glyph; any other action
  (Cancel, a record's Print view) is plain. Glyphs are CSS drawings, never a
  font or icon asset.
- **Place.** A page's actions sit together at the inline end of its top bar,
  on that bar's line, and never in a row of their own above the content: at
  the end of the publication reader's toolbar (on web readers and their print
  pages), at the end of the breadcrumb row on a page without that toolbar
  (`.page-bar`, written by `tools/public-alpha` `page_bar`: papal and
  reading-plan source readers), and at the inline end of an instrument's
  header or the Source Library's reader head, beside the first line under its
  title (`.page-actions-host`). A narrow screen may move a group under its
  bar, but it stays one group. The print page's own Generate PDF controls are the page's
  content, not a bar, and keep their place, in the same look.
- **The reader toolbar** is one line: Previous, the document selector and
  Next, then the page actions, every control the same compact height on one
  centre line. The selector's name is its `aria-label` (its caption is
  visually hidden), because the caption above it made the browse group taller
  than the actions, which then sat half a caption higher than the controls
  beside them. Previous and Next show a short word and an arrow; their
  accessible names keep the full phrase and any treatment fallback. On a narrow
  screen they become arrows either side of the selector and the actions share
  the line beneath equally: two lines where there were four.

The protected Liturgy entrances keep their own Share and Print actions
(`reader-share-print.*`) until their owning deliverable releases those files.

### Tables

One shared table component in `site.css` (2026-11-16, at the maintainer's
request that tables stop feeling dated) replaces boxed cells and zebra rows
everywhere a site page sets a table: open composition with hairline rules
between rows, one firmer rule under the head and after the last row,
sentence-case column labels in the interface face tinted by the section ink,
tabular numerals, and a faint section-tinted row under a hovering pointer.
Catalogue tables add the work title in the reading face, quieter descriptive
columns, a muted `Planned` or dash state set apart in words and tone, middle
dots between a cell's links, and a small `PDF` mark on a PDF-only descriptive
link (or `Generate PDF` for a bare format label) whose `?print=1` target
triggers in-place native PDF generation directly instead of opening a stub page
(2026-12-09). The sticky head and the narrow-screen reflow
described under the Catalogue archetype are unchanged in behaviour; a reflowed
row is one entry with a single rule beneath it, and a cell's several links
stack one per line instead of wrapping around their separators. Reader document tables use the
same rules inside their own scrolling region. The browser instruments' tables
use them too (2026-11-16, superseding the earlier allowance for instrument
overrides): Encyclicals and the Scripture plan keep only their density,
columns, alignment and totals row, and Encyclicals' narrow-screen entries are
ruled rows with the column label above each value, not boxed cards. Catena,
History, Law, Sources and Publications set no table, and the protected Liturgy
sets none. The sticky catalogue head is transparent until it is stuck, where
the browser can tell (a scroll-state container query), so it draws no band
across a page's corner wash. Above the reflow width a cell of links is at
least wide enough for its usual names (`Full Study Guide`, `Generate PDF`) to
stand on one line, so the automatic layout no longer squeezes a provider column
until such a name breaks in two; a long title still wraps. Since 2026-12-01
Seasonal Handbooks tables (`catalogue-table-handbooks`), whose provider cells
carry full publication titles, stack each provider row across the full width
with an inline provider label below the 760px breakpoint so titles wrap cleanly
without mid-word chopping; absent-edition styling (`catalogue-absent`) covers
`Planned`, `Planned with Easter Sunday`, `Unresolved`, and `—`; and non-propers
ID tables align detail cells under the title column rather than the narrow ID
track. Since 2026-12-25 propers tables (`catalogue-propers`) across both rites
use tighter desktop cell rhythm, subordinated all-`Planned` rows, build-time
season dividers with published counts, compact `Study · Synthesis · Homily`
(`Estudio · Síntesis · Homilía`) table link labels, inline-label full-width
provider stacking below 760px (collapsing all-`Planned` narrow rows to a single
muted line), and progressive collapsible summary bands for streaks of five or
more consecutive `Planned` rows (expanded without JavaScript and in print); the
postconciliar Sunday table adds an open-band four-button segmented cycle bar
(`All | Year A | Year B | Year C`, defaulting to `All`, `?cycle=` query state
preserving `#sunday-propers-calendar` and scroll restoration, keeping
cycle-invariant solemnities visible with explicit cross-cycle cues); and
since 2026-12-29 every `Planned` / `Previsto` status cell in both English and
Spanish catalogue tables (including `Planned with Easter Sunday` / `Previsto
con el Domingo de Pascua` and cycle-filtered fallback cells in
`propers-table.js`) renders the shared `.planned-tag` pill without the
cross-language screen-reader note, while cross-language fallback links retain
`.planned-tag` with `.planned-tag__note` and `Unresolved` / `Sin resolver` /
`—` stay muted italic `.catalogue-absent` text.

Breakpoints are discovered from content rather than assigned to device names.
The foundation prototype's breakpoints are starting hypotheses. Real routes
must prove where navigation, dense rows, contextual rails, and text measures
recompose.

## Reader archetype

The Reader makes the work and current locus immediately evident, then gets out
of the way:

1. breadcrumb or compact corpus/domain context;
2. work title and concise provider, edition, and revision qualification;
3. primary actions: native PDF generation when admitted, Contents, and Source details;
4. optional in-page Contents that does not permanently squeeze the text;
5. one primary text column with stable heading, paragraph, and footnote
   anchors;
6. source notes and qualifications adjacent to the claim they support;
7. typed contextual objects after the reading or in one deliberate surface.

Contents reflects actual headings. A browser-readable treatment never hides
its native PDF action, and a print-only treatment remains discoverable with an
explicit availability state rather than a dead Reader. Citation copy uses a
stable public URL and visible human locator; it does not imply that a current
mutable page hash is an immutable research citation.

The publication Reader is a renderer over the authoritative publication
source. [web-editions.md](web-editions.md) controls this lane: never create a
second editable prose copy or edit a generated web edition merely to obtain a
presentation effect; preserve visible revision identity, rights colophon, and
declared omissions; and re-run currency checks after renderer changes.

## Catalogue archetype

The Catalogue is list-first. Its default is a ruled, information-dense row or
group, not a tile wall:

1. task-oriented title and one-sentence scope;
2. search or filter controls proportionate to the corpus, with applied
   constraints visible and removable;
3. honest count named by object type;
4. grouped work rows with product title, collection, explicit provider,
   Independent treatment labels, browser/PDF availability, and material state —
   where a row links a web-readable document, it links the document's reader
   page (which carries the PDF action); where an output is PDF-only with no web
   reader, the main link directly invokes native PDF generation (`?print=1`)
   in place ([repository](repository.md#public-navigation-and-catalog));
5. useful zero state that repeats the active constraint and offers a concrete
   recovery action.

Independent treatments may be visually grouped but never merged into one
edition. A Parallel treatment link appears only when structured data records
that relationship. On narrow screens, column labels become inline terms in a
coherent row. Filters must not consume the first screen before results begin.

Publications remains a generated discovery view. It may expose metadata,
browser-read links, canonical PDFs, and facets without creating a second owning
catalogue or moving a publication's canonical home.

Home and the library landings share compact rows, a consistent page measure,
and table headings that remain visible while their table scrolls through the
page. Preserve the seven portal identities and order. Narrow tables place the
publication title above its actions; descriptive fields retain enough measure
for prose. Proper calendars retain their ID, cycle and named provider columns.
Keyboard focus clears the actual sticky heading and leaves its focus ring
visible, including at enlarged text sizes.

The renderer explicitly opts these tables into `catalogue-table`. Its spacing,
heading-height and sticky-offset custom properties permit deliberate reuse by
an app without applying the landing layout or navigation memory there. Apps
remain unchanged until their owning work opts in. The small heading observer
measures the focus clearance; CSS supplies a fallback without JavaScript.

Moving between landings or publications preserves the landing position within
the current session and each browser-history entry's position. An explicit
section link on a new visit takes precedence; native history remains usable
without JavaScript or storage. Landing navigation uses immediate scrolling so
a fragment's animation cannot overtake native history restoration.

## Instrument archetype

The Instrument couples one exact object, one primary interpretive plane, and
one auditable evidence plane:

1. object selector or stable cited locus;
2. human-readable identity with edition, jurisdiction, date, or recension as
   applicable;
3. primary text, comparison, or timeline plane;
4. evidence/context surface holding source hierarchy, rights, availability,
   derivation, uncertainty, and technical identity;
5. explicit partial, withheld, unread, unsupported, and invalid states;
6. typed transitions to proven related objects.

Wide layouts may place a compact contextual rail beside the primary plane only
when it does not move or materially narrow that plane. Narrow layouts have one
reading order; secondary material becomes in-flow disclosure or one modal
surface, not squeezed side-by-side panes. Digests prove byte identity only;
they never stand in for authority, verification, correctness, or reuse
permission.

## Wave 1 real-route contract

Wave 1 applies the accepted foundation to actual data. Each surface has a
first-useful-content target and an explicit first-glance exclusion:

| Unit and surface | Primary job and object | First useful content | Deliberately not shown first |
| --- | --- | --- | --- |
| C0 Home | orient within the corpus and choose a task or editorial portal | clear corpus identity, task entrances, and the beginning of the seven-portal orientation | dashboard metrics, giant hero, fabricated recent activity, or a card wall |
| C1 Publications | find and distinguish a work, treatment, and available format | useful generated results plus the active constraint and honest object count | a full-screen filter form, duplicate owning hierarchy, or provider-conflated edition |
| D0 publication Reader | identify and read one provider-qualified publication | title, provider/revision identity, canonical PDF/source actions, and the opening substantive prose | permanent sidebars, extended technical provenance, or decorative masthead display |
| E0 Commentary | read Scripture and follow the held commentary attached to its exact extent | cited Scripture locus and text followed by the first applicable chronological or typed commentary link | global controls before Scripture, squeezed desktop columns on narrow screens, or implied commentary text |
| F0 Sources | find or inspect a Work, Edition, Artifact/Segment, or Passage | human identity, material availability, and either the first result or selected evidence object | hashes, retrieval detail, long legal apparatus, or unproved cross-corpus connections |

For every unit, wide evidence must show that context does not displace the
primary plane. Narrow evidence must show one coherent reading order, a useful
first viewport, and no page overflow. Keyboard evidence must cover entry,
operation, dismissal, and focus return. Invalid, empty, partial, unsupported,
withheld, unread, external-only, and zero-result states must remain explicit
where the underlying model supports them.

Contextual transitions are links between named corpus objects, not vague
recommendations. Every transition must preserve the current route's reading
position where practical and land at a stable address with enough visible
identity to confirm the destination.

## Jump and future corpus search

The immediate shared-shell action remains **Jump**. It may resolve a small,
explicit, static destination set and demonstrate interaction grammar. It may
not be called global corpus search or imply coverage beyond its fixture.

Production **Search** remains J0 → J1 → J2:

- Codex defines typed search jobs, result taxonomy, and exact, ambiguous,
  invalid, and empty states using real public corpus objects.
- Claude benchmarks a public-only static index for payload, latency, memory,
  multilingual behavior, route state, and rights leakage.
- Implementation follows only after that measured design is selected.

Production Search must recognize exact public routes, object IDs, conventional
citations, and known aliases before lexical matching; group results by type and
say why each matched; preserve Work/Edition/Artifact/Segment/Passage/provider
distinctions; expose ambiguity instead of substituting a nearest object; index
public material only; provide stable shareable state within static-hosting
constraints; and leave useful browse routes and direct URLs when JavaScript is
unavailable.

No hosted dependency, AI answer layer, personalization, analytics, crawler-only
extraction, or unmeasured search engine is accepted by this foundation.

## Contextual relationships

Contextual navigation displays only relationships proven by current
repository-owned structured data. Presently safe categories include:

- explicit containment;
- Passage → controlling Artifact or Segment;
- Catena fragment → Scripture locus;
- Catena passage → Source Library passage;
- act descent, act change, and unit history;
- document → owning catalogue page;
- Mass → propers → resolved Scripture loci.

Do not synthesize translation_of, used_by, derived_from, canon
correspondences, Law → Source citations, or generic related recommendations
from titles, keywords, prose, or domain proximity. Data-missing relationships
are recorded as future schema or generator opportunities under the owning
guidance, not fabricated as interface links.

Every displayed edge names its relation and direction, has deterministic
ordering, and remains traceable to its source identifier and public revision.
A new relationship type is first a schema and generator work unit with
no-private/no-withheld-leakage tests; only then may it become a UI feature.

## Source, rights, absence, and progressive disclosure

The first view answers: What is this? Which edition or treatment? What portion?
Can I read it? The following may be deferred to one deliberate Details action:

- hashes;
- extended artifact provenance;
- long rights or legal apparatus;
- secondary technical metadata.

The following may not be deferred, weakened, or conveyed only by color:

- required licence acknowledgement at the point of use;
- a withheld-text reason;
- typed absent, unread, unsupported, partial, external-only, and invalid state;
- the distinction between availability and redistribution rights.

Public access is not redistribution permission. Withheld prose is not sent to
the client merely because the interface can name its record. Uncertainty names
what is uncertain and why. A digest proves bytes, not authority or rights.

IIIF identities may later be typed external aliases for actual witnesses, but
Triptych does not treat an external Manifest or Canvas as its own Artifact and
does not implement a viewer without a concrete witness, rights disposition,
and accessibility and performance need.

## Responsive, accessible, no-JavaScript, and print behavior

Every production surface must pass semantic landmarks, heading order, native
control semantics, keyboard operation, visible focus, focus restoration,
logical reading order, concise status announcement, practical touch targets,
contrast, and non-color state checks. Navigation uses links and
disclosure/dialog behavior rather than an application menubar.

The comparable site-wide evidence matrix is:

- 1440 × 900;
- 1024 × 768;
- 768 × 1024;
- 393 × 852;
- 320 × 852.

Also exercise 200% text enlargement, exact 320-CSS-pixel reflow, meaningful
400% zoom/reflow, keyboard-only operation, forced colors, reduced motion,
browser print where print is not delegated solely to the canonical PDF,
no-JavaScript/static truth, console and network health, HTTP state, and
accessible names. Real routes additionally need at least one real-device or
assistive-technology review before release.

Do not create pixel-diff baselines before a real-data surface has independent
visual acceptance. Motion is optional, short, and never required to understand
state. Print suppresses interactive chrome and points readers to, not away
from, the canonical PDF.

## URL and citation behavior

Published paths, route-owned query keys, and meaningful fragments are citation
assets. The accepted label Publications does not rename /texts/. A future
migration must inventory existing public forms and provide additive parsing,
canonicalization, or an explicit compatibility mechanism before changing them.
GitHub Pages provides no request-time rewrite or state-specific metadata.

Each addressable object needs a canonical public route and an object or locus
identifier within that route. Invalid cited objects fail closed with the bad
value visible and a recovery path. They never silently select object zero, the
previous object, a nearest verse, or a default edition.

Local reading progress is deferred from the current foundation and Wave 1. If
introduced later for long-form publications, it must be optional, work with
storage unavailable, and yield to an explicit URL. Day's no-memory behavior is
intentional and remains unchanged.

## Static architecture and performance

The no-JavaScript page owns identity, primary content or an honest browse
entry, truthful print options, essential source qualification, and legal links.
Browser-native generation requires JavaScript; its unavailability must remain
explicit when JavaScript is disabled rather than implying a stored PDF exists.
JavaScript progressively enhances navigation, filtering, relationship panels,
and later Search. Public projections are generated, versioned, deterministic,
additive, public-only, and lazy by route. A page must not load the whole corpus
to show one object.

The implementation remains static and incrementally improved. The shared
layout seam, browser-core drift, duplicate helpers, hash-history defects,
nested landmarks, focus defects, and measured narrow overflow are engineering
debt, not permission for a framework or browser-stack rewrite.

Until separately changed and tested:

- no external CDN webfont dependency (self-hosted WOFF2 fonts remain explicitly
  allowlisted in `tools/public-alpha` beside their verbatim OFL licences);
- no icon library;
- no framework migration;
- no root-relative link that breaks custom-domain-root or `/triptych/`
  project-path portability;
- no new asset type outside the generator allowlist;
- no violation of the HTML payload ceiling or static/no-server deployment
  model.

Production gates measure compressed bytes, requests, cold and warm
initialization, main-thread work, p50/p95 interaction, memory, layout shift,
image decoding, and narrow-network behavior. Exact budgets come from measured
real-route baselines rather than invented foundation numbers. Large images need
appropriate derivatives and dimensions.

## Relationship to canonical PDFs

The browser is the navigable, responsive corpus view. Its native PDF action
assembles a selected edition's current canonical sections and shared styles,
then typesets that request under the [printing contract](../docs/printing.md).
Reader and Catalogue surfaces expose admitted generation choices and name
print-only availability honestly. Historical printings remain separately
identified; a past review does not approve a new rendering. The 2026-11-03
clarification supersedes this design review's installed-PDF assumption:
there is no maintained PDF collection in Git or elsewhere, and a style or
structure change does not require rebuilding that collection before deployment.
Disposable browser results remain optional and bound to current inputs.

## Rejected directions

| ID | Rejected direction | Binding consequence |
| --- | --- | --- |
| RA-01 | One universal page layout | Reader, Catalogue, and Instrument share language and behavior, not geometry. |
| RA-02 | Dashboard or giant-hero Home | Home begins with calm task and corpus orientation plus the seven portals. |
| RA-03 | Card grid as the default | Use ruled lists and selective composition that preserve comparison and status. |
| RA-04 | Permanent sidebars everywhere | Context is deliberate and reflows into one narrow-screen reading order. |
| RA-05 | Faux medieval or ecclesial ornament | Credibility comes from authority and evidence, not parchment, crests, decorative crosses, or institutional imitation. |
| RA-06 | Literal global shell on Liturgy | Preserve the protected four-action adapter and first viewport. |
| RA-07 | Calling a bounded title fixture Search | It remains Jump until J0–J2 prove real typed corpus coverage. |
| RA-08 | Flattening Work/Edition/Artifact/Segment/Passage | Preserve explicit object identity for citation and rights truth. |
| RA-09 | Merging provider outputs or calling them Source Editions | Show Independent treatments with explicit provider metadata; use Parallel treatment only for a proven relationship. |
| RA-10 | Digest-first Source interface | Human identity and material availability precede hashes and technical provenance. |
| RA-11 | Generic related recommendations | Display only deterministic structured relationships. |
| RA-12 | Framework or IIIF migration as foundation work | Preserve the static architecture and add a viewer only for a justified witness. |
| RA-13 | Freezing prototype typography, spacing, masthead density, or breakpoints | Semantic roles are accepted; exact pixels must be proved with real content. |
| RA-14 | Hiding rights or absence to simplify the interface | Required acknowledgement and typed absence remain immediate. |
| RA-15 | Treating missing relationship data as design permission | Record the opportunity; do not fabricate the edge. |

## Operational boundary

This design contract does not authorize a broad architecture rewrite, changes
to the protected liturgy family, integration to main, or public cutover.
Feature and integration branch checkpoints may be committed and pushed within
the authority recorded in the master plan, but main integration and Pages
publication remain later explicit decisions. Parallel lanes use separate full
checkouts and never share a working directory or index.

## Wave 1 correction acceptance record

C0, C1, D0, and E0 are accepted and were not reopened by the correction
checkpoint. Independent review of the corrected F0 and shared shell answered:

1. **Sources:** Does the interface express Work → Edition ownership while
   keeping Artifact, Segment, and Passage as edition-owned siblings, with the
   Passage's controlling Artifact identified directly or through Segment?
2. **One-Passage state:** When the selected Edition has one Passage, are the
   selector and exact `Passage 1 of 1` retained while impossible Previous and
   Next actions are omitted?
3. **Wide shell:** Does each wide surface show exactly one current-location
   signal and a meaningful bounded Browse control rather than a duplicated
   domain label plus generic Menu?
4. **Compact shell:** At 393px and 320px, do the domain label, Menu, and bounded
   Jump remain visible, named, operable, and free of clipping or overflow?
5. **Preservation:** Are the four accepted compositions, protected Liturgy,
   PDFs, routes and hashes, real-data boundary, and epistemic states unchanged?

Independent review recorded accepted dispositions for F0 and the shared shell
in the roadmap and operational ledgers. The accepted answers preserve the
exact contracts above; they do not accept production implementation or
authorize integration, deployment, or cutover.

## World-class completion

The corpus experience is complete only when every public route is assigned an
archetype and owning object model; every supported object has truthful
identity, availability, source, and citation behavior; cross-corpus
relationships are typed and auditable; global discovery works across public
corpus types without leakage; canonical PDFs remain obvious; all current paths
have a compatibility disposition; and the release passes deterministic
generation, route/state/browser/accessibility/performance/visual checks plus
independent product, source, rights, and release review.

Visual coherence alone is not completion. Neither is an accepted foundation
prototype. Real production surfaces retain independent visual acceptance gates,
and integration or deployment has its own authorization and evidence.

## Change control

Amend this document only for a deliberate site-wide product or visual decision
or an accepted real-route design contract. Put surface-specific semantics in
the owning guidance, observed route facts in the corpus inventory, technical
architecture in the implementation guidance, and execution progress,
limitations, evidence, next actions, and review disposition in the roadmap.
Record material rejected directions and their compatibility consequences here
rather than leaving them in chat or temporary continuity.
