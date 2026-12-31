# Generation Metadata

For anyone who edits a publication's `generation-metadata.tex`, or commits a
change to a publication's source files. The record says what produced a
document and what state the project was in; the revision stamp says when its
text last changed. [The editorial standard](../editorial.md) requires both.

## The record

Every canonical publication keeps `generation-metadata.tex` beside `main.tex`
and imports it exactly once, at the terminal display point. Its first active
declaration is one

    \AIGenerationProvenance{workflow-id}{workflow-version}{workflow-digest}{run-id}{seed-commit}{install-commit}

followed by one or more `\AIModelContribution` declarations. Together these
are the complete tracked audit record. They typeset nothing, so adding them
leaves a document's PDF byte-identical.

A profile may let a companion that is derived mechanically, with no prose of
its own, declare `\AIInheritedGenerationMetadata` from one named canonical
source. The companion still displays its own revision stamp once.

### Provenance fields

Each of the six fields is a value or the literal `unknown`, which records that
the fact could not be recovered. Write a digest, run id or commit only when
you read it from the run or from the repository's own history, and never carry
a digest, run id or seed commit without the workflow it belongs to.

- The **run id** is the engine's deterministic hash of workflow, version, seed
  commit and normalized arguments. It identifies a run. Nothing that
  identifies a session, host, user or machine path may enter the record.
- The **seed commit** is the commit the run was pinned to when it was seeded.
  It is never rechecked against `HEAD`.
- The **install commit** is where the produced artifact entered the tree. It
  and the seed commit are different facts; infer neither from the other.

Comparing the record with what the project declares now is advisory display. It
never blocks a build, check or release, and it gives no authority to rebuild,
reinstall or review again. Whether research has gone stale is a different
question, owned by [`staleness.md`](../staleness.md). A document that records
no origin is shown no comparison.

### Model contributions

Reproduce every exposed model identifier, qualifier and client or runtime fact
verbatim. Name a component that was not exposed as unavailable, specifically,
and never guess it. The same standard applies to every provider. Declare
separate contributions when the model, qualifiers or material runtime differ,
keep contributions with the same model and qualifiers adjacent, and never
repeat an exact declaration.

## Revision timestamp

Each edition's "Last revised (UTC)" stamp is derived from Git, never
hand-written or declared in a canonical source. It is the greatest author
time, in whole-second UTC, of the commits that changed a file in the edition's
source closure: the provider-tree files its entrypoint reaches through
`\input` and `\include`, with macro-built paths expanded, their literal
artwork, and the publication's declared generator data. An assembled
projection contributes its canonical content and generator dependencies, and
only to an edition that includes it; a saved generated copy contributes
nothing.

Shared `src/common/` typesetting, `generation-metadata.tex` and the history of
a generated document-type entrypoint lie outside the closure. A change to a
template, the preamble or the contribution log therefore revises no edition. A
change to a section, a leaf format file, a projection's content inputs or
content-bearing material shared within a provider does. Each edition of a leaf
has its own stamp, so a homily that reads none of a changed chronology page
keeps its date. Author time survives cherry-pick and rebase, so integrating a
commit does not move the stamp.

`scripts/_edition_revision.py` is the single implementation, and its module
text states the closure exactly. The PDF's line and `ModDate`, the native print
bundle, the web reader, the document library and the metadata gate all take
the value from it. The untracked discovery index under `build/corpus-index/`
may keep a derived copy so that opening the catalogue does not replay every
history; [web data](../web-data.md#local-discovery-index-and-ordinary-indexed-reading)
owns that contract, and the index is never a second authority.

### Commits that revise no text

A commit that changes closure files without revising any edition's text must
carry the trailer `Edition-Revision: none`; the derivation then looks past it
to the next older commit.

- Use it for a mechanical refactor that moves authored text byte for byte
  between files, or for a change confined to generated skeletons or shared
  templates.
- Never use it for a commit that changes any edition's wording, or that
  regenerates a page the reader sees from changed data, such as a chronology
  page.
- Split a commit that mixes the two.

`none` is the trailer's only value, and any other fails the derivation. The
derivation also reads the marked commit's pre-image in the edition's leaf, so
that text moved into a new file keeps the date of its last real revision.

### Without usable history

The value is never guessed. A shallow clone, or a tree that is not a Git work
tree, fails the build with a request for full history, and CI checks out
complete history for the jobs that render stamps. An edition built while a
closure file is untracked or differs from `HEAD` is stamped with the build's
UTC time, and every rendering prints `<time> (uncommitted sources)`. The
metadata gate refuses such a PDF once the sources are committed, and refuses a
committed-looking PDF while they are not.

## What the reader sees

The rendered publication displays the revision stamp once, without a
standalone `Generation Metadata` or `AI Generation Metadata` heading. It does
not display model identity, qualifiers, effort, agent instances, client or
runtime records, contribution counts, workflow digest, run, seed or install
records, or any other production history. No PDF or web edition publishes
prompts, process narration, machine or session data, or a chronological ledger
of agents. Audit detail that is safe and needed for reproducibility stays in
the tracked declarations or the owning research and production records.

## What the gates refuse

The source gate refuses a revision timestamp declared in a canonical source or
written by hand; missing, duplicated, misplaced or malformed provenance;
provenance fields without their workflow; exact duplicate contributions;
generic model labels that name only a family; missing exposed qualifiers;
invalid inheritance; and handwritten display substitutes.

The rendered check applies to the surface actually produced. A PDF needs title
and subject metadata and a `ModDate` equal to the derived revision, with no
automatic creation date or trailer ID. Every reader surface shows the revision
once and omits the internal records named above. The check does not scan for
the workflow id and version as bare strings, because they are an ordinary word
and a small integer. It does not make a PDF a prerequisite of a source or web
release.
