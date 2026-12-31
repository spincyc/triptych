# Register the sources the guide relies on

Make every source behind this guide permanent and findable, so that a reader or
a later author can go from a sentence to the exact words. That means the sources
of the passages in `research/source-pack.toml`, the books that establish the
appointed texts, and whatever settled a date or a right. Sources listed in
`research/scope.md` under "Read but not used" wait for a later library pass.

Read `guidance/liturgy/propers-three-documents.md` and `guidance/sources.md`. You own `research/source-bindings.toml`,
`research/source-dispositions.toml`, the `source_id` of each passage in the pack,
and the records you add under `src/sources/`.

## Register and bind

1. Look for an existing record first, under the author's other names and in the
   volumes that contain the work.
2. For a new one, work from the `retrievals.md` files in
   `build/tpt-runs/<RUN_ID>/artifacts/research-*/`. Check each hash and extent
   against the bytes. Keep lawful files of reasonable size. Otherwise record why
   the source is `remote`, `restricted` or `unavailable`; a source whose text may
   not be kept is still registered by identity and hash.
3. Bind each source, as below, with the fingerprint that
   `tools/source-library fingerprint <source_id>` prints.
4. Fill in `source_id` for each passage. Correct a locus or a misread word that
   the bytes settle. If a passage is not in its source at all, say so in `notes`.

```toml
schema = 2
record_type = "bindings"
document = "{proper}"

[[bindings]]
source_id = "<the most exact record: passage, artifact or edition>"
role = "direct-witness"
states = ["cataloged", "acquired", "inspected"]      # only what was done; "verified" also needs verified_on
context = "<what was read there, and what it supports or settles>"
source_fingerprint = "<sha256:...>"
loci = ["<place read>"]
```

`role` is one of `direct-witness` (an author the guide reports), `textual-control`,
`official-control` (the Missal, the rubrics or the calendar), `translation-control`,
`currentness-control`, `rights-control`, `context`, `reception`, `analogue`,
`bibliographic`, `corpus-boundary`, `negative-search` and `lead`.

## Say what each binding is for the shared commentary

Every binding needs at least one row in `research/source-dispositions.toml`.
Deferring a commentary passage is an ordinary outcome; the row is the queue for a
later pass.

```toml
schema = 1
contract = "proper-study-source-dispositions-v1"
document = "{proper}"
numbering = "vulgate"

[[sources]]
id = "<unique kebab-case key>"
binding_index = 1                  # counted from 1
binding_sha256 = "<from binding-digests>"
source_id = "<that binding's source_id>"
source_fingerprint = "<that binding's fingerprint>"
locus = "<the place read, in the author's own numbering>"
relationship = "direct-exegesis"   # or analogue, doctrinal-illumination, liturgical-commentary
disposition = "deferred"
reason = "<why>"
missing_criteria = ["<the check still needed>"]
scripture_extents = [{ token = "Gen", first_chapter = 1, first_verse = 3, last_chapter = 1, last_verse = 5 }]
```

| `disposition` | For | Fields that differ |
| --- | --- | --- |
| `deferred` | a commentary passage not yet ready for the shared corpus | as above; `scripture_extents` is the Scripture the author expounds, in Vulgate numbering, or `[]` with `"scripture-extent"` among the missing criteria |
| `rejected` | one that fails a criterion | as `deferred` |
| `admitted` | one already in the shared corpus, or whose extent, attribution, edition, wording, rights and date are all established | `passage_ids = ["passage...."]` in place of the last two fields; read `guidance/catena.md` before admitting a new one |
| `not-commentary` | a Missal, Bible, calendar or rights source | `relationship = "not-commentary"`, without the last two fields |
| `lead` | a catalogued work nobody has opened, bound with `role = "lead"` | `relationship = "lead"`, without fingerprint or the last two fields |

## Check

```sh
python3 scripts/_proper_study.py binding-digests --provider {provider} --document {proper}
tools/source-library validate --bindings src/{provider}/{proper}/research/source-bindings.toml
python3 scripts/_proper_study.py source-dispositions --mode source --provider {provider} --document {proper}
python3 scripts/_source_pack.py check --provider {provider} --document {proper} --phase research
```

After your last edit, run `tools/source-library validate` once for the whole
library. No other check of the whole repository belongs here: those run after the
documents are accepted.
