# Pipeline lane: the Catena data pipeline

Repo main `fa82dc30d`; the live site's manifest names the same revision. "Measured" means computed from the 73 book
packs, 128 apparatus packs and 73 scripture files served on :8700, a 12-of-512 sample of the text packs, or a small
local run. "Estimate" means extrapolated. No full build, `make` target or test suite was run.

## 1. Path from source to page

| Stage | Input | Code | Decides |
|---|---|---|---|
| Edges | `src/sources/commentary/fragment-loci.yaml` + 73 shards (92 MB, 94,280 rows) | `load_edges` `_catena.py:1100` | extent, `work_id`, `english_versions`, date override |
| Library | `src/sources/works/**`: 11,590 works, 16,151 editions, 16,976 artifacts read eagerly; segments and passages (114,493) on demand | `load_sources` `:973` | text, language, rights, translators |
| Author scope | `src/sources/inventories/author-standing-v1.toml` | `_catena_scope.Scope` | who may appear |
| Rows | all of the above | `fragments_for_book` `:2484` | order: undated last, then year, author, work, chapter, verse, id |
| Chapter membership | extents | `catena-model.js` `fragmentsOnChapter`, run once in node (`:3120`) | which chapters show a fragment |
| Leads | `passage-commentary-index.yaml` (562 rows) | `leads_for_book` `:2627` | works named but not held |
| Write | - | `_structure_files` `:3254`, `_emit` `:3049` | files below |
| Stage | git blob ids + producer code closure | `_browser_data.py build_family` | rebuild or skip, atomic swap |

- **Pairing** is authored, never inferred: `english_versions: [{passage_id, coverage: whole|excerpt, basis}]` on the
  non-English edge, checked by `_english_version_problems` `:1399`, which the build also runs.
- **Dates** come from the work's `composed` year or the edge's `text_date`; otherwise
  `composition_date_unestablished` is required (`_date_fields` `:644`, enforced in the build).
- **Rights**: the Rule 9 test (public domain, a redistributable licence, or a reviewed permission) is in
  `_passage_errors` `:1896`, reached only from `check`. The build does not apply it (finding 1).
- `_catena_audit.py`, `_catena_queue.py` and `tools/commentary-work-index` are research and accounting tools. They
  publish nothing. `_catena_aurea.py` is an offline extractor.

## 2. Published files (under `/browse/structure/`)

| Output | Files | Gzip | Expanded | Largest |
|---|---|---|---|---|
| `catena/index.json` (plain) | 1 | - | 91.5 KB | - |
| `catena/books/<NN-book>.json.gz` | 73 | 8.07 MB | 82.0 MB | Psalms 1.16 MB / 10.7 MB; Genesis 0.79 / 8.8 MB |
| `catena/apparatus-packs/<000..127>.json.gz` | 128 | 17.48 MB | 141.7 MB | 149 KB, average 137 KB |
| `catena/scripture/<NN-book>.json` (plain) | 73 | - | 0.49 MB | - |
| `sources/text-packs/<000..511>.json.gz` (`sources` family) | 512 | ~242 MB (estimate) | ~786 MB (estimate) | average 472 KB |
| `paragraphs/index.json` + 8 edition packs (guidance says 7) | 9 | 64 KB packs | - | index 22 KB |

94,280 fragments; 126,373 chapter placements; 9,833 fragments stand in more than one chapter; 1,334 chapters, all with
commentary and all with some English. Languages: en 45,644, la 33,393, grc 8,452, es 6,791. Leads 7,360; blocked 0.
The whole site is 8,989 files. **Budget correction to the common brief** (`release/pages-budget.toml`): uncompressed
warns at 650 MB and fails at 850 MB; compressed warns at 400 and fails at 600 MB; files warn at 12,000 and fail at
20,000. `.json.gz` files count almost fully against both byte limits. I did not measure the current site total.

### Shapes (real data, `...` marks a cut)

`catena/index.json`
```json
{"numbering":"vulgate","chapter_digits":3,"voices":["original","translation:en","translation:es","translation:la"],
 "texts":"structure/catena/text/","scripture":"structure/catena/scripture/",
 "apparatus_packs":{"schema":"triptych-hash-packs/v1","buckets":128,"prefix":"structure/catena/apparatus-packs/","suffix":".json.gz"},
 "text_packs":{"schema":"triptych-hash-packs/v1","buckets":512,"prefix":"structure/sources/text-packs/","suffix":".json.gz"},
 "book_packs":{"schema":"triptych-catena-book-packs/v1","prefix":"structure/catena/books/","suffix":".json.gz"},
 "canon":[{"token":"Gen","name":"Genesis","title":"The Book of Genesis","testament":"old","chapters":50,"last_chapter":50,"path":"01-gen"},"..."],
 "held":[{"token":"Tit","name":"Titus","chapters":3,"fragments":251,"path":"structure/catena/63-tit/","present":[1,2,3],
   "commentary_chapters":[{"chapter":1,"fragments":95,"english":44},"..."],"languages":["en","es","grc","la"]},"..."],
 "absences":{"work.augustine.epistolae-ad-galatas-expositio":[{"language":"en","finding":"in-copyright","reason":"..."}]}}
```
`texts` and each `path` are logical prefixes only; no such files are served.

`catena/books/30-bar.json.gz`: `{"schema":"triptych-catena-book-pack/v1","chapters":{"005":CHAPTER,...}}`, where CHAPTER is
```json
{"token":"Bar","name":"Baruch","chapter":5,"chapters":6,"numbering":"vulgate","text_prefix":"structure/catena/text/",
 "languages":["en","grc","la"],"blocked":[],"refusals":{},
 "leads":[{"author":"Albert the Great","date":"1280","title":"Commentarii in Baruch"}],
 "sources":{"1":{"work_id":"work.theodoret-of-cyrus.commentarius-in-ieremiam-baruch-et-lamentationes","author":"Theodoret of Cyrus",
   "work":"Commentarius in Ieremiam, Baruch et Lamentationes","date":430,"language":"grc","voice":"original","edition":"...",
   "edition_published":"...","translators":[],"container":"","rights":"licensed"}},
 "fragments":[{"id":"passage.theodoret-of-cyrus....2026-sophia-scriptura-pg81-greek.105-2","source":"1","locator":"105.2",
   "review":"verified","text_words":55,"extent":{"token":"Bar","first_chapter":5,"first_verse":1,"last_chapter":5,"last_verse":2},
   "english_versions":[{"passage_id":"passage.theodoret-of-cyrus....2026-sophia-scriptura-claude.105-2","coverage":"whole","basis":"..."}]}]}
```
Optional: `additional_extents` on a fragment (10,299); on a source, `composition_date_status: "unestablished"` with
`composition_date_basis`, always beside `date: null`. `sources` keys are ordinals local to one chapter, not stable ids.

`catena/apparatus-packs/044.json.gz`: `{passage_id: entry}`, bucket = FNV-1a-32(id) mod 128
```json
{"id":"passage....105-2","basis":"Expounds Jerusalem putting off mourning garments (5:1) ...","date_basis":"...","acknowledgement":"...",
 "source_record":{"edition_id":"...","artifact_id":"...","artifact_sha256":"0f30...","segment_id":"...","physical_line_ranges":[[365,365]]}}
```
Optional: `acknowledgement` (82,116 rows), `text_structure` (23,705), `snippets` (12). It must never carry `text`.

`sources/text-packs/NNN.json.gz`: `{passage_id: {id, locus, source, language, text, artifact_id, artifact_type, rights,
rights_basis, edition_id, edition_path, work_id}}`, bucket mod 512.

`catena/scripture/30-bar.json`
```json
{"schema":"triptych-catena-scripture/v1","token":"Bar","chapters":{"1":{"ref":"Baruch 1","book":"Baruch","token":"Bar","numbering":"vulgate",
 "loci":{"vulgate":[{"chapter":1,"first":1,"last":22}],"hebrew":["..."],"hebrew-unnumbered-titles":["..."]},"unresolved":null}}}
```
Optional: `edition_loci`, `refused`, `canonical_bounds` (Psalms).

`paragraphs/douay-rheims.json.gz`: `{"01-gen/001":{"edition":"douay-rheims","token":"Gen","chapter":1,"breaks":{"3":"projected",...}}}`

## 3. Findings

### 1. MAJOR - The build silently drops or mislabels commentary, and deployment never runs the check that would notice
Evidence, from the test suite's own fixture in a temp root. Every case exits as a successful build:

| Fault introduced | Result |
|---|---|
| TOML typo in `author-standing-v1.toml` | 0 fragments |
| One author's name changed in that registry | that author's fragments gone |
| Unreadable `work.toml` | that work's fragments gone |
| Unreadable `artifact.toml` | published with `rights: ""` and no artifact id |
| Artifact marked `restricted` | row still written, `rights: "restricted"` |

- Causes: `if not scope.allowed_work(work_id): continue` (`:2532`); `scope.errors` never read in `_structure_files`
  (`:3310`), although `_reader_commentary_products._scope` does raise on it; `controlling_artifact(...) or {}` (`:2539`);
  no Rule 9 test in the build.
- `check-catena` refuses all of these, but it is absent from `DEPLOYMENT_SOURCE_MEMBERS` (Makefile) and from every
  workflow. `check-commentator-inventories`, which validates the registry, is absent too.
- What still protects the site: `sources` withholds restricted text, and `public-alpha verify` fails if no apparatus
  exists or a listed passage has no text. A *partial* drop passes both. Renaming "Cornelius a Lapide" in the registry
  would remove 45,907 fragments, 49% of the corpus, from a green deployment (inference from the fixture result).
- Rule gap: `source-reader` accepts any `licensed` artifact; only `check-catena` requires a redistributable licence.
- State today is sound: 94,280 edges, 94,280 published, no duplicates, no differences.
- **Fix (S):** in `_structure_files`, raise on `scope.errors`, on any edge whose work is out of scope, and on a missing
  or non-publishable artifact. Move the Rule 9 test into one function used by `_passage_errors` and the build. Assert
  published ids equal edge ids. Add `check-catena` to `DEPLOYMENT_SOURCE_MEMBERS`.

### 2. MAJOR - Opening one short fragment downloads about 0.6 MB
- Average text pack 472 KB plus average apparatus pack 137 KB, for a fragment that is often a few hundred words.
  Hashing by id scatters a chapter's fragments, so each further fragment usually costs another pair. Genesis 1 has
  2,393 fragments, 1,540 of them English, so reading it through would touch nearly every pack.
- **Fix now (S):** more buckets. Measured by re-bucketing: text 512 -> 2,048 gives 75 KB packs, about +16 MB, +1,536
  files; apparatus 128 -> 512 gives 46 KB packs, +6.2 MB, +384 files. An open drops to about 120 KB. The browser reads
  bucket counts from the descriptor. Change `TEXT_PACK_BUCKETS` (`tools/source-reader:174`) and
  `SOURCES_TEXT_PACK_BUCKETS` (`_catena.py:2962`) together; verify refuses a mismatch.
- **Better for continuous reading (M):** per-chapter English text packs. Estimate 1,334 files and ~105 MB, because
  multi-chapter fragments repeat (factor 1.81). Measure the site total first.

### 3. MAJOR - Every chapter visit downloads and parses the whole book
- Psalm 1 costs 1.16 MB gzip and 10.7 MB of JSON; Genesis 40 costs 0.79 MB and 8.8 MB. The median chapter alone is
  6.4 KB gzip; the largest, Genesis 1, is 82 KB. `guidance/web-data.md` still describes the old chapter-sized cost.
- Fix: section 4(a).

### 4. MAJOR - More than half the corpus has no date, mostly for one author
- 50,450 of 94,280 fragments (53.5%) are undated; 45,907 are Cornelius a Lapide, across 73 of the 150 undated works.
  Undated texts form a separate section by a recorded decision (Rule 7), so this is a data gap, not a sorting bug.
- **Fix (M, research):** review composition dates for those 73 works first. Do not substitute death or reprint years;
  Rule 7 forbids it.

### 5. MINOR - "Works not held" are never in date order
- Lead dates are strings (`"1280"`), but `leads_for_book` sorts by date only when it is an `int` (`:2668`). All 7,360
  leads fall to the same key. All 560 chapters with more than one lead are out of date order. Genesis 1 begins Alcuin
  804, Ambrose 397, Augustine 430.
- These years are author-death metadata, so the page must not present them as composition dates.
- **Fix (S):** parse the year in the sort key, and fold "Basil of Caesarea" with "Basil the Great" through the registry.

### 6. MINOR for the build, important for any index - One person appears under several names
- 53 author strings are 49 people: Origen has three forms, Bede two, Athanasius two. "Origen of Alexandria, under whose
  name the fragments are printed" is an attribution caution and must survive as one.
- **Fix (S):** emit `person_id` from `_standing.Registry.for_name`; every one of the 53 strings resolves today.

### 7. MINOR - Machine translation is recorded only in free text
- 39,966 of 43,748 English translations (91%), and 3,948 of 6,791 Spanish texts, name Claude, ChatGPT or similar in
  `translators` or `edition`. All 39,966 carry `review: "verified"`, which describes the transcription, not the translation.
- Consequence: a filter, author index or search result cannot reliably say "machine translation".
- **Fix (S-M):** a declared edition field, emitted as `translation_kind`, not a name match in the browser.

### 8. MINOR - `check-catena-structure` compares the build with itself
- It first builds `browser-data-catena`, then regenerates and compares the same directory. That proves determinism only,
  at the cost of a second full derivation. Its comments (12,049 tracked files, 348 s) and its advice to "commit the
  result" predate generated data leaving Git. The same applies to `check-catena-paragraphs`.
- **Fix (S):** replace it with invariants on the built output: ids, counts, rights values, every link resolves.

### 9. MINOR - Avoidable build cost
- `fragments_for_book` scans all 94,280 edges once per book: about 49 CPU s in total (measured rate, extrapolated).
  Group edges by token once (S).
- TOML parsing of passages was about 70% of a profiled 1,006-fragment book. Every row, with text, stays in memory until
  the last book is done.
- Any edit under `src/sources/works` rebuilds the family, though only 349 works appear in it.

**Sound, keep:** placement (0 wrong, 0 missing over 126,373); pairing (47,300 links, every target published; 3,770 of
48,636 non-English fragments unlinked); byte-reproducible packs (73 of 73 re-compressed identically here); atomic stage
swap; complete code closure in the fingerprint; one chapter-membership rule shared with the page; no prose in spines.

## 4. Adding outputs

Rules common to all four:
- Extend `_structure_files`; it already holds rows, text and membership. A new family would repeat the library load and
  passage parsing, and must also be added to `BROWSER_DATA_FAMILIES`, `FAMILIES`, the "thirteen families" test and guidance.
- Code edits and new files under `src/sources/commentary` invalidate the fingerprint automatically. Any other input must
  be named in the family's `input_files`.
- Write only `.json` or `.json.gz` under `structure/catena/`; `_scan_prefix` rejects anything else.
- `_reader_commentary_products.build_catalog` (`:82-102`) treats any unknown file as a plain chapter. A new directory
  crashes it unless skipped there, and each new index descriptor must be popped at `:85`, or the terminal reader will
  look for packs it does not have.
- `public-alpha verify` parses every structure file. Do not put a `token` string and a `loci` object in one record
  unless they are real Scripture loci.
- Update `guidance/web-data.md` (pack layout) and `test_catena.py:1650` (pinned descriptors).

| | (a) Chapter shards | (b) Author/work index | (c) English search | (d) Permalink |
|---|---|---|---|---|
| Extend | `book_chapters[padded] =` (`:3401`): write `chapters/<NN-book>/<CCC>.json.gz` | after the book loop, from `rows` and `standing` | where `carried["text"]` is in hand (`:3345`), behind a flag so `build_catalog` skips it | `bucket_map[identifier]` (`:3351`): add `at: [["Gen",1],...]` after membership is known |
| Files | 1,334, replacing 73 | 1; optional 349 per-work lists | about 256 term shards + document table | 0 |
| Size (gzip) | 9.07 MB, replacing 8.07 | 40 KB (204 KB raw); lists 1.1 MB | ~11 MB document-level + ~1 MB table; ~60 MB with word positions | +0.52 MB |
| Browser | `chapterTarget` + new descriptor | new view | new view | `#fragment=<id>` -> bucket -> `at` -> chapter |
| Fails if careless | pack tests in `test_catena*.py`; `test_catena_production.py:10898-10975` | author totals double-count multi-chapter fragments | **no existing check covers its rights** | tests that compare apparatus entries |
| Size of work | M | S-M | L | S |

Basis: (a), (b) and (d) were measured by building the outputs from published data. (c) is scaled from 1,705 English
fragments, about 217 distinct words each and ~10 million postings in all.

- **(a)** Replace the book packs; do not ship both.
- **(b)** Key by `person_id`; keep the attribution caution, `date: null` and translation kind.
- **(c)** Do document-level AND search first, sharded by term hash, common words dropped. Phrases can be confirmed from
  the text only after finding 2 is fixed; at 472 KB a candidate it is unusable. Admit only rows that pass the shared
  Rule 9 function, label machine translations, and state that coverage is English only.
- **(d)** 94,280 separate files would break the 20,000-file limit. Ids average 90 characters. Of 44 ids in the 1 August
  fixture, 34 still resolve; the 10 gone include four Luther passages. Add a retired-id list so an old link explains
  itself, and a check that no published id disappears without a row.

## 5. Regenerating only the catena family

```sh
cd .
S=$PWD/.scratch/browser-data
TRIPTYCH_BROWSER_DATA_ROOT=$S make browser-data-catena                          # fingerprinted; skips if current
python3 -B scripts/_browser_data.py build --family catena --out "$S" --force    # same stage, always rebuilds
python3 -B scripts/_catena.py structure --out "$S"                              # direct, no stamp, no atomic swap
python3 -B scripts/_browser_data.py build --family sources --out "$S"           # needed if text buckets change
```
To view it on :8700, copy `$S/structure/catena` to `<repo>/.scratch/overlay/browse/structure/catena`.

- Measured under load: library load 13 CPU s (33 s wall); Titus, 240 fragments, 0.65 CPU s; edge YAML about 0.27 CPU s
  per MB; Bible readers 2.4 CPU s.
- **Estimate for the full family: 6-8 CPU minutes, single process, roughly 15-25 minutes wall at today's load.** Peak
  memory was not measured; expect several GB. I did not estimate `sources`.
- There is no single-book option. Adding `--book TOKEN` (S), refused without `--out`, would make iteration practical:
  most of a slice's time is the library load.

## 6. Tests

- Generator: `test_catena`, `_projection`, `_scripture`, `_rights`, `_undated`, `_scope`, `_aurea`, `_linkage`.
- Page over generated data: `test_catena_production` (418 tests), `_passage_readers`, `_snippets_reader`, `_undated_readers`.
- Terminal reader: `test_reader_commentary_products`, `test_lectern`.
- Transport and stage: `test_gzip_packs`, `test_source_reader_packs`, `test_public_alpha_packs`, `test_browser_data`.
- Accounting: `test_catena_audit`, `test_catena_queue`, `test_coverage`.
- Missing: a test that the *build* refuses each fault in finding 1; one that leads sort by year.

Run one with `python3 -B -m unittest tools.tests.test_catena`.

## 7. Not checked
Truth of attributions, dates or translations; page behaviour; `sources` internals beyond the pack writer and
readability rule; full-build time and memory; total site size; the test suite. I skimmed the acquisition queue and the
non-discovery verbs of `commentary-work-index`, since they publish nothing.
