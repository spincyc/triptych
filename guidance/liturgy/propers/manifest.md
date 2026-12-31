# The manifest and the printed page

`proper-components.toml` tells the programs what each section of a guide is, which texts
it treats and which contracts it follows. `scripts/_proper_components.py` checks it, and
its messages state the exact expectation. The
[document type](../../document-schemas.md#document-types) `proper-study-v1` supplies the
entrypoints, title block, date pages and closing provenance. A leaf writes its own
sections, places each by component key in a region of `publication.toml`, and gives the
title fields there.

## Pins

A new manifest states all of these. A published leaf keeps the values it was accepted under.

```toml
schema = 2
appointed_text_completeness = "complete"   # or "rights-limited", "reference-only"
presentation_contract = "interpretive-pagination-v1"
format_contract = "propers-format-v1"
authority_contract = "authority-standing-v1"
chronology_presentation = "orientation-v4"
coverage_contract = "argued-elements-v1"
element_keys = ["introit", "collect"]      # every appointed element, in order
```

Outputs and labels are derived. The bare document id is the expansive study, `-synthesis`
the concise study and `-homily` the homily. The study is labelled "Full PDF" when the texts
are complete and "Research PDF" otherwise.

## Components

Each `[[components]]` entry has a `key`, a `path` used once, a `kind`, the `modes` it
appears in (`research`, `synthesis`, `homily`), its `element_keys`, and what it
`depends_on` and `references`. Within each document, list the components in the order it
prints them.

| Kind | Mode | How many | Declares |
| --- | --- | --- | --- |
| `appointed-text` | research | one | every element |
| `proper-treatment` | research | one | every element |
| `interpretive-lane` | research | one or more for each lane | the elements it uses |
| `integrated-commentary` | synthesis | one | the elements it uses |
| `homily` | homily | one | the elements it uses |
| `front-matter` | any | as needed | what it treats |
| `terminal-apparatus` | each mode | at least one | what it treats |

`coverage_contract = "argued-elements-v1"` is what lets lanes, commentary and homily declare
only the elements they use. Declare what the prose argues from, since a reviewer reads the
list as a claim. The `appointed-text` component carries one web anchor for each element,
`\label{proper-<element-key>}`.

Two to five `[[lanes]]` describe the interpretations. "Lane" is the manifest's word and no
reader sees it. Each lane has a stable `key`, `authors`, `carrying_authors`,
`senses` (all four), `element_keys`, its own `component_keys`, and `sources` beneath the
leaf's `research/`. Under the authority pin the checker looks up `carrying_authors` in the
standing inventory and applies the
[rule for the two](../propers-three-documents.md#authorities-and-their-standing). It
confirms who they are. Whether both do real work in the argument is the reviewers' question.

One interpretation, with its component:

```toml
[[components]]
key = "hour-to-rise"
kind = "interpretive-lane"
path = "sections/40-hour-to-rise.tex"
modes = ["research"]
depends_on = ["each-element"]
element_keys = ["introit", "collect", "epistle"]      # the texts its argument uses
references = ["research/interpretations.md", "research/source-pack.toml"]

[[lanes]]
key = "hour-to-rise"
authors = ["John Chrysostom", "Thomas Aquinas", "Augustine of Hippo"]
carrying_authors = ["John Chrysostom", "Thomas Aquinas"]   # as named in the standing inventory
senses = ["literal", "allegorical", "moral", "anagogical"]
element_keys = ["introit", "collect", "epistle"]
component_keys = ["hour-to-rise"]
sources = ["research/interpretations.md"]
```

## Format

`src/common/propers-format.tex` owns the look of every guide. A leaf defines no fonts, page
dimensions, macros or environments of its own.

- Open each interpretation with `\properlane{key}{title}` and close it with one `fourSenses`
  block, whose items are `\item[Literal.]`, `\item[Allegorical.]`, `\item[Moral.]` and
  `\item[Anagogical.]` (in es-US, `Literal.`, `Alegórico.`, `Moral.` and `Anagógico.`). A short running head is set with `\runninghead{...}`.
- Sections have no printed numbers, so link to one by its name, as in
  `\hyperref[sec:date-location]{Scriptural Date and Location}`. `\ref` to a section is refused.
- An `\input{...}` is written literally. The programs trace the sources by reading them and
  cannot follow a computed path.
- The homily region holds the spoken component alone. The type prints each homily
  terminal-apparatus component exactly once after it.
- Each locus in References is cited somewhere in that document.
- A path from the other form of the Mass, or another edition or language, is refused.

## The printed page

The web page is the publication. A PDF is made on request with `tools/print-document`
([printing](../../../docs/printing.md)) and must then meet this contract. The expansive study
runs 20–50 pages and the concise study 10–12, terminal matter included. If one falls outside,
change the writing and leave type size, margins and spacing as they are.

### The concise study's first four pages

A `[presentation]` table names a different component for each role.

| Role | Kind | Physical page | Content |
| --- | --- | --- | --- |
| `inventory` | front-matter | 1 | Every appointed element in order |
| `overview` | front-matter | 1 | Four rows, one for each sense |
| `chronology` | front-matter | 2 | `generated/scriptural-date-location-page.tex` alone |
| `themes` | front-matter | 3 to 4 | The essay "The Propers: Themes and Movement" |
| `commentary` | integrated-commentary | begins 5 | The comparison |

The expansive study's appendix of dates is the other generated page,
`generated/scriptural-date-location.tex`: declare it as a `front-matter` component in
`research` mode. Both generated pages name `research/chronology-annotations.tex` and
`research/chronology-table.tex` in their `references`. To print a second evidence profile beside the
default date, select it in `research/chronology-profile-comparisons.toml` and regenerate:

```sh
tools/tpt proper-chronology annotations --provider <provider> --document <document> --presentation orientation-v4 --write
tools/tpt document-types refresh --leaf <provider>/<document>
```

Each authored role's own component marks its place with `\zlabel{triptych:concise:<marker>}`,
each marker once and in this order: `inventory:start`, `inventory:end`, `overview:start`,
`sense:literal`, `sense:allegorical`, `sense:moral`, `sense:anagogical`, `overview:end`,
`themes:start`, `themes:end`, `commentary:start`. The generated page carries its own
`chronology:start` and `chronology:end`. The print check reads the settled page numbers from
these. It proves where things stand; someone still has to look at every page.
