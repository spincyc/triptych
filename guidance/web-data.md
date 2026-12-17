# Web data: fragments, structure, and native print pages

The published pages are assemblers. The repository carries structured data; a
page fetches the structure it needs, fetches only the fragments that structure
names, and puts them together in the browser. Canonical TSV, TOML, YAML and TeX
remain tracked sources; the generated browser products formerly under
`src/web/data/` are reproducible outputs outside Git.

The thin metadata under `src/index/` is a deliberate exception to that output
storage rule. It supplies discovery and addresses without copying complete
reading bodies. Ordinary terminal reading uses it as described below; the
complete site retains its sealed browser-product contract.

Print pages and native TeX source bundles are a separate bounded projection of
admitted outputs, described [below](#native-print-pages-and-source-bundles).
They do not precompute a PDF or replace canonical sources.

## Tracked discovery and ordinary indexed reading

On 2026-11-12 the maintainer authorized one shared, Git-tracked thin index for
fast discovery and selected reading. `src/index/` may contain stable IDs,
canonical paths, hashes, sizes, dependency addresses and the minimal metadata
needed to browse: titles, short search incipits, authors, dates, counts, offered
choices and their qualifications, including their source and provenance notes.
The document catalogue retains derived revision dates under the
[editorial timestamp rule](editorial.md#revision-timestamp). Complete passage
bodies, converted editions and browser reading-body payloads do not enter this
index. TSV, TOML, YAML, TeX and source-owned fragments remain authoritative;
an index is regenerated from their existing owners.

`scripts/_corpus_index.py` owns the address and integrity layer under
`src/index/corpus/`. Its small root names bounded hash-checked shards. Path
rows bind exact bytes and Git file identity; source-record rows map an ID to
its kind, canonical path and declared dependencies. Surface discovery records
live beside that layer and use the existing producers' publication filters.
An index entry grants no new rights, evidence state, editorial approval or
release authorization. The source library's reserved evidence-state word
`indexed` remains forbidden; “indexed reading” names this access method only.

Ordinary Lectern `open` and `snapshot` use this contract:

1. Check index membership against the current Git index and dirty working-tree
   paths. Clean startup does not read historical blobs, parse every source
   manifest or SHA-256 the corpus. Git metadata is a discovery check, not proof
   of the bytes that will be read.
2. Load only the discovery shards and selected dependencies the view needs.
   Read actual canonical bytes and verify their SHA-256 and size before the
   owning producer or browser model consumes them. Missing, unindexed,
   changed, malformed or unsafe inputs fail visibly; equal-size edits and
   restored mtimes do not bypass content verification.
3. Keep session membership fixed and consumed byte values immutable. A session
   is not a copied snapshot of the whole corpus: a later read of changed bytes
   fails against that session's index. Refresh the index and reopen after
   changing source membership or content.
4. Reuse disposable selected projections only when their current code,
   history and exact dependency identities match. `.scratch/reader-data`
   stores these projections; clearing it costs recomputation of the requested
   records, not a full family build. A projection cache never repairs an
   authoritative source or updates a tracked expectation.
5. Within one session, selected projections may share a calendar-wide
   derivation each of them needs, such as a calendar's validated Latin
   provenance or its oration-conclusion sources (`session_derived` in
   `scripts/_corpus_index.py`). Every reuse re-reads and verifies each
   canonical input that derivation consumed and records it as a dependency of
   the reusing projection, so a disk-cache entry binds the inputs a fresh
   derivation would. Index maintenance, checks and publication builds never
   reuse derivations.

`scripts/_reader_products.py` and the `_reader_*_products.py` modules route
logical browser paths to the smallest supported unit of their existing owner:
a selected Mass, year, commentary passage, source edition, history record or
publication edition. The browser models still own interpretation and rendering.
Missing data never becomes an empty library, a silently omitted work or a
reason to start an unrelated corpus rebuild. First opening a publication may
run its converter; first opening a large selected source may still read that
source's natural unit.

This explicitly supersedes the former whole-corpus warm check before ordinary
Lectern reading. It does not relax complete source audits, index rederivation,
rights checks, browser-product recording or site publication. Full index
checks independently rederive the metadata and hash canonical inputs; explicit
CI and publication checks retain their full scopes. Startup acceptance is not
a report that the entire corpus passed those audits.

Index maintenance is explicit. Review regenerated metadata together with its
canonical change; never hand-edit a derived row or silently refresh it during
reading. `tools/corpus-index refresh --readers` updates changed surface
discovery through its owning producers, then updates addresses and hashes.
`tools/corpus-index check --readers` independently replays every discovery
projection and checks the complete address layer. `src/index/readers.json`
binds each surface's input and output aggregates without copying another
per-file inventory. A low-level refresh without `--readers` refuses stale
surface proofs; it cannot bless an old discovery projection after its inputs
change. Publication revision metadata additionally requires committed source
and producer inputs and usable complete history. Setup and measurement commands are in
[Reader setup and performance](../docs/reader-performance.md).

## Generated products and canonical inputs

`release/browser-products.json` records each generated family's canonical input
identity, recipe, complete output membership, hashes and byte counts, together
with an aggregate identity. `tools/browser-products` validates and reproduces
that descriptor through `scripts/_browser_products.py`. It is a mechanical
record with `editorial_approval = false`, never source evidence or a substitute
for rights, source review, or publication authorization.

The default sealed cache is `build/browser-data`; workspace sessions set
`TRIPTYCH_BROWSER_DATA_ROOT=.scratch/browser-data`. Mutable producer output
defaults to the sibling `build/browser-data-work`, or `.scratch/browser-data-work`
under that setting. Explicit `--out` selects an unsealed working destination;
producers must never write into a sealed cache entry. The descriptor-relative
paths such as `structure/propers/roman-1962.json` remain the logical publication
paths regardless of where the cache lives.

Warm checks of sealed publication products hash current canonical inputs and
every expected output, including exact family and aggregate membership. An exact cache miss may rebuild offline
from canonical sources and compare with the committed expected bytes. Missing
data must trigger that rebuild or an explicit failure, never a smaller library,
empty catalog, or fewer print editions. A stale descriptor or corrupt entry
fails closed; a build must not adopt new output hashes to make itself pass.

An older family key can supply identical bytes after inputs change. The typed
`.browser-products-candidates-v1.json` at the cache root only selects a possible
match; the current committed descriptor still supplies every expected path,
hash and size. Existing current-key entries are checked first. A corrupt current
entry or matching candidate fails without repair or a generation fallback.
Unrelated candidates have no effect. Promotion verifies complete membership
before and after copying, then repeats the current-input checks. Cache entries
still contain only `data/`; the candidate index is disposable metadata, never
an input identity or a validation receipt. `record` retains its independent
cold-build proof and does not use candidate reuse to establish new bytes.

When a previous web-reader family differs by only some editions, `build`
can also stage individual reader files from that family. Each retained file
must match the current descriptor's size and SHA-256. The converter generates
the other editions and a fresh index, and the build verifies the entire
family against the current descriptor before sealing it.

The Sources writer can also reuse individual text and edition packs. It
compares the uncompressed bytes of each privately staged candidate with a
fresh strict projection of the current records. The compressed file must
match the current descriptor. Indexes are regenerated and the entire family
is verified before sealing. Neither pack reuse nor partial web-reader reuse
is available to a cold recording pass.

Each build or cold pass gives the private Make graph in
[`browser-families.mk`](../scripts/browser-families.mk) one request per
missing family. It discovers requests in a fresh directory. A family runs
once per pass, and the two largest source-library consumers run in sequence
when both are needed. The product manager holds the lock, verifies outputs
and inputs and promotes the result. Only `make record-browser-products`
updates the descriptor after independent cold builds agree.

The Pages build worker prepares the complete snapshot once for the writer
and the generated checks. The separate source worker runs canonical checks.
Locally, `make pages-source-checks` alone selects just the families its gates
read. When combined with a site build, those gates share the complete set.
For a check that reads only certain families, use
`tools/browser-products build --family ID --family ID --run COMMAND …`.
The child receives the private snapshot in `TRIPTYCH_SELECTED_BROWSER_OUTPUT`.
The tool holds a shared lock during the check and rechecks the snapshot and
inputs on exit. Publication still requires the complete product set. Input
scans default to one worker for local trees of small files. To measure a
different filesystem, set `TRIPTYCH_BROWSER_INPUT_WORKERS` to an integer
from 1 through 8. The process CPU budget caps the effective count.

Pages restores cache candidates from Actions. The optional public bootstrap
is disabled while `archive` in `.github/browser-products-bootstrap.json` is
`null`. Pin an immutable archive only when measured reuse warrants both
downloads. The bootstrap checks transport bytes and archive membership,
including packed JSON. Ordinary builds and checks remain offline and
establish acceptance independently. CI saves current products after the
independent site check. The final gates still precede deployment.

The complete browser descriptor is the one freshness proof for every generated
publication family, the source-reader and act-history projections included. Its input
closure is the audited set each producer reads ([below](#what-a-family-key-covers)),
and its cold path runs the strict producers (`source-reader structure --strict`,
the act-history cold replay) in two fresh passes. Exact SHA-256, size and
membership comparisons, fresh inputs before and after generation, current code
without inherited bytecode, and the publisher's held private snapshot establish
mechanical reuse. The full research replays (`source-reader structure --check`,
`act-history structure --check`) stay in `make check-research-sources`. No
mechanical proof confers publication authority.

**Projection receipts retired, 2026-11-04.** The source-reader and act-history
projections each also carried a tracked receipt under `src/sources/inventories/`.
Each copied its family's complete output table (18,443 and 557 per-file hashes,
about 3.5 MB) that the descriptor already records, and keyed freshness to a
second, broad input scope (`src/sources`, both provider trees, `scripts/`,
`tools/`, `guidance/`, `workflows/`) that staled on any guidance or test edit.
Their other fields were tallies of the projection bytes the descriptor binds;
the source index carries its `counted` block itself. Do not reintroduce a
per-family receipt: a projection that needs a stronger proof gets it in its
recipe or its family key. The last receipts are in commit
`935940abe2de9f04ae0253362034188d5149b0b1`.

This storage change does not move `src/sources/bibles/<edition>/chapters/`.
Those fragments retain their existing owner and checks. It also does not move
source artifacts, reinterpret their rights, or turn generated JSON into a new
canonical authoring format.

Do not pre-render every possible reader state. A propers browser offers a mass
and a translation. Rendering those combinations
ahead of time is every mass times however many translations — 1,248 mass pages
across the three calendars as this is written, and the figure only grows — and
adding a
translation would rewrite every page. The same trap sits one level down: a
fragment set keyed by mass and translation would be just as combinatorial. So
the rule is that **file counts must be additive, never multiplicative**. Adding
a translation adds that translation's fragments and changes nothing else.

### What a family key covers

A family's input identity covers what its producer can read, and nothing else:

- the data trees and files its recipe declares in
  [`_browser_product_recipes.py`](../scripts/_browser_product_recipes.py);
- the code closure of its producer, which
  [`_browser_product_inputs.py`](../scripts/_browser_product_inputs.py)
  computes from the current source and never takes from a list: modules
  reached by `import`, by a literal `importlib.import_module` or `__import__`,
  every module of a package imported by name prefix, and files under
  `scripts/` or `tools/` that a path names (`ROOT / "tools" / "citations"`,
  `sibling("mass-propers")`, a literal such as `"tools/source-library"`);
- the harness that runs and identifies it, including `browser-families.mk`,
  `_browser_products.py`, `_browser_product_recipes.py`,
  `_browser_product_inputs.py` and their imports;
- the root dependency pins (`requirements*.txt`, lock files), because the
  installed library versions shape the bytes.

Both halves stay conservative where a narrower closure has not been proved,
while narrower audited closures keep unrelated edits from staling families.
Code a producer could load counts even when a run does not execute it; the
full-library consumers (`act-history`, `propers`, `sources`) still declare all
of `src/sources` (and serialize in `scripts/browser-families.mk` when built
together so they do not triple-load the 200k-file library concurrently). The
narrower families declare only what their producers read: `bibles` declares
`src/sources/bibles`; `calendar` and `rubrics` declare `src/sources/calendars`
plus `missal-designators-v1.toml`; `readings` declares `src/sources/reading-plans`
and the seven Bible work trees; `paragraphs` declares the Clementine Vulgate
and the seven Bible work trees; `ordinary` declares `src/sources/calendars`,
`src/sources/inventories` (excluding provider review records), and the 29 work
trees named by `*-ordo-missae-v1.toml`; `catena` declares `src/sources/bibles`,
`src/sources/commentary`, `src/sources/works`, and its two standing/permission
inventories; and `documents` and `web-editions` declare provider trees,
`src/common`, `src/sources/bibles`, `src/sources/calendars`,
`src/sources/chronology`, `missal-designators-v1.toml`, and only the Bible,
chronology, and sanctuary-dictionary work trees they actually open. When a
caller requests a subset of families (`product_ids`), `_browser_products.py`
hashes and verifies only those selected families rather than all thirteen, and
subprocesses launched through `_run_selected` can inherit the parent's
already-verified snapshot via a nonce-authenticated receipt (`inherited_selected_products`).
Guidance, tests, docs, project records, review records no producer reads, and
code outside every closure belong to no key. A rights or
publication record is an input only of a family that reads it: `documents`
and `web-editions` read `release/publications/` and the publication language
table `release/site-languages.toml` (and the tracked discovery index mirrors
those narrowed scopes in `scripts/_reader_index.py`, binding `AUTHORITIES` only
to `sources`, `liturgy`, and `history`), `act-history` hashes the liturgical-text
publication policy, and `propers` and `sources` read the reviewed authority
records their recipes name. Publication does not rest on these keys: current
rights/withheld-text filters, publishable-edition and hold/withdrawal
membership checks, and reader/print completeness checks remain independent
mandatory gates.

**Exclusions.** A recipe's `exclude_paths` carves paths out of its declared
trees. Each is a repository path inside one of those trees, never under
`scripts/` or `tools/`; its segments are literal, or `**` for any number of
whole segments. An excluded path that exists stays in the key by name and kind
(a file, or a directory holding files), because a listing of its parent or a
probe of the path itself sees exactly that: its appearance or disappearance
stales the family. Its bytes, and everything beneath a directory, do not. The
audit holds a producer to the same line: it fails a family that opens or lists
an excluded path or touches anything beneath one.

Every family whose trees contain `src/sources/inventories` excludes the
provider review and bookkeeping records there (`publications-v1.toml`,
`classification-review-v1.toml`, their `claude-` and `gemini-` counterparts, and
`source-family-migration-v1.toml`), which change with nearly every
publication. No code closure names them, and on 2026-11-12 the audit found no
producer opening them: the source library's tree walk only lists and probes
them. A provider's run archives and standing findings under a leaf's
`evaluations/` are likewise excluded in every family that holds a provider tree
(`act-history`, `documents`, `propers`, `sources`, `web-editions`) and in the
reader-index derivation scopes: the source library's symlink preflight,
binding discovery, and cache fingerprinting all stop at `evaluations/`, and no
producer opens or lists files beneath them.

Local `make web-figures` builds (`scripts/_web_figure_build.py`, without
`--candidates` or `--force`) reuse verified unchanged SVGs in `build/web-figures`
when the local `manifest.json` schema, generator, and host `pdflatex`/`pdftocairo`
versions match, double-compiling only missing or changed figures and pruning
removed ones while leaving `scripts/_web_edition_figures.py` and the digest-pinned
Pages cache contract untouched.

Every family whose trees contain the thin reader index (`documents` and
`web-editions`, which declare all of `src`) excludes `src/index`. Full
publication derivations never read it, and keying its bytes would bind the
release record, which the index hashes, back into the descriptor that record
binds. `_browser_product_recipes.py` applies the exclusion to any recipe whose
trees hold the index.

The descriptor's aggregate identity commits to the sorted family input
commitments and to nothing else, so a change outside every family's key stales
nothing. Neither Git state, timestamps, mtimes, a cache pathname nor a restored
cache supplies trust. The descriptor is excluded from its own input identity.
Only complete verified families are promoted;
publication consumes a verified snapshot for its whole operation and binds the
union of the family keys as the products' canonical site sources.

`tools/browser-products audit` is the executable proof that the keys are
complete. It runs each producer cold with an audit hook installed through a
temporary `sitecustomize`, so every Python child is observed as well (a
forked child, such as each web-edition conversion, inherits the hook), records
each repository file opened or probed and each directory listed, and fails if
a family touches a path outside its key or reads ignored state such as
`build/` or another `.scratch/` tree. A non-Python child is reported and the
repository paths in its arguments are judged as reads; its own further reads
are not observed. The full audit takes several minutes, so the suite runs it
only on request (`TRIPTYCH_BROWSER_PRODUCT_AUDIT=1` with
`tools/tests/test_browser_product_inputs.py`). Run it when a producer starts
reading a new data file, and declare that file or tree in the recipe.

**When to re-record.** `check` and `key` name the families whose inputs
changed. A re-record is required after changing a family's declared data, a
module in its code closure, the harness, a dependency pin, or a recipe, and
only then. An edit to guidance, tests, docs, an unread review record or
unrelated code leaves every key, and so the deployment, as it was. So does
refreshing an excluded record in place, such as a provider publication
inventory; creating or deleting one stales the families that exclude it.

When changed inputs include edition content, commit those sources before
recording. An uncommitted edition's revision stamp uses the build time, so
independent document-catalog generations differ. Committed sources supply
the stable author-time stamp required by the byte comparison.

Keep test and validator bytecode out of canonical data trees, using
`PYTHONDONTWRITEBYTECODE=1` or a scratch `PYTHONPYCACHEPREFIX`. Input membership
includes ignored files there: a stray source-tree cache can bind the descriptor
to a file that a fresh clone does not contain.

## A property that is global to the project lives once, at project level

A section is downstream of the universals it sits on. If a section defines
something another section would reasonably need, it is in the wrong place.

The canon of scripture is the worked example. Which books there are, what order
they stand in, what each is called and how many chapters each has were reached
through `scripts/_catena.py canon`, because the catena was the first thing that
needed to walk the whole Bible. That made one page the owner of a fact about
scripture. Every other consumer — `index-bible`, `typeset-bible`, the propers
and their citations, the reading plan, the document catalogue — would then have
had to import it from the catena, which is backwards, or grow its own copy,
which is the restatement that drifts. This repository has already paid for that
once: two copies of the same propers diverged in five ways and nothing compared
them.

So the canon lives in `scripts/_canon.py` and the catena imports it like anyone
else. `scripts/_corpus.py` set the precedent: four facts about a document lived
in four files, each read by whichever tool happened to need it, and were lifted
into one module that `check-generation-metadata` and `public-alpha` now share.

## Anything with an inherent order sorts in that order in a directory listing

That sentence is the whole of the path convention, and `guidance/sources.md`
settles it repository-wide along with its two limits; what follows is its
application to the canon. A listing of the corpus
should read as the Bible reads, not as a filing cabinet.

    structure/catena/01-gen/001.json          Genesis 1
    structure/catena/21-ps/150.json           Psalm 150
    structure/catena/53-cor-1/013.json        1 Corinthians 13

Four rules, each removing a question rather than answering it repeatedly:

- **The canon position first, zero-padded to two digits.** A listing then comes
  out in canonical order and Genesis stops sorting after Ezekiel. The number is
  the book's place in `_canon.books()`, which reads the canonical edition's one
  tracked book index — 73 books, 46 Old Testament including the deuterocanon and
  27 New. It is derived on every call and never typed: a hand-written table of 73
  name-to-number pairs beside a derived one is exactly the restatement above.
  Two digits because the canon is 73 books; the width is stated, not implicit.
- **Lowercase.** A capitalised path inherits every capitalisation question with
  it. `Gen` and `gen` are one file on a case-insensitive filesystem and two on a
  case-sensitive one, so a rename that looks clean on Linux can arrive elsewhere
  as a collision — and once a path is capitalised, every consumer must agree
  forever on the exact casing of every token. *Genesis* and *1 Corinthians* are
  display forms and belong in the text a reader sees.
- **The ordinal last** — `cor-1`, not `1cor` — so the books of one name group
  under that name, and so no component begins with a digit that is not the
  canonical one. A leading digit is a nuisance in a glob, in an identifier
  derived from a path, and in anything reading the component as a number.
- **Chapters zero-padded to one width for every book,** derived from the longest
  book the index reports, so `9` sorts before `10` and a reader never has to
  know which book has how many chapters to predict a path.

All four are derived in `_canon.path_forms` and `_canon.chapter_name`, and every
consumer calls them rather than composing a path out of parts. The emitted
`index.json` writes the path and the padding down, so the browser follows what
the generator wrote instead of knowing the convention by heart.

**This governs paths and nothing else.** The citation grammar is untouched: a
citation still addresses `Gen 1:1` and `1 Cor 13:4`, and an edition that omits
the deuterocanon or orders its books differently is a display concern.

**Still outstanding.** `src/sources/bibles/<edition>/chapters/Gen/1.json` is
capitalised, unnumbered and unpadded, and so are the other source trees.
Migrating them touches `index-bible`, `typeset-bible`, the catena and the propers
at once, so it belongs in one coherent change rather than in pieces.

## Fragmentation: chapter-addressed spine, content-addressed payload

**You pay for what you read.** A file is cut at the natural unit of the thing
inside it, never at the shape of one view of it, and everything is collapsed by
default so the payload is usually never fetched at all.

The catena is the worked example and the measurement is the argument. Its book
file was 605,923 bytes — 459,992 of prose from thirteen fragments that all sit
on Genesis 1, and 138,665 of leads about the other forty-nine chapters — and the
browser fetched the whole of it to render any chapter. A reader on Genesis 40
downloaded 606 KB to be told nothing is held there. It is now two layers:

| Layer | Addressed by | Holds |
| --- | --- | --- |
| `<NN-book>/<chapter>.json` | the chapter | who comments here, and what is led to, refused or blocked. **No prose.** |
| `text/<passage_id>.json` | the fragment | one fragment's words, and the apparatus explaining them |

Measured on Genesis after the split: the median chapter spine is 2,887 bytes and
the worst is 15,107; Genesis 40 is 2,745 bytes against 605,923, which is 0.45%
of what it was. Opening one fragment costs a median 26,925 bytes and at worst
203,349 — paid only by the reader who opens it.

The two addressings are the point, not an inconsistency. A fragment may span
chapters. Addressed **by** chapter it is *named* under both, which is what the
page promises; if its text were also *stored* by chapter it would be written
into both — the multiplication `browser-core.js` forbids, and which
`guidance/catena.md` Rule 6 forbids a second time, because a fragment cut at a
boundary attributes to one chapter words written about another. A chapter with
nothing at all gets no file, and `index.json` lists which chapters have one, so
the empty commentary case costs no spine request.

Scripture has a separate, complete addressing layer:
`structure/catena/scripture/<canon.path>.json`, discovered through the Catena
index's `scripture` prefix. `python3 scripts/_catena.py structure` writes one
file per canonical book with schema `triptych-catena-scripture/v1`, its `token`,
and every chapter under `chapters`. Each chapter is an ordinary Vulgate-numbered citation with
precomputed addressing loci, edition departures, and refusals. It carries no
verse text and exists even where the commentary spine holds nothing.

The browser and terminal reader fetch this book file lazily and read the
edition's native ranges in their recorded order, including splits across
chapters or books. Native verse numbers, range labels, and paragraph records
travel together. Canonical Psalm 50 therefore reads King James Psalm 51;
canonical Daniel 13 can reach Susanna and then Bel. An absent, unreadable, or
refused projection never falls back to fetching the same chapter number from
the chosen edition. The source tools own all numbering conversion; consumers
only select the loci already computed for that edition.

The trade is real and is stated on the page rather than hidden: text that has
not been fetched is not in the document, so the browser's own find-in-page
cannot reach it. That is why each fragment's length is printed beside its name —
a reader chooses what to open knowing how long it is.

Each Catena book entry in `held` includes `commentary_chapters` in canonical
order. Only chapters with admitted excerpts appear. Each row gives the chapter
number, its fragment count and the count in English. A cross-chapter passage
counts once in each chapter where it can be read. The separate `present` list
continues to address every chapter spine, including those with research only.
Both readers can locate a readable chapter without fetching its text.

A Catena text payload may additionally carry `snippets`, reviewed internal
Scripture links governed by [Catena](catena.md#verse-specific-excerpts-within-a-held-passage--2026-11-08).
Each row carries `id`, `start`, `end`, `extent`, `locator` and `basis`; offsets
are half-open UTF-16 positions in that payload's exact, untrimmed `text`.
The shared model selects overlapping rows and slices that same text. There are
no separate excerpt payloads or verse-by-fragment product files. Invalid
snippet metadata refuses the text; absent or nonmatching snippets retain the
complete natural fragment.

The accompanying `source_record` projects the parent's `edition_id`, ultimate
`artifact_id`, `artifact_sha256` and, where declared, `segment_id`,
`physical_line_ranges` and `artifact_page_ranges`. These fields describe the
existing controller, not a newly verified source or a downloadable scan.
The source library remains the owner of their identities and evidence states.

### Sources discovery

`source-reader structure` publishes a small
`triptych-source-discovery/v3` root at `structure/sources/index.json` and
bounded work-metadata shards under `structure/sources/catalogue/`. Each shard
contains at most 128 works in the finder's default author order. The root
retains the complete counts, facets and shard addresses; a shard retains
identity, title, author, language, date, rights disposition, passage counts and
the route to each edition. Repeated labels are interned by the shared
`triptych-source-catalogue/v2` format. No passage body enters either layer.

Initial browsing loads enough shards for its first page. Further pages load
more; a search, filter or changed sort loads the complete discovery metadata
before claiming complete results. Edition bibliography and apparatus remain
in the edition payload, and passage text is fetched only when opened. Browser
and terminal use the same `sources/reader-model.js` finder. Explicit full
validators expand all shards and verify complete membership. The tracked
`src/index/sources/` projection uses the same discovery shape for indexed
terminal reading; it does not replace the publication product's descriptor.

## The paragraph layer

`structure/paragraphs/<edition>/<NN-book>/<chapter>.json`, one file per edition
per chapter that opens a paragraph anywhere in it, each about 220 bytes:

```json
{"edition":"king-james-version","token":"Gen","chapter":1,
 "breaks":{"3":"projected","6":"printed","9":"printed","14":"printed"}}
```

The derivation is `scripts/_paragraphs.py` and is not reimplemented anywhere
else. What this layer adds is the addressing, on the same terms as everything
above: a chapter that runs on has no file, so the 404 is the answer.

**A printed mark and a projected one are not the same claim.** A mark the
edition's own printing carries is the edition's; a projected break is this
project's inference from the witnesses that concur. The value says which, the
page marks the projected ones apart and states the counts beneath the chapter,
and an edition with neither runs on and says so rather than borrowing another
edition's paragraphs. It is the same distinction the missal map draws between
`promulgated` and `printed`, for the same reason: a weaker claim must read as
one.

**The layer is not a reader control, and the `?paragraphs=off` query this
document once described was withdrawn on 2026-08-01.** Where a chapter divides
is how the chapter reads; offering that as a preference invited a reader to
switch off the edition's own paragraphing, which is the edition's, not a
setting. The opt-out that genuinely exists is the typesetter's
`--no-paragraphs`, for reviewing an edition mechanically rather than reading
it — a mechanical review must be able to see the edition and not this project's
reading of it, and that is the need the withdrawn query was actually serving.

**It is emitted from the wrong place, on purpose and temporarily.** Where an
edition opens a paragraph is a property of that edition and belongs beside its
verse fragments, in `index-bible build`. It is emitted by `_catena.py paragraphs`
because the catena is its first consumer and `index-bible` was live in another
lane — exactly the shape `canon()` had before it was lifted — and it should move
there as soon as that file is free.

## The four layers

Each layer is generated from the one above it and is checked against it, so a
consumer never has to trust that two representations agree.

### 1. Verse text — canonical

Per-book TSVs under `src/sources/works/<publisher>/<work>/editions/<edition>/`,
each with an artifact record carrying its hash, rights basis, and the exact
transformation that produced it. This is the only layer with provenance, and it
is the only layer a rights question is ever answered from.

### 2. Chapter fragments — what a reader fetches

`<bible-root>/<edition>/chapters/<BookToken>/<chapter>.json`, written by
`index-bible build`:

```json
{"book":"Ps","chapter":24,"verses":{"1":"Unto the end, a psalm for David...","2":"..."}}
```

A chapter is the unit that is small enough to send for a three-verse antiphon
and large enough to serve a reading that runs to the end of one — around 3 KB
in the middle of the distribution, 15 KB at the worst. The passage range does
the cutting, so a fragment never needs regenerating when a citation changes,
and the same fragments serve the propers browser and the reading plan.

`index-bible check` verifies every fragment against a fresh derivation and
fails on three things: a fragment that differs, a fragment that is missing, and
a fragment left behind after the chapter that produced it stopped being
derived. The third matters most — an orphan is the failure that looks like
success.

Fragments follow `--bible-root`, so a licensed edition's fragments are written
outside the repository along with its index and cannot reach the public tree.

### 3. Structure — citations resolved

`<out>/structure/propers/<calendar>.json`, written by `mass-propers structure`:

```json
{"ref":"Psalm 116:10, 15","book":"Psalms","token":"Ps","numbering":"hebrew",
 "loci":{"vulgate":[{"chapter":115,"first":10,"last":10},{"chapter":115,"first":15,"last":15}],
         "hebrew":[{"chapter":116,"first":10,"last":10},{"chapter":116,"first":15,"last":15}],
         "hebrew-unnumbered-titles":[{"chapter":116,"first":10,"last":10},{"chapter":116,"first":15,"last":15}]},
 "edition_loci":{"clementine-vulgate":[{"chapter":115,"first":1,"last":1},{"chapter":115,"first":6,"last":6}]},
 "unresolved":null}
```

Every citation is resolved here, for every way an edition is addressed, so that
**no numbering logic ships to the browser**. A page reads the `loci` key its
chosen translation's manifest entry names and takes the loci already computed
for it. Three addressings, not one per translation (`_psalms.ADDRESSINGS`):
`vulgate`, `hebrew`, and `hebrew-unnumbered-titles` — the Hebrew numbering as
an edition that leaves psalm inscriptions unnumbered prints it, a verse or two
lower through most titled psalms (the King James *Miserere* is 51:1 where the
Hebrew numbering says 51:3). The title convention is not a numbering system,
but an edition in it cannot be read with the Hebrew loci, and until 2026-10-01
the King James, Revised Version and World English were: one verse off wherever
a psalm has a numbered heading.

Editions of one addressing can still print a psalm's verses differently — the
Clementine, 1899 Douay and CPDV print Vulgate 147 as verses 1-9 where the
concordance, following the Challoner Douay, numbers them 12-20 — which is why a
citation is never converted into its own numbering, and why an edition's own
departures are carried apart. Where an offered edition's `verse-aliases.tsv`
moves a citation's loci, its loci stand under `edition_loci[<edition>]` and the
page takes them in place of the addressing's (Lent 2's *Credidi*, Vulgate
115:10, is the Clementine's 115:1); where that table refuses a verse — a verse
the edition divides, a book it arranges otherwise — the reason stands under
`refused[<edition>]`, beside any addressing that cannot take the citation
(`refused["hebrew-unnumbered-titles"]` for an inscription endpoint or one of the
sixteen psalms the concordance flags). The table is read through `_projection`
as `index-bible` reads it, so the page and the indexes place one citation
alike. A psalm citation also states the `numbering` it is written in, which the
page prints beside its reference.

A citation that cannot be converted carries the reason in `unresolved` and no
loci at all. This is the load-bearing rule of the whole design, and a
conversion that would lose a cited verse is one that cannot be made: the
responsorial `Psalm 56:13-14` is refused because no Vulgate verse answers
Hebrew 56:14 at all — every tracked Vulgate witness divides that psalm's body
into fewer verses — and the refusal names the bound. A page that explains
itself beats one that is quietly wrong. Until 2026-10-01 christ-the-king's
`Psalm 28:10-11` and the responsorial `Psalm 150:5-6` were refused too, because
the concordance read alone ends both psalms a verse early: the printing it was
compiled from carries 28:11 and 150:6 inside the verse before. That printing's
own alias table records both, and `_psalms` now reads the two together.

A psalm cited whole converts to the verses it is, not to a chapter number.
Vulgate `Psalm 147`, the 1962 palm-sunday Procession Antiphon, is Hebrew 147
from verse 12; served as Hebrew 147 it gave a Hebrew-numbered reader the eleven
verses of Vulgate 146 first. The conversion (`_psalms.convert_range_whole`,
which the Bible indexes and the reading plan use too) closes an open end at the
psalm's concordance bound before converting, and leaves open again any end the
citation runs past where the converted piece reaches its own psalm's bound:
a whole psalm is served whole, and a half-open range stays "to the end of the
psalm", because editions of one system number the same psalm differently — the
Vulgate side of that antiphon stays `147` whole, which the Challoner Douay
prints as verses 12-20 and the Clementine as 1-9.

Each citation is read under its own numbering — its cycle's, else its
proper's, else the calendar's — which is the rule `show` applies too. The eleven
postconciliar antiphons that print Vulgate numbers inside the Hebrew-declared
file declare `psalm_numbering: vulgate` on the proper and resolve to the verses
they cite; a twelfth, christ-the-king's, does too since 2026-10-01. Until
2026-09-25 the structure pass read all twelve under the calendar's numbering,
and served eleven as unresolved for the wrong reason and ot-25's
`Psalm 118:4-5` as the wrong psalm while `show` printed the right one.

Each calendar file is written compact, with one top-level key and one mass per
line. Indentation was about a quarter of the raw bytes and a fifth of the
gzipped bytes the browser downloads and parses. One mass per line keeps a
regeneration's diff to the masses that changed. `index.json` stays indented.

Cycle-varying propers keep each year's citations apart under `cycles`, because
a merged list is one the browser cannot tell apart — and because merging them
silently dropped 43% of the postconciliar citations when it was first written.

The outer structure remains `triptych-propers-structure/v1`. Fresh generation
adds stable, source-authored form identity without removing the v1 flat view:
each proper carries `form_id`, a multi-form mass carries ordered
`forms: [{id, name, ordinal, propers}]`, and concatenating those grouped
`propers` in ordinal order exactly reproduces the legacy flat `mass.propers`.
This is an additive compatibility rule, not permission to guess identity.
A legacy payload with no form manifest or form labels may normalize its sole
formulary to `main`; any payload showing multiple or ambiguous formularies but
lacking stable IDs is refused. Display labels remain presentation, never keys.

The same public Proper rows retain source-authored `ordinary_disposition`
semantics. Stable ids, anchors, conditions and seats remain exact. The public
producer replaces a basis withheld by its existing witness-caution filter with
neutral structural prose; the full study basis remains in the source record.
Safe bases remain unchanged. An `alternative` row carries stable `group`
and `option` ids plus this public basis; every member is preserved inside one
atomic unresolved choice until a consumer has an explicit selection. An
`unplaced` row carries a stable group, a public basis, and exactly
`before-frame` or `after-frame`; it remains visible in source order with an
unseated identity. Names, parentheses, adjacency, and array order infer none of
these meanings. A form may also override its Mass's `ordinary_frame`; the
effective frame is the selected `forms[].ordinary_frame`, then the Mass frame,
then the implicit full frame. The cross-layer Ordinary checker rejects orphan
choice groups, mixed seats, unknown or backwards full-frame rows, middle-frame
unplaced claims, and an unplaced claim made stale by a newly declared slot.

A recension projection retains its aggregate historical boundary as the
top-level `stands_before` list. Each generated `mass.recension` stamp retains
the optional `act` on its primary claim and on every row under `also`. These ids
are act-history stations or attribution records: consumers display them and may
link them to the act history, but do not derive chronology, causation, or an
unstated middle recension from their order. The absence of a row-level `act`
remains meaningful and must not be filled from the aggregate boundary.

A Proper body's checked internal structure is projected the same way
(`mass-propers.public_text_structure`, C2 gap G14). Beside the exact `text` it
describes -- the Latin body, or one published translation -- a
`text_structure` carries only offsets:

```json
"text_structure": {"stanzas": [0, 61, 125],
                   "actions": [{"kind": "rubric", "start": 98, "end": 117}]}
```

`stanzas` are stanza starts and each action a half-open `[start, end)` span,
all counted in UTF-16 code units, which is how the browser indexes a string;
the source records count code points and the generator converts. The source
record's hash, page-image record, witness lines and `opens` words never cross
this boundary. A structure that no longer describes its text fails the
structure pass rather than being dropped, and a withheld body publishes no
structure. The published text bytes are identical with or without one.
`src/sources/calendars/README.md` owns the source shape. The shared renderer
sets each stanza as its own paragraph inside one `.composed` group and each
`rubric` as a rubric span, never as principal text; it applies a structure
whole or not at all.

A source-side translation-absence audit is richer than its public projection.
Generated Proper absence rows expose exactly `{target, lang, state}`. `target`
contains only `{mass, form_id, proper, cycle, occurrence, extent}`; `state` is
`unavailable` or `rights-restricted`. Incipits, notes, witnesses, source and
artifact IDs, locators, hashes, rights evidence, and permission internals never
cross this boundary. Cycle-specific rows live inside that cycle's owner.
Neither public state implies that a wording body is held: its language
capability is `held: false, available: false`.

### 4. Manifest — what may be offered

`<out>/bibles.json`, written by `index-bible manifest`, lists exactly the
editions whose records say `publishable: true`. A licensed text is excluded
when the file is generated rather than filtered in the page, so a browser
cannot offer what the project has no right to serve even if its fragments were
somehow present beside it. Each entry names the structure `loci` key the
edition reads (`_psalms.addressing` of its `numbering` and `psalm_titles`), so
the page takes the key rather than deriving it.

The orations have the same manifest and it works the same way, but it is a key
inside each propers structure file rather than a file of its own:

```json
"translations": [
 {"lang": "en",
  "source_id": "edition.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861",
  "label": "The Roman Missal translated into the English language for the use of the laity...",
  "rights": "public-domain", "caution": "A pre-1955 lay hand missal...",
  "held": 160, "composed": 564}
]
```

A scripture edition is a property of the site; an oration witness is a property
of one missal. The rights position differs sharply between the two books, the
coverage differs with it, and a page has already fetched this file by the time
it can offer anything — so a second top-level file would be fetched once per
missal anyway and would be one more thing to keep in step. What is kept exactly
is the load-bearing property of `bibles.json`: the list is **derived from what
was actually published**, after `publishable_translations` has dropped every
licensed text, so it cannot name a translation the structure pass withheld.

**A proper may carry two translations in the same language**, and that is the
point of offering a control at all: the reason to show a choice is that
translations differ. It is also the only detector this corpus has for a bad
transcription. Two independent readings of the 1861 Cummiskey missal disagree
at 45 of the 153 orations they share, and all 38 errors the site was serving
sat inside those 45 — where they agreed, they were right 54 times out of 54.
`check-calendar-masses` therefore keys translation uniqueness on
`(lang, source_id)`: the same witness twice is a copied row, two witnesses are
the feature.

The generator sorts the manifest `(lang, -held, source_id)` and each Proper's
translation array into the same order. This is stable presentation order.
The shared reader preserves an explicit witness choice and exposes coequal
witnesses for selection under the liturgy-browser vision. It offers the union
of witnesses available within the selected Mass, including partial witnesses
and identified project translations. An intersection would hide a witness
merely because another prayer lacks its text. Aliases of one source do not
create additional witness choices.

Where the chosen witness has no translation for a proper, the absence is stated
where the text would have been. It is not filled in from another witness: that
is the same rule the page already applies to a missing language, and quietly
substituting one translator for another is exactly the confusion a choice of
witness exists to prevent.

### Typed Missal coverage

`scripts/_missal_coverage.py` owns the additive
`triptych-missal-coverage/v1` report and its per-unit projection.
`mass-propers structure` and `mass-ordinary structure` attach those reports
after their existing resolution and publication filters; `complete-missal`
composes the same reports. The browser selects their units through the
existing semantic events. It does not count translation rows or reconstruct
a second calendar resolution.

The file-level report states `count_basis` and `denominator` once. The
per-Mass reports nested in `masses[].coverage` carry the same counts and
languages but omit those two constants (`_missal_coverage.nested`); a page
reads a nested report's counts against the file-level basis.

Canonical represented text identities, their appointed occurrences, and
published translation-witness alternatives are separate counts. Cycle
containers are not empty extra bodies; their actual children carry coverage.
Availability, rights, relation to target wording, and recorded collation stay
independent. Available historical wording does not become exact target text,
and Bible citation expansion is not exact Missal wording. Public negative
metadata retains the restricted projection stated above.
Coverage records describe rights evidence through `publication_basis` and
aggregate `publication_bases`. These fields grant no publication permission;
the source text's `rights` authorization and the public projection's identity
and content quarantine checks still control its admission.

Each axis is read from the record that owns it (`_missal_coverage`, 2026-10-19).
A Latin body takes its relationship, collation and basis from its own
`latin.provenance` and `latin.publication`: only a collated
`editorial-projection-exact-to-target` is `exact-target`, under the
words-not-strings rule in [propers-for-agents](propers-for-agents.md), and a
body a recension inherits through `text_from` is `uncollated` and never
`exact-target` for the inheriting target. A translation row's relation comes
from its entry, else from its witness row's declared `witness_relation`. A
body absence takes its availability from the typed source reason behind the
public `unavailable` state: `no-exemplar` is `not-sourced`, `rights-withheld`
is `not-publishable`, and `witness-gap`, which the Propers sidecars use both
for a checked absence in the witness and for an identity not yet established
against it, stays `unresolved`. Only the class crosses into coverage, never
the reason's witness, locator or note.

The independent expected-target owner is
`src/sources/inventories/missal-expected-targets-v1.toml`. Its sourced slices
name their edition, territory, language, time boundary and enumeration state.
Missing expected identities remain visible even when no held Mass row can
supply them. A complete fixed-calendar or Preface slice does not establish a
whole-book denominator; unresolved enumeration keeps that denominator unknown.
Neither represented-unit availability nor an inventory's validity is a claim
of textual completeness.

A source-owned text-slot join may qualify `calendar_proper_name` with
`calendar_proper_occurrence`, a positive integer excluding booleans. It is
one-based among **all** exact-name Proper nodes in the joined calendar form,
including Scripture nodes; it is not a direct-body provenance ordinal, source
prayer ordinal, or overall Proper position. The independently inventoried
source slot must establish that correspondence. Without the qualifier the
existing unique-name rule remains: a missing or repeated name is unjoined and
classified `not-represented`. An explicit out-of-range occurrence likewise
stays `not-represented`, and unresolved source identity stays `unresolved`.
Adding, removing or reordering same-name nodes requires rechecking the source
join. This optional v1 input field adds no public renderer field and establishes
structural representation only, never wording, publication, or whole-book
completeness.

The structure file's `coverage.expected_inventory` is a projection
(`_missal_coverage.published_expectations`) of the full join
`_missal_coverage.expectations` returns. It keeps every slice with its
per-kind state counts, every boundary, and the inventory state. It replaces
the one row per expected target with exact totals in `target_states`
(`represented`, `not-represented`, `unresolved`) and with `not_represented`,
the `{id, slice_id, kind}` of each expected target no held Mass represents.
Those rows were 1.4 MB of the 1962 file and no page read them; a consumer that
needs each target's classification calls `expectations()`. Slices are
published without their `source_refs`. Those name repository records,
including restricted editions' artifact records, which the tracked inventory
keeps and public data must not carry as rights context.

### Propers discovery index

`mass-propers structure` also writes
`structure/propers/search/<calendar>.json`, one small discovery projection per
edition. It is derived from the same public structure in memory, and
`structure --check` checks both its bytes and orphan search files. Each row
keeps the edition-qualified Mass key and one explicit form id; a Mass with
three source forms has three rows, never an implicit first form. The row carries
the title, kind, season, source-declared fixed `MM-DD` where present, Proper
incipits and citations with their slot and cycle identity, public translation
witness labels, and form-scoped represented-unit coverage. A fixed calendar
date is not a resolved civil date or an occurrence claim.

The structure's Mass order is the one formulary-list order; readers do not
re-sort it. A Mass that a list presents specially carries `listing` — a
display `season` where it is grouped outside its own season, and a public
`note` its mark refers to. The full structure omits the field elsewhere; each
search row and read-catalog descriptor carries it as `null`. It is
presentation, never a calendar fact: the Mass keeps its own `season`.
[Reader list presentation](liturgy/roman-1962-propers.md#reader-list-presentation)
owns the rule, and `proper-search.js` reads it for the web and terminal lists.

The index carries no Proper body, source-side absence note, rights record,
page locus, or citation conversion. It supplies only search and result-preview
facts already admitted in the served structure. `public-alpha` enforces its
exact text-free schema before copying it. Civil-date and saint-identity search
need separate source-owned joins; names are searchable as titles but do not
establish a saint identity.

Selected reading has a separate contract. A
`triptych-propers-read-catalog/v1` supplies navigation metadata and a
`triptych-propers-read-mass/v1` supplies one complete public Mass. Their
calendar, Mass key and generation identity must agree before rendering; forms,
choices, qualifications and rights-filtered wording remain owned by the
ordinary producer. The static manifest advertises a thin `reader_file` and
selected Mass payloads for every offered calendar.

**Which missals are offered.** The Propers manifest (`structure/propers/index.json`,
and its tracked discovery counterpart under `src/index/`) lists a missal only
where `mass-propers.contributed_bodies` counts at least one published Latin or
English Proper body that the missal itself contributes, from the same canonical
coverage the page reports. Scripture reconstructions, incipits, citations,
placeholders and empty records are not bodies, and a recension's inherited
bodies are its base's: in a Mass it does not state, only bodies collated to its
own witness count. A calendar that fails stays generated data and is not a
choice. The rubrics index still states every calendar whose precedence can be
resolved; Day, Propers and Lectern offer the missals present in both. Each
manifest row also carries the registry's `edition_qualification`, the line the
readers print beside the designator in their Selection details. Publication checks
prove that the thin metadata is the exact projection of the complete public
calendar and that each selected payload contains its complete source Mass,
with the same generation and qualifications. The thin index's `source_sha256`
binds the exact complete calendar bytes before its generation is computed, so
a body-only edit changes the generation and mixed deployment payloads fail.
Full calendar products retain
their independent coverage and rights checks. Indexed terminal reading uses
the same logical paths to derive a selected Mass, with discovery metadata
under `src/index/propers/`. Neither path pre-renders combinations of a
Mass, language, witness and reader mode.

## The calendar layer

`structure/calendar/<calendar>/<civil-year>.json`, written by `calendar-days
structure`, answers the one question the four layers above cannot: which mass
does a given date point at. It sits beside the structure files rather than
above them, because it is derived from the calendar's mass index and the
arithmetic in [calendar computation](liturgy/calendar-computation.md), not from
verse text.

One file per civil year per calendar is additive in both directions: a year
adds one file per calendar and a calendar adds one file per year. A file per
date would be neither, and it is the trap the propers browser already avoids.
`structure/calendar/index.json` names the calendars, the span, and the path
template, so a page discovers the set with one fetch and then fetches the year
it wants.

The layer is a **finding aid and never an authority**, which is a constraint on
the data and not only on the page. A date carries every candidate the rules
reach — a temporal day and a fixed-date feast both stand, unranked, because no
general table of precedence is stated. A celebration whose transfer to a Sunday
belongs to the competent authority carries both forms, each tagged with the
option it holds under, so nothing in the file resolves a territorial decision by
arithmetic. Where the rules run out — a year with no Sunday in the Christmas
octave, a 1962 year with twenty-three Sundays after Pentecost — the year records
the refusal in `unresolved` instead of choosing. Each file carries the advisory
that says so, so the caution cannot be separated from the data.

A second map, `ferial_formulary`, answers the question `days` cannot: which Mass
a feria takes on a date whose index carries none. In the 1962 books that is most
of the year — RGMR 299 gives a proper Mass only to the ferias of Lent and
Passiontide and to the six Ember Days of Advent and September, and appoints the
Mass of the preceding Sunday everywhere else — so a date absent from `days` is
usually the book's own arrangement rather than an untranscribed gap. The entry is
a **reference and never a copy**: it is a mass key in the same propers structure
`days` points at, carrying the same kind of `rule`, so the Sunday's text exists
in exactly one place and a feria cannot drift from the Sunday it repeats. It
states no ranking, and a date carrying a feast carries its ferial formulary
beside it, unused; whether the day is a feria belongs to the rubrics layer below.
Where a calendar's own rubric explicitly provides otherwise, the map follows the
date-keyed exception recorded in the canonical calendar-computation guidance; it
does not substitute the feast that occupied the preceding Sunday. Where no such
rubric has been read for that calendar, the map fails closed. The reformed books
give a weekday its own formulary and, in Ordinary Time, a choice under IGMR 355,
so the postconciliar files carry none.

## The rubrics layer

`structure/rubrics/<calendar>.json`, written by `calendar-rubrics structure`,
supplies the one thing the calendar layer deliberately withholds: the ranking.
It is a separate layer rather than a field on the day files, because it is a
separate kind of claim. A day file says *this date carries these masses*, which
is arithmetic. A rubrics file says *this one takes the day, under this numbered
rubric*, which is a reading of a code — and a reading has to be citable,
arguable, and correctable in one place.

The layer is **one file per calendar and none per year**. That is the whole of
its storage design and it is not an optimisation: an assembly precomputed per
date per calendar would be some seventy-four thousand objects over the span the
day files cover, and correcting a single rubric would invalidate every one of
them at once. So the page fetches the rules once, the year it wants once, and
derives the day in the browser. Adding a year adds nothing here; adding a
calendar adds one file.

The source is `src/sources/calendars/<calendar>/rubrics.yaml`, beside the mass
index it classifies. It carries the precedence table with its locus, the bases
that assign each mass to a row, the rules that constitute a day the index has no
formulary for, the commemoration ceilings, the oration rules, and — as much as
the rest — what it does not decide. It does not name the book: `edition` and
`edition_short` are the book's designator and its derived short form, read from
the missal designator registry (`src/sources/inventories/missal-designators-v1.toml`,
see `guidance/missals.md` §10), and a mass index or rubrics source that writes
either of them out again is refused by `check-calendar-masses`. Every rule names the rubric number behind
it, and every rule is transcribed from a collated in-repository publication
rather than read afresh. Where the file departs from that publication it says so
in `divergences` and does not silently choose.

Two consequences are worth stating because they are easy to erode:

- **`calendar-days` is not changed by this.** Its refusal to rank was correct
  and stands; `precedence.stated` is still `false` in the day files. The
  authority arrives as a separate tracked artifact that can be checked and
  disagreed with on its own.
- **A calendar directory now holds more than one kind of file.** Discovery under
  `src/sources/calendars` is therefore by declared `schema`, in
  `scripts/_calendars.py`, shared by every tool that reads the directory. A file
  whose schema nothing claims is a hard failure: silently skipping it would let
  a mass index with a mistyped schema stop being checked.

The derivation itself lives in `src/web/browser/liturgy/assembly-model.js` and
exists once. `calendar-rubrics check` runs that same file under node against the
solved cases each source carries, so the page and the check cannot drift. A
missing model and a missing `node` are hard failures there, for the reason a
file with an unclaimed schema is one: naming a verification that did not happen
is still a green line, and a green line asserts that something was confirmed.
Each solved case may assert only fields the tool enumerates, so a misspelled
field name is an error rather than a field nobody checked; the fields no case
asserts are listed on every run.

## The Ordinary layer

`structure/ordinary/<calendar>.json`, written by `mass-ordinary structure`, is
the unvarying frame the propers are set into. It is a layer of its own and not a
mass, because a mass index entry needs a `registry` and either `propers` or
`forms`, `calendar-spine` would read it as a celebration with no date, and
`mass-propers census` would count it into totals two publications carry and make
them lie. The postconciliar mass index says so of itself: *the invariant Ordinary
is out of scope*.

One file per calendar, none per year, and the same additive rule as everywhere
else: a missal adds one file, a prayer adds a row, and adding either rewrites
nothing.

The source is two objects and only one of them holds words:

- an **artifact** under the edition that prints them — a TSV, one physical line
  per printed block, with a hash and a rights record; and
- an **inventory**, `src/sources/inventories/<calendar>-ordo-missae-v1.toml`,
  which holds the order of sections, the witnesses, and what is absent and why,
  and never restates a line an artifact already carries.

That split is not tidiness. The propers side learned it expensively: a hand-typed
second copy of an artifact drifted from it at 45 loci, and every error the site
was serving sat inside those 45.

**Two absences, kept apart.** Each element records which of its two texts is
missing and under which named reason, because the reasons are different and the
difference is the point. On the postconciliar missal protected Latin new matter
has no distribution basis recorded here. English can be absent for a different
reason: no exact authoritative exemplar, a different rightsholder, or a
permission limited to a web-display surface that does not extend to the
repository's clonable static-data bundle. On the 1962 missal the gaps and their
witnesses differ again. Collapsing all of these into one "missing" would hide
exactly what a reader needs to be able to see. An element that carries neither
text nor a stated reason is a hard failure: a silent gap is the one thing this
layer must never emit.

The artifact owns the text and layout it prints; the inventory owns the later
editorial classification of that evidence. An artifact-backed section therefore
may set one default Latin-absence reason and narrow it with
`absent_latin_by_element`. Every override must name an English source row whose
Latin artifact holds no text and must point to a reason the inventory declares.
This classification is local to the target recension: a 1962 finding does not
propagate into the pre-1955 projection of the same witness. Target-recension
exclusions remain separate accounting and never erase the source-side finding.


**Additional text retains its own witness.** An artifact-backed Ordinary section
may declare `additional_texts` for one missing language of an existing emitted
source element. Each entry names `element` and exactly one `english` or `latin`
source block using the existing witness/artifact/elements/column and provenance
contract. It cannot replace a held side, introduce or reorder an element, target
an exclusion or inserted occurrence, or change source-owned metadata. The base
artifact's specific absence declaration stays true and is validated before the
join; the new witness's own qualification identifies both that lack and the
additional source. Overall language absence clears only where that separately
identified text is available, and witness counts keep their separate owners.
Optional language-local source-row turns use the existing exact partition
contract and require a stated reading basis, including for a single actor.
Every additional prayer, form or dialogue must carry a nonempty exact partition,
including a single actor-unknown turn where the source does not establish one;
the renderer must never inherit the base witness's actor for the new language.
This is an additive Ordinary-v1 inventory field; generated JSON continues to use
the existing translation/turn fields and source-library schemas are unchanged.

**A complete English source can replace an abbreviated witness.** An
artifact-backed section may declare `english_replacements` for an existing
spoken element. Each entry carries exactly `element`, `replaces`, `english`,
`english_turns`, and `turns_basis`. The closed `replaces` block binds the base
`witness`, `artifact`, and lowercase SHA-256 `text_sha256` of the existing
projected English, after any declared junction cut. The new `english` block
uses the same explicit source, rights, relation and exact-row partition contract
as additional text. The original artifact remains unchanged and is not
misrepresented as the replacement's source. A source-specific repeated or cut
element needs its own exact declaration. The join cannot create or reorder an
element, resolve a missing side, change Latin, or inherit the base English's
provenance or actors; conditional phrases are checked against the new body.
Any claimed correspondence to the target edition still needs its own source
finding. No missing phrase may be composed or silently borrowed.

**Source fragments remain language-local.** An optional `turns` list partitions
already selected artifact rows in their source order; it adds no text or
semantic destination. `gloss = true` in the Ordinary v1 model identifies a
page-checked source translation printed beside a recitation, carried as
nonspoken explanatory matter. It requires its own source basis and carries no
speaker, dialogue role, action or printed cue. The shared renderer names it as
a note, and the CLI sets it apart from recitation; hiding rubrics retains it.
The source's full text remains recoverable. Do not zip two languages by turn
index: the 1861 English Kyrie has three acclamations and a gloss, while its
Latin derivative carries only the three acclamations. `mass-ordinary` enforces
this additive contract; no source-library record schema changes.

**Languages are declared, and one of them holds nothing.** Each file carries a
`languages` block naming every language the layer speaks of, the side of
`absent` that records why each is missing, and how many of the file's elements
each reaches. It is the schema's table and not a missal's, so it is stated once
in `mass-ordinary` rather than twice in the two inventories that would each
repeat the same rows. The browser's language control is filled from it and can
offer a declared language even where all or part of that language is unavailable;
the reader then sees the reason at the element and at the place it falls due.
Reading the reason by ISO code against the side-names is the mistake this
replaced: `show --lang la` once found nothing under `la`, fell through to the
English side, and reported a Latin gap under an English rightsholder. The
language side, source, and reason must travel together.

**Rights basis and publication surface are separate axes.** `public-domain` and
`project-created` are not the only provenance states. A rights record may
preserve evidence of a free-use grant, including the ELLC grant for ecumenical
common texts and its required acknowledgement, without carrying the text.
`licensed-free` remains a provenance/schema state, not a claim that the current
assembled or source-Git surface publishes such a payload. The current tree
quarantines the ELLC payload and retains only its text-free grant metadata.
ICEL's standing permission is different and narrower: it is a conditional
permission for exact approved, recognized, and promulgated text on a no-fee
noncommercial Internet site, not for the clonable data file from which this
static site is assembled. Its text-free source metadata may likewise retain the
basis and required excerpt acknowledgement while the public bundle retains no
ICEL payload.

A licensed or permitted witness must declare a nonempty `acknowledgement` before
an eligible surface may display its text. If a later surface is separately
approved to display it, that acknowledgement must travel beside every text it
covers rather than appear only in a detachable footer.
For excerpts from the 2010 Roman Missal translation, ICEL's current prescribed
form begins `Excerpts from the English translation`; the entire-work form is not
an interchangeable substitute. An acknowledgement is a condition and an
attribution, not a rights decision by itself.

**Variants are the celebrant's choice, not a filter.** Where a missal offers
several forms of one element — the four postconciliar Eucharistic Prayers — the
inventory declares a variant group and each element names its option. The 1962
missal has one Canon and declares no group, so the control does not appear for
it at all. Exactly one option is marked default, and the default is the order the
book itself prints: any other basis would be this project preferring one prayer,
which `guidance/editorial.md` forbids in an apparatus a reader cannot argue with.

## Assembling the site

`scripts/_browser_product_recipes.py` owns the thirteen offline producer families
and their exact logical output prefixes. Twelve — `bibles`, `encyclicals`, `act-history`,
`calendar`, `catena`, `documents`, `ordinary`, `paragraphs`, `propers`, `readings`,
`rubrics`, and `sources` — have `browser-data` delivery and are copied into the
published `data/` tree. The thirteenth, `web-editions`, has `site-build` delivery:
every web reader's Markdown, converted from canonical TeX
([web editions](web-editions.md#pipeline)), is read while the site is assembled
and never published as a file of its own. Each output path has one producer. A
new directory or family requires a recorded recipe and complete descriptor
membership; it cannot enter publication merely because a directory walk finds it.

For a workspace:

```sh
export TRIPTYCH_BROWSER_DATA_ROOT=.scratch/browser-data
tools/browser-products key
tools/browser-products build
tools/browser-products check
make public-site
```

`key` reports the current descriptor identity without generation. `build`
verifies warm families and rebuilds only genuine exact misses from canonical
inputs, offline. `check` checks existing cache bytes without generation or
network. A cache restored from CI is only a candidate until these checks pass.
A cold pass runs the missing families' producers side by side, each in its
own process and staging directory, and collects them in recipe order; most
producers are single-threaded, so one after another they left all but one
core idle.

When `check` reports changed inputs ([what a family key
covers](#what-a-family-key-covers) says when), review the effects and run
`tools/browser-products record`. It compares independent cold builds for the
families whose recipe or inputs changed before updating the mechanical
descriptor; every other family keeps its exact prior proof after fresh input
and byte checks. Recording is explicit and grants no editorial or publication
approval.

For isolated producer work, use an unsealed destination, for example
`tools/mass-propers structure --out .scratch/browser-data-work`. Such output is
not a published cache entry. Public assembly uses the verified products and
preserves the same logical data routes; it does not copy an arbitrary working
tree or fetch binary evidence to fill a miss.

### Native print pages and source bundles

Each admitted output has one print page. The 2026-12-16 inventory comprises
611 provider outputs (including synthesis and homily companions), eight Bibles,
350 papal selections and six reading-plan volumes, 975 in all.
[`_native_print.py`](../scripts/_native_print.py)
owns that admitted universe, the route rule and the page itself. Publications
print from `print/<provider>/<output>.html`, Bibles from `print/bibles/<id>.html`,
and a source reader's edition from its reader path under `print/`. The page is
small and carries no edition text: title and edition or companion label, what
Generate PDF does, the native controls, any earlier TeX PDF in the
[print archive](../release/print-archive.json), and a link to the edition's web
reader where one exists. Reader pages carry a Generate PDF action that links
there; a plain click generates the PDF in place from this page's selection
([web editions](web-editions.md#browser-printing)). Since 2026-11-04 every admitted output of an eligible or conditional
leaf, companions included, has a web reader; the outputs of the 36 ineligible
leaves (cards, workbooks, server guides, 1962 sanctuary dictionaries,
quick-reference matrices) have no HTML reading surface. Since 2026-12-09
catalogue and `/texts/` main links for those PDF-only outputs carry `?print=1`
directly so primary clicks generate the PDF in place without landing on a stub
page, while their `print/` page remains published as the selection manifest
owner and new-tab/no-JS fallback. The publisher refuses a build whose native
admissions differ from its included publications, publishable Bibles and source
readers.

The Generate PDF action assembles current canonical sections and shared styles
into an exact native source bundle, then typesets the requested edition in the
browser under the [repository contract](repository.md). Illustrated outputs
carry only the artwork their edition typesets; that positive selection is
[`_native_print_artwork.py`](../scripts/_native_print_artwork.py). A style or
structure change may invalidate source bundles and disposable browser results;
it does not require generating, storing or uploading a PDF corpus.
Source/runtime delivery and historical source-evidence packs remain distinct
from generated PDF output. Normal Pages assembly typesets no edition; its only
TeX run compiles web-edition figures inside the pinned TeX image
([web editions](web-editions.md#pipeline)).

Native source-bundle version 1 also permits repeated UTF-8 sections and styles
to use content-addressed raw objects. Unique text remains inline. Optional
`sourcePacks` group shared files by canonical parent directory and path, with
at most 32 members and 8 MiB expanded bytes per gzip pack. Raw objects remain
available for fallback. The publisher and browser verify compressed and
expanded identities and complete declared membership; mounting restores the
original paths and bytes. These objects are generated source transport, not
another editable source or a PDF collection. Render identity is owned by
[document schemas](document-schemas.md#native-print-sources), independently of
this transport packaging.

The browser runtime initially loads common TeX infrastructure and defers pinned
font groups until native access requires their bodies. The complete filesystem
namespace and exact file metadata remain available during discovery. Any access
to an omitted font body makes the whole attempt provisional, even if the engine
produces output: fetch and verify the required group, then restart with fresh
workers, source inputs and auxiliary files. At most three provisional attempts
precede a fourth attempt with the complete original inventory. This applies to
pdfTeX and to XeTeX with its PDF converter; optional unknown-file misses retain
their existing meaning. Only a completed, verified result may enter the
disposable requested-PDF cache. Deferral changes transfer timing, never font
selection, source rights or the pinned bytes.

Web readers keep their reading layout; their Print action generates from their
print page's selection without leaving the reader. Bundle render identity is owned by
[document schemas](document-schemas.md#native-print-sources). Neither confers
editorial approval nor certification of a physical printer's pagination or
duplex alignment; native recipes retain their separate profile and
exact-artifact review gates.

The act-history catalogue keeps a stage's legacy single `text_binding`,
`text_projection_path` and `text_binding_sha256` unchanged. A stage with authored
`text_bindings` retains that ordered ID array and adds equally ordered
`text_projections`, whose entries contain exactly `text_binding`,
`text_projection_path`, `text_binding_sha256` and the native binding's `title`.
Each path is `native-texts/<binding-slug>.json`; the catalogue's `native_texts`
index names each distinct payload once even when several stages use it.
No literal text enters the stage catalogue. The reader opens a separate lazy
disclosure for every descriptor and checks its own ID, hash, title, stage
membership, extent and literal-publication basis before displaying wording.
Ambiguous, duplicate, missing or mismatched descriptors fail visibly without
fetching an unowned route. Adding constituents neither preloads them nor joins
them into a complete book. `guidance/act-histories.md` owns their evidence and
partial-coverage requirements.

The fragments are the exception, and deliberately so. They live beside the
edition that owns them, at `src/sources/bibles/<edition>/chapters/`, because
that is where `index-bible` checks them for staleness and orphans. Copying them
into the data root as well would put the same verse text in the tree twice.

So the deploy copies, for each edition named in `bibles.json` and no other:

    src/sources/bibles/<edition>/chapters/  ->  <site>/<edition>/chapters/

Driving the copy from `bibles.json` rather than from the directory listing is
what keeps a licensed edition out of the site: an unpublishable edition is
absent from the manifest, so it is never copied, even if its fragments were
sitting in the tree. A deploy that walked `src/sources/bibles/` instead would
publish whatever it found.

`tools/public-alpha build` performs that assembly, into `data/` inside the
artifact, so the browser reaches the whole root through one `?data=` setting.
`tools/public-alpha verify` re-derives the same map and refuses the artifact if
it carries an edition the served `bibles.json` does not offer, or if a chapter
the structure files cite has no fragment beside it in the edition's own
numbering.

### Initial cold-product reconciliation — 2026-11-02

The first complete cold derivation exposed sixteen stale fields in the prior
reading-plan projection. Fourteen refusal messages now distinguish an absent
exact selection from a claim that the edition does not carry the text. The
World English Esther selection remains refused and reports the first existing
alias refusal. Judith 15:14 is now explicitly refused for King James, Revised
Version and World English: their retained chapter 15 ends at verse 13, and the
available alias tables supply no mapping for 15:14. This prevents a silently
partial reading. It does not assert that the wording is absent elsewhere or
invent a replacement address. Canonical texts, citations, ranges, reading
membership and alias tables were unchanged; the current mechanical output was
adopted after the retained chapter bounds and aliases were independently
checked. Establishing a new mapping or correcting an appointed citation still
requires its own source review. The predecessor projection remains in commit
`84c2f7e041af77230095987ae7eb86b0f4d2f92e`.

## Rights

Verse text is not the only rights-bearing payload. Composed propers, Ordinary
text, rubrics, translations, and other authored wording require their own
per-text and per-surface basis. Bare lectionary assignments and citations are
facts, and project-authored structure may be licensed as project work, but a
structure file does not become non-rights-bearing merely because it is JSON.
That is why publication filters must inspect every wording-bearing layer rather
than only Bible fragments.

Permission to *use* a text is not permission to *republish* it, and an
ecclesiastical imprimatur is not a copyright licence — it attests that a work
is free of doctrinal error and says nothing about who may copy it. An edition
becomes `publishable: true` on the strength of a licence from whoever holds the
copyright, recorded with the acknowledgement wording that licence requires.

## Adding a translation

1. Register the edition and its verse text in the source library, with rights.
2. Add it to `EDITIONS` in `tools/index-bible`, declaring `language`,
   `numbering`, `psalter`, `psalm_titles`, `rights`, and `publishable`.
3. `index-bible build` for its index and fragments; `index-bible manifest` to
   refresh the offered list.

Nothing else changes for an edition that prints the numbering it declares. No
page is rewritten, no existing fragment is touched, and no structure file is
regenerated. An edition whose own `verse-aliases.tsv` records departures is the
exception: its loci are carried under `edition_loci` and `refused`, so
`mass-propers structure` and `reading-plan structure` add them, and
`mass-propers structure --check` fails until they do.

## Adding a translation of the orations

1. Register the witness in the source library, with its rights, and record its
   `label` and any `caution` in the calendar's
   `src/sources/inventories/<calendar>-proper-translations-v1.toml`.
2. Add each rendering to its proper's `translations`, naming that `source_id`.
   A proper that already carries another witness's English keeps it; the two
   stand side by side and their disagreement is the thing worth having.
3. `mass-propers structure` to rewrite the structure files. The witness
   manifest and every translation's order fall out of that one pass.

The project's own translations are the one witness that names no `source_id`,
because the project is its own witness and a language holds at most one of
those. They still need a manifest row, and they need it more than any other
witness does: a `project-created` translation is *published*, and until its row
could be reached the only English on the site with no source behind it was also
the only English served with no caution. So the sidecar's `sources` table takes
a row keyed `source_id = ""`, and `mass-propers` reads it exactly as it reads a
named witness — the label it prints and the caution it renders come from that
row and are not invented by the tool. The postconciliar calendar's project-
created orations are labelled as the project's, cautioned as unreviewed and
non-liturgical; derive their current count from the inventory rather than this
guidance page.

`check-calendar-masses` refuses a `source_id` that resolves to no record in the
source library, in the propers and in the sidecar alike. An id that names
nothing is worse than none at all: it reads as provenance and answers nothing.

## Packed `.json.gz` transport, data-origin seam, and artifact budgets

All files tracked in Git remain uncompressed plaintext. Generated browser
products (`build/browser-data` / `.scratch/browser-data`) and the published
`build/public-alpha/site/browse/` tree use deterministic `.json.gz` packs
(`scripts/_gzip_packs.py`: `compresslevel=9`, `mtime=0`, OS byte `255`,
FNV-1a-32 UTF-8 bucket hashing) to keep the GitHub Pages artifact well within
static-hosting limits:

- **Browser baseline:** Clients must support native
  `DecompressionStream('gzip')` (Chrome 80+, Firefox 113+, Safari 16.4+, Node
  18+); no JS gunzip polyfill or uncompressed `native-tex` fallback ships.
- **Pack layout:** Top-level manifests (`bibles.json`,
  `structure/<family>/index.json`, `structure/act-history/<slice>.json`) remain
  plain `.json` and declare their pack transport metadata (`text_packs`,
  `edition_packs`, `apparatus_packs`, `book_packs`, `unit_packs`, `mass_packs`,
  `pack_mode`, `chapter_pack_mode`). Indexed Lectern and `?data=fixture` omit
  pack descriptors so browser models fall back transparently to single logical
  `.json` paths.
  - `paragraphs`: per-edition `structure/paragraphs/<edition>.json.gz` (7 packs).
  - `sources`: 512 hash buckets `structure/sources/text-packs/<000..511>.json.gz`,
    256 hash buckets `structure/sources/edition-packs/<000..255>.json.gz` (with
    repeated artifact metadata folded onto `artifacts[]`), and gzipped
    `catalogue/*.json.gz` shards. Within each text bucket, the writer orders
    entries by language and then passage ID so gzip can reuse nearby phrases.
    Readers still look up each passage by its ID.
  - `catena`: per-book `structure/catena/books/<NN-book>.json.gz` and 128
    textless apparatus buckets `structure/catena/apparatus-packs/<000..127>.json.gz`;
    canonical passage `text` is read from `sources`'s shared `text-packs` and
    cross-family referential integrity is verified by `tools/public-alpha verify`.
  - `act-history`: 64-bucket `code-of-canon-law/unit-packs/<00..63>.json.gz`
    (1-bucket packs for smaller slices) plus gzipped `catalogue.json.gz`,
    `stage-history.json.gz`, `units.json.gz`, `state/*.json.gz`,
    `station/*.json.gz`, `comparisons/*.json.gz`, `search/*.json.gz`, and
    `native-texts/*.json.gz`. `edition-cross-references.json` remains plain `.json`.
  - `propers`: 16-bucket `structure/propers/mass-packs/<cal>/<00..15>.json.gz`
    plus gzipped `<cal>.json.gz`, `reader/<cal>.json.gz`, `catalog/<cal>.json.gz`,
    and `search/<cal>.json.gz`.
  - **Bible chapters:** Canonical chapters remain untouched under
    `src/sources/bibles/<edition>/chapters/` in Git; `tools/public-alpha` packs
    offered editions per book into `browse/<edition>/books/<Book>.json.gz` and
    advertises `"chapter_pack_mode": "book-gzip"` in the served `browse/bibles.json`.
- **Data-origin seam:** `browser-core.js` resolves `window.TRIPTYCH_DATA_BASE_URL`
  or `<meta name="triptych-data-base">` (overridden by `?data=`) and sets
  `credentials: 'omit'` on cross-origin fetches; `native-tex.js` resolves
  `window.TRIPTYCH_DATA_ORIGIN` or `<meta name="triptych-data-origin">` so bulk
  read-only data can move to external object storage (e.g., Cloudflare R2) by
  configuration if the compacted corpus ever approaches hosting ceilings.
- **Hard budget gates:**
  - Tracked Git files: warn >= 25 MB, fail >= 45 MB (zero exceptions;
    `scripts/check_tracked_file_sizes.py`, wired into `make check-document-schemas`
    and `.github/workflows/repository-hygiene.yml`).
  - `release/browser-products.json`: warn >= 10 MB, fail >= 20 MB; total
    browser-product output files < 15,000 (`scripts/_browser_products.py`).
  - GitHub Pages site (`tools/public-alpha verify --deployment-target github-pages`
    and `.github/scripts/check-pages-artifact-budget.py` before upload):
    uncompressed warn >= 650 MB / fail >= 800 MB; compressed `tar.gz` warn >=
    400 MB / fail >= 600 MB; file count warn >= 12,000 / fail >= 20,000; single
    file warn >= 10 MB / fail >= 20 MB; `PUBLICATION-MANIFEST.json` and
    `SHA256SUMS` < 5 MB each.
  - All privacy, quarantine, and liturgical rights scanners decompress
    `.json.gz` payloads and `native-tex/source-packs/*.bin` before inspection.
