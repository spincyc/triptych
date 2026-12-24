# Calendar Mass Indexes

Normalized YAML indexes of Roman-rite mass formularies and their ordered
propers, one directory per calendar and one `propers.yaml` in each. That file's
`sections` map is the single canonical mass list, labeled by kind
(`christological`, `marian`, `sanctoral`, `seasonal`, `common`), with `requiem`,
`votive` and `occasional-prayers` for the Masses that no day appoints. There is no other copy: a
top-level `masses` key duplicates the list and `check-calendar-masses` rejects
it.
`guidance/sources.md` owns the contract; this file records what is here and how
to read it.

```text
src/sources/calendars/
  recensions.json      # capability catalog; never a calendar index
  roman-1962/
    propers.yaml        # every mass of the calendar: seasonal, marian,
  postconciliar/        # christological and sanctoral alike
    propers.yaml
  roman-pre-1955/
    propers.yaml        # departures from roman-1962
    kalendarium.yaml    # the printed Kalendarium, day by day, with grades
```

Beside each index stands `titles.yaml`: the Latin and English title of every
Mass, each with its source and place, and the titles that could not be
established. Change a displayed title there, not in `name`, which other files
use as an identity. `check-calendar-masses` checks the table.

Each directory also has a `rubrics.yaml`: the precedence rows, the bases and the
rules of transfer and commemoration. Two of its blocks apply to every calendar.

- `civil_years: {first, last, why}` states the years the reader offers.
- `colours` gives each celebration its liturgical colour. `rules` is an ordered
  list; the first rule that matches wins, and a celebration with no rule is an
  error. A rule selects by `keys`, `key_matches`, `name_matches`, `kind` or `basis`,
  states the colours in `uses`, and cites the book in `rule`. A use may carry
  `part`, `optional` and `when`. `days` gives the colour of the days that have no Mass of
  their own.

`kalendarium.yaml` is one record per date: feast, grade and rank of person,
octave, vigil and commemorations, with the pages read. `calendar-rubrics` takes
the grade of each feast from it and refuses a dated Mass that it omits.

## Recension capability catalog

`recensions.json` is the single identity and capability catalog for the Roman
book states and language/territory expressions named by tracked evidence. Their
display names are not here: every coherent missal, and so every calendar
directory below, is named by its row in
`src/sources/inventories/missal-designators-v1.toml`, and no `propers.yaml` or
companion restates `edition` or `edition_short` (`guidance/missals.md` §10). It is
JSON so the YAML-only calendar discovery cannot turn an unsupported row into a
calendar selector. `check-calendar-masses` validates the catalog, every cited
source record, and the one-to-one mapping between its `calendar` fields and the
actual `propers.yaml` indexes.

Capability `data_availability` describes target-attested repository data, not
mechanical fallback from a neighboring recension. `publication_availability`
is a separate rights/surface claim; held or partially collated data can remain
unavailable for publication, but absent target data cannot claim a publishable
surface. `collation` distinguishes direct collation,
mixed evidence, a finding aid, and an unestablished claim. Detailed and
derivable coverage stays in each row's capability-keyed `coverage_ref`; every
available or partial capability names a record whose schema covers that domain,
and its availability claim cannot exceed the record. Counts are not copied into
the catalog. An `interval-gap` has no `calendar`, and every unavailable
capability must be named by an activation requirement.

## What an index is

An index is a planning and cross-reference spine. It answers "which propers
does this mass have, in what order, and out of which verses or text is each
one built" without opening a missal. It is not a source of record: it carries
no artifact hash, and a publication still binds the edition and artifact that
control each text through its own `research/source-bindings.toml`.

The index alone is not evidence for a citation or text. Each file's
`verification` header and individual rows state the applicable evidence grade,
and a publication binds the source artifact separately. Treat no row as more
verified than those records say. Known divergences remain in
`open_collation_items`; fix one by collation, not by harmonizing the file into
false uniformity.

## Translations

A proper that carries `text` may carry `translations`, a list of renderings in
other languages. Each entry needs `lang`, `text`, and a `rights` basis of
`public-domain`, `licensed`, or `project-created`. A public-domain or licensed
translation names its `source_id`, and that id must resolve to a record in the
source library; a licensed one also carries the `notice` its licensor requires.

**A proper may hold two translations in the same language, and should.** What
may not repeat is the pair `(lang, source_id)` — one witness speaking twice in
one proper is a copied row, not a second reading. Two witnesses are the reason
a translation control is worth offering at all, and their disagreement is this
corpus's only detector for a bad transcription: the two independent readings of
the 1861 Cummiskey missal here disagree at 45 of 153 shared orations, and all
38 errors the site was serving sat inside those 45. A translation that names no
`source_id` — only a `project-created` one may — has nothing to tell it from
another in its language, so a language holds at most one of those.

```yaml
translations:
- lang: en
  rights: public-domain
  source_id: edition.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861
  text: |
    Exert, we beseech thee, O Lord, thy power, and come...
- lang: en
  rights: public-domain
  source_id: artifact.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861.temporal-orations-en
  text: |
    Stir up thy power, we beseech thee, O Lord, and come...
```

Which one a page shows is not left to list order. `mass-propers structure`
writes a per-calendar witness manifest beside the masses, ordered by coverage,
and sorts every translation list into that order; see `guidance/web-data.md`.

A translation is someone's expression and is not relicensed by inclusion; see
`THIRD_PARTY.md`.

An overlay entry collated visually from an exact page-image artifact records
all three of these fields together:

```toml
artifact_id = "artifact.example.exact-facsimile"
passage_id = "passage.example.collect"
ia_leaf_range = [912, 913]
```

`ia_leaf_range` is a zero-based, inclusive Internet Archive BookReader range;
the legacy `ia_leaf` field, when retained, equals its first member. The passage
must be dated and verified, name the same exact artifact and hash, and cover the
corresponding one-based artifact pages (leaf + 1). `printed_page` gives the
visible printed page or full inclusive range and must agree with the passage's
locus. The calendar checker resolves all of this against the source library;
an impressive-looking but stale or partial passage ID is not provenance.

The page-image artifact proves what was read and where. It does not silently
become the translation's publication basis. `source_id` continues to identify
the translation witness, and that witness's `[[sources]].artifact_id` names the
independent rights artifact. Thus a remote whole-book PDF whose mixed contents
remain unresolved can control a visual passage while a separately tracked,
bounded public-domain derivative supplies the publication basis.

Until a calendar's translations can move into its propers they are recorded in
`src/sources/inventories/<calendar>-proper-translations-v1.toml`, and
`check-calendar-masses` holds that sidecar to every rule above.

An original study translation may bind its exact Latin source with the three
entry fields `source_latin_sha256`, `source_latin_passage_id`, and
`source_latin_publication_source_ids`. Supply all three together: the exact
UTF-8 body hash, the Latin provenance's registered passage, and its nonempty,
unique publication-source IDs. The translation remains `project-created`
without a human translation `source_id`. The checker and reader resolve its
stable source form, cycle and occurrence against the canonical calendar and
Latin provenance, require a collated public-domain body or an exact finite
qualified Latin adoption permitted on every served surface, and reject changed
wording or source associations. A qualified basis must pass its owning
authority's complete body, source, proof and scope checks. Inherited entries
also stop carrying English when the effective child's Latin body differs. These
fields do not establish the English's fidelity or approval; its independent
translation review remains in the owning research record. Older unbound study
translations retain their existing qualifications.

A separately sourced whole English body on a `source: scripture` owner uses an
exact positive overlay target (`mass`, `form_id`, `proper`, `cycle`,
`occurrence`), `extent = "body"`, one `project-created` English translation,
and `scripture_body_source = { admission_id = "..." }`. Its admission must be
an exact finite packet path and SHA-256 registered in `mass-propers`; the
production registry currently admits none. The packet's
`triptych-scripture-body-translation-admission/v1` contract pins its exact
target and English SHA-256, complete official English `target_witness`, ordered
independent Latin `source_passage_ids`, all `source_record_sha256` ancestors,
held `source_payload_sha256` bytes, and reviewed whole-body variant and
arrangement `assessment`. The checker and overlay producer both refuse an
unknown admission, changed evidence or text, missing target witness, or an
unheld or non-public-domain Latin source. A citation and a self-asserted method
establish no whole body. This route does not reuse `source_latin_*` for absent
canonical Latin. Positive and negative whole-English-body records keep the
same coverage coordinate and denominator; only English acquires body scope,
while the Latin Bible carrier and separate Scripture component retain their
existing meaning. Admission proof stays source-owned and is not projected into
the public translation.

An inherited whole-body positive is first validated against its actual source
calendar, and exact `inherited_inapplicable` exclusions are applied normally.
Any surviving body needs a separately registered target-recension admission,
selected by the closed `(source admission_id, requested calendar)` mapping in
`mass-propers`. That child packet is rechecked against its own complete target
witness and the exact English body; matching citations never establish child
agreement. The effective-calendar checker enforces this even when the child
has no local translation sidecar.

An unavailable translation may still have an exact official witness. Record it
without its wording: `witness_artifact_id` and `witness_passage_id` identify the
registered artifact and verified passage, while `verified_on_page`,
`verified_artifact_page`, `verified_printed_page`, `verified_heading`, and
`verified_url` retain the locator. The checker requires the passage to be
inspected, verified, dated, controlled by the named artifact, to cover the
recorded artifact page, and to pin the artifact hash. These audit fields never
enter the public propers structure; its unavailable projection is limited to
the canonical target, language, and state.

Use `no-exemplar` only when no exact exemplar is known. If an exact body is
known but cannot be published on the named surfaces, use `rights-withheld` and
name the registered source that establishes the restriction. Do not assign a
single `rights` basis to a mixed-rightsholder body. The Palm Sunday Simple
Entrance Antiphon is the live case: the official artifact interleaves ICEL text
with a Revised Grail Psalm span, so ICEL's permission cannot describe the whole
proper.

A rejected detector is not an exemplar. The six typed Gospel Acclamation gaps
at Nativity Vigil and Day, Pentecost Vigil and Day, Easter 3 Year C, and
Ordinary Time 15 Year A record the liturgies.net candidates only by detector ID
and quarantine hash. The ICEL Antiphonary contains no Gospel Acclamations, and
the likely Lectionary/CCD ownership plus a USCCB comparison supplies neither an
exact redistributable witness nor permission. They remain `no-exemplar`, with
no ICEL rights or witness metadata.

## A body may record its checked internal structure

A Proper's `text` is one string, and the hard wraps in this file are not its
lineation. Where a witness's page shows more -- a Sequence printed in strophes,
a rubric printed inside the prayer it governs -- that structure is recorded
beside the words as `text_structure`, never by editing them. The same key may
stand on a direct proper that carries `text` and on a translation, in the
sidecar or inline; a proper carrying `takes_from` carries none, because the
structure travels with the words it describes.

```yaml
text_structure:
  text_sha256: <SHA-256 of the exact text string>
  checked: "<the page images the boundaries were read on, at what resolution, and when>"
  witness_artifact_id: <optional tracked text artifact the stanza lines index>
  stanzas:
  - {offset: 0, opens: "<first words>", witness_line: <one-based line>}
  - {offset: 61, opens: "<first words>", witness_line: <line>}
  actions:
  - {kind: rubric, offset: 98, text: "<the exact span, parentheses included>"}
```

- `offset` counts Unicode code points into the exact `text`. `text_sha256`
  pins that string, so an edited text cannot keep a structure recorded against
  other bytes; re-derive the offsets from the page and the new string.
- `stanzas` lists at least two stanza starts, the first at 0, each at the start
  of a word and after the one before. `opens` repeats the stanza's first words
  as the text has them (whitespace aside), so a reader of the record can see
  where each falls. With `witness_artifact_id`, every stanza names the physical
  line of that tracked, hash-checked artifact where it begins; the checker
  hashes the artifact and refuses a line past its end or one that runs
  backwards. A line is a tie to immutable bytes, not a reading: an OCR text
  layer may damage the words on it, and the page image named in `checked` is
  what establishes the boundary.
- `actions` lists typed inline actions in text order, none overlapping and none
  crossing a stanza boundary. `kind` is closed to `rubric`: a printed direction
  inside the principal text, such as the Pentecost Alleluia's genuflection, set
  as a rubric and never spoken. `text` is the exact span at `offset`.
- A boundary or action is recorded only where it is mechanical and was checked
  on a page image. File line breaks, sentence ends or a translation's blank lines
  suggest a candidate; they are not the evidence.

`check-calendar-masses` validates every `text_structure` through
`mass-propers`' own `text_structure_problems`, and `mass-propers structure`
publishes only offsets, as `guidance/web-data.md` describes; the witness, its
lines, the page record and `opens` stay on the source side. The 1962 Pentecost
Sequence and Alleluia, their Lasance and Caswall English, are the first users.

## A long rite may name its parts

A Mass or service of many Propers may carry `part_titles`, one row for each
part, in the order of its Propers:

```yaml
part_titles:
- {before: First Prophecy, la: 'De lectionibus', en: 'The Lessons', from: heading, at: '1962 typical edition, printed p. 194, PDF 275'}
```

- `before` is the first Proper of the part. Its name must occur once in the Mass.
- `la` is what the page calls the part and `en` a plain English form of it.
- `from` says where the page has the words: `heading`, `running-head` or
  `rubric`. Words from a rubric may stand in another case here, because the
  rubric uses them inside a sentence. `at` is the page.

The rows belong to the Mass and not to the Proper, so a text borrowed through
`takes_from` does not bring the heading of its own rite with it. Only `la` and
`en` are published, as `part_title` on the Proper.

A rite that comes before a Mass is an entry of its own, with `ordinary_frame`
`none`. Where one calendar states both, the Mass names the rite in
`preceding_service`. A recension that inherits the Mass names it on the rite
instead, in `precedes`; the base's `preceding_service` then gives way.

A service that names the inherited Mass it `precedes` may also carry
`precedes.takes`, a list of Propers which the base calendar holds inside that
Mass and this book prints in the service. They then stand only in the service.

## Latin provenance and publication

The Latin `text` in this index is a transcription lead. Its presence does not
establish either where the exact words were read or permission to publish
them. Those are separate per-text decisions in:

```text
src/sources/inventories/<calendar>-proper-latin-provenance-v1.toml
```

Each direct text node is keyed by `mass`, `form`, `proper`, reading `course`
and `cycle`, plus a one-based `occurrence`. The occurrence is load-bearing:
repeated names are legitimate. Palm Sunday, for example, has seven target
occurrences named Procession Antiphon: six direct source-owned bodies and one
Scripture-owned occurrence. The Latin-provenance ledger therefore has six
direct-body rows, while the translation overlay counts all seven targets; their
occurrence ordinals must not be copied across those two ledgers. Each Latin row carries the SHA-256 of the exact Unicode
string, so a changed text cannot keep an earlier decision by name alone.
A source-appointed composed proper whose wording was never held also carries
no `text`. It carries `text_status` with state `unavailable`, scope
`proper-body`, and either a registered `witness-gap` reason or a
`no-exemplar` reason with no `source_id`. This is a structural appointment, not
a former text body: it owns no Latin provenance row or hash. Creating either
would fabricate an identity for wording the repository never possessed.

When a rights review removes a body from the current YAML, the state is
different. Its row retains that former hash and whatever evidence was actually
established, if any, with `body_status = "removed"`. Unresolved provenance
stays unresolved; quarantine never upgrades a search lead into a transcription
source. The matching proper carries no `text`; it carries the same unavailable
`proper-body` status but with a registered `rights-withheld` reason. That
reason's `source_id` identifies rights/search context only. It does not assert
that the removed bytes were read from, or are exact to, that source. This
rights-withheld pairing is checked bidirectionally. The hash remains an audit
identity, not a store from which a consumer may recover or reconstruct the
wording.

A third case is a complete source body held privately but never published or
transcribed into this index. Its unavailable/proper-body `text_status` carries
`body_status: held-unpublished` and exactly one `rights-withheld` reason naming
an exact registered artifact, segment or passage. The marker is forbidden on
mass statuses and gap reasons. It carries no text, former hash or Latin
ledger row; adding one would falsely describe a local transcription/removal.
The source witness and exact appointment locator remain factual metadata; this
state alone establishes no target-edition wording correspondence or permission.
Unmarked rights-withheld owners keep the existing removed-body rule. The public
projection still emits only neutral unavailable/held:false/withheld:true state;
`public_text_status` strips the private marker and reasons.

`provenance_status` identifies the transcription witness, source date,
locator, relationship, transformations, verification witness, evidence,
authority, and confidence. `publication_status`, `publication_basis`, and
`surfaces` independently say whether the words may be emitted to `web`,
`download`, `print`, `cli`, the tracked `corpus-data`, or `public-git`. Both
tracked surfaces must be affirmative while the wording remains in this public
repository. A witness may be
fully identified while publication remains unresolved; naming a Holy See
edition never supplies a Vatican permission or a public-domain conclusion.

The defaults are fixed to unresolved. An affirmative public-domain row needs
an exact per-text collation against a registered witness. A permission or
licensed row needs its distinct rights authority, evidence, retrieval date,
conditioned notice, and the exact surfaces covered. `publication_source_ids`
and `publication_locator` bind that rights basis to registered evidence
independently of the transcription and verification witnesses. Missing records, orphan
records, stale hashes, ambiguous occurrences, and incomplete grants fail
closed in generated browser/download/print data and in CLI output.

Most source YAML remains tracked while the per-text collation is completed;
an explicitly quarantined `body_status = "removed"` row is the exception and
has no corresponding YAML wording. Filtering projections does not retract
other words from the current Git tree or any removed wording from its history;
the unresolved `corpus-data` and `public-git` exposure is a separate
maintainer/counsel disposition, not a permission this schema infers.

## Entry shape

Each file is a mapping with an identifying header and a `sections` map. Each
section carries its `kind`, a display `label`, and a `masses` list: dated
masses in civil date order within their kind, seasonal masses in
liturgical-year order.

```yaml
- key: advent-1                # kebab-case identity, stable within the file
  name: First Sunday of Advent # the edition's catalog name
  registry: '39'               # quoted registry id; never a bare number
  season: advent
  propers:
  - name: Introit
    incipit: Ad te levavi
    source: scripture          # scripture | composed | mixed
    verses:
    - book: Psalms             # canonical Catholic-canon name
      ranges:
      - begin: {chapter: 24, verse: 1}
        end: {chapter: 24, verse: 3}
      ref: Psalm 24:1-3        # the edition's printed string, a side field
  - name: Collect
    incipit: Excita, quaesumus
    source: composed
    text: |
      Excita, quaesumus, Domine, potentiam tuam, et veni...
```

### Recension departure shape

A recension index stores only its departures from `text_from`; it does not copy
the inherited calendar. Its `stands_before` header is a nonempty, unique list
of act ids, and every id must resolve through the Latin Missal acts inventory.
The list states the explicit historical boundaries of the whole recension, not the source
of its inherited text.

Every departure has a required `departure` and `basis`. The primary claim and
each mapping under `also` may carry an optional `act`, also resolved against the
acts inventory:

```yaml
text_from: roman-1962
stands_before:
- de-rubricis-simpliciorem-1955
- maxima-redemptionis-1955

- key: example
  departure: replaced
  act: maxima-redemptionis-1955
  basis: The source record establishes this difference at that station.
  also:
  - departure: unrecorded
    act: editio-typica-1962
    basis: The later station inventories the difference but no causal act was found.
```

`act` names the act-history station or attribution record. It is not always a
causal claim: an `unrecorded` row may be inventoried at the first later witness
while explicitly stating that no promulgating act was found. Leaving `act`
unset is required when no honest station has been established; consumers must
not infer one from the base calendar or from `stands_before`.

## Citations are machine-primary

A passage is structured data, not a string to re-parse. `book` is the canonical
canon name, so `Ecclesiasticus` and `Sirach` both resolve to `Sirach`. `ranges`
holds one or more contiguous extents, and a citation that selects several
stretches of a chapter becomes several ranges:

```yaml
- book: Psalms
  ranges:
  - begin: {chapter: 22, verse: 8}
    end: {chapter: 22, verse: 9}
  - begin: {chapter: 22, verse: 17}
    end: {chapter: 22, verse: 20}
  ref: Psalm 22:8-9, 17-20
```

- A range may cross a chapter boundary, as the Passions do:
  `begin: {chapter: 18, verse: 1}`, `end: {chapter: 19, verse: 42}`.
- A chant sung entire is cited by chapter, with no `verse` on either edge.
- `part` records a printed part-verse letter: `{chapter: 4, verse: 10, part: b}`.
- One-chapter books resolve into chapter 1, so `Philemon 9-10` encodes as
  chapter 1, verses 9 to 10.
- `ref` preserves what the edition actually prints and is never authoritative;
  the ranges are.

`tools/tpt citations encode` derives this form from a printed citation and is
idempotent, so re-running it on an encoded index changes nothing. It refuses a
citation it cannot encode without guessing rather than writing a wrong range.

- `source: scripture` carries `verses`, the full ordered set of passages that
  construct the text, and no `text`.
- `source: composed` carries the full Latin `text` and no `verses`.
- `source: mixed` carries both: the scriptural constituents and the full text.
- A celebration with several Mass formularies — the Nativity's four Masses, the
  Vigil and Day Masses of Epiphany, Ascension, and Pentecost — replaces
  `propers` with `forms`, each form carrying its own `id`, `name`, and
  `propers`, and optionally its own `ordinary_frame`. The source-authored `id`
  is a nonempty lowercase kebab-case string and is unique within the mass. It is
  stable identity for sidecars and consumers; the printed `name` remains the
  display label. `main` is reserved for the implicit sole formulary of a mass
  without `forms`, so it cannot be an `id` when a mass has multiple forms.
- A proper whose text varies by Lectionary cycle carries a `cycles` mapping
  keyed `A`, `B`, `C`. Where the cycles differ in kind, `source` moves inside
  each cycle; otherwise it stays on the proper.
- A proper whose text varies by the **weekday** cycle carries a
  `weekday_cycles` mapping keyed `'I'` and `'II'`, quoted, with the same inner
  contract as `cycles`: each key holds `verses`, `text`, or both under the
  proper's `source`, or carries a `source` of its own where the cycles differ in
  kind; the mapping excludes top-level `verses` and `text`.

  ```yaml
  - name: First Reading
    source: scripture
    weekday_cycles:
      'I': {verses: [...]}
      'II': {verses: [...]}
  ```

  **`A`/`B`/`C` and `I`/`II` are two different cycles and must never be poured
  into one key.** The Sunday course runs on three years and the ferial course of
  Ordinary Time on two, and neither ever determines the other;
  `guidance/liturgy/calendar-computation.md` owns that arithmetic and is the
  only place it is stated. What the schema owes it is two keys: a numeral
  written as a letter, or a letter as a numeral, is a year of readings served on
  the wrong day. `check-calendar-masses` refuses both of them on one
  proper — one slot reads on one course. It also refuses `weekday_cycles` in any
  calendar but `postconciliar`, which is the only one with a two-year course at
  all, and on any mass whose `season` is not `ordinary-time`, because the
  General Introduction confines the two-year course to the ferias of Ordinary
  Time; a `I`/`II` numeral outside it is a category error, not a fact.

  Known limitation, stated here so no later wave discovers it by landing on it:
  the translation overlay is keyed `(mass, form_id, proper name, cycle,
  occurrence)` and cannot see
  inside `weekday_cycles` any more than it can inside `cycles`. That is harmless
  while these propers are pure scripture, whose English is a bible's; the moment
  an English text is recorded for a cycle-varying slot, one row would answer
  both cycles and attach one year's words to the other's reading.
- `notes` records a structural fact — a conditional element, an appointed
  alternative, a long and short form — in one short sentence.
- `ordinary_disposition` records the exact source row's non-cumulative
  relationship to the normal Ordinary frame. It has three closed kinds; the existing alternative and unplaced shapes are:

  ```yaml
  ordinary_disposition:
    kind: alternative
    group: gospel-form
    option: shorter-form
    basis: The source prints this as the shorter alternative to the principal Gospel.
  ```

  ```yaml
  ordinary_disposition:
    kind: unplaced
    group: blessing-before-mass
    region: before-frame
    basis: The source prints this blessing before the Mass begins.
  ```

  `group` and, for an alternative, `option` are stable lowercase kebab-case
  identifiers. `basis` is always a nonempty source-grounded statement.
  `region` is exactly `before-frame` or `after-frame`; it does not license an
  unknown row in the middle of the Mass. Every member of an alternative,
  including its principal member, carries the field. Each effective formulary
  must retain at least two distinct options for the group and every member must
  carry the same basis. One option may intentionally cover several consecutive
  rows as a bundle only when those rows belong to the same semantic Ordinary
  seat. Without an explicit anchor, each group and each multi-row option is
  one contiguous source-order run. Source order selects nothing, and names do not cause rows to be inferred
  into a group. The union of `before-frame` rows is an exact prefix of the
  formulary and the union of `after-frame` rows is an exact suffix. Resolution
  validates the groups again, so removing an option or leaving an orphan
  annotation fails instead of silently changing the appointment.
- `takes_from` says where a text is printed instead of printing it again. See
  the next section.


### Source-owned applicability and exact choice anchors

The optional top-level `proper_appointment_facts` maps a stable fact ID to
`edition`, `values`, `basis` and exactly one selector: `season_values`,
`mass_values` or `usage_values`. Values are unique nonempty source-owned enum IDs. Each owner
season maps to one value or explicit `null`. A `mass_values` selector maps only
positive exact source Mass keys to `{value, basis}`; each binding states its
held source heading or rubric and one declared value. Missing keys have unknown
eligibility, with no default. Labels, biographies and civil dates establish no
subject binding. The edition must be this source calendar. The shared
`ordinary-seating.js::prepareProperAppointments` consumes Day's existing derived
season and date or the exact selected source Mass identity; it computes no
calendar arithmetic. Unknown facts or unsupported conditions do not select a
normal option.

An explicit choice cannot attest unknown source-Mass eligibility. An option
whose condition covers the entire unknown domain can still be selected without
asserting a subject fact. The Common non-Virgins II principal Lesson is
universally eligible within its source group; its additional Epistle is an
optional `pro Vidua` reading. Six exact dated source headings establish widow
eligibility and retain both options, never a cumulative or mandatory substitute.

`usage_values` is a closed map with exactly `own-sunday` and `borrowed-feria`,
each naming one declared value. Shared Seating derives usage once from the
original canonical branch, selected readable, exact source Mass and form. A
settled, said own Sunday requires matching winner/readable/candidate identities,
an explicit absent borrowed formulary and temporal source provenance. A said
borrowed feria requires matching borrowed-formulary and current-Mass keys,
ferial source provenance and the same settled winner/readable/candidate checks.
Missing or mismatched evidence, an unused advertised formulary, another
readable, a commemoration or calendar-independent Propers leaves usage unknown.
Neither an option nor a URL can attest usage. The CLI passes the original
canonical context to this same owner and preserves the selected selector map
in the adapter's fact identity; it does not implement a second usage rule.

The four Advent Sunday Alleluia appointments use this selector to distinguish
their own Sunday provision from actual ferial reuse. This does not authorize
a general ferial chant omission or establish another season's rubric.

An alternative disposition may add `anchor` and `when`. `anchor` is the exact
source coordinate `{mass, form_id, proper, occurrence}`, with positive one-based
occurrence and the internal single-form ID `main`. Every member carries the
same anchor, owner, form and basis, and the anchor names exactly one member.
This permits a distant additional reading to remain at its printed source
position while the choice appears at its principal reading seat. Original
source ordinals remain intact. `when` is exactly `{fact, in: [enum IDs]}`;
every option in a conditional group states its applicability, with identical
conditions on all members of an option. Zero applicable options refuse; one
proved applicable option selects deterministically; multiple held options
require an explicit choice.

A conditional singleton uses exactly
`{kind: conditional, group, basis, when}`. It has no option or anchor. A proved
false condition makes the appointment inactive; an unknown condition remains
a typed applicability obligation. A singleton printed acclamation must not be
invented into an alternative group merely to record its season.

New anchored alternatives must share one established semantic seat in both
framed and unframed execution. The one source-qualified exception is optional
`seat: reading-1`, allowed only beside `kind: alternative` and `anchor`.
Every group member must carry the same qualification, and every known native
role must agree: a Gospel cannot become a first reading through this field.
The Common Single Martyr III Lesson, source unit4217, and its additional
Epistle4237 qualify their exact anchored group this way. This neither renames
the Lesson nor adds a global Lesson mapping, cross-edition correspondence or
an Ember-reading rule.

The resolver derives `appointment_identity` before following a wording
reference. Its coordinate identifies the appointment; `taken_from` and the
existing text/translation identity still identify the terminal wording owner.
Source files may not author this derived identity. Whole-Mass inheritance
retains appointment conditions. A single-Proper wording reference does not
inherit a target's new applicability unless its own wrapper states it.

At a foreign inherited-recension boundary, every new anchor, `when`, `seat` or
conditional disposition receives derived, text-free `appointment_applicability`:
`{state: unresolved, reason: foreign-source-applicability, source_edition,
target_edition, basis}`. The editions must be distinct and the target must be
the current calendar. Raw words, rows and provenance remain generatable;
valid legacy `{kind, group, option, basis}` fields remain diagnostic. Pure
legacy groups with no new metadata remain unchanged. Execution refuses this
unsupported applicability rather than treating it as unconditional or as a
missing text body. This marker is derived only and cannot be source-authored.

The bounded 1962 source records are
`inventories/roman-1962-common-appointments-v1.toml` and
`inventories/roman-1962-common-reading-appointments-v1.toml` (relative to
`src/sources/`). Their source scopes, qualified exceptions and unresolved
reading pools remain controlling; populated choice rows do not establish a
complete Common corpus or annual eligibility.

### Correlated source paths

A Mass may author `proper_source_paths` when the held source permits a complete
reading set or ties several separate reading roles to one provision. It is a
list of exact relations `{id, form_id, basis, paths}`. Each path is exactly
`{id, standing, calendar_cycles, choices, members}`, optionally with
`when: {fact, is: boolean}`. `standing` retains `principal` or `optional`; it
never selects a default. Relation IDs may not collide with actual Proper-group
IDs, and distinct relations may not share appointments or actual groups.

`calendar_cycles` is `{family: sunday|weekday, in: [...]}` with held A/B/C or
I/II values. Every member names an exact same-Mass/form positive-occurrence
`appointment` and a `material_cycle: {family, cycle}`. The material family is
`cycles` with A/B/C, `weekday_cycles` with I/II, or explicit `null` with `all`
for flat material. The material must be held on that exact appointment. A
calendar Year B or C may therefore select source-authorized Year A material
without changing the calendar's own cycle.

`choices` maps actual same-form group IDs to their exact option IDs. Each path
contains every member of each selected option bundle. Across its paths the
relation conserves the complete raw membership of every group it owns. This
is a source-authored tuple, never a Cartesian product, a cross-seat Proper
group, a heading join or an inference from array order. All authored material,
including inactive branches, must validate before selection.

Shared Seating admits a path before enriching its selected material from the
Bible and projecting the requested language or body. Raw source validation
and rights-safe publication filtering remain independent producer gates and
may precede admission. The CLI uses the shared admission and preserves all raw
material maps, guards, original source ordinals and references. Bible reconstruction is
added only for admitted exact material owners; unselected children remain
unenriched. An unknown calendar cycle or actual-use condition remains a typed
obligation. An explicit path cannot establish an unknown actual-use fact, and
URL state carries no fact attestation. A sole proved eligible path may select
deterministically; principal/optional standing and source order select nothing.

The producer derives relation `source_edition`, each member's
`source_path_relation`, and its `appointment_identity`; source files cannot
author these guards. Foreign inherited path members retain raw words, maps and
provenance with the existing unsupported-applicability marker, even when they
carry no disposition. Static source admission can validate that diagnostic
shape; execution still refuses unsupported foreign applicability.

The bounded NO source records retain their OLM 1981 appointment scope. These
relations assert neither actual use nor target-2008 wording, correspondence,
publication or rights. Other conditional referrals remain unresolved until
their exact source relation and actual-use facts have owners.

## A mass may say where its text is printed

The books do this constantly. A fourth-class feria takes the preceding Sunday's
Mass (RGMR 299). A Sunday after the Epiphany resumed after Pentecost takes the
Twenty-third Sunday's chants over its own orations, Epistle and Gospel (RGMR
298). A third-class saint takes a whole Mass from the *Commune Sanctorum* and
supplies only a Collect. Until `takes_from` existed the only way to carry such a
day was to retype the text beside itself, and the copies drift: the four resumed
Sundays after the Epiphany held the same orations twice and the two copies had
already disagreed at `caelestis` against `coelestis`, at `Caelestibus` against
`Coelestibus`, and over whether one citation was a contiguous range or three
discrete verses.

`takes_from` is a mapping. On a mass it takes `mass`, optionally `form`,
`citation`, `note` and mass-only `appointment_overrides`; on a proper it also
takes `proper`, defaulting to the
referring proper's own name. `mass` names a key in **the same file** — a
reference never crosses calendars, because the two books print different prayers
under the same names. `citation` records the edition's own printed pointer, which
is the evidence that the reference is the book's and not the reader's.
The 1962 Pentecost Ember Saturday longer form takes the Pentecost Sequence
with `latin_ending: omit-final-alleluia`. The cited local rubric appoints the
full hymn through *Amen*. The producer selects that extent after checking
publication of the source body and preserves the stanza openings. The English
witnesses retain their own printed endings. The shorter form uses the complete
Pentecost Latin ending.

The narrow same-mass exception is a proper in one form naming a directly printed
proper in a **different** sibling form. A mass-level self-reference, a same-form
proper reference, and a sibling target that is itself only a reference remain
cycles and are refused.

```yaml
- key: resumed-epiphany-5
  name: Fifth Sunday after the Epiphany, resumed after Pentecost
  registry: 48R
  season: after-pentecost
  takes_from: {mass: epiphany-5, citation: RGMR 298}
  propers:                       # replacements, matched on `name`
  - name: Introit
    takes_from: {mass: pentecost-23, citation: RGMR 298}
```

- A mass carrying `takes_from` starts from the referenced formulary, then
  applies its own `propers` as replacements matched on `name`. That is what a
  third-class saint is: the Mass of the Common, with the Collect of the saint.
  A local proper the referenced formulary does not print is appended rather than
  dropped.
- A mass's `takes_from.appointment_overrides` may replace an exact inherited
  appointment group. Each entry is exactly `{mass, form_id, group,
  state: replaced, by: [source coordinates], basis}`. `by` names unique local
  appointments in their exact source order. The resolver removes the entire
  named inherited group and inserts those rows at its declared principal
  anchor. It refuses unreached groups, nonlocal coordinates and implicit
  collisions. Each replacement receives derived `appointment_replacement`
  metadata with the source group, anchor and basis; shared runtime validation
  requires the same functional seat. Conditions are those of the local rows,
  never silently borrowed from the replaced group. Source files may not author
  the derived marker. This is how Euphemia's expressly appointed Gospel
  replaces the Common Gospel menu, and the nonbishop Doctor form retains its
  own exact chant occurrences without a second inherited chant group.
- A mass carrying `takes_from` may not also carry `forms`; a reference into a
  mass that *is* printed in forms must name which form.
- One narrow mass-level absence may accompany `takes_from`: `text_status` with
  `state: unavailable` and `scope: proper-collect`. It means the referenced
  formulary supplies every held proper except its Collect, because the dated
  mass's own proper Collect is unavailable. The resolver therefore omits only
  the inherited Collect and retains every other borrowed proper with its
  provenance. Such a mass carries neither `forms` nor a local Collect; other
  `text_status` scopes cannot accompany `takes_from`.
- A proper carrying `takes_from` carries no wording of its own — no `source`,
  `text`, `verses`, `cycles`, `weekday_cycles`, `incipit` or `translations`.
  All of those come from the resolved proper, and a second copy here is the
  restatement the key removes. It may carry `ordinary_disposition`, because
  that is structure of this appointment rather than a copy of the target's
  wording; the resolver preserves it on the resolved row.
- References may chain. A cycle, a mass-level self-reference, a same-form proper
  self-reference, a missing mass and a missing proper are each refused by
  `check-calendar-masses`; the explicit different-sibling exception above is the
  only same-mass reference.
- The resolution is `resolve_propers` in `scripts/_calendars.py`, read by the
  validator and by `mass-propers` alike, so the reference the gate accepts and
  the reference the site resolves cannot come apart. Nothing is ever copied into
  the file; correcting the Common corrects every mass that takes it.
- `mass-propers` looks a borrowed proper's `translations` up under the mass that
  **prints** it, so an English oration is recorded once and served at every mass
  the Missal appoints it on.
- The census counts what each file *carries*, so a mass that takes a formulary
  lowers the proper count. Its two `taking` rows count what the calendar
  *appoints* from elsewhere. Neither shape is a placeholder.

## A Common direction is not resolved text

`common_from` records a source-witnessed Common direction for exactly the named
Missal slots when the Common formulary is not held as resolvable text. It is
deliberately separate from `takes_from`: the latter borrows an existing
formulary, while the former preserves only a witnessed structural appointment.
Consumers must expose the direction and must not turn it into words.

```yaml
common_from:
  scope: missal-antiphons
  source_id: artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf
  locus: artifact page 112, printed page 104
  options:
  - mass: commune-martyrum
    selection: "<printed Common subheading>"
text_status:
  state: unavailable
  scope: missal-formulary
  reasons:
  - kind: no-exemplar
```

`options` are coequal where more than one is printed; list order selects
nothing. Each `mass` must exist in this file's `kind: common` section.
`selection`, when present, records the printed subdivision label but does not
claim that the subdivision has been modeled as a form. `source_id` and `locus`
identify the registered structural witness. A mass carrying `common_from`
never carries `forms`. The currently admitted `missal-antiphons` scope is exact:
the registered ICEL Antiphonary can attest the Common direction for the Entrance
and Communion Antiphons, but carries no orations and resolves none of the words.
It therefore cannot account for the Collect, Prayer over the Offerings, or Prayer
after Communion.

`text_status` keeps the missing words separate from the verified direction.
Its `state`, `scope`, reason keys, and source ids are closed and checked.
`proper-collect` belongs only to the exact `takes_from` case above, where it
suppresses the borrowed Common's Collect. `missal-formulary` accounts for the
whole Missal formulary when target wording is unavailable; it does not include
Lectionary options. It is required on a text-free Common destination and on a
text-free dated `common_from` mass. With `state: unavailable` it otherwise stands
alone. A partially witnessed Common carries named forms and retains its
whole-formulary limitation. Its recovered prayers confer no dated Common
selection. A dated or seasonal Mass may use `state: partial` beside exactly one of
real `propers` or `forms`; `common_from` may accompany the flat `propers` case
because its narrow antiphon direction resolves no text, while `takes_from` may
not. The independent status, not the Antiphonary pointer, accounts for every
missing word. The reason kinds reuse the Ordinary
inventory's `witness-gap`, `rights-withheld`, and `no-exemplar` vocabulary.
`witness-gap` and `rights-withheld` name the registered source that establishes
the gap; `no-exemplar` names the absence of an exact copy and therefore omits
`source_id`.

At proper level, `scope: proper-body` preserves an exact source-owned composed
slot while recording why its body is unavailable. A `witness-gap` or
`no-exemplar` proper-body was never held and therefore has no Latin provenance
row. An unmarked `rights-withheld` proper-body is a quarantine owner and must
have the matching Latin-ledger `body_status = "removed"` row with the former
body's exact hash. The explicit private `body_status: held-unpublished` case
instead records held source wording never published here and forbids a former
hash or Latin-ledger row. The shared public unavailable state does not collapse
these three source histories.

```yaml
- key: target-formulary-not-held
  name: Target formulary not held
  registry: 'example'
  season: example
  text_status:
    state: unavailable
    scope: missal-formulary
    reasons:
    - kind: witness-gap
      source_id: artifact.example.restricted-target-edition
```

A proper named `Placeholder` is never an alternate representation of this
state. It invents a composed slot the Missal does not own and is rejected by
`check-calendar-masses`; use the mass-level typed absence instead.

A composed prayer with an externally consultable facsimile may carry
`consultation_page` and a short source note beside its typed body status.
The Proper producer requires exactly one registered Latin witness link at
that page for that Mass and form. Both readers carry the page and source
note to the individual prayer, including a standalone Read view.

## An exceptional rite may not take the normal Ordinary frame

Omitting `ordinary_frame` means that the normal full Ordinary applies. The
field may live on the mass or on an individual member of `forms`; a selected
form's explicit frame overrides the mass-level frame, and otherwise the mass
field (or the implicit full default) applies. Record it only where the source
establishes an exception:

```yaml
ordinary_frame:
  applicability: none
  basis: The source identifies this service as a liturgical action, not a Mass.
```

`applicability: none` means there is no Mass frame to borrow, as for the
Absolution or a set of prayers said in another Mass. `applicability:
unavailable` means the rite includes a Mass but the repository has not modeled
a frame that can seat it honestly, as when a Vigil, its specialized Mass
boundary, and a following Hour remain one bundled entry. A rite whose order is
known takes neither: declare it in the Ordinary inventory as described below.
Both explicit states require a nonempty source-grounded `basis`; consumers fail
closed and suppress the generic Ordinary. Do not mark a Mass `none` merely
because blessings, processions, extra lessons, or another exceptional Proper
structure surround or enter it.

The 1962 Ordinary inventory also declares the preliminary lessons of the Ember
Wednesdays, both forms of each Ember Saturday, and Wednesday of the fourth
week of Lent. Each `[[lesson_frames]]` entry identifies a Mass and form,
the consecutive Proper occurrences following the Kyrie, the prayer following
the greeting, and the final reading and chants. The printed locus establishes
the posture cues and whether the Gloria intervenes. The Ordinary of the 1920 typical edition
declares its own rows, without the shorter forms, which its book does not print. Its
calendar names those under `withheld_frames` with `absent_from_book: true`.

A fully seated special 1962 Mass can declare `full` with its source basis.
The corresponding `special_mass_frames` entry in the Ordinary inventory
binds exact element inclusions, omissions and before/after seats to that
individual Mass and form. A seat selects each Proper by name and, for a
repeated name, its one-based occurrence. An opening group may precede
the first Ordinary section heading. The producer validates the groups
against the authored formulary and the available Ordinary elements.

The postconciliar Missal's Palm Sunday, Chrism Mass, Evening Mass of the Lord's
Supper, Celebration of the Passion, Easter Vigil, extended Vigil of Pentecost,
Ash Wednesday and 2 February are declared the same way. A frame may also carry:

- `[[special_mass_frames.parts]]`: a part of the rite that the common Order
  does not have, with `key`, `name`, exactly one of `before` and `after` (an
  element of the common Order, said that day or not), and optionally
  `direction`, `latin_incipit`, `missal_number`, `speaker`, `kind` and
  `alternatives`. Its address is `<mass>/<key>`, and a seat may use it as
  `anchor`. A part whose text is not carried states all three of
  `absent_latin`, `absent_english` and `absent_spanish` with the inventory's own
  reasons; a part that is an action states none.
- `[[special_mass_frames.sections]]`: the rite's own divisions, each with `key`,
  `name`, `first` and `last`, where the common headings do not fit it.
- `[special_mass_frames.directions]`: one plain sentence for an element, shown
  under its heading on that day.

Where the book makes a part depend on the place (baptisms or none, the washing
of feet or none, three ways to enter on Palm Sunday), every branch stands with
its condition in the `direction`; none is dropped silently. Directions are this
project's own short statements of what the rubrics order, not their words.

## A formulary may appoint the Ordinary's variables

The Ordinary's appointable variables are the Preface, the Communicantes, the
Hanc igitur and, in the postconciliar book, the dismissal. The owning Ordinary
inventory under `src/sources/inventories/*-ordo-missae-v1.toml` declares them
as `[[appointments]]`, with their options, dated spans and sourced defaults. A
formulary records its own printed direction with `ordinary_appointments`, on the
mass or on one of its `forms`:

```yaml
ordinary_appointments:
  preface: {option: de-spiritu-sancto, locus: "printed page and line of the direction"}
  communicantes: {option: pentecoste, locus: "..."}
```

Resolution takes the formulary's own direction first; a feria that borrows the
formulary does not inherit it. Then it takes a dated span the book states, then
the sourced default. Otherwise the variable is unappointed and its typed
stand-in is shown. A common form never stands silently in a proper seat.
`check-calendar-masses` refuses an option the Ordinary inventory does not
declare, and `mass-ordinary` refuses a declared option that no row prints.

A Common may record the direction it prints. That direction is read only where
the Common is itself the day's Mass, as on the Saturdays of Our Lady. A day
that takes a Common through `takes_from` records its own direction.

A recension does not inherit its base's directions. `tools/mass-propers` drops
them from every inherited mass and applies only the recension's top-level
`attested_appointments`: a mass key mapped to variables, or `forms` mapped to a
form id and its variables. Each entry cites the recension's own witness.

A recension does not inherit its base's seasonal, optional or replacing rules
for a proper either. Such a place is marked and its page stops, until the
recension's `stated_proper_rules` states what its own book appoints:

```yaml
stated_proper_rules:
- mass: commune-virginum-1
  form_id: main
  compared_with: <sha256>   # the base's rules at exactly these places
  fact: roman-pre-1955-common-chant-regime
  basis: "what the recension's own book prescribes, with its pages"
  places:
  - {proper: Gradual, occurrence: 1, in: [advent, regular, tract]}
```

Each place states one of four things. `in` lists the values of the entry's
`fact` at which it is said, and a season is that of the day of celebration.
`choice: true` keeps it in a group of alternatives with no season. `always:
true` appoints it at every season. `appointed: false` drops it. `occurrence`
counts the base's places of that name, so only the last place of a name can be
dropped. A group of alternatives is stated whole, in one entry, by season or by
choice. A place whose words differ is a native entry, never `appointed: false`.
If the base's rule changes, `compared_with` no longer matches and loading stops.
Compare the two books again, then take the new value from the message.

A dated span in the Ordinary inventory may name a `weekday`.

## A closing Alleluia may be left unsaid after Septuagesima

Some antiphons end in an Alleluia which the book itself directs to be left out
after Septuagesima. The antiphon is held as printed. A calendar's
`unsaid_closing_alleluias` holds the direction:

```yaml
unsaid_closing_alleluias:
  unsaid: {anchor: easter, from: -63, to: -1}
  locus: "the book"
  directions:
  - la: "the direction in the book's words"
    en: "..."
    es: "..."
    places:
    - {mass: commune-unius-martyris-4, form_id: main, proper: Offertory, occurrence: 1, page: 817}
```

Each place is where the book prints the direction, and `page` is the PDF page.
A direction may have `said`, the days that have the Alleluia, where a Mass
prints the borrowed antiphon with "(T. P. Alleluia.)".
`printed` keeps a misprint of the book that `la` corrects. A Mass that takes the
antiphon from a listed place follows it. The English and Spanish directions are
the project's. A recension states its own table and does not inherit its base's.

The structure marks the closing words of the Latin and of each translation with
the `unsaid` span of the Order of Mass inventories. A dated Mass leaves them out
on those days. A view with no date shows the antiphon as printed, under the
direction. Loading stops if the antiphon does not close in one plain Alleluia,
so one printed `(T. P. Alleluia.)` cannot be listed. The words a recension takes
from its base may have the brackets; building the structure stops if its own
Latin has them. A translation may have them, or a plain Alleluia, but not none.

## A printed alternative the day settles

A Missal leaves small choices to the priest's eye. A calendar keeps them as
printed. `scripts/_said_words.py` marks them beside the words, by rule, when the
structure is built, and a reader says what the day or the Mass settles:

- `(T. P. Alleluia.)` and its English forms: said from the Mass of the Easter
  Vigil to the end of Eastertide, with no label and no brackets. On other days
  it is not there.
- "Ps. 64, 2-3." inside a chant: a printed label, never part of the words.
- "V. Glory." or "℣. Gloria Patri." at the end of an Introit: the whole Gloria
  Patri. An Introit without it, as in Passiontide, gets none.
- `N.` in a prayer: the saint of the Mass, in the case the sentence asks for.
- `(Martyrem tuum atque)` and "bishop (or confessor)": settled by the Latin
  title of the Mass.
- `solemnitatem (commemorationem)`: the first word when the Mass is said, the
  second when it is commemorated.
- "Secret (Pro Martyre tantum)": headed "Secret" in a Mass that takes this one
  from a Common.

`saint-names.yaml` holds the names. A Mass has its English name, and each Latin
form that its prayers need with the page that prints it. Loading stops if a name
is not in the title of its Mass. Add a form only from a printed page. Where the
form is not held, or the name is open, as for the Pope or in a Common, `N.`
stays and the page says what it stands for.

Two options of a Common set may be one prayer, with and without the words said
only in one place. The group then has `place_words`:

```yaml
place_words:
  shown: anniversary-in-church
  without: anniversary-outside-church
  locus: "the book that prints the direction"
  direction: {la: "in the book's words", en: "...", es: "..."}
```

A Mass that leaves the group `unresolved` shows the prayer of `shown`, with the
words that `without` lacks in brackets, under the direction.
`check-calendar-masses` stops if the two differ in more than one group of words.

## What people call a Mass

A reader looks for "wedding", and the Missal prints "Missa votiva pro sponsis".
`everyday-names.yaml` gives the everyday words and, for each missal, the Masses
they mean: Mass keys, or `kind` for every Mass of one kind, the most likely
first. `scripts/_everyday_names.py` reads it for the search of the Missals and
stops at a Mass, a missal or a sentence that does not exist. The words help to
find a Mass; they never rename it or give it to a day.

`not_here` is for a Mass that the missal has and this library does not hold yet,
such as the wedding Mass of the present Missal. The search and the list of
Masses then show that sentence and offer the older missals' Masses under their
own names. When the Mass comes, give its key and take the sentence away.

## Helping a reader to choose

The Commons, and the Masses that no day appoints, are put together by the reader:
the Missal offers several readings for one place. `reading-hints.yaml` says in a
few plain words what each of them is about, keyed by the reference as the
calendar writes it. The words are this project's own and not the headings of the
Lectionary. When a reading joins such a choice, add its hint; a place where one
reading has none sets out every text instead of a list.
`scripts/_reading_hints.py` reads the file.

```yaml
reader_notes:
- words: These are some of the readings of this Common. The Lectionary has more, and any of them may be chosen.
  locus: Ordo Lectionum Missae (1981), 71 and 83
```

`reader_notes`, on a section or on a Mass, are the plain sentences a reader needs
before choosing: when such a Mass may be said, or that the book offers more than
stands here. `locus` is the place in the book that says so. The notes of a section
stand on all its Masses, before a Mass's own.

## A form may be celebrated on the evening before

```yaml
celebrated:
  when: evening-before
  locus: "the Missal's rubric for the vigil Mass, with its registered locus"
```

A form with `celebrated.when: evening-before` is a vigil Mass for the evening
of the preceding day. On the solemnity's own civil date the Day entrance does
not offer it as a coequal choice, but an explicit `form=` still selects it.
Placing it on the preceding civil date is not yet modelled.

## A rubric may appoint one text across a span of days

The Missal appoints a text on a range of days as readily as on one. Under the
Sequence at Easter it prints *Sequentia dicitur usque ad sabbatum in albis
inclusive*, and under the Sequence at Pentecost *Et dicitur cotidie usque ad
sequens sabbatum inclusive*: twelve further Masses, one appointment each.

`takes_from` already carries such a text without copying it, one proper at a
time. What no file could say was that the twelve days are **one** appointment,
and the cost of not saying it was not documentary. The Easter span survived as
an English sentence in a `notes` string — a free field no tool reads and no
check tests — the Pentecost span was written nowhere at all, and eleven of the
twelve days rendered as a finished Mass with no Sequence in it.

So the span is stated once, in the calendar's `rubrics.yaml`, under a top-level
`appointed_across` list, and the masses reference the text as they reference
any other:

```yaml
appointed_across:
- id: victimae-paschali-laudes-within-the-octave-of-easter
  label: the Sequence Victimae paschali laudes, at every Mass of the octave of Easter
  prints: {mass: easter-sunday, proper: Sequence}   # where the text is written, once
  keys: [easter-monday, easter-tuesday, ...]        # the masses it is appointed on
  before: Gospel                                    # where it stands in each
  stated: true                                      # the rubric was read from a witness
  locus: Proprium de tempore, Dominica Resurrectionis, ... printed p. 330
  latin: Sequentia dicitur usque ad sabbatum in albis inclusive.
  note: ...
```

- The span **never carries the text**. Each mass in `keys` takes it with an
  ordinary proper-level `takes_from`, placed where the Missal prints it, and
  `resolve_propers` swaps it in position. Correcting the one printing corrects
  every day the rubric appoints it on.
- The reference stays bare — `takes_from: {mass: easter-sunday}` — and carries
  no `citation`. The printed pointer is the span's `locus`, written once;
  thirteen copies of it beside thirteen references would be the restatement
  `takes_from` exists to remove.
- `stated` and `locus` are two fields so that a day list this repository is
  confident of can be told from a printed rubric it has never seen.
  `stated: false` with `locus: null` is that sentence, and it is enforced: a
  `stated: false` row may carry neither a locus nor the rubric's Latin, because
  a quotation with no locus is a quotation from nowhere.
- `scripts/_calendars.py` holds the reader, `spans_of`, so the gate and any
  renderer read one derivation rather than two.
- `check-calendar-masses span_problems` joins the halves and reports four
  things nothing reported before: a mass in `keys` that appoints no proper of
  that name, a mass that **prints** the text instead of referencing it, a text
  that does not stand immediately before the slot `before` names, and a span
  whose authority and evidence disagree. A mass printed in `forms` is held to
  the rule in **each** form: the Ember Saturday of the Pentecost octave prints
  a longer and a shorter Mass, and a Sequence supplied to only one of them is
  missing from whichever Mass is actually said.

Propers stand in the order the edition appoints them, not in a fixed template,
so Tracts, Sequences, palm-rite antiphons, the Improperia, the Exsultet, the
prophecies, and the litanies appear only where they are actually appointed. The
invariant Ordinary is out of scope, and prefaces are not recorded.

## Citation conventions

The two calendars cite differently, and each file declares its own rule:

| | `roman-1962` | `postconciliar` |
| --- | --- | --- |
| Psalms in chants and orations | Vulgate numbering, as printed | the Missal's own printed numbering |
| Psalms in readings | Vulgate numbering | Lectionary (modern/Hebrew) numbering |
| Latin orthography | `j` retained, no accents | `i` for `j`, no accents |

A postconciliar entry can therefore cite Psalm 26 for its entrance antiphon
and Psalm 27 for its responsorial psalm. That is the books' own inconsistency,
not the file's.

### Numbering divergences outside the psalter

The psalter converts between numberings through a tracked verse-level
concordance, and `scripts/_psalms.py` owns it. Nothing else can: the
postconciliar Lectionary cites the Nova Vulgata, no witness of that
versification is tracked here, and every bible in this library follows the
Vulgate division. Where the two divide a book differently — Joel, Malachi, and
single chapters of Isaiah and Micah — the reference does not fail. It resolves,
to different words. `Joel 3:1-5` returned the valley of Josaphat instead of the
outpoured spirit, in Latin and English alike, and appeared in no error count.

A calendar therefore records the correspondence itself, per citation, in a
top-level `citation_divergences` list beside `open_collation_items`:

```yaml
citation_divergences:
- book: Isaiah
  chapters: [9, 64]            # omit where the chapter counts themselves differ
  divergence: the Vulgate opens chapter 9 one verse earlier...
  numbering:
    hebrew: resolved           # see below; every other numbering must be ruled on
  citations:
    "Isaiah 9:5": "Isaiah 9:6"          # the Child born to us, not the spoils
    "Isaiah 2:1-5": "Isaiah 2:1-5"      # stated even where nothing moves
```

The left side is the citation as this calendar prints it; a scalar right side
is the reference addressing the same text in Vulgate numbering, parsed by
`tools/tpt citations`, so the two cannot drift apart. A correspondence that
holds unchanged is written out rather than omitted: inside a divergent locus,
silence is not evidence that anyone checked.

Every scalar resolution is written in Vulgate numbering, because that is the text each
was read out of. Not every indexed edition is in that numbering, and the answer
is not the same for every book: the English Bibles keep the Vulgate's division
in the prophets, where only the Hebrew differs, but follow the Greek through the
New Testament and the deuterocanon, where a Lectionary citation already stands
where it belongs. `numbering` therefore rules, per locus, on every other
numbering an indexed edition is in — one of `resolved` (that numbering divides
the book as the Vulgate does, so the resolution corrects it too), `as-cited`
(it divides the book as this calendar cites it, so the citation is left exactly
as it stands), or `unrecorded` (neither is established, or this file's citations
for the book do not all speak one system, so the citation refuses there). There
is no default: whichever it were would be applied silently to the books nobody
had thought about yet, and the two live answers are opposites.

A citation target may instead be a map of numbering keys to reference strings.
`vulgate` remains required; optional keys must name registered numberings. An
explicit alternate applies only to that exact source reference before its
locus stance; omitted targets retain the stance, including refusals. Parts
remain source coordinates: selecting containing whole Bible verses establishes
no translated part cuts.

`tools/tpt index-bible` validates the list against the citations actually made
before it indexes anything, and fails the build on a resolution for a reference
no longer cited, one landing in another book, one addressing no text in an
edition holding that book and using the resolution, a declared chapter nothing
reaches, or a numbering left unruled. A citation reaching a divergent locus with
no correspondence recorded is refused: left out of every index and reported
unresolved. That is deliberate. A missing passage is a question; a plausible
wrong one is an answer, and this defect is what answering wrongly looks like.

Where a book's Vulgate renders another ancient text, no verse can be named that
carries the cited words, and a row above would only force one. The calendar says
so instead, once per book, in a top-level list:

```yaml
citation_recensions:
- book: Tobit
  numbering: vulgate           # the Bibles this is true of
  note: This Bible's Tobit was translated from another ancient text...
```

The passage is still served as cited, and every citation of the book carries
the note under `recension`, by addressing, for the reader to print beside it. A
book nothing cites is an error.

Psalms go through the concordance alone. Where the Lectionary counts a psalm's
verses otherwise than the concordance does, the calendar names the same words in
the concordance's count, and every Bible is then reached as usual:

```yaml
psalm_verse_counts:
  reason: The Lectionary counts these psalms as the Nova Vulgata does...
  citations:
    Psalm 11:4, 5, 7: Psalm 11:5, 6, 8   # as printed: as the concordance counts
```

Both sides must be the same psalm, and a citation nothing makes is an error.

Two inventories stand behind these lists. `scripts/_citation_numbering.py`
compares, for every citation of the three calendars, the words the offered
Bibles actually print, and `citation-numbering-review-v1.toml` answers each
place where they part. A new finding with no row fails the tests.

These entries resolve text. They do not settle the collation question of which
numbering the file should print, which stays an `open_collation_items` entry.

## Facts a Mass's readings carry from an inventory

Two facts about the postconciliar readings are kept beside the calendar, in
`src/sources/inventories/`, because each was read through one book in one pass.
`mass-propers` refuses either file when it falls out of step with the calendar.

- `postconciliar-memorial-readings-v1.toml` says which readings a memorial must
  have. The rest are suggestions, and the weekday's are read by default. Every
  memorial needs a ruling. The structure carries it on the Mass as
  `memorial_readings`.
- `postconciliar-psalm-responses-v1.toml` gives the verse each responsorial
  psalm's response is taken from, as a citation and never as wording. Every
  appointed psalm needs a row or a reason. A row read outside the 1981 book
  names its `source`, listed at the end of the file. The structure carries it on
  the psalm's citation as `response`.

## Validating

```sh
tools/tpt check-calendar-masses                       # every index
tools/tpt check-calendar-masses --calendar roman-1962
tools/tpt citations check --root src/sources/calendars # citation contents only
tools/tpt citations parse "Baruch 3:9-15, 32-4:4"  # encode one citation
```

`check-calendar-masses` checks the schema header, entry identity and
uniqueness, the `propers`/`forms` exclusivity, the source-kind rules above, and
the cycle shape, then delegates citation contents to `tools/tpt citations`, which
owns the canon. Both run inside `make check` and need PyYAML
(`requirements-tools.txt`); `make check` skips rather than fails without it.

## Current contents

<!-- census:begin — derived; edit nothing between these markers -->

| Calendar | Section | Masses | Propers | Masses holding only placeholders |
| --- | --- | ---: | ---: | ---: |
| Roman Missal, 1920 typical edition | seasonal | 21 | 221 | 0 |
| Roman Missal, 1920 typical edition | marian | 6 | 21 | 0 |
| Roman Missal, 1920 typical edition | sanctoral | 87 | 143 | 0 |
| Roman Missal, 1920 typical edition | requiem | 10 | 36 | 0 |
| Roman Missal, 1920 typical edition | votive | 20 | 0 | 0 |
| Roman Missal, 1920 typical edition | occasional-prayers | 26 | 6 | 0 |
| Roman Missal, 1962 typical edition | seasonal | 128 | 1451 | 0 |
| Roman Missal, 1962 typical edition | christological | 8 | 103 | 0 |
| Roman Missal, 1962 typical edition | marian | 19 | 180 | 0 |
| Roman Missal, 1962 typical edition | sanctoral | 307 | 1751 | 0 |
| Roman Missal, 1962 typical edition | common | 30 | 382 | 0 |
| Roman Missal, 1962 typical edition | requiem | 29 | 120 | 0 |
| Roman Missal, 1962 typical edition | votive | 36 | 400 | 0 |
| Roman Missal, 1962 typical edition | occasional-prayers | 49 | 148 | 0 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | seasonal | 390 | 2883 | 0 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | christological | 7 | 104 | 0 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | marian | 14 | 109 | 0 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | sanctoral | 201 | 1235 | 0 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | common | 7 | 1008 | 0 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | votive | 9 | 129 | 0 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | weekday-orations | 2 | 6 | 0 |

| Calendar | Rank | Entries | Celebrations |
| --- | --- | ---: | ---: |
| Roman Missal, 1920 typical edition | (no rank) | 68 | 68 |
| Roman Missal, 1920 typical edition | Comm. | 3 | 3 |
| Roman Missal, 1920 typical edition | Duplex | 8 | 8 |
| Roman Missal, 1920 typical edition | Duplex I classis | 1 | 1 |
| Roman Missal, 1920 typical edition | Duplex II classis | 8 | 8 |
| Roman Missal, 1920 typical edition | Duplex majus | 16 | 16 |
| Roman Missal, 1920 typical edition | I | 1 | 1 |
| Roman Missal, 1920 typical edition | II | 1 | 1 |
| Roman Missal, 1920 typical edition | III | 4 | 4 |
| Roman Missal, 1920 typical edition | Semiduplex | 19 | 19 |
| Roman Missal, 1920 typical edition | Simplex | 41 | 41 |
| Roman Missal, 1962 typical edition | (no rank) | 207 | 207 |
| Roman Missal, 1962 typical edition | Comm. | 104 | 104 |
| Roman Missal, 1962 typical edition | I | 37 | 37 |
| Roman Missal, 1962 typical edition | II | 47 | 48 |
| Roman Missal, 1962 typical edition | III | 211 | 211 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | (no rank) | 405 | 403 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | All Souls commemoration | 1 | 1 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | Feast | 24 | 24 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | Memorial | 69 | 69 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | Optional memorial | 120 | 120 |
| Roman Missal, 2002 third typical edition, 2008 emended reprint | Solemnity | 11 | 11 |

| Measure | Roman Missal, 1920 typical edition | Roman Missal, 1962 typical edition | Roman Missal, 2002 third typical edition, 2008 emended reprint |
| --- | ---: | ---: | ---: |
| Masses | 170 | 606 | 630 |
| Propers | 427 | 4535 | 5474 |
| — named `Placeholder` | 0 | 0 | 0 |
| — inside a `forms` block | 0 | 214 | 1329 |
| — carrying a `cycles` mapping | 0 | 0 | 306 |
| — carrying a `weekday_cycles` mapping | 0 | 0 | 410 |
| Masses holding only placeholders | 0 | 0 | 0 |
| Masses taking a formulary from another entry | 30 | 202 | 0 |
| Propers taking their text from another entry | 65 | 289 | 754 |
| Propers that are not placeholders | 427 | 4535 | 5474 |
| — of those, scripture-bearing | 174 | 2482 | 3083 |
| Encoded passages | 218 | 3064 | 4065 |
| Distinct books cited | 29 | 59 | 73 |
| Distinct slot names | 153 | 189 | 117 |

Counted from `src/sources/calendars/*/propers.yaml` and written here by
`tools/mass-propers census --write`, which is the only thing that writes the
block above; `make check-propers-census` refuses a copy that has drifted. What
each row counts, because two honest counts of “propers” differ by hundreds
when they key differently: a **mass** is one entry under `sections[*].masses`.
A **proper** is one entry in a mass's `propers`, or in the `propers` of one of
its `forms`; a proper carrying `cycles` counts once, not three times.
Placeholders are **inside** the proper and mass totals, and are also given
their own rows. A mass **holds only placeholders** when every proper it holds,
those inside `forms` included, is named `Placeholder` — keying on the mass's
own `propers` alone undercounts, because it misses the masses whose
placeholders sit inside a `forms` block. **Scripture-bearing** means a
`source` of `scripture` or `mixed`, or a `cycles` entry that is. **Encoded
passages** and **distinct books** are `tools/citations check`'s own counts,
one passage per encoded citation entry and books counted distinct within a
file. **Distinct slot names** counts distinct proper `name` values, with
`Placeholder` among them. The two **taking** rows count the entries that name
where their text is printed instead of printing it — a feria taking the
preceding Sunday, a saint taking a Mass of the Common. Such an entry holds few
propers or none, so it lowers the proper count while raising what the calendar
can actually show: every row above counts what a file **carries**, and these
two count what it **appoints** from elsewhere. Neither is a placeholder.

The rank rows count **entries**, and a calendar's rank rows sum to its
`Masses` above. `(no rank)` is a row and not an omission: the temporal cycle
prints no rank at all, so unranked entries are a large group in both indexes,
and a table that dropped them would invite the ranks it does show to be read
as the whole book. **Celebrations** counts what those entries name. One entry
can print more than one celebration — a pair of optional memorials falling on
the same day, or the Greater Litanies kept with Saint Mark — and the index
records the join only in the entry's `name`, joined with `;`, so that is where
it is read from; the plural rank word marks some such entries and not others,
and it never says how many. Where the two columns differ the index is keeping
more celebrations than it holds entries: reading the entry count as a count of
celebrations understates the calendar, and folding the celebrations into the
entry count would break the sum against `Masses`, so both are given and
neither replaces the other. A **rank** is reproduced exactly as the file
prints it. `Optional memorial` and `Optional memorials` are two rows because
they are two different words in the index, and the two Missals' rank
vocabularies are not one scale — no row of this table is comparable across
calendars, which is why rank is tabulated down the page and not across it.
This table answers what an index is scoped to; it does not answer which
entries are Sundays, because no entry states that and it is not derived here.

<!-- census:end -->

### Language-only whole-body absences on Scripture assignments

A canonical `source: scripture` assignment can retain a separately verified
English whole-antiphon body without establishing the Latin target's body
classification. An English `[[untranslated]]` row with `extent = "body"` is
admitted on such a target only for `reason.kind = "rights-withheld"` and an
exact inspected, verified, hash-pinned registered English passage. Its `locus`
is `proper-body:` followed by the shared coverage identity of calendar, mass,
form_id, proper, cycle, occurrence, and lang. Artifact, page, verification date,
and reason source must agree. No publication permission or removed-body hash is
inferred. An ordinary Scripture assignment does not create a body target.

The text-free public unit coverage may add `body_languages: ["en"]` only for
that exact body target, with `component: "proper-body"` and a separate
`scripture_component`. This optional field has the single closed shape shown
here. Only English enters its body denominator; Latin retains Scripture
delegation and no new Latin body claim. Existing units without the field keep
their existing language scope. The existing public absence target must match
the unit's exact target identity. Read selects an eligible held English body
first; otherwise it shows the typed whole-body absence. Bible references and
excerpts remain separately identified components and cannot close the gap.

## Finite historical sources for an applied oration group

`execution_sources` is a separate source/execution sidecar domain. Its first
method closes six exact Roman1962 host/form/slot/cycle/occurrence records in
`workflows/reviews/reader-completion-2026-10-26/oration-execution-six-authority.json`.
It grants no whole-body `translations` entry and removes no `untranslated` row.
Each native record retains the complete literal historical English, the
received historical Latin transcription, page-image verification, a separate tracked whole-English publication row,
current host and companion Latin/proof dictionaries, and a separately existing
companion English publication binding. Lasance Latin retains the received transcription with printed stress accents
removed; Chair Latin retains its accents. Neither stored Latin string changes
under this method. Literal whole English and normalized Latin comparison are
separate claims. Source partitions use Unicode codepoint
bounds and checked UTF8 byte bounds; the public projection explicitly uses
UTF16 bounds and must preserve surrogate boundaries.

The only execution is a settled, actually applied dated1962 RG110 two-member
group with those exact source owners and form. The petition becomes readable
English while the principal witness's literal printed cue remains labelled
historical source apparatus. The companion supplies only its separately proved
literal English and printed cue; no conclusion is expanded or constructed.
A missing companion cue, a name placeholder, a later shared conclusion, or an
explicit witness that does not hold the companion keeps execution unresolved.
Unknown contexts and source/proof changes refuse this projection. The raw
Propers entrance and ordinary English coverage keep their existing holds.

The public `execution_sources` field carries only the closed source projection,
source/proof hashes and publication-passage identities. Selected reader events
use `executionSource` and separate `executionSourceCoverage`; they do not put a
petition into `translation.text`, `selected.text`, a legacy export, or the
printed-rubric `text_structure` domain. Source apparatus remains visible in the
reader and print and is excluded from executed-prayer copying.

## Finite Common name execution

The separately adopted two-case `name_execution_sources` domain preserves the
whole historical N. template and literal same-book name controller. It creates
a labelled execution inference only for the exact adopted occurrence and
source-backed use, with independent conclusion controls. It changes no ordinary
translation, absence, canonical Latin or existing six-source conclusion method.
See `guidance/liturgy/finite-name-execution.md` for the closed two-case contract,
explicit Patrick Mass-use requirement, source/derived separation and refusals.
