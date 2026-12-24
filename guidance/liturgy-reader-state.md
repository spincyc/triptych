# Liturgy Reader State and Semantic Fixtures

## Status and scope

This is the implementation guide for the accepted M1 contract named in
[`liturgy-browser-roadmap.md`](liturgy-browser-roadmap.md). The governing
product contract remains [`liturgy-browser-vision.md`](liturgy-browser-vision.md).
This guide explains the shared state and regression artifacts without
repeating either document.

The DOM-free contract is
`src/web/browser/liturgy/reader-state.js`. Consumer projections are in
`src/web/browser/liturgy/reader-state-adapters.js`. Both use the existing
browser-global/CommonJS pattern. The canonical Day and Propers routes load both
modules before their entrance-specific reader controller; the retained legacy
route names canonicalize to those same public entrances.

## Versioning

Reader states use `triptych-liturgy-reader-state/v1`; fixtures use
`triptych-liturgy-reader-fixture/v1`; parsed URL envelopes use
`triptych-liturgy-url-state/v1`.

The meaning of v1 is frozen at the accepted snapshot
`c1a590f5854215d68d167d9040e188f41762663e`. An optional field may be added to
v1 only when absence remains valid and every consumer preserves it safely.
Rename a field, narrow or broaden an identity, reinterpret a state, or make an
optional field required only in a new version. Validators reject an unknown
version.

## Reader-state boundary

Every state names `entrance` explicitly. It is never inferred from a missing
date.

- `day` requires a real civil date, a stable edition identity, and a stable
  calendar identity. Optional territory and locality are stable nested
  identities, never labels. Readable formulary, Bible and numbering,
  language selections, Ordinary options, cycle, alternative, semantic
  location, apparatus hooks, coverage, choices, and comparison are conditional
  fields. It may not carry the Propers `formulary` or `browse` fields.
- `propers` requires a stable edition identity and an edition-qualified
  formulary identity. A future unselected landing state uses the explicit
  `browse: {"kind": "browse-entry"}` sentinel instead; `formulary` and
  `browse` are mutually exclusive. Civil date may be stated only as explicit
  `null` to record date independence. Calendar and selected-readable-Day fields
  are forbidden. Known calendar uses never become part of formulary identity.

Optional cycle codes are strings; an alternative is a stable identity;
original, translation, oration, and Ordinary language/witness selections use
the contract's closed language-field names; and legitimate option groups map a
stable group ID to a stable option ID. Invalid shapes fail validation rather
than surviving as arbitrary extension data.

The v1 top-level field vocabulary is closed in code. Unknown fields fail; v1
has no implicit extension data. `apparatus`, when present, is an object whose
only fields are optional Boolean `why`, `rubrics` and `sourceNotes` selections. Every
conditional field is validated by property presence, so `false`, an empty
string, an array, or a wrong object cannot bypass validation. `null` is not a
generic absence spelling. Its documented state-level meanings are: a Propers
`civilDate` asserts calendar independence; `requestedMode: null` states that no
mode was requested; `cycle: null` states that no cycle was selected; and
`comparison: null` states that no comparison was requested. Bible numbering
may be `null` when an edition declares no separate numbering identity, and Day
territory or locality may be `null` for the universal or non-local branch.
Other inapplicable fields are omitted.

`requestedMode`, when present, is `null` or one of `read`, `missal`, `study`,
and `compare`. A non-null comparison requires Compare mode, and Compare mode
requires a valid non-null comparison. Comparison anchors remain entrance
specific as described below.

Stable IDs carry identity. Edition names, celebration titles, translated
headings, control labels, DOM IDs, CSS classes, notice prose, and current
disclosure state do not. `requestedMode`, semantic location, comparison, and
other future state fields are representable now. The integrated public URL
spellings are `mode` for `requestedMode` and `location` for an exact semantic
event ID. `compare` names an implemented comparison dimension; its explicit
peer keys remain entrance-specific.

The adapters accept resolved data; they do not fetch it. Day receives the
existing `MassAssembly.derive()` result. Proper and Ordinary data remain the
generated structures. `OrdinarySeating` remains the only seating and event
order implementation. The CLI adapter consumes `mass-today --expanded` JSON
and joins it to those same stable structures; it never parses terminal
headings. This keeps calendar resolution, browser presentation, and terminal
formatting outside the contract.

## Semantic results

An event ID is a source coordinate, not a heading scrape:

- an Ordinary section is `ordinary-section/<section.key>`;
- an Ordinary element is `ordinary-element/<element.key>`;
- a Proper is `proper/<edition-id>/<formulary-id>/<three-digit-source-ordinal>`.

The Proper ordinal is stable within a generated-data revision and across
Read/Missal projections because placeholders retain their source positions. It
is not a permanent citation if a lawful source correction inserts or reorders a
Proper. The semantic hash makes that revision visible; adding durable
source-owned per-Proper IDs would require an explicit contract-version decision
rather than silently changing existing coordinates.

The Proper coordinate identifies an occurrence. `semanticSlot` is a typed
cross-edition alignment identity from the adapter's closed vocabulary;
`editionSlotLabel` retains the generated Proper `name` only as an edition-local
label. A role without a defensible alignment is explicitly
`edition-local-unmapped`, never slugged into identity from its label. Form,
source kind, selected cycle, selected references or composed-language witness,
seat, rights, and provenance hooks remain separate assertions. Future semantic
comparison aligns the stable slot identity and its structured context, not the
edition-local event ID, label, or line number.

Fixture `semanticHash` is SHA-256 over the ordered event IDs joined by a single
line feed, with no trailing line feed. It detects order or identity drift while
excluding text, labels, formatting, generated timestamps, and DOM structure.
Exact selected text remains owned by existing source and browser/CLI tests;
fixtures assert its stable citation, language, witness, rights, and provenance
identity instead of copying Mass text.

## Coverage, absence, and choice

Coverage rows are scoped and discriminated:

- `supported` is `complete` or `partial`;
- `unsupported` names an unsupported date, object, or missing Ordinary;
- `unavailable` names text not held or withheld, a missing translation or
  language, or an unresolved citation;
- `absent` records explicit semantic absence.

Reasons retain repository-owned terms such as `Placeholder`, `unresolved`, and
Ordinary `absenceKey` values. Availability completeness does not assert that a
source claim has been independently verified. A correctly absent unit is not
silently treated as incomplete coverage.

An open coequal choice is `unresolved-authorized-choice`. It preserves a
reason, at least two uniquely identified options, and source hooks. It may not
carry a selected or default option. The resolver accepts only an explicit
answer or a separately supplied deterministic source result; it has no first
array, manifest, DOM, or incidental-source-order path. Multiple translation
witnesses likewise remain unresolved unless the request identifies a witness.
The page may still set them all, in the order the inventory records for them:
the maintainer chose Caswall as the voice of the five Sequences, and another
version of the *Dies irae* stands folded under his. The request stays without a
witness.

When the calendar cannot rank its candidates, `calendar-reading` carries
`unresolved-reading-choice` with the resolver’s reason and readable
formularies. Selecting a text keeps the appointment unsettled and the winner
empty. Only the reader can select a candidate in this state.

Cycle-bearing material on the calendar-independent Propers entrance follows
the same rule. An explicitly requested held cycle selects only that cycle; an
invalid explicit cycle fails closed; and a single held cycle is deterministic.
When two or more cycles remain held with no request, selected semantic material
is a `cycle-alternatives` result with `choice-required` availability. Each
alternative retains its own stable cycle identity, citations or composed
material, rights, availability, and source hooks. Stable-key sorting may make
the representation canonical, but may never choose an alternative. The adapter
neither concatenates mutually exclusive readings nor overwrites one cycle's
composed text with another. The Propers URL uses the stable `cycle` key for an
explicit cycle and the stable `alternative` key for another explicitly named
alternative. The shared contract validates their nonempty identities; whether
the selected production formulary holds them remains adapter-owned and fails
closed when it does not.

The optional `properChoices` map names complete source group identities
(`proper-choice/<edition>/<mass>/<form>/<group>`) and their option IDs. Both
entrances serialize it as sorted JSON in `proper-choices`. The Propers scalar
`alternative` remains compatible for one group; declaring the same group in
both forms refuses. Adapters reject stale groups, options not held by their
source group and incompatible cycle selections. A valid source option may
still carry a typed body or translation gap; selecting it does not make its
words held.

Native controls accumulate independent group selections and preserve their
semantic focus. Date, edition, type, Mass or form changes clear stale choices;
presentation changes retain them. The map selects groups already supplied by
the generated source data. It creates no appointments, inferred applicability
or allowed-path relation between source-correlated groups.

The producer's exact `appointment_identity` is distinct from terminal wording
provenance. The calendar schema owns anchored groups, optional source-qualified
`seat: reading-1`, applicability facts and explicit inherited-group replacements.
Shared Seating validates these before either framed or unframed execution.
Day consumes the existing derived owner season and exact selected source Mass
identity. Calendar-independent Propers may qualify a seasonal view by an
explicit held option, never by inventing a date. An explicit choice cannot
attest unknown subject eligibility; an option covering the whole unknown
subject domain remains selectable without asserting that fact.
Source-use facts additionally require the shared owner's exact positive
canonical winner, candidate and selected said-readable tuple. Borrowed-winner
context does not establish usage for a different selected commemoration.
Propers and incomplete canonical context leave source use unknown; source
choices and URL state cannot supply that fact.
Unsupported inherited-recension applicability remains a text-free
`appointment_applicability` marker and refuses execution; it is not a
proper-body witness gap. See the
[calendar schema](../src/sources/calendars/README.md#source-owned-applicability-and-exact-choice-anchors).

Mixed owned text follows the composed-text witness/absence selector. Its
optional `selected.scriptureComponents` carries only Bible ID, numbering and
references; it does not replace a missing whole chant body. Pure Scripture
continues through its existing Bible reconstruction selector.

A source-owned `proper_source_paths` relation may additionally constrain
several groups to one held reading set. Its qualified `properChoices` identity
selects a path ID; the source path supplies the exact compatible sibling tuple.
Conflicting sibling choices refuse. Native path controls, CLI choices, Share
and Print use the same state map and source admission owner. The calendar's
cycle remains distinct from each admitted material cycle, including a held
Year A set authorized on a Year B or C calendar day. Missing actual-use facts
remain unresolved even after an explicit path selection. No URL or choice
attests an evening celebration, an Ascension arrangement or previous reading
use. See the [source contract](../src/sources/calendars/README.md#correlated-source-paths).

Day Compare fixes the state's civil date and a named territorial context, then
resolves each edition side independently before comparing semantic units. Every
part of both Masses has a row, in the order each book says them. Parts with the
same known slot share a row; a part with no known slot shares one only with a
part of the same printed name, or of the other name that `SAME_PARTS` in
`reader-comparison.js` lists for it (`printed-name-only`), and otherwise stands
alone. That is a place on the page and claims no relation between the texts. An
empty side says that its Mass has no such part only where the record of that
Mass is whole and leaves no part without a known slot; otherwise it says that
nothing is set beside the part, that the book has a separate service before the
Mass, or that the prayers of the weekday are to be chosen. A choice
the book leaves open inside a Mass shows all its texts. Where a side has several
Masses on the day, or a Mass several forms, the page asks which one to compare.
`mass` and `form` name it for the first missal, `peer-mass` and `peer-form` for
the second; a second Mass that missal does not offer on the date refuses. The
last two are valid only in Compare, and go with a change of date, place or
either missal. A `territory` that divides neither calendar on the date, as after
stepping away from a transferred feast, is settled by the observance in force
and the address is corrected; a name neither calendar knows refuses. When a
comparison cannot be opened, the page that stands puts its own address back.
Propers Compare fixes corresponding edition-qualified formularies and rejects
a civil-date anchor.

The integrated Propers comparison dimensions are `oration-language`,
`lectionary-cycle`, `reading-alternative`, `translation-witness`, and
`bible-edition`. A cycle comparison names both
held cycles explicitly. A reading-alternative comparison uses full source
option identities from one held choice group, such as
`proper-choice/postconciliar/presentation-lord/main/gospel/longer`. It selects
that option without discarding the other source evidence or resolving another
choice group. Each comparison holds the other semantic selections fixed;
equal, missing, unknown, cross-group, or mixed-dimension peers refuse. Bible
expansions retain their reconstruction qualifications and establish no civil
date applicability. A translation-witness comparison explicitly names the primary
`translation-witness` and `peer-witness` in the same selected language; aliases
of one canonical witness cannot form two sides. Partial witnesses are the union
of held selected-unit coverage, and each missing witness body stays unavailable.
This axis uses `same-source-event` correspondence only within one identical held
structure object and edition/formulary/form revision. Every event must match its
unique `proper-structure` hook and exact source owner; duplicate, mismatched or
missing coordinates refuse comparison. Units carry a `sourceCoordinate` and
`compare/source/<Proper-event-id>` location, including units without a proved
cross-edition semantic slot. Display labels and input array order never define
correspondence. Other comparison axes retain their mapped functional-slot guard;
this source-coordinate rule grants no cross-edition equivalence.

A Bible-edition comparison explicitly names both `bible` and `peer-bible` from
the currently publishable Bible manifest. The peers must be distinct and keep
the manifest's own numbering. Edition, source formulary/form, Proper language,
translation witness, cycle, reading alternative, legitimate options, and
`textDisplay` stay fixed. Each side fetches and renders its own fragments through
the existing citation/locus conversion. It uses the same checked source-coordinate
rule as witness comparison; a label, an array position, or a cross-edition slot
never substitutes for source membership.

Each Bible cell carries `bibleCitations` evidence: citation reference, coordinate
resolution `resolved` or `refused`, and the precise refusal reason. Resolved
coordinates do not guarantee complete fragments: the existing renderer retains
chapter-load failures and missing-verse notices. This evidence describes the selected
Bible independently of the adapter's structural Proper availability. A mixed
Proper may retain held composed text while a cited Bible passage refuses; a
held passage in the other Bible cannot supply a replacement. Empty citation
lists mean that the source unit is not scriptural. Existing Bible reconstruction
and numbering qualifications remain visible, including in print. These renderings
establish neither exact Missal wording nor approved Lectionary wording, date
applicability, a new source correspondence, or new publication rights.

Day's recension comparison remains independently resolved
for its explicit date and territorial context.

## Legacy URL compatibility

The v1 inventory is:

| Route | Hash keys | Query keys |
| --- | --- | --- |
| Day | `date`, `missal`, `bible`, `orations`, `why`, `ordinary`, `ordinary-lang`, `rubrics`, `mass`, `form`, `translation-witness`, `mode`, `location`, `text-display`, `scripture-companion`, `compare`, `peer-missal`, `territory`, `proper-choices`, `oration-mass`, `oration-territory`, `source-notes`, `sprinkling`, `low-mass-prayers`, `epiphany`, `ascension`, `corpus-christi`, `memorials`, `peer-mass`, `peer-form`, and manifest-declared Ordinary variant keys | `data` |
| Propers | `missal`, `type`, `mass`, `bible`, `orations`, `form`, `cycle`, `alternative`, `translation-witness`, `mode`, `location`, `text-display`, `scripture-companion`, `ordinary-lang`, `compare`, `peer-orations`, `peer-cycle`, `peer-alternative`, `peer-witness`, `peer-bible`, `proper-choices`, `rubrics`, `source-notes` | `data`, `missals` |

The Order of Mass page (`order-of-mass.html`) names no date and no Mass, so it is
outside this contract. Its whole address is `missal`, `lang` (`la`, `en`, `es`,
`both` for Latin with English, or `both-es` for Latin with Spanish), `rubrics=0`,
`source-notes=1` and `location`; an edition it does not offer refuses. Without
`missal` it opens the readers' default edition, and without `lang` it follows the
saved Ordinary language. It reads those preferences and writes none.

The contract preserves current spelling and canonical route order. Unknown
legacy pairs remain in a compatibility envelope and round-trip with both key
and value encoded. Canonical serialization spells out every current
preference-sensitive semantic value, including values equal to repository
defaults, so another reader's stored preferences cannot reinterpret a shared
URL. A variant key valid in another edition is preserved as inert and is never
applied across editions. Duplicate semantic keys and an explicit value invalid
under the selected manifests fail closed. Day and Propers
`translation-witness` values, and Propers `cycle` and `alternative` values, use
stable nonempty public identities. Their canonical order follows the five base
Propers keys, and serialization never uses implementation-scoped aliases.
Production adapters retain ownership of whether the selected formulary actually
holds the named choice or witness.

`form` is valid only beside an exact selected `mass` and names a
source-authored form ID held by that Mass. The internal single-form `main`
sentinel is omitted from public state and an explicit `form=main` refuses. A
multi-form Mass without `form` remains choice-required; a form without a Mass,
or an invalid form, fails closed without substituting or concatenating text.
`mode` uses the closed reader-mode vocabulary. `location` names an exact
semantic event and is restored only inside the selected result.

A step to the previous or next day drops `mass` and `form`. A step back to a day
on which the reader read a Mass by name in this visit writes that `mass` and
`form` again, for the same edition and territory. Nothing is stored, and no other
way of opening a date does this.

`oration-mass` is valid only on the Day entrance and names one exact Mass,
offered by the weekday's own source-permitted choice, whose prayers are read
with that weekday's readings. `oration-territory` is valid only beside an
explicit `oration-mass` and names its exact territorial branch. Neither key is
inferred from preferences or manifest order; a change of date, edition,
territory, Mass or form clears both, and Compare refuses them.

URL fields outrank valid remembered preferences, which outrank
repository-declared defaults. A throwing or absent storage adapter yields no
remembered preferences and does not fail the reader. The contract has no
storage or geolocation dependency and never infers territory. Both canonical
pages apply the contract now: invalid explicit semantic values refuse, route
aliases canonicalize without dropping the query string, and history state
retains the semantic location needed to restore navigation.

`rubrics=0` hides the Ordinary's rubrics and `source-notes=1` shows the source
notes beside the prayers, on both entrances. Each is a disclosure over text
already in the document: neither changes the selection, the events or Contents.
Day always spells `rubrics`; elsewhere an absent key means the default (rubrics
shown, notes hidden) and stays absent.

On Day, `sprinkling=1` and `low-mass-prayers=1` add two parts that only some
Masses have to Missal mode: the sprinkling with holy water before a Sunday Mass,
and the prayers after Low Mass at its end. Each stands open under its label, on
paper too, and the reader may close it for as long as the page stays.
These do change the events and Contents. An absent key means that the reader has
not asked, and stays absent. The people's Communion needs no key: it stands at its
place under the statement of when it is given. The Ordinary's own conditions say
on which days and in which Masses a part is never used (`days`, `except_days`,
`except_masses` in the inventory), and the index's `occasions` say which books
hold these parts.

On Day, four keys say what the reader keeps where the present calendar leaves it
to the place or to the celebrant: `epiphany` (`january-6` or `sunday`),
`ascension` and `corpus-christi` (`thursday` or `sunday`), and `memorials`
(`weekday`, `memorial` or `ask`). The first value of each is the calendar's own.
State holds them as `observance`. They choose which Mass opens on a day where the
calendar gives more than one, and the page names the other with a link. They
never change the calendar result and never infer a place.

`withObservances` settles them once the day is derived:

- On a day that turns on a key, the canonical address always carries the value in
  force, the calendar's own one too. On any other day the key is dropped. A step
  between two days that both turn on it therefore keeps it.
- An address without the key that names a `mass`, `form`, `location` or another
  key of one Mass is read with the value under which that Mass is the day's, else
  with the calendar's own. The saved setting never fills it. An address that names
  only the day is read with the saved setting, else with the calendar's own.
- A Mass or territory held by one arrangement of a feast alone outranks a
  contrary `epiphany`, `ascension` or `corpus-christi`, and the address is
  corrected. An explicit `mass` outranks `memorials`, which stays as written: it
  says what the next such day opens.

- The three days are published as two territorial branches. The setting opens
  one of them; without it the page opens the day the General Roman Calendar
  prints and says so.
- On a day with optional memorials the weekday constitutes the day in the
  published rubrics and the memorials are optional (Universal Norms on the
  Liturgical Year, 14), so the weekday opens. `memorials=memorial` opens the
  memorial where there is just one; `memorials=ask` opens the choice.

These are choices of the browser pages. `adaptDayReading` and
`adaptPropersReading`, which the terminal reader uses, still return the open
choice. `adaptDayPage` and `adaptPropersPage` build on them: where the source
ranks one reading as principal they show it and return the others as
`otherReadings`, for their place in the Mass. Texts the source joins as equals
are returned unselected, and the page sets out all of them.

## Remembered setup

A reader's setup is remembered in this browser by `reader-preferences.js` under
`triptych:liturgy:preferences:v1`. The record holds the sixteen setup keys in URL
spelling: `missal`, `bible`, `orations`, `mode` (`read` or `missal` only),
`ordinary-lang`, `text-display`, `scripture-companion`, `rubrics`, `why`,
`source-notes`, `sprinkling`, `low-mass-prayers`, `epiphany`, `ascension`,
`corpus-christi` and `memorials`. It also holds `translation-language` and `translation-bible`,
the translation to return to from an all-Latin page; no URL carries those two.
The former record `triptych:liturgy:propers` is still read when the new one is
absent. Dates, Masses, forms, choices, territory, locations, witnesses,
Ordinary variants and every Compare key are never remembered.

- **Reading it.** `withRemembered` fills only keys the URL leaves unstated,
  before normalization, and only values that the selected entrance and mode can
  use. A remembered `mode` yields to an explicit `mode`, `ordinary` or
  `compare`; remembered Latin accompaniment yields to an explicit `orations`,
  and a remembered companion to an explicit `bible`. The committed URL then
  spells the complete selection, as before. The four observance keys are filled
  later, by `withObservances`.
- **Writing it.** A choice is saved when the reader makes it, from any control,
  and only for the keys that differ from what the page shows. Opening, sharing
  or stepping from a link saves nothing. Changing one thing on someone else's
  link saves that one thing.
- **A first visit.** While the record holds neither a missal nor a language and
  the address that was opened named no missal, the Day page says under its title
  which missal and languages it shows and offers the others. Each answer, or
  *Keep this*, is saved like any other choice, and the answered part goes.
- **Without storage.** Reads give an empty setup and writes report failure; the
  reader and its URLs work unchanged.

`reader-settings.js` holds the one Settings sheet. Its page choices (typeface,
line spacing, text width, layout of two languages, keeping the screen on) are a
separate record, `triptych:liturgy:display:v1`, and text size is
`triptych:liturgy:text-size:v1`. These never enter a URL, the reader state, or
print.

The Language control is a view over separate keys, not a new one. *English*
(or another translation in use) sets `orations`, `bible` and any
`ordinary-lang` to that language. *Latin* sets them to Latin with the Clementine
Vulgate. *Both* is the translation with `text-display=latin-and-selected` and
`scripture-companion=clementine-vulgate`. A selection that matches none of the
three, including the first-visit default, is shown as mixed.

Every link between the entrances, and "Copy a link to today with my settings",
is built by `linkTo` in `reader-preferences.js`. It carries the setup keys and
the identity its caller names. Compare crosses as the last reading mode. The
link to today names no date, Mass, form or location.

## What a page loads, and when

A reader page loads what Read needs. `reader-optional-runtime.js` adds the
Ordinary presenter, the Compare modules or the Study view, with that mode's
stylesheet, once validated state asks for it. The Compare form loads its code
the first time Compare is chosen. A module that fails to load is an error the
page shows; it never changes what is printed.

The oration conclusions carry no checksums into the browser.
`scripts/_oration_display_readings.py` and `scripts/_oration_endings.py` prove
at the release gate that the published bodies and descriptors are the approved
ones, and the tests prove that the browser composes the same words from them.

## Adding a fixture

Fixtures live only under
`tools/tests/fixtures/liturgy-reader-state/<version>/`; never place one below
`src/web/data`. To add one:

1. Choose a lawful tracked state and name its
   `tracked-production-data` basis paths, or mark it `synthetic-non-public`
   with a `synthetic-contract`, `nonPublic: true` basis plus
   `contractOnly: true`, `liturgicalText: false`, and
   `historicalClaims: false`.
2. Name the entrance and every requested identity explicitly.
3. Derive the expected result through the existing assembly, generated
   structure, and seating code. Keep edition labels outside identity and do not
   copy full Mass text.
4. Assert resolved identity, calendar result or explicit date independence,
   semantic event order and slot identity, selection availability, Bible or
   translation witness, rights, source hooks, seats where applicable, coverage,
   typed absences, choices, and legacy/canonical URL state where one exists.
5. Compute the semantic hash from ordered event IDs and run
   `tools/tests/test_liturgy_reader_state.py`.

Synthetic catalogs exercise the same validator as tracked data. Tests prove
their sentinel identities occur nowhere in generated public data and that the
release map contains the contract modules but no fixture path.

## Accepted M1 boundary

External review accepted the cycle-alternative and v1 property-presence model
after correction `c6b8070ae76e75153448895a19a0b916c18806ea` and final micro-fix
`c1a590f5854215d68d167d9040e188f41762663e`; the focused suite passed all 38
tests. That acceptance was the historical M1 boundary. The canonical Day and
Propers routes have since integrated the contract, adapters, visible reader
modes, and semantic-location restoration. Comparison UI remains outside this
contract; calendar, source, and recension changes still require their own
evidence and review.


## Latin accompaniment presentation

The optional v1 `textDisplay` field and additive `text-display` hash key accept
`selected` and `latin-and-selected`. Absence preserves the existing selected
language presentation and legacy canonical URL. An explicitly requested value
round-trips in both entrances; invalid or duplicated values fail closed. It is
a remembered preference, not a fifth mode. Comparison holds it fixed.

“Latin beside translated prayers” pairs held composed and Missal bodies
within their existing Proper, selected cycle, or Ordinary element. A selected
Latin component appears once. Each side keeps its witness, rights, relationship,
checked internal structure and precise absence. The normalized primary selection
and event/Contents order are unchanged. Scripture remains the selected Bible
edition unless the separate companion selection below is requested. Source and
translation stanza/turn arrays are never zipped; source-owned alignment below an
element needs its own evidence.


## Latin Bible companion presentation

The optional v1 `scriptureCompanion: {id, numbering}` descriptor and additive
`scripture-companion=<Bible ID>` hash key name one held Latin Bible alongside
the primary selected Bible. Absence preserves the existing state, canonical URL,
requests and liturgical DOM. Explicit empty, unknown, non-Latin or duplicate URL selections
fail closed. This is separate from prayer `textDisplay`, is remembered, and
stays fixed across every Compare axis. The primary Bible selection, event,
source hooks, coverage, semantic location and Contents order remain unchanged.

“Latin Vulgate beside Scripture” explicitly selects
`scripture-companion=clementine-vulgate`, the current publishable Latin edition.
Each citation pairs that edition with the selected Bible, identifying language,
edition witness, numbering, psalter and public rights state. A primary selection
of the same edition appears once. Each side independently reads the generated
`loci`, `edition_loci` and `refused` through the existing loader and renderer.
A refused or missing side does not suppress or borrow the other edition's text.
Bible reconstruction and exact-Missal-wording qualifications remain visible.

The citation is the common semantic fragment. Its loci, verses and paragraphs
retain their edition's order; there is no array zipping or runtime numbering
conversion. Finer verse, stanza or turn correspondence needs an exact
source-owned mapping or an explicit inexact/refused outcome. This presentation
does not claim such alignment or repair gaps in the held text.
