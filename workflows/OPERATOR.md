# TPT Workflow Engine — Operator Documentation

## New proper studies: `proper-study`

New and substantially revised proper guides use `tools/tpt proper-study`, the
schema-2 successor for both the 1962 and postconciliar Roman Rite collections.
It produces the expansive study, concise `-synthesis` companion and standalone
`-homily` from one canonical owner. The old `proper` and `proper-finish` were
retired on 2026-11-04, with the `pdf/` install tree their publication gates
required. Each definition declares `retired`, naming `proper-study` as its
successor: the engine refuses to seed it, and a run it already started keeps
`status`, `replay` and `debt`. The definitions and their `propers/` fragments
stay byte-for-byte as frozen records of those runs, so their PDF install
stages and gates are history, not instructions. The current three-document contract
preserves the established first four pages for the concise companion when
printed, while its remaining argument and the expansive study follow their
distinct roles. Read
`guidance/liturgy/propers-three-documents.md` for the owning standard. The
`proper-study` workflow is at version 26. Its current path publishes source
and reader editions; optional print rendering is separate. The version
paragraphs below retain the contracts of earlier runs.

The driver grammar is unchanged:

```sh
tools/tpt proper-study <canonical-proper-id> seed --provider gpt
tools/tpt proper-study <canonical-proper-id> advance <run-id> --run-gate
tools/tpt proper-study <canonical-proper-id> advance <run-id> --result <result.json>
```

For a dated request, add `--date YYYY-MM-DD`. `--audience "adult parish assembly"`
states the default homily audience; `--research-handoff <repo-relative-path>`
can supply a preliminary source dossier. These arguments are pinned into the
run and every packet; a handoff supplies leads, never inherited verification.
The 1962 and postconciliar targets always run separately, with their own
calendar, texts and interpretation records. No import from the other family
or another governing edition is allowed.

The printed packet chooses which advance command is valid. Use full IDs for
new leaves; the scope gate checks exact provider authorization before research.
Postconciliar discovery validates registry-fixed formula slugs and the selected
edition-locale for `PC-S` Proper-of-Time, `PC-R` General Calendar replacement
and `PC-G` General Calendar solemnity targets. Scope permits an authorized new
target before context creates its source owner. `PC-R` and `PC-G` chronology
then requires one exact adopted edition disposition and its registry-fixed,
same-edition owner. All Souls requires one complete adopted expansion; mixed or
partial shapes fail closed. Other postconciliar families require an explicit
registry resolver rather than a grammar-only pass.

### Current source and reader path: version 26

Version 24 runs nothing that covers the repository until the study, its concise
companion and its homily have all passed cold review. Before then every check
reads this leaf and the records it names. Source registration used to run
`make check-sources` and build the source projection twice, and
`research-preflight` built it a third time, each at the cost of minutes of CPU
and gigabytes of memory, and again whenever a review sent work back to research.

| When | Checks |
| --- | --- |
| Before the homily is accepted | This leaf's records, bindings, dispositions and preflights; one whole-library `tools/source-library validate` at the end of source registration; the trial web conversion before study review |
| `artifact-gates`, after it is accepted | The strict source projection, once |
| Once per push, for every accepted guide it carries | The inventory refreshes, `make prepare-browser-data`, `make check-sources`, and the deployment gates in `AGENTS.md` |

The trial conversion stays early because it judges the writing: it takes half a
minute, and a study the converter refuses would otherwise pass three reviews
first. The operator owes the last row and may hold several accepted guides for
it. A v23 run cannot continue under v24; finish it on its own branch.

Version 25 only corrects the installer's wording: the browser data comes from
the Make targets that replaced `tools/browser-products`. No stage, check or
route differs from version 24, and a v24 run finishes on its own branch.

Version 26 changes where a refused strict projection goes. The projection reads
every record in the library, so what it refuses is often outside the guide: a
Git-ignored source file this checkout lacks, or another guide's record. Versions
24 and 25 sent every refusal to `research`, which reopened all four accepted
reviews. It now returns to `build-artifacts`, one stage back, whose worker finds
the cause, and the gate runs again. The reviewed-inputs check at the same gate is
unchanged: a repair that alters evidence the reviews sealed still goes to
`research`. A v24 or v25 run keeps its old route, so its operator should run
`tools/tpt source-reader structure --strict` before advancing `artifact-gates`,
and advance only when it exits 0.

Version 23 narrows `research-review` and `web-review` seals to
`proper-study-v6` (leaf-local evidence, cited chronology sources, admitted
Catena edge records, and leaf content/evidence identities — excluding global
toolchain scripts, `Makefile`, unrelated language-chrome entries, and
unrelated Catena book shards) and scopes `publication-gates` strictly to the
leaf (`three-document-publication`, `public-alpha check --provider/--document`,
`document-library check --provider/--document`, and `web-edition check --leaf`).
Historical version 22 runs remain valid archived records.

The sequence is context, research, reusable source registration, cold research
review, expansive study and cold review, concise study and cold review, homily
and cold review, source/schema gates, canonical web conversion and cold review,
reader installation, and terminal publication gates:

```text
scope-gate -> resolve-context -> research -> source-registration
  -> research-preflight -> research-review
  -> author-study -> study-preflight -> study-review
  -> derive-synthesis -> synthesis-preflight -> synthesis-review
  -> derive-homily -> homily-preflight -> homily-review
  -> build-artifacts -> artifact-gates
  -> generate-web -> web-review -> install-publication
  -> publication-gates -> ACCEPTED
```

Every author stage runs at `high`; every review at `xhigh`. Dispatch each as a
new worker with no authoring conversation history, exactly the compiled packet
and its result destination. Never prefill a PASS from preparatory work or use
an author as the cold reviewer of that work. Follow each packet's repair route;
the linear diagram shows the passing path, not permission to bypass a loop.

Version 22 makes the workflow language-aware without changing an English
run's work. At seed, the engine derives the run's `language` argument from the
identity: `python3 scripts/_proper_study.py language --document {proper}`
reads the edition-locale through `release/site-languages.toml` and returns
`en-US` or `es-US`. The argument is never passed. `seed --language` is
refused, and the derived tag is part of the run id and every packet header.
The scope gate re-derives it and refuses a run whose tag no longer matches.

For es-US, the same stages compile with the Spanish fragments that the
pipeline attaches through `fragments_when`. The study, synthesis and homily
preflights add `spanish-verb-forms`, `english-leakage`, `citation-format` and
`quotation-sources`, which pass English with "not applicable".

A non-default-language review seal also records what the language table
decides for the identity: its tag, the language's site prefix, its
edition-locale and its default-language counterpart. The table's chrome
strings and the reader's code are not sealed, so a site label correction
never reopens a review. Research must write `research/renderings.toml`. From content onward,
the gates hold the leaf's section architecture to its default-language
counterpart's. The catalog row goes to the language's own catalog
(`es/library/novus-ordo-liturgy.md`).

A `--research-handoff` dossier that carries the generated block of
`python3 scripts/_proper_study.py handoff` must match the counterpart's
records as they now stand. Regenerate it before seeding if they have moved.

The rules are in
[Published text in Spanish](../guidance/liturgy/postconciliar-propers.md#published-text-in-spanish-es-us).
The first runs are seeded as:

```sh
tools/tpt proper-study liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-b \
  seed --provider claude --date 2026-11-29 \
  --audience "asamblea parroquial hispana de adultos en los Estados Unidos" \
  --research-handoff workflows/handoffs/spanish-advent-2026-12-12/pc-s01.md
```

An English run's packets differ from version 21 only in the version, the
digest and the `language` argument.

Version 21 adds `section-references` to the study, synthesis and homily
preflights. The propers format leaves every section unnumbered, so a `\ref`
prints an empty number in print and a heading count or a bare label on the
web page; a study names a section in words. The check binds leaves that state
`proper-study` v21 or later, so earlier publications stay valid until their
next revision. A cold web review of the Claude postconciliar Fourth Sunday of
Advent found four such references after every other check had passed, and its
repair reopened the study, both companions and every later review
([production record](reviews/claude-pc-s04-production-2026-12-07/CYCLES.md)).

Version 21 also makes `orientation-v4` the presentation new runs declare and
the preflights and research gate require (`--require-orientation-v4`). It keeps
v3's rows, order and sealed evidence and changes only what the reader sees on
the Scriptural Date and Location page: book names without a stray period, plain
locators, written-out source names, and no production vocabulary
([Scripture chronology §14.1](../guidance/scripture-chronology.md#141-the-propers-wired)). Published
v1, v2 and v3 leaves keep regenerating their own bytes until a revision moves
them; moving another provider's leaf needs that provider's authority.

Version 20 directs authors and cold reviewers to the revision guidance tried
on the First Sunday of Advent. The shared packet also directs research to the
appointments of the particular 1962 Mass across the liturgical year. The
[Advent production record](reviews/gpt-1962-01-advent-2026-11-29/CYCLES.md)
documents the trial under version 19.

Version 19 separates the research projection from aggregate publication
products. Source registration generates and checks the strict ordinary working
source-reader projection and runs the source audits. Its preflight repeats the
strict projection check. The complete browser descriptor is recorded and checked
at installation, after all output declarations and release records exist.
Version 18's registration instruction asked the web-editions producer to read
an unfinished scaffold before those later stages could create its inputs.
Do not invent release placeholders or partial descriptors to cross that boundary.
The complete publication checks remain mandatory. Active version-18 runs must
be reseeded; their recorded work supplies evidence, never inherited acceptance.

Version 18 aligns authoring packets with the single-source schema and reader
contracts. Proper regions place components by key; their paths and membership
stay in `proper-components.toml`. Publication identities, output IDs and labels,
and release IDs and owning catalogs are derived rather than copied into records.
Component contract pins remain explicit. Revision timestamps come from Git;
authors record provenance and contributions without writing timestamp declarations.
All three outputs have readers under one leaf's web declaration. The canonical
conversion receives the workflow's cold web review; companions are converter-verified
unless their own inspection is recorded. Active version-17 runs must be reseeded;
historical terminal records retain their original identities.

Before dispatching `generate-web`, the coordinator commits the reviewed source
and evidence checkpoint. Workers check all three edition revisions with
`scripts/_edition_revision.py show --json` and require `uncommitted: false`;
they have no commit authority. Dirty source closures receive the conversion's
current time, so their web bytes cannot be compared across later conversions.
Keep the checkpoint stable through web review and publication, and repeat the
checkpoint and review after a source repair.

Recording a completed web inspection does not change its own source seal.
Source identities project only `inspected`, `inspected_by` and `inspection` out
of the leaf's web declaration and its recognized companion inspection tables.
The declaration's `reviewed` date, eligibility, constructs, contents and withdrawal
remain sealed, as do actual source and converted reader bytes. The full original
declaration still passes its owning validator.

Version 17 starts every leaf from a document type (the convention is owned by
`guidance/document-schemas.md`). Authors write section files and the
`publication.toml` `[document]` declaration; `tools/tpt document-types refresh`
writes `main.tex`, `synthesis.tex`, `homily.tex` and the Scriptural Date and
Location page from that declaration and the leaf's chronology record. No stage
writes date-location prose. The study, synthesis and homily preflights and the
artifact gates run `document-types refresh --check`; reviews do not review the
generated page as prose. A run seeded against version 16 fails closed.

Version 16 adopts the source-first publication contract in
`guidance/document-schemas.md`. The existing `build-artifacts` name now means
source and schema validation. Its `artifact-gates` successor goes directly to
`generate-web`: no PDF is built or installed, no `visual-review` stage runs,
and no visual PASS is fabricated to fill the removed stage. Fixed-page rules
remain in the print profiles and apply when that edition is rendered.

Current `scripts/_proper_study.py check` commands explicitly pass `--mode source`.
They validate the declared kind, source roles, edition entrypoints and contracts,
run the owning source/content gates, and bind full source, evidence, render and
output identities. The engine's dispatch, accepted-result and final-acceptance
checks use the same source mode. Seals record `mode = "source"`, and the
publication result records `publication_mode` separately from print behavior.
`research/artifacts.json` remains a legacy print receipt; it is not created or
renewed as a substitute source approval. `research/web-artifact.json` remains a
generated Markdown receipt, not acceptance.

Review findings return to their evidence, study, concise, homily or publication
owner. An upstream source repair invalidates the affected review and downstream
work. Changed web output returns to conversion/review. The engine seals actual
inputs in its hashed dispatch packet and accepted result; a reviewer cannot
supply or refresh that seal. Research review keeps the `proper-study-v5`
contract, including chronology computation, source admission, source-record
ancestry, canonical edges and declared external owners. In source mode the
evidence closure binds exact metadata and witness hashes without implicitly
hydrating binary evidence. Image inspection or other witness use still requires
the exact payload and the source profile's real check.

The web review additionally binds the full typed content/evidence/render/output
identities and exact generated Markdown. Publication gates verify the current
source and reader identities, authorization, release records and family catalog.
They do not compare or require installed PDFs. Global source-projection and
release concerns remain checked, while document-specific checks stay scoped to
the owner. `document-library check --document` and `web-edition check --leaf`
read only the owner's own leaf (and a leaf it inherits provenance from), so an
unfinished guide beside it cannot fail them. These are currentness checks
against their declared inputs, not a new scholarly review or a clearance of
inherited chronology/currentness findings.

Two driver practices hold for every source-and-reader run. Run every stage,
gate and worker with `PYTHONDONTWRITEBYTECODE=1`, the workspace
`TRIPTYCH_BROWSER_DATA_ROOT`, and Python with the pinned Markdown first on
`PATH`. Install the pinned Python dependencies outside the checkout before
seeding. A package installed in a checkout-local scratch directory can enter
the chronology computation seal and the list of inputs for native print. The web probes refuse an unpinned Markdown, and a bytecode cache
written under `src/` counts as a browser-product input. No stage builds a PDF,
but the Pages `print-compile` job typesets every admitted edition, the new
leaf's three included, and deploy waits on it. Before pushing, compile them
with `tools/native-print-compile prepare --only publication:<provider>/<output>`
(one `--only` per output) and `compile`.

Print one selected edition with `tools/print-document`, as described in
`docs/printing.md`, or use the separate manual print CI path. Browser printing
flows the reader page; it does not reproduce the exact fixed layout of a prior
PDF. Historical fixed-layout downloads, where offered, are independently
verified archive deliveries. None renews source review or old render approval.

Complete reusable pipeline changes and checks before seeding a real run. A run
remains bound to its workflow version and digest. An active older run fails
closed against a changed definition; seed a new run rather than migrating or
restamping its reports. Historical terminal status and saved-packet integrity
replay remain available with their original identity and `deterministic: null`.

### Historical proper-study print path: through version 15

The following receipt behavior and version narratives describe earlier print
runs. They do not add PDF stages or approvals to the current source path. Omitting `--mode`
from the standalone `_proper_study.py` CLI, or passing `--mode print`, retains
the historical exact-PDF checks; every current engine invocation opts into
source mode explicitly.

`research/artifacts.json` is print receipt schema 2 from 2026-09-23. Schema 1
also digested each edition's TeX `.log`, which contains build time and absolute
paths. Schema 2 binds PDFs, render inputs and physical-page `.aux` graphs; its
gates still read logs for settled references. A print gate refuses schema 1 and
prints the `snapshot` command. A historical visual-review seal embeds that
receipt; an old print approval cannot be reused for changed bytes.

The historical research seal contracts remain distinct. `proper-study-v3`
requires canonical chronology records and computation/registry identity;
`proper-study-v4` adds what that computation reads and cites; `proper-study-v5`,
introduced in version 15, adds source-admission evidence. Source mode does not
rewrite these historical seals or their accepted results.

Version 2 corrects two command recipes: PDF review writes to a dedicated
stage/iteration raster child because its helper replaces the whole destination,
and web conversion uses `--output build/web` because the converter appends the
provider. Existing v1 publication provenance and run records remain v1; the
frozen v1 source is retained in Git commit `af9b2d10a`.

Complete active v1 runs before replacing their bound definition. The engine
loads only the current definition for an ID; it has no historical-version
resolver. Running `replay` recompiles the current packet under its matching
version and digest. Terminal `replay` instead checks the saved packet's integrity
and returns `deterministic: null`, both before and after a version change.
Terminal status and that integrity report remain available after a version change.

Version 3 incorporates the maintainer's clarified extent: 20–50 physical pages
for the expansive study and approximately 10–12 for the concise companion.
The concise opening restores page 1's appointed map and four senses overview,
page 2's canonical chronology dossier, and pages 3–4's Themes and Movement;
developed interleaved commentary begins on page 5. The owning profile names
the explicit presentation contract, component roles and physical-page markers.
New runs require that contract; existing schema-1 and older schema-2 publications
keep their original validation rules. Source, content and visual reviewers
judge the material; marker and PDF-count gates prove only mechanical placement.

Version 4 is what the first real Claude run of this workflow found, and it
changes no stage order. Each of the six review stages now declares
`review_scope`, so a later evaluation of the same document is told what moved
since it last read it, as the two older pipelines already tell their
evaluators; under version 3 every re-review was a full cold read, and one
review reached three consecutive rounds raising nothing but new findings
against a ceiling of four. The six review schemas now admit the `accepted` and
`escalation` severities that `common/result-format.md` documents in every one
of their packets and that the engine has always handled; under version 3 a
reviewer that followed its packet and accepted a defect had its whole
submission refused. Both changes move the workflow digest, so a version-3 run
cannot advance under them: complete it, or seed a new run.

Both study authors now build their own settled, edition-scoped proofs before
cold content review. The later three-document build may make bounded layout
repairs, but changed source bytes invalidate their prior content seals. Before
visual review, the artifact gate checks exactly the completed research, study,
synthesis and homily reviews and routes stale inputs to the earliest affected
author. Future visual/web reviews are outside that gate's scope. The terminal
gate still checks every required review. A visual finding requiring source
layout changes returns directly to that source owner; disposable artifact
regeneration from unchanged sources remains an artifact repair.

After the original September 20 productions reached ACCEPTED, this clarification
requires fresh production identities and independent review. Preserve the old
accepted packets, results, provenance and artifacts; never rewrite a terminal
run or carry its approval across new chronology, prose or layout. Verified
same-owner research may be reused only after its new boundary is independently
checked. The postconciliar chronology path consumes explicit verified
appointments from its own edition tree and independently queries the neutral
chronology corpus; it does not borrow the 1962 resolver or its dates.

Version 6 (commit `79bf799fb`) made the shared typography contract mandatory
through `--require-format` and was not recorded here when it landed.

Version 7 lands the workflow half of the liturgical-commentator decisions of
2026-09-22, recorded in `guidance/liturgy/liturgical-commentators-plan-2026-09-22.md`
(D1, D2 and D5; proposal step 7). It waited for the Claude 1962 Eighteenth
Sunday run, seeded under version 6, to publish. The research reviewer now
confirms, for every liturgical commentator used, the element comparison, that
his locus supports only elements his Mass shares with this formulary, and that
his recorded standing permits the role he plays. The four fragments that state
the two-author rule now say "Fathers or saints, as the three-document profile
defines them", so every packet points to the profile's definition: the Blessed
count beside a Father or canonized saint, and a Venerable or an ecclesiastical
writer never counts. The authority contract that step 6 made opt-in is now
mandatory. Each `scripts/_proper_study.py check` from `study-preflight` onward
passes `--require-authority`, which refuses a manifest that does not declare
`authority_contract = "authority-standing-v1"`, and the component checker then
tests each lane's `carrying_authors` against
`src/sources/inventories/author-standing-v1.toml`. `author-study` is told to
declare the contract and each lane's carrying authors.

The proposal put that flag on `research-preflight`. It sits at
`study-preflight` instead, because `proper-components.toml` does not exist
until `author-study` writes it. No earlier stage is told to write it, the
research phase of `_proper_study.py check` never reads it, and the research
seal does not cover it, so a research-phase requirement would refuse every new
leaf. The research reviewer's standing check is the judgment before prose; the
gate is the mechanical check at the first point the declaration can be read,
and every later content, artifact and publication gate repeats it, as they
repeat the presentation and format contracts. These changes move the workflow
digest, so a version-6 run cannot advance under them: complete it, or seed a
new run. Published leaves are not re-gated; `check-proper-components`
validates their manifests under the contracts they declare.

Version 8 makes two changes, one to a fragment and one to the research seal.

The contract fragment's sentence on the four senses and the old quotas is
rewritten. Version 7 read "There is no global substitute for each
interpretation's four senses, mandatory cultural gallery, or
exploratory-proposal quota", which parses as requiring a gallery and a
proposal quota of every interpretation. The GPT postconciliar Twenty-seventh
Sunday run, `17099e79f3655b7d`, needed a recorded clarification during research,
intervention 0000 (`encoded: false`), to read it as the profile intends. The
fragment now
says what `guidance/liturgy/propers-three-documents.md` says, in two sentences:
each interpretation carries its own four senses and no global table substitutes
for them; the older two-document contract's mandatory cultural gallery and
exploratory-proposal quotas do not apply and are not reinstated, and a gallery
or proposal appendix is no substitute for an interpretation's argument. This
version encodes that intervention.

The research review's seal now covers the chronology's inputs. Under
`proper-study-v3` it named the computation's code and nothing the code read, so
a seal could miss the data a chronology answer rests on and the sources it
cites. The Claude postconciliar Twenty-fifth Sunday run, `472e2eb20876b22a`,
spent two of its four review cycles there: its first research review found 153
verse files the computation opened and the leaf had not declared, and its
second found that none of the nine sources the chronology record cites had a
file in the seal. The research-review command now selects `proper-study-v4`.
`computation_reads` in `scripts/_proper_chronology.py` runs the leaf's record
and annotations computation in a fresh interpreter under an audit hook, with
the calendar parse cache off and no compiled bytecode, and reports every file
it opens, every repository file it compiles, and every source its claims cite.
None of these is listed by hand. The seal adds every file read outside the leaf, every
compiled module beyond the named computation inputs, each cited Scripture
chapter file, and each cited source-library record with its ancestry and
available payload; `chronology_cited_sources` names the ids. Inside the leaf,
the seal's existing rule decides: `research/`, `propers/` and `instance/` are
already sealed whole, and the component manifest, which the postconciliar
adapter opens only to refuse a disagreement, is authored after research and is
not evidence. A read under `build/`, which would be a cache standing in for a
source, and a read of any other leaf file are refused rather than sealed.

Across the nine proper-study leaves in the tree on 2026-10-01, every
`proper-study-v3` seal is a subset of the same leaf's `proper-study-v4` seal.
The GPT 1962 Nineteenth Sunday and GPT postconciliar Twenty-seventh Sunday
seals each gain about 1,560 files: the Clementine chapters, three editions'
verse texts and the canonical book index the computation opens. Four other
leaves gain the Douay-Rheims chapters their records cite as Scripture
witnesses. `research/review-dependencies.toml` still declares every other
external owner, and the research fragment now tells the researcher that these
need no declaration.

Both changes move the workflow digest, since the fragments and the pipeline's
review command are inside it, so a version-7 run cannot advance under them:
complete it, or seed a new run.

Version 9 applies the 5 October 2026 comparative quality review. Research and
study packets examine each reading's particular exegetical question and its
distinctive argument, inference, movement or consequence; different readings
may answer the same question. Homily packets test whether the text drives its
decisive turn. Psalm research checks traditional occasions and remembered
events separately from composition. The existing homily manifest describes
all research informing the speech, without requiring spoken enumeration.
Stages, effort, page ranges and source requirements are unchanged. The v4
research seal and automatic chronology dependency discovery from version 8
remain in force. These packet changes require a new run; historical terminal
records retain their identity.

Version 10 applies the 12 October 2026 reader-page audit. New runs use the
`orientation-v1` chronology presentation: generated passage/subject/date rows
and short sourced location phrases replace exhaustive dossier cells. The full
chronology evidence remains available, and old publications retain their
original rendering contract. Research and content reviewers test a consequential
textual difficulty against a witness's actual inference; concise and visual
reviews test the rendered passage-to-occurrence/place/date lookup. These
changes preserve stage order, effort, page ranges, and source requirements.
Finish or supersede active runs before changing their pinned digest; never
restamp historical verdicts.

Version 11 adds an early canonical web conversion probe to `study-preflight`
before `study-review` seals the source. Missing,
duplicate or undeclared appointed-text anchors, rendered anchor loss and other
converter failures now return to `author-study`. The converter remains the
single owner of these mechanical checks; the author follows the placement
contract in `guidance/web-editions.md`, and cold review judges placement.
This closes the late failures recorded for GPT postconciliar PC-S54 on
6 October and GPT 1962 identity 61 on 13 October 2026.

The probe needs pandoc and the exact Python Markdown pin in
`requirements-public-alpha.txt`, just as final conversion does. Establish that
environment before advancing the gate; a different installed version is a
failure, not permission to skip the rendered audit. The gate writes disposable
output beneath `build/tpt-runs/<run>/artifacts/study-web-probe`; a later attempt
may replace it. For completed commands, the native gate log retains each
stage/iteration's command, exit status and diagnostic. A timeout or launch
failure instead appears in the structured gate result. An old probe file never
proves a failed attempt passed. Future synthesis and homily files need not exist.
The probe grants no web approval, writes no review receipt and installs nothing;
the later generation, web review and publication gates still run.

Version 12 applies the 16 October 2026 page-2 corrections found by the Claude
postconciliar Twenty-ninth Sunday run. New runs declare
`chronology_presentation = "orientation-v2"`, research generates rows with
`--presentation orientation-v2`, and every content, artifact and publication
gate passes `--require-orientation-v2`, which refuses a v1 declaration. The v2
rows give the narrated-event row only to Gospel pericope keys, never to the
Gospel acclamation; print verse ranges in Passage cells with the en dash; and
name each psalm citation's numbering with the other system's psalm, as
`guidance/scripture-chronology.md` §14.1 specifies. Query loci, chronology
records and the published `orientation-v1` leaves' generated bytes are
unchanged. Version 12's study and synthesis preflights also carry a
locus-aware references-used check and an extended house-voice screen
(`tools/check-content-preflight`, `scripts/_house_voice.py`). Finish or
supersede active version-11 runs; never restamp historical verdicts.

The fragment and gate change the pinned workflow digest. Seed a new version-12
run to adopt them; do not alter historical terminal records, restamp accepted
verdicts or try to resume a terminal blocked run. Existing schema-1 conversion
and historical publication validation are unchanged.

Version 13 adds explicitly authorized reference-only 1962 studies under
`guidance/liturgy/propers-three-documents.md`, "Appointed-text publication mode".
The production plan must separately authorize the exact provider and identity.
Context, scope and the two appointed-source records declare `reference-only`;
the schema-2 manifest must agree and label the canonical output `Research PDF`.
The appointed-text component holds precise element-specific source locators,
and the 1962 profile defines locator and inspection records in the existing
`retrieved.txt` and `verified.md` filenames. No full proper-body reproduction,
new transcription, substitute translation or close paraphrase is requested.
Operational limitations remain distinct from publication rights.

The source examination, complete inventory, analytical depth, chronology,
page ranges, stage order, effort and cold reviews remain required. This is a
different authorized publication scope, not a way to retry rejected text
generation. Seed a fresh version-13 run; preserve historical accepted and
blocked runs and their original verdicts. No acceptance transfers from them.

Version 14 applies the 21 October 2026 register correction. The maintainer
found the Claude 1962 Christ the King study, concise study and homily still
written with unearned profundity, empty significance, jargon and hokey
application, after every stage had passed them. `guidance/editorial.md`,
"Say what the texts say, plainly", now names the defect, and the contract,
the three authoring fragments and the shared review fragment point every
author and reviewer at it; `review.md` makes register a reviewed criterion,
with a recurring pattern blocking. `author-study` and `study-review` stop
treating a closing roll call of every element as coverage, `derive-synthesis`
and `synthesis-review` refuse thematic pages filled with coherence claims, and
`derive-homily` and `homily-review` replace the old list of rhetorical devices
with the profile's plain-teaching rule. No screen or gate changed. Stage
order, effort, page ranges and source requirements are unchanged. Seed a
fresh version-14 run to adopt it; preserve historical runs and their verdicts.
The evidence and the decisions are in
`workflows/reviews/register-remediation-2026-10-21/RECORD.md`.

Version 15 restores a source-registration stage between research and its
preflight. The three-document workflow had omitted the older pipeline's
registration stage and allowed a checked witness absent from the library to
remain ordinary bibliography. New runs must register exact used witnesses and
reconcile every binding in `research/source-dispositions.toml`. An admitted
fragment requires a verified passage and the Catena owner's validated canonical
Scripture edge; checked holdings can instead carry a concrete deferral,
rejection or non-commentary disposition. Uninspected leads remain explicit
leads. The [source-registration fragment](fragments/proper-study/source-registration.md)
owns the record format and commands, including the complete local-binding hash
that keeps two uses of the same artifact distinct. Rights still govern storage
and publication separately, and no harvest lead is automatically admitted.

The research preflight enforces this handoff and checks the source-library
reading projection is current after registration. Research seal v5 retains the
v4 chronology evidence and adds admitted passage ancestry, any constituent work
outside an anthology controller's ancestry, the canonical edge and alias
records, canonical endpoint evidence, and bounded admission computation inputs.
Existing source-library schemas, historical v3/v4 seals and terminal run
records keep their meanings. Seed a fresh version-15 run to adopt this contract;
reuse historical research only after checking its evidence and disposition,
without restamping its old acceptance.

A driver archives a terminal run into its leaf with
`tools/proper-study-run-archive <run-id> --cycles <cycles-record>`, which
verifies every result and packet against the run's state before it writes.
The default archive preserves those bytes exactly and refuses private
filesystem paths and recognized operation handles. If a retained result's
top-level `notes` string or list of strings names files under the current
checkout, opt in with
`--redact-repository-paths`. This creates a declared public derivative after
native hash verification: only the current repository-root prefix plus its
separator is removed from path tokens in those notes. HTTP(S) source URLs,
decisions, findings, seals, artifact fields, packets and other records remain
unchanged. Residual absolute filesystem paths in any input refuse the whole
archive; this flag does not clear arbitrary private content. The native run
is never edited. `redaction-receipt.json` records the policy, original and
archived file hashes, and every changed JSON pointer and replacement count,
without recording private path values. `record.md` labels the derivative and
retains both accepted-native and archived result hashes. Repeating the same
command against the same native run reproduces the derivative exactly.

`--redact-operation-handles` is a separate opt-in for a known execution-handle
form: `aggregate session` followed by decimal digits, case-insensitive, with
optional whitespace before the digits. Only a retained result's top-level
`notes` string or string entries in its top-level `notes` list may replace that
whole token with `<operation-handle>`. Other content and source URLs remain
unchanged. A recognized handle in a substantive field, nested notes, packet,
seed, intervention, terminal report, archive filename or cycles reference
refuses the complete archive; this option does not authorize arbitrary privacy
sanitization.

Either or both redaction options may be selected. With the operation-handle
option, receipt schema 2 lists the enabled policies and operations in fixed
order and records each changed JSON pointer's replacement count by policy,
alongside the native and archived hashes. The native files, acceptance and
review seals remain unchanged. Without this new option, exports using only
`--redact-repository-paths` retain their existing schema-1 receipt and bytes
when no recognized operation handle is present.

`--relativize-artifact-paths` is a third, independent opt-in. Only a retained
result's top-level string `artifact_path` may lose the exact current checkout
prefix plus separator, and only when its suffix is a canonical repository
descendant. Empty or absolute suffixes, dot or traversal components, duplicate
separators, backslashes, control characters and symlink escapes refuse the
archive. Relative artifact paths stay byte-exact. This option does not rewrite
notes, nested artifact fields, decisions, findings, review seals or other
files; all residual private content still refuses the entire export.

With the artifact-path option, receipt schema 3 lists enabled notes-path,
operation-handle and artifact-path policies in that fixed order, with original
and archived file hashes and per-policy JSON-pointer counts. `record.md`
declares the derivative. The verified native run, packets and acceptance remain
unchanged. Without this option, existing default exports and schema-1/2
derivatives retain their behavior and bytes.

`--redact-worker-scratch DIR` is a fourth, independent opt-in. It is for the
worker scratch directory the driver assigns outside the checkout, which results
may name: in notes, or in fields such as `validation.worker_logs`.
- DIR must be an existing absolute directory that is neither the repository,
  inside it, nor an ancestor of it.
- Where DIR begins a path token in any string of a retained result, outside
  source URLs, it becomes `<worker-scratch>`.
- A path that traverses out of DIR refuses, and so does every other absolute
  path, sibling prefixes included. A `..` that stays inside DIR, as in
  `DIR/research-0/../resolve-context-0/x.html`, is redacted like any other path;
  one that leaves DIR at any point refuses, even if it comes back.
- Packets, seeds and terminal reports are never rewritten; interventions only
  under `--redact-interventions` or `--redact-intervention-worker-scratch`,
  below.
- DIR may be given more than once; each is checked and redacted alike.

Receipt schema 4 lists the enabled policies in fixed order: notes path,
operation handle, artifact path, worker scratch. It records every changed JSON
pointer with its count, and the original and archived hashes, without
recording DIR itself. Because DIR is not recorded, an archive made with this
option is reproduced by passing the same DIR again. The test suite's
committed-archive reproduction covers schemas 1 to 3 only.

The privacy audit treats an angle-bracketed template root such as
`<document_root>/` or `<worker scratch>/` as prose, and HTML/XML closing tags
such as `</em>`, `</a>`, or `</span>` as markup, not as machine paths. A
relative glob segment such as `gpt-*/CYCLES.md` is not a root path either:
a slash after `*` is read like a slash after a word character, while
`/tmp/*/x` and a slash after a space still refuse. This reading was added
after run `4b0244162b1e2201` reached ACCEPTED, for the glob segments its
research 0 notes quoted. A bare top-level system directory name such as
`/home` or `/tmp`, quoted without a subpath in a hygiene report ("no /home or
/tmp string appears"), names no host detail and is read as prose too; `/home/`,
`/home/user`, `/tmp/x`, `/tmpfoo` and `/tmp.d` still refuse. This reading was
added after run `dcd652c81ff32c02` reached ACCEPTED, for its build-artifacts 0
hygiene validation.

A timeout in the content preflight can quote the Makefile’s system
interpreter `/usr/bin/python3` in a finding. The next packet repeats that
finding. The archive retains both copies verbatim when the entire message
matches the preflight timeout, the checkout is already shown as `<repo>`
and the document is a relative identifier. A different executable, an
absolute argument or extra text prevents that match. The same interpreter
path outside this diagnostic still fails the privacy check.

`--redact-user-home` is a fifth, independent opt-in (receipt schema 5). Where a
retained result string quotes the bare current user home directory token (for
example in a hygiene-grep report, never a subpath with a trailing `/`), it
becomes `<user-home>` outside source URLs; subpaths under home still refuse.
The receipt records every changed JSON pointer and original/archived hashes
without recording the home directory itself. This option was added after run
`1166cebbde68c425` reached ACCEPTED, for the bare home-prefix grep terms left
in three research/source-registration summaries.

A single-quoted editorial slash-suffix such as `'/grace'` (quoting the suffix
of a phrase like `reason/grace`, strictly `/` plus two or more lowercase ASCII
letters closed by `'`) is read as prose; subpaths, extensions, punctuation,
digits, and unquoted `/grace` still refuse. `--redact-repository-ancestors` is
a sixth, independent opt-in (receipt schema 6): where a retained result string
outside source URLs quotes an elided strict ancestor prefix of the current
checkout (`<ancestor>/...` with at least two path components and a literal
`/...`), it becomes `<repository-ancestor>/...`; non-ancestors, non-elided
subpaths, and packets still refuse. The receipt records every changed JSON
pointer and original/archived hashes without recording the private ancestor
path. Both were added after run `47b456bf260fd153` reached ACCEPTED, for the
quoted `'/grace'` finding phrase and the elided workspace ancestor prefix in
`research-review-0005.json`.

A URL's language segment named in prose, such as "the English at the same
path under `/en/`" (strictly `/` plus two lowercase ASCII letters plus `/`),
is read as prose; a further segment, a third letter, capitals, digits, a
suffix such as `/en/.cache`, and a one-slash `/en` still refuse. A sentence's
closing period after it is prose. This was added after run
`b9ee489b4bb28f17` reached ACCEPTED, for research 0's note that the Holy
See's English page sits at the same path under `/en/`.

A UNC root needs a host name, or the `.` and `?` device prefixes, after its
backslashes. A TeX line break quoted before closing punctuation, as in `(\\)`,
is therefore read as prose; `\\host`, `\\host\share`, `\\.\pipe` and `\\?\C:`
still refuse. `--redact-home-relative-paths` is a seventh, independent opt-in
(receipt schema 7): each whole home-relative path token in a retained result
string, a tilde and slash with everything up to the next delimiter, becomes
`<home-relative-path>` outside source URLs, so no part of the subpath survives.
Absolute paths, and home-relative paths in packets, still refuse. The receipt
records every changed JSON pointer and original/archived hashes without the
replaced paths. Both were added after run `525a632191b82a44` reached ACCEPTED:
web review 1 quoted a TeX line break, and research 0 named the location of the
operator's global guidance in a limitation note.

`--redact-interventions` is an eighth opt-in (receipt schema 8). It applies the
path policies selected with it (repository paths, worker scratch, user home,
repository ancestors, home-relative paths) to the top-level `text` string of
each `interventions/*.json`, under intervention-specific policy names, and needs
at least one of them. There the repository-root policy covers the whole string:
a path under the checkout loses its prefix, and the bare checkout root becomes
`<repository>`. No other key is touched, and a changed intervention is written
as the engine writes one. Operation handles, residual absolute paths and paths
in any other key still refuse the whole archive. The receipt records each
changed `/text` pointer with its count, policy and both hashes, and `record.md`
names the policies. It was added after runs `de812c4c88951050` and
`307e03ee211a6724` reached ACCEPTED with whole worker briefings, naming the
checkout, two host scratch directories and home-relative guidance paths,
recorded as intervention text; record a short summary instead.

`--redact-intervention-worker-scratch` is a narrower alternative, written the
same day on another branch and reconciled with it on merge. It also writes
receipt schema 8, under its own policy name
(`declared-worker-scratch-prefix-in-intervention-strings-v1`), cannot be
combined with `--redact-interventions`, and needs `--redact-worker-scratch
DIR`. Where the same DIR begins a path token
in a recorded driver intervention, it becomes `<worker-scratch>` too; every
other absolute path in an intervention still refuses. The receipt names each
changed intervention with its original and archived hashes and changed JSON
pointers, and `record.md` declares those intervention files derivatives. A
word hyphenated across a line break in a quoted transcription, as in
`spon-/sam`, is read as prose: `-/` between letters followed by one bare word;
`x-/home/user`, `a-/b.txt`, `a-/2024` and `-/var/log` still refuse. Both were
added after run `0b5aaace6f7454a3` reached ACCEPTED: its driver's host note to
source registration 0 named the worker scratch directory, and research review
2 quoted a column of Peter Chrysologus with its line breaks. Do not put an absolute path
in an intervention in the first place: name a worker's scratch area by stage
and iteration instead.

Numbered citation sub-items joined by a slash to another number or numeric range
(`16(c)/59-60` in `NUALC 5/16(c)/59-60`) and transliterated words ending with
an apostrophe joined directly by slashes to alphabetic gloss words (`hu'/autos`,
`hu'/autos/Ipse`) are likewise read as prose; non-numeric citation suffixes,
extra segments, file extensions, single-quoted `'hu'/autos`, and system root
subpaths (`hu'/home/user`, `hu'/tmp/x`) still refuse. Both were added after run
`01a31f64115ba423` reached ACCEPTED, for the NUALC citation in
`research-review-0000.json` and the Hebrew/LXX/Latin `Gen. 3:15b` glosses in
`study-review-0001.json` and `study-review-0002.json`.

Archive tooling changes belong after terminal acceptance, not inside a live
sealed run. The worker-scratch option was added after run `77c1ca91ef2d5e93`
reached ACCEPTED, for the paths its workers left in `validation.worker_logs`.

While a run is live, land nothing that its stages do not own. The
`proper-study-v4` and `proper-study-v5` research seals cover every module the chronology
computation compiles, `scripts/_tooling.py` included, so registering any tool
mid-run stales the accepted research review. The artifact gate then routes
back to research, and the linear pipeline reruns every stage after it. The
Claude 1962 Twenty-first Sunday run `a8bcc37ea3420a07` spent nine stages that
way on 15 October 2026.

## Overview

The deterministic AI-guidance workflow engine drives a cycle of fresh AI
workers, each given exactly one compiled instruction packet, each required to
return a structured result. The engine owns fragment selection, packet
composition, transitions, iteration bounds, and stop conditions. No AI agent
decides what instructions its successor receives.

## Commands

### List available workflows

```bash
tools/tpt workflow list
```

### Show a workflow definition

```bash
tools/tpt workflow show proper-study
```

### Read a workflow's own help

```bash
tools/tpt proper-study --help
```

Prints the workflow's grammar, every action with its flags, and how to name a
document. `tools/tpt proper-study` with no arguments prints the same thing.

### Find a document id

```bash
tools/tpt proper-study list
tools/tpt proper-study list --json
```

Every document the workflow can be seeded for, one per line and in a stable
order. The workflow declares where its documents live, in
`document_discovery`, so the list is what is actually on disk rather than
something maintained by hand: for `proper-study`, every leaf under
`src/<provider>/liturgy/roman-rite/**/propers/<family>/` that has a `main.tex`. A
leaf without one is not listed, because it cannot be run.

You do not have to type the whole id. Any unique tail of one stands for it,
so these are the same command:

```bash
tools/tpt proper-study liturgy/roman-rite/1962/propers/temporal/49-ninth-after-pentecost seed
tools/tpt proper-study 49-ninth-after-pentecost seed
```

A tail matching more than one document is refused with the candidates listed.
A tail matching none is refused with the full id it would have to be given as,
ready to copy — a document that does not exist yet is named in full, and
seeding one is an ordinary thing to do, since the seed stage's own job is to
report what a leaf is still missing. If the tail looks instead like a
misspelling of something that does exist, that one document is named.

Anything containing a `/` is taken as a full id and passed through untouched,
so a command that worked before still works, and so a leaf that has not been
created yet can still be seeded.

### Create or replay a run bootstrap

```bash
tools/tpt proper-study <proper-id> seed [--provider <gpt|claude>]
```

Example:

```bash
tools/tpt proper-study liturgy/roman-rite/1962/propers/temporal/49-ninth-after-pentecost seed --provider gpt
```

The first invocation creates a run directory under
`build/tpt-runs/<run-id>/`, persists the canonical bootstrap response, and
emits it. Every later identical invocation verifies the run and emits those
same stored bytes when the repository commit, workflow identity, and normalized
arguments are unchanged, even after the run has advanced. A repeated seed
writes no packet, event, result, transition, counter, or state. The output
includes:

- `bootstrap_version`: the bootstrap protocol version
- `run_id`: the deterministic run identifier
- `workflow_id`, `workflow_version`, `workflow_digest`: the bound workflow
  identity
- `repo_commit`, `normalized_args`: the other deterministic run inputs
- `stage`, `iteration`: the original seed-stage packet identity
- `packet_hash`: SHA-256 of the compiled packet bytes
- `packet_path`: repository-relative path to the original packet file
- `instructions`: the exact next controller action and command

`seed` is not a status or resume command. Use `status` for current state,
`replay` to verify and reproduce the current packet, and `advance` to perform a
transition. A repeated seed fails closed if the workflow source, manifest,
state, bootstrap, or original packet no longer matches the run. Pre-fix runs
that lack stored bootstrap evidence cannot replay it; continue them with
`status`, `replay`, or `advance`, or deliberately discard the old run before
seeding again.

### Advance a run

After a fresh AI worker has processed the packet and produced a structured
JSON result:

```bash
tools/tpt proper-study <proper-id> advance <run-id> --result <path-to-json>
```

For fan-out stages, pass one flag per workflow-defined lane; the engine joins
the lane results itself:

```bash
tools/tpt proper-study <proper-id> advance <run-id> --lane-result <lane-id>=<path-to-json> ...
```

For gate stages (mechanical checks), the engine runs the checks directly:

```bash
tools/tpt proper-study <proper-id> advance <run-id> --run-gate
```

Which of the three forms a stage takes is fixed by its execution policy, not by
you, and `tpt` prints the exact command with every packet. See Execution policy
below.

The output includes the next packet (if the workflow continues) or a
terminal disposition (`ACCEPTED` or `BLOCKED`).

Every command after `seed` names the document as well as the run id, and the
document is checked against the run. A command naming a different document is
refused.

### Check run status

```bash
tools/tpt proper-study <proper-id> status <run-id>
```

### Verify the current packet

```bash
tools/tpt proper-study <proper-id> replay <run-id>
```

Recompiles the current packet from the persisted state and compares it with the
recorded hash, writing nothing. It also reports whether the packet file on disk
still matches what was recorded. Exit status is non-zero if the recompiled
bytes differ.

### Record a manual intervention

```bash
tools/tpt proper-study <proper-id> intervene <run-id> --text "Check the Latin collation against page 412"
```

Interventions are stored under the run's `interventions/` directory with
`encoded: false`. They represent workflow debt: ad hoc instructions that
have not yet been promoted into reusable fragments, evaluator criteria,
deterministic gates, or document-specific rules.

### Show unencoded workflow debt

```bash
tools/tpt proper-study <proper-id> debt <run-id>
```

Lists all interventions with `encoded: false`.

## The driver cycle

The parent agent (Claude or Codex session) follows this cycle:

1. **Seed**: Run `tpt proper-study <id> seed` to create a run and get the first
   packet.
2. **Dispatch**: Read the execution policy `tpt` states at the top of the
   `instructions` it just printed, and do exactly what it says:
   - `SINGLE`: start one clean AI worker, give it exactly the packet contents,
     and require its structured result as JSON at a path you choose.
   - `FANOUT / HOST-MAX`: start one clean AI worker per listed lane and none
     besides, give each exactly its own lane packet and a working area of its
     own, disjoint from every other lane's, and require one structured result
     per lane.
   - `PROGRAM GATE`: start no worker; `tpt` runs the stage itself.
3. **Advance**: Run the command `tpt` printed — `advance <run-id> --result
   <path>`, one `--lane-result <lane-id>=<path>` per lane, or `--run-gate`.
4. **Follow**: Read the next packet emitted by `tpt`. Go to step 2.
5. **Stop**: Stop only when the disposition is `ACCEPTED` or `BLOCKED`.

The next section states each policy in full.

An `advance` that fails changes nothing: the run stays on the stage it was on,
and the result it refused is not part of the run. Read the error, fix what it
names — a malformed result, a full or read-only run directory — and run the
same command again. Never hand-edit `state.json` to get past one; a run whose
state or recorded files were edited fails its next command, and cannot be
accepted.

## Execution policy

Every stage declares how its work is dispatched, and `tpt` states that policy at
the top of the `instructions` it prints with each packet. The only thing you
choose is how many lanes of a fan-out stage run at once.

The reasoning effort is declared too, and is not one of your choices. Each
agent stage or lane resolves to a level — `low`, `medium`, `high`, `xhigh` or
`max` — which `tpt` prints in the instructions and carries in the packet's
`EFFORT` header line. Dispatch each agent at the level named for it, and change
a level by changing the workflow rather than the invocation: the level is
hashed into the packet, so a run answered at some other level is not the run
its record describes. A program gate names none, because no agent runs it.

### Single

`EXECUTION POLICY: SINGLE`. Start exactly one fresh subagent at the reasoning
effort the instructions name, give it exactly the packet contents, and advance
with the result it returns:

```bash
tools/tpt proper-study <proper-id> advance <run-id> --result <path-to-json>
```

Launch no additional agents for the stage, and add no work of your own to what
the packet asks for.

### Program gate

`EXECUTION POLICY: PROGRAM GATE`. Start no subagent at all. `tpt` runs the
stage's checks itself:

```bash
tools/tpt proper-study <proper-id> advance <run-id> --run-gate
```

### Fanout / host-max

`EXECUTION POLICY: FANOUT / HOST-MAX`. The instructions list every lane in
canonical order with its own packet path, `lane_packet_hash`, and reasoning
effort. Start one fresh subagent per listed lane and none besides, each at its
own lane's effort — lanes of one stage need not share a level, and running them
together is no reason to level them — give each exactly the contents of its own
lane packet and the location of a working area of its own, and require one
structured JSON result per lane. Then advance with one `--lane-result` flag per
lane:

```bash
tools/tpt proper-study <proper-id> advance <run-id> \
  --lane-result evidence-discipline=<path> \
  --lane-result reception-sweep=<path> \
  --lane-result synthesis-argument=<path> \
  --lane-result citation-integrity=<path> \
  --lane-result profile-conformance=<path>
```

A lane result repeats the `stage` and `iteration` like any other result, and
adds two fields binding it to its own lane packet:

```json
{
  "stage": "content-evaluation",
  "iteration": 0,
  "lane": "citation-integrity",
  "lane_packet_hash": "the lane_packet_hash tpt printed for this lane",
  "disposition": "PASS | CHANGES_REQUIRED | BLOCKED",
  "summary": "One or two sentences.",
  "findings": []
}
```

- `lane`: the lane's own id, exactly as the instructions and the lane packet's
  `LANE` header line name it
- `lane_packet_hash`: the `lane_packet_hash` the instructions printed for that
  lane

The rest of a lane result follows its own stage's contract: an evaluation lane
returns the evaluator shape, a `research` lane the research shape, and the
dispositions each admits differ. See Structured result formats below.

Run as many lanes at once as your host supports, up to all of them. If it
supports fewer concurrent subagents than there are lanes, take the lanes in the
canonical order the instructions list them, run one batch at your host's
maximum, then the next, until every lane has finished. Batching changes no lane
id, no lane order, and no lane packet byte.

Give every lane a working area of its own, disjoint from every other lane's,
and name it in that lane's dispatch: it is where the lane writes anything that
is not its result, such as scripts, retrieved files and intermediate output.
The instructions state the requirement and no path shape, because where a host
keeps scratch space is the host's business; a directory per lane is enough. Only
the driver can do this, since no lane can see its siblings. A read-only lane
still writes: in run `ca03f1b357e7ec25` two of seven concurrent research lanes
worked in one scratch directory, and a sibling replaced one lane's `build.py`
mid-run under a name either would have chosen. That lane noticed and said so in
its hand-back; nothing else would have. A lane whose evidence came from a
sibling's script returns a result that is correctly shaped, hashed and joined,
and wrong. The policy text lives in `scripts/_workflow.py`, outside the
workflow-source digest, so stating it moved no run's digest.

`tpt` performs the join. Do not invent, omit, combine, or subdivide lanes; do
not summarize, merge, reconcile, reorder, or edit a lane result; and do not
supplement a lane's work yourself. A lane that cannot do its work returns
`BLOCKED` in its own structured result, and the workflow decides what that
means.

The submission is all or nothing. A lane the stage does not declare, the same
lane submitted twice, a result whose `lane` disagrees with the flag that
carried it, a `lane_packet_hash` other than the one emitted for that lane, and
any declared lane left out are each refused with the run untouched — no lane's
result becomes part of the run because another lane's was acceptable. Fix what
the error names and submit the whole set again.

The flags are not interchangeable either: `--result` on a fan-out stage,
`--lane-result` on a single stage or a gate, and `--run-gate` on anything but a
gate are all refused.

## Structured result formats

Every result repeats the `STAGE` and `ITERATION` of the packet it answers. The
engine rejects a result naming any other packet, which is what makes a
resubmitted, stale, or wrong-stage result an error instead of a transition.

### Worker (linear or revision) stages

```json
{
  "stage": "author-proper",
  "iteration": 0,
  "disposition": "PASS | BLOCKED",
  "summary": "What you did, in one or two sentences.",
  "artifact_path": "path/to/main.tex"
}
```

`BLOCKED` is how a worker reports that it could not do the stage's work; the run
stops there rather than advancing on work that did not happen.

#### Accounting for the findings you were given

A stage that declares `reports_repairs` in the pipeline, and whose packet's
`PRIOR_FINDINGS` header carries blocking findings, must on `PASS` say what
became of each one:

```json
{
  "stage": "content-revision",
  "iteration": 1,
  "disposition": "PASS",
  "summary": "One or two sentences.",
  "artifact_path": "src/claude/.../main.tex",
  "finding_dispositions": [
    {"id": "CON-PRO-002", "outcome": "repaired"},
    {"id": "CON-CIT-021", "outcome": "not-repaired",
     "note": "why it could not be cleared"}
  ]
}
```

Every forwarded blocking finding appears exactly once, and no others. A result
that omits one is refused, because a dropped finding reads exactly like a
repaired one and the engine would score an abandoned defect as progress. The
engine holds the stage to the blocking ids it recorded when it routed them
there, so a report naming an id it did not forward is refused too.

`reports_repairs` is declared per stage — on the five bounded-revision stages
of both propers pipelines and nowhere else — because not every repairing stage
can make the report. A fan-out `research` re-entry receives blocking findings
and returns a result the engine composed by joining its lanes: no agent wrote
it and no lane can speak for the whole, and requiring the report there failed
every research re-entry unconditionally. `research-synthesis` returns an
evaluator shape, whose schema defines no such field. Where a stage cannot
report, its findings' owner keeps the id comparison described under Iteration
bounds below; the report displaces that heuristic exactly where it exists.

Two things the engine does not enforce, whatever a fragment asks for. A stage
handed no blocking findings has nothing to report and the check returns before
reading the field, so a `finding_dispositions` volunteered there is accepted
and ignored — a first authoring pass is not a failed repair, and the run's
budget never sees the report. And the field's shape is validated by schema
rather than by stage, so any stage returning the worker shape may carry it
without refusal, reporting or not.

`not-repaired` is a legitimate outcome and is not a failure of the worker. On
a stage that reports, it is the only way the engine learns that the stage has
stopped converging — see Iteration bounds below — and the mechanism depends on
revisers using it rather than claiming repairs they are not confident in. One
production's central defect survived three rounds precisely because each round
reported it repaired.

### Research lane stages

A lane of the read-only `research` stage returns evidence rather than an
artifact, and validates against `workflows/schema/research-result.json`:

```json
{
  "stage": "research",
  "iteration": 0,
  "lane": "scripture-context",
  "lane_packet_hash": "the lane_packet_hash tpt printed for this lane",
  "disposition": "PASS | BLOCKED",
  "summary": "One or two sentences on what was swept and what was found.",
  "findings": [
    {
      "id": "SCR-001",
      "claim": "What the lane asserts, in one sentence.",
      "evidence": ["Each source named precisely enough to be checked."],
      "notes": "Uncertainty, disagreement, negative results, evidence state."
    }
  ]
}
```

Every finding carries all four of `id`, `claim`, `evidence`, and `notes`, and
`evidence` is a list of strings. A sweep that found nothing records the negative
result as a finding rather than omitting it.

There are only two dispositions. `PASS` means the lane did its sweep, whether or
not it found much; `BLOCKED` means it could not, and because `research` is a
linear stage the run stops there. There is no `CHANGES_REQUIRED` for a research
lane and the engine rejects one — a research lane judges nothing and asks no one
to revise anything.

Finding IDs use the lane's own prefix, listed with the lanes under The propers
workflow below.

### Evaluator stages

```json
{
  "stage": "content-evaluation",
  "iteration": 0,
  "disposition": "PASS | CHANGES_REQUIRED | BLOCKED",
  "summary": "One or two sentences.",
  "findings": [
    {
      "id": "CON-001",
      "severity": "blocking",
      "location": "page 4",
      "problem": "Description of the issue.",
      "required_result": "What the reviser must produce.",
      "repair_target": "research | brief | authoring"
    }
  ]
}
```

Only `blocking` findings trigger revision. `advisory` findings are recorded
but do not block.

Finding IDs must be stable across iterations. Use `CON-` prefix for content
evaluation and `VIS-` for visual evaluation; `research-synthesis` is an
evaluator too and has its own prefix, below.

`content-evaluation` also names who repairs each defect. Every blocking finding
it returns carries `repair_target`, validated against
`workflows/schema/content-evaluation-result.json`, and it names one of three
owners: `research` when the evidence is not there and a sweep must go and get
it, `brief` when the evidence is there and `research/scope.md` states it
wrongly or drops a bound it recorded, and `authoring` when the brief is
adequate but the canonical leaf's prose, structure, or use of citations is not.
The set is closed, a blocking finding that omits the field is refused, and
advisory findings do not carry it. `visual-evaluation` and the gates route no
repairs and use no `repair_target`.

`tpt` reads the field and picks the route itself, in the order the workflow
declares its routes: one blocking finding naming `research`, from any lane,
sends the run to `research`; failing that, one naming `brief` sends it to
`research-synthesis`, the brief's sole writer; and a join whose blocking
findings all name `authoring` goes to `content-revision`. So a
`CHANGES_REQUIRED` content evaluation can print `"stage": "research"` or
`"stage": "research-synthesis"` as the next stage. That is correct, not a bug —
the run resweeps or restates, reauthors, and is evaluated fresh. Only the
findings that chose the route are forwarded, so the research lane packets carry
the `research` findings and none of the others. You neither choose the route
nor summarize anything into it.

A lane of a fan-out evaluator returns this same shape plus `lane` and
`lane_packet_hash`, and uses its own lane's finding-ID prefix; see Execution
policy above. Each lane reports only on the criteria its own lane fragment
gives it. `tpt` writes the joined result to `results/<stage>-<iteration>.json`:
every lane's findings verbatim, each tagged with the `lane` that raised it, in
canonical lane order, with the worst disposition any lane returned and a
`summary` that rolls the lanes' dispositions up in that same order.

#### Observations: what a lane saw and its criteria do not reach

An evaluator result may carry, beside its findings, entries whose schema
defines `observation_fields` — `content-evaluation` and the other evaluators,
never a worker stage or a research lane:

```json
{
  "observations": [
    {"location": "sections/50-interpretive.tex P4",
     "note": "carries no 'what the element-by-element reading misses' field"}
  ]
}
```

An observation has no severity and routes no repair. It exists so that a real
defect a lane saw outside its own criteria reaches the run at all. Before it,
the only route from a lane to the record was the driver writing a finding of
its own, which the fan-out policy forbids — so in one production four genuine
defects, in three classes, were located by max-effort lanes, correctly
declined by every lane that saw them, and lost. `tpt` joins observations in
canonical lane order like findings, and the stage that records standing
findings writes them to the tracked record beside them.

An observation is not a way around lane ownership. A class of defect that
keeps appearing in observations is a fragment that needs to give some lane the
criterion.

### The research-synthesis stage

`research-synthesis` returns the evaluator shape above, validated against
`workflows/schema/evaluator-result.json`. Its judgment is about the research it
has just read rather than about a document, so its findings carry no
`repair_target`, and what you submit differs by disposition:

```json
{
  "stage": "research-synthesis",
  "iteration": 0,
  "disposition": "CHANGES_REQUIRED",
  "summary": "One or two sentences.",
  "findings": [
    {
      "id": "SYN-001",
      "severity": "blocking",
      "location": "patristic-reception",
      "problem": "What the joined research lacks.",
      "required_result": "What that lane must come back with."
    }
  ]
}
```

`PASS` carries `findings: []` and an `artifact_path` pointing at
`research/scope.md`. `advance` prints the `author-proper` packet.

`CHANGES_REQUIRED` means the research is insufficient but plausibly
recoverable: concrete missing or inadequate research that the existing seven
lanes could reasonably supply on another pass. Every such result must carry at
least one `blocking` finding, and the engine refuses one that names none. Each
blocking finding names in `location` the lane that owes the work — one of the
seven lane ids — and says in `required_result` what that lane must come back
with. Use the `SYN-` prefix for finding ids, stable across iterations.
`advance` prints the seven `research` lane packets again, each carrying these
findings verbatim on its `PRIOR_FINDINGS` line, and you dispatch the seven
lanes as you did the first time. You summarize nothing into them.

`BLOCKED` means genuinely unrecoverable within this workflow: another pass
through the same lanes cannot reasonably solve it — a required source
unavailable under current policy, irreconcilable identity or formulary
uncertainty, an authoritative witness that cannot be obtained, corruption.
`advance` prints the terminal `BLOCKED` disposition and the run ends. A thin
first sweep is not that, and asking for what no lane can supply is not
`CHANGES_REQUIRED`.

The retry loop is bounded by this stage's own `max_iterations`. No stage on
its route reports what it repaired, so what charges that budget is a blocking
finding id this stage already had standing from its previous failure — see
Iteration bounds below — and the third such failure blocks the run, which
`advance` reports as `iteration limit exceeded for research-synthesis: 3/3
failures that did not converge`. A `PASS` resets the count. The budget is this
stage's alone: `content-evaluation` has its own, and a run that evaluator sends
back to `research` spends nothing here.

### Gate stages

Gates are run by `tpt` directly. No AI worker result is needed. The gate
produces:

```json
{
  "stage": "mechanical-gates",
  "iteration": 0,
  "disposition": "PASS | FAIL",
  "findings": [
    {
      "id": "GATE-BUILD-CANONICAL",
      "severity": "blocking",
      "check": "build-canonical",
      "problem": "command exited 1: ...",
      "required_result": "canonical PDF must build without fatal errors"
    }
  ]
}
```

A finding quotes what the check printed, with the repository root and home
directory replaced by `<repo>` and `<home>` so the same failure reads the same
on any machine. The untouched output of every check is kept under the run's
`gate-logs/`.

## Iteration bounds

A looping stage carries two budgets, and they answer different questions.

`max_iterations` bounds **repair that was attempted and failed**. What charges
it is a repair report: where the stage that this stage's findings were routed
to declares `reports_repairs` and returned at least one finding as
`not-repaired`, the failure that follows costs an iteration. Repairs that
succeeded cost nothing, and neither do fresh findings raised against a changed
document — that is progress, and permitting it is what the budget exists for.
The first failure of a streak is charged whatever happens, because it has no
repair report behind it and because exempting it would loosen every declared
limit by one.

**Where no report exists the budget still compares finding ids, and that is
deliberate.** It reads the blocking ids this stage has just raised against the
ids it had standing from its previous failure, and charges the budget when any
of them repeat. That is what happens wherever the stage a failure's findings
were routed to does not declare `reports_repairs`: two of
`content-evaluation`'s three repair routes, `research` and `brief`, whose
repairing stages cannot supply a report; `research-synthesis`, whose failure
re-enters the `research` fan-out; and every gate. Deleting the comparison there
would leave such a stage bounded by
`max_total_iterations` alone, silently doubling every limit an operator
declared. Ground truth displaces the heuristic exactly where it exists and
nowhere else, and the way to retire it for a route is to make that route's
repairing stage able to report, not to remove the only bound it has.

**A gate keeps the id comparison whatever its reviser reports**, and there it
is not a heuristic at all. What makes an id untrustworthy is that an AI
evaluator mints it for its own report and cannot know which ids an earlier
iteration used. A gate's ids belong to a program: the id is a check id, the
same check refusing the same leaf produces it again, and a repeat means the
tool re-ran and refused again after a repair was claimed. That is better
evidence of a loop than the claim is of progress, and it is the one place a
reviser's word should not displace a measurement.

`max_total_iterations` bounds **consecutive failures** whatever they name, and
defaults to twice `max_iterations`. It is the bound that catches an optimistic
reviser, which is the failure mode this design accepts in exchange for never
again scoring a fresh defect as an unrepaired one. `content-evaluation`
declares `max_iterations: 4` in both `proper.json` and `proper-finish.json`,
and since `proper` version 27 and `proper-finish` version 5 both declare the
ceiling explicitly — ten in `proper`, eight in `proper-finish` — because three
productions reached the doubled default with their counts still falling and
their last findings genuinely new; a ceiling that is reached only by a stage
doing new work each round is set a little above where the work stopped.

Both counters, and the standing ids the comparison reads, reset when the stage
passes. `advance` names which bound stopped a run: `N/M failures that did not
converge` is the repeat budget, and `N/M consecutive failures` the absolute
ceiling.

## Run state directory

Each run has a state directory, and nothing about it is durable:

```
build/tpt-runs/<run-id>/
    manifest.json          # immutable run metadata
    bootstrap.json         # immutable canonical seed response bytes
    state.json             # mutable run state
    events.jsonl           # append-only event log
    packets/               # compiled guidance packets
    results/               # submitted structured results, named for the packet
    gate-logs/             # untouched output of every gate check
    artifacts/             # worker-produced artifacts (by reference)
    interventions/         # recorded manual interventions
```

A fan-out stage adds one packet and one result per lane beside the stage's
own, named for the lane's canonical index and id:

```
packets/content-evaluation-0000.txt
packets/content-evaluation-0000-lane-00-evidence-discipline.txt
packets/content-evaluation-0000-lane-01-reception-sweep.txt
results/content-evaluation-0000.json
results/content-evaluation-0000-lane-00-evidence-discipline.json
results/content-evaluation-0000-lane-01-reception-sweep.json
```

The stage's own `results/<stage>-<iteration>.json` is the joined result `tpt`
composed; each `-lane-` file is exactly the bytes that lane returned. The state
records both, so a run whose lane packet or lane result was edited afterwards
fails its next command and cannot be accepted.

`.gitignore` line 1 is `/build/`, `make clean` is `rm -rf build`, and in a
`wt` agent workspace `wt tidy` deletes everything the clone ignores, without
asking. No run state has ever been tracked, and none of it survives a routine
cleanup. Read this directory as the working notes of a run in flight, never as
a record anything later may depend on.

What stands against the document itself has a tracked home instead. A stage
that declares `records_standing_findings` — `content-evaluation` and
`synthesis-evaluation` in both propers pipelines, and no other stage — writes
the blocking findings still standing against the leaf, the observations its
lanes recorded, and the run's whole escalation ledger, to

```
<document_root>/evaluations/blocking-findings-v1.toml
```

where each write replaces that stage's own entries whole, so the record states
what stands now rather than accumulating history, and leaves the other stage's
alone. A `PASS` writes that stage's header with no entries rather than deleting
the file: "this leaf was evaluated and nothing stands" and "nobody has looked"
are different facts, and they are now facts per stage. It is written before the run's commit, so a write that fails
aborts the advance and the obvious retry works; and it is written on a
terminal transition too, which is the case it exists for, a run that blocks
being a run whose findings have nowhere else to go. The declaration is per
stage because every evaluator used to write this path: a `web-evaluation`
asking for changes replaced the leaf's content findings with findings about
generated HTML.

**Nothing reads it back.** It is a record for a person, and the format such a
record has. Carrying a previous production's standing findings into a new run
automatically is still owed, and it is owed somewhere the run's identity can
cover it, because this file is untracked working-tree state that no
`repo_commit` moves with and no `workflow_source_digest` covers. Two designs
would do it: an operator subcommand whose output is committed, so that
`repo_commit` carries the findings the way it carries everything else a run is
bound to; or the record's own hash in `compute_run_id` and in the acceptance
audit, so that a run seeded against one set of standing findings is a
different run from one seeded against another. Reading the file at seed
without either was tried and backed out — it broke seed idempotency, which
`tpt proper seed` promises in terms and a whole test suite protects, because
the pristine recompile that verifies a re-seed knew nothing about the extra
argument.

The run can be inspected at any time. The state file records the current
stage, iteration counts, packet hashes, result hashes, transitions, and
final disposition. It is checked against the immutable manifest on every load,
so an edited, truncated, or relocated run reports an error instead of
advancing.

## Determinism

Given the same repository commit, workflow version, document type, arguments,
workflow state, and prior structured results, `tpt` emits the same next
guidance packet byte-for-byte. The packet SHA-256 is recorded in the run
state and can be verified with `replay`.

No timestamp, and no absolute or machine-specific path, appears in the hashed
packet material. What determines the packet bytes is the workflow source
(definition, fragments, schemas), the repository commit, the stage, the
iteration, the stage's execution policy and lane identity, the reasoning
effort, the normalized arguments, the repo-relative `DOCUMENT_ROOT` the
workflow's own template resolves from them, the repair owners the stage's
schema admits, and the forwarded and carried findings.

Two of those are worth saying plainly, because a reader who expects them
excluded will be wrong. `RUN_ID` is in the header and is hashed: it is the
engine's own digest of the workflow, version, seed commit and normalized
arguments the header already carries, so it restates hashed bytes rather than
adding an input, and it is there because a worker that must record what
produced the document it is writing cannot otherwise read the run off its
packet. `DOCUMENT_ROOT` is a path, and it is hashed: it is repo-relative and
built from the arguments, so it varies with the run's identity and never with
the machine.

Nothing about how your host scheduled a fan-out stage reaches those bytes: no
worker process id, launch or completion timestamp, scheduler slot, or
completion order. Running five lanes at once and running them one at a time
compile the same lane packets, and lanes that finish C, A, D, B are joined
exactly as A, B, C, D, so the same lane work yields the same successor packet
whatever your host's capacity. `replay` reports each lane's recompiled hash
beside the one recorded, and calls the run non-deterministic if any lane
diverges.

Forwarded findings are part of those bytes. When a fan-out stage is a linear
one — `research` is — and its join passes, `tpt` forwards the joined findings
into the next stage's packet: every lane's findings verbatim, each tagged with
the `lane` that raised it, in canonical lane order. The `research-synthesis`
worker reads the engine's own join on its packet's `PRIOR_FINDINGS` header line,
and you are never asked to summarize the seven lanes into it. A
`CHANGES_REQUIRED` content evaluation forwards the blocking findings that own
the route it took and no others. `replay` rebuilds whatever a packet was
compiled with by the same rule that forwarded it, reading the recorded result,
and fails closed if that file is missing or no longer hashes as recorded, so
the packet replays to the same bytes.

A run is bound to the workflow source it was seeded against. Editing
`workflows/pipelines/proper.json`, a fragment, or a schema stops every existing
run with an error; the changed workflow applies to new runs. That is deliberate:
a run cannot claim continuity with a deterministic sequence it is no longer
following.

## Promoting workflow debt

When an ad hoc intervention has been applied enough times to be worth
promoting, an operator:

1. Edits the workflow definition (`workflows/pipelines/proper.json`) or
   fragments (`workflows/fragments/`) to encode the instruction as a
   permanent part of the workflow.
2. Marks the intervention as `encoded: true` in its JSON file under
   `interventions/`.

The engine never auto-promotes interventions, and a recorded intervention never
reaches a packet: nothing in packet compilation reads `interventions/`. An
intervention is a note about guidance the workflow does not yet give, and it
changes no packet and no recorded hash. Promotion is a deliberate human act,
and it applies to runs seeded after it.

## The propers workflow

The following diagram and lifecycle describe the legacy `proper` workflow
(1962 propers synthesis production), with its historical print contract. They
are not the current `proper-study` source path shown above. `proper` and
`proper-finish` were retired on 2026-11-04 and seed no new run; this section
and the version history below it are the record their existing runs are read
against. Its stages are:

```
seed
  ↓
authorize-target
  ↓
scope-gate (programmatic)
  ├─ FAIL → BLOCKED (the target is not authorized; nothing is produced)
  ├─ PASS ↓
resolve-context
  ↓
source-audit
  ↓
research (fan-out, seven read-only lanes)
  ├─ scripture-context
  ├─ patristic-reception
  ├─ liturgical-history
  ├─ theological-synthesis
  ├─ source-citation-coverage
  ├─ cultural-afterlife
  ├─ precedent-search
  ↓ joined findings forwarded
research-synthesis
  ├─ CHANGES_REQUIRED → research → the seven lanes resweep → resynthesize
  ├─ BLOCKED → run ends
  ├─ PASS ↓
source-registration
  ↓ the lanes' retrievals become records in src/sources/
author-proper
  ↓
content-preflight (programmatic)
  ├─ FAIL → content-revision → reevaluate (never research: these are leaf defects)
  ├─ PASS ↓
content-evaluation
  ├─ CHANGES_REQUIRED, a research defect → research → synthesis → registration → author → reevaluate
  ├─ CHANGES_REQUIRED, a brief defect → research-synthesis → registration → author → reevaluate
  ├─ CHANGES_REQUIRED, authoring defects only → content-revision → reevaluate
  ├─ PASS ↓
build-artifacts
  ↓
mechanical-gates (programmatic)
  ├─ FAIL → artifact-revision → rebuild → re-gate
  ├─ PASS ↓
visual-evaluation (AI)
  ├─ CHANGES_REQUIRED → visual-revision → rebuild → mechanical-gates → visual
  ├─ PASS ↓
final-acceptance (programmatic; accepts the artifacts)
  ├─ FAIL → artifact-revision → rebuild → mechanical-gates → visual → accept
  ├─ PASS ↓
publish-artifacts
  ↓
generate-web
  ↓
web-evaluation (AI)
  ├─ CHANGES_REQUIRED → web-revision → generate-web → re-evaluate
  ├─ PASS ↓
install-publication
  ↓
publication-gates (programmatic; accepts the run)
  ├─ FAIL → publication-revision → install-publication → re-gate
  ├─ PASS ↓
ACCEPTED
```

### The lifecycle a run completes

A run is not finished when the PDFs build. The lifecycle is:

```
authorize -> produce -> artifact-accept -> publish -> catalog-wire
          -> publication-accept
```

Authorization comes first and is a separate decision from identity. The 1962
propers collections are closed, and `guidance/liturgy/propers-production-plan.md`
is the maintainer's record of that closure and of every target since reopened.
**A valid permanent identity is not authorization.** The registry and the
profile keep the identities complete and fixed so that a guide, if one is ever
written, can be placed; an identity with no guide is the normal state of the
collection, not a queue entry. `scope-gate` therefore asks three questions and
requires all three: that the identity is one the 1962 calendar registers, that
the provider is one this repository publishes for, and that the production plan
carries an authorization for **exactly** that provider and that identity. A
refusal is terminal — `BLOCKED`, not a revision loop — because a run whose
target was never authorized has nothing to revise.

Authorization is strictly per provider. Authorizing `gpt` for an identity
authorizes nothing for `claude`, and neither authorizes a neighbouring
identity or the series either belongs to. `authorize-target` writes one entry
per provider-and-identity pair and writes nothing at all when the pair is
already recorded.

Publication comes last and is gated in its own right. `final-acceptance`
accepts the *artifacts*; `publication-gates` accepts the *run*, and it is the
only stage that can produce `ACCEPTED`. What it verifies is set out under
Final acceptance below.

Mechanical gates use existing Triptych tools:
- `tools/tpt check-proper-components`
- `make doc DOC=<proper> PROVIDER=<provider>`
- `make doc DOC=<proper>-synthesis PROVIDER=<provider>`

Visual evaluation is performed by fresh AI evaluators who inspect rendered
page rasters produced by `tools/tpt pdf-review`.

Each stage declares how it is run:

- `single`, one fresh subagent: `seed`, `authorize-target`,
  `resolve-context`, `source-audit`, `research-synthesis`,
  `source-registration`, `author-proper`,
  `content-revision`, `build-artifacts`, `artifact-revision`,
  `visual-revision`, `publish-artifacts`, `generate-web`, `web-evaluation`,
  `web-revision`, `install-publication`, `publication-revision`. Every
  authoring and revision stage mutates the canonical leaf, `source-audit` may
  retrieve and write the provenance files, `research-synthesis` is the sole
  owner of `research/scope.md` and the only place the seven lanes' findings are
  reconciled, and `source-registration` is the sole writer of `src/sources/`,
  so each of them owns an authoritative artifact that exactly one agent may
  hold. The publication stages own authoritative artifacts too — the
  scope entry, the installed PDFs, the generated and the tracked web edition,
  the release records, and the catalog cell — one owner each.
  `web-evaluation` is `single` rather than a fan-out because there is one
  conversion to judge and one edition to judge it against; nothing partitions.
- `program`, run by `tpt` itself: `scope-gate`, `content-preflight`,
  `mechanical-gates`, `final-acceptance`, `publication-gates`.
- `fanout/host-max`: `research`, `content-evaluation`, and `visual-evaluation`.
  All three mutate no authoritative artifact — one discovers, two judge — so
  their work is partitioned across lanes that can run at the same time. Nothing
  a lane does to the repository can conflict with a sibling's, because no lane
  writes there; the scratch files a lane does write go in the working area of
  its own that the driver assigns it.

`research` declares seven lanes, in canonical order:

1. `scripture-context`, finding IDs `SCR-`
2. `patristic-reception`, finding IDs `PAT-`
3. `liturgical-history`, finding IDs `LIT-`
4. `theological-synthesis`, finding IDs `THE-`
5. `source-citation-coverage`, finding IDs `COV-`
6. `cultural-afterlife`, finding IDs `CUL-`
7. `precedent-search`, finding IDs `PRE-`

A research lane writes nothing in the repository. It does not touch the
canonical leaf, `propers/verified.md`, `propers/retrieved.txt`,
`research/scope.md`, or any shared source inventory; it typesets nothing,
revises no prose, and does not read or merge another lane's findings. Its only
product is the structured result it returns to `tpt`, and `tpt` forwards the
join of the seven to `research-synthesis`, which owns the integration.

`research-synthesis` integrates and does not research. It runs no web search,
no repository precedent search, and no source acquisition; it hunts no cultural
afterlives and looks for no new witnesses; and it may not fill a gap from model
memory. It selects the notable-and-quotable entries and the interpretive
proposals from what the `cultural-afterlife` and `precedent-search` lanes
returned rather than finding its own. It is an `evaluator` stage rather than a
linear one, so it has three answers about whether the joined seven-lane research
can be authored from: `PASS` sends the brief on, `CHANGES_REQUIRED` sends the
run back through the seven lanes, and `BLOCKED` ends it. See Structured result
formats above for what to submit for each.

`author-proper` reads that brief as immutable input and may not repair it. An
author that finds it insufficient, contradictory, or missing evidence it needs
returns `disposition: "BLOCKED"` naming what the brief lacks, and because
`author-proper` is a linear stage the run stops there: the `advance` that
submitted the result prints the terminal disposition, and the author's summary
is the record of what the research left out. The author has no route back into
`research` of its own: only `content-evaluation` sends a run to another sweep,
and only for a defect it found in work the author already produced. When the
run stops here instead, improve the research guidance or the sources it sweeps,
then seed a new run.

`content-evaluation` declares five lanes, in canonical order:

1. `evidence-discipline`, finding IDs `CON-EVI-`
2. `reception-sweep`, finding IDs `CON-REC-`
3. `synthesis-argument`, finding IDs `CON-SYN-`
4. `citation-integrity`, finding IDs `CON-CIT-`
5. `profile-conformance`, finding IDs `CON-PRO-`

`content-evaluation` is also the one stage that routes its own repairs. Each
blocking finding its lanes raise names `repair_target`, and `tpt` reads that
field to decide where a `CHANGES_REQUIRED` join sends the run — back to
`research` if any of them names `research`, to `research-synthesis` if any
names `brief`, and to `content-revision` otherwise. See Structured result
formats above.

`visual-evaluation` declares four, in canonical order:

1. `density-and-hierarchy`, finding IDs `VIS-DEN-`
2. `page-rhythm`, finding IDs `VIS-RHY-`
3. `fixed-pagination`, finding IDs `VIS-FIX-`
4. `clipping-and-apparatus`, finding IDs `VIS-APP-`

Each lane's fragment under `workflows/fragments/propers/lanes/` states what that
lane alone owns and mandates its distinct finding-ID prefix, so the joined
findings keep stable, non-colliding ids. For the two evaluators the fragments
partition the numbered criteria of the shared stage fragment, with no criterion
invented or dropped; for `research` they partition the questions asked, and each
lane is told which questions belong to the other six. `research-synthesis`
bounds its repeat loop at three; `content-evaluation` bounds its three-owner
repair loop at four from version 22. `research` has no revision loop of its own
— a lane that cannot sweep returns `BLOCKED` and the run stops, and a re-entry,
whether routed from `content-evaluation` or sent back by
`research-synthesis`, is a fresh visit to the stage on the budget of the
evaluator that sent it.

The `proper` workflow is at version 29. The `proper-finish` workflow is at
version 7.

Version 29 and `proper-finish` 7 answer a cold review of the pipelines, run
after `05f2d2fd7c2cf8b3` spent three of its four synthesis rounds draining one
class of defect a site at a time. Three of its eighteen findings are encoded
here; the rest are recorded and unfixed.

`synthesis-preflight` is a program gate between the companion's writers and
its evaluation. `content-preflight` is reachable only from `author-proper` and
`content-revision`, and both are forbidden to write the companion, so every
companion byte a run wrote reached two AI lanes without a program having read
it. The gate runs seven of the thirteen checks under a new `--edition` scope
on `check-content-preflight`: `house-voice`, `structural-meta-labels`,
`proposal-fields`, `references-used`, `identifiers-resolve`,
`unquoted-not-quoted` and `restricted-not-reproduced`. The other six are
excluded because the flag does not narrow them — `bindings-valid`,
`relation-coverage` and the three chronology checks read one record for the
leaf, and `provenance-matches-run` would hold a companion's reviser to a
canonical fact. A refusal routes to `synthesis-revision`, whose repair owners
can act on it; routing it to `content-revision`, which may not write those
files, would have blocked the run at three refusals, because a gate keeps the
finding-id comparison whatever a reviser reports.

The scope had to be resolved and not assumed. Twelve companions define
`\TriptychSynthesisEdition` and input `main.tex`; three do not define it at
all and input their own section list, so a guard in a file they share takes
the canonical branch there, and a resolver that inferred the flag from the
edition's name would have screened the wrong prose in three leaves. The
dropped branch is replaced by spaces with newlines kept, so a refusal names
the line an editor shows and an inline `\fi{}` guard reads as the one sentence
the reader gets. The gate refuses six of the fifteen manifest-era leaves
today, and that set is a strict subset of what `content-preflight` already
refuses: no leaf is refused for the first time by it.

What it does not do is catch the class that prompted the review. A References
entry describing what a cited edition supplied in terms of apparatus the
companion does not print is a semantic claim about its own prose, and none of
the thirteen checks sees it. That wants a fourteenth check, which is a new
check and not a scope.

The standing-findings record is schema 4, and a write now replaces only the
recording stage's entries. Both propers pipelines have declared
`records_standing_findings` on `content-evaluation` and on
`synthesis-evaluation` since the edition sequence split the two evaluations
apart, and the synthesis evaluation always runs last, so while the file was
rewritten whole it deleted every content-lane advisory, accepted finding and
observation on every run that reached `derive-synthesis` — the v25
`web-evaluation` failure recreated by giving a second stage the same
declaration. Run `05f2d2fd7c2cf8b3` lost `CON-EVI-002` that way: a real defect
in `research/scope.md`, correctly left unrepaired because no stage of that
pipeline may write the brief, which afterwards stood nowhere in the tree.
Entries are keyed by the stage that raised them, `[[stages]]` carries one
header per stage that has spoken, and a `PASS` writes its own header with no
entries, so "evaluated and nothing stands" and "nobody has looked" stay
different facts per stage. A schema 1, 2 or 3 file is upgraded rather than
discarded: it was written whole by one stage and names it, so its entries are
attributed there and superseded only when that stage speaks again.

Four revising stages are told that `generation-metadata.tex` exists.
Version 27 told three; `artifact-revision`, `visual-revision`, `web-revision`
and `publication-revision` were not, and two of them are authorised to change
what the document says. The cost is not only a stale timestamp: it disarms the
one check that could catch a late edit, because `check-generation-metadata`
compares the rendered PDF's ModDate against the source declaration, so an edit
that does not move the timestamp leaves both sides consistent at the stale
value. The instruction is conditional where it has to be — a catalog cell and
a release record are not files the document builds from, and
`publication-revision` may not rebuild, so there the normal answer is to leave
the record alone and the exceptional one is `BLOCKED`.

Two fragment sentences that contradicted the engine go with it.
`content-evaluation` told a lane the record holds no advisory and to mint a
fresh id when restating one, which is the id churn the record exists to stop;
it now names all four collections. `result-format` told every evaluator that
an accepted verdict reaches the tracked record, which is false for
`visual-evaluation` and `web-evaluation`, neither of which records standing
findings and after neither of which a recorder runs; that is now hedged the
way the observations paragraph already was.

A gap the review names and this version does not close: those two stages
cannot recover the ids they minted in an earlier iteration. Their fan-out lane
packets carry an empty `PRIOR_FINDINGS` by design, they may not read earlier
results, and the tracked record never receives their findings. In
`05f2d2fd7c2cf8b3` the driver handed those ids back by hand, and without that
two `accepted` ids would have been re-raised as blocking and refused, costing
all four lanes their work. A second gap: escalations are still written whole
from the run ledger, so a new production over a leaf drops the escalations a
previous one recorded.

A run seeded against `proper` 28 or `proper-finish` 6 fails closed and is
seeded again.

Version 28 and `proper-finish` 6 answer a run that blocked while converging.
`6fb5fba4867eb8cf` failed eight consecutive content evaluations with a repeat
budget of 1 of 4 and never once a repair its reviser could not make. What
stopped it was the absolute ceiling, which is the right stop for a document
that keeps failing and the wrong one for a review that keeps finding. Four
changes follow from that, and one from the run after it.

`max_novel_iterations` bounds a third counter: consecutive failures that
repeated nothing and left nothing unrepaired. Both evaluations declare 3, so
three rounds of genuine new work still run and the fourth stops the run with a
message that asks a person to decide whether the standing findings are worth
another round. It is not a verdict on the leaf.

`review_scope` puts `REVIEW_SCOPE` in every evaluation packet after the first:
the leaf-relative files that changed since that stage last read the document.
Lanes read the whole document once and the diff thereafter. A blocking finding
against a file outside it, whose id is not already standing, must carry
`out_of_scope_reason`; without one the engine refuses the submission, and on a
fan-out stage that costs every lane's work, so check it before you join.

`accepted` is a fourth severity for a defect that is real and not worth a
repair round. It carries `accepted_because`, takes no repair owner, blocks
nothing, and binds the run: a later round that raises the same id as blocking
is refused. Accepted findings and advisories are both written to the leaf's
standing findings record, which is now schema 3, so a judgement outlives the
round that made it.

`synthesis-evaluation` admits a second repair owner, `seam`, routed to
`synthesis-revision`, which now declares `repairs: ["derivation", "seam"]`.
A `seam` finding is a defect in canonical prose that both editions input and
only the companion's form makes visible. Run `da04e65ca4ec963b` raised nine
against one companion, and the two that were seam defects reached a reviser
forbidden to repair them; it reported them unrepaired, correctly, and under v5
the next round would have raised them again until the budget ran out.

Version 27 and `proper-finish` 5 encode what three Claude productions of the
Fourteenth, Fifteenth and Sixteenth Sundays asked for. Two reached the
content loop's absolute ceiling with their blocking counts still falling
(18, 17, 10, 5, 5, 3, 3, 3 in one; 18, 12, 10, 8, 7, 5, 7 in the other) and
their last findings genuinely new; the third died at a host limit one lane
short of a complete evaluation. Their handoffs named the same causes.

`content-evaluation` gains two criteria. Criterion 13, fidelity to the
appointed texts, asks whether what the guide says an appointed text says,
asks or does is so — three false assertions about a Collect stood through
three and four consecutive evaluations of one leaf as observations, and four
lanes said in their notes that no criterion owned them; the
evidence-discipline lane owns it. Criterion 14, fidelity to the guide itself,
asks whether the guide's statements about its own contents are true of the
built edition; the profile-conformance lane owns it. Criteria 4 and 5 regain
the clauses of the profile paragraphs they are drawn from — each substantial
claim one fullest home, repeated quotations and recaps removed, the
interpretive section a discovery section and not a recap — after the
synthesis-argument lane escalated the gap three times in one production.
Criterion 1 asks that a claim carry one bound wherever it recurs, and
criterion 7 binds a collection-wide count to the sweep behind the guide,
because a sibling leaf landed in the repository between an authoring and its
evaluation and falsified a count no lane had swept.

`proper-finish` gains `brief-revision`. That pipeline begins after research
and had no stage that could write `research/scope.md`, so a brief defect
found there had no owner: two productions recorded a stale brief layer that a
later authoring pass would regenerate and a wrong biblical locus the leaf had
fixed and the brief still carried. Its content evaluation now admits `brief`
beside `authoring`; a `brief` finding routes to `brief-revision`, the brief's
one writer in that pipeline, which corrects the sentence in place and hands
the run to `content-revision`, where the same evaluation's `authoring`
findings arrive under `CARRIED_FINDINGS`. `proper`'s route is unchanged:
there `research-synthesis` remains the brief's only writer. The finish
pipeline's content loop takes the same four repeats as `proper`'s, and both
declare their absolute ceilings — eight and ten.

The standing findings record now carries the run's escalation ledger under
`[[escalations]]`, from every stage, so the decision an escalation asks of a
maintainer outlives the run directory; seven escalations of one production
survived only because a driver copied them into a handoff by hand.

Three revising stages are told about `generation-metadata.tex`, which only
the author had been told existed: `content-revision`, `derive-synthesis` and
`synthesis-revision` bring the revision timestamp forward and record their
contribution, after a companion derived at 19:06 was found stamped 17:30.
`content-revision` now revises the canonical edition alone, as the sequence
requires, makes the smallest change that clears a finding and re-reads it in
place, sweeps a class that has survived a site-by-site repair, and compares
the rebuilt page count against the build it started from, since a 28-word
repair once surfaced as a widow forty-five pages downstream. `derive-synthesis`
treats the canonical edition's statements about the companion — `format.tex`'s
`\editionnote`, the scope appendix — as constraints to satisfy, and the
companion-conformance lane owns them. `check-proper-components --aux` requires
the brief synthesis to begin on page 3: it verified only that three anchors
were adjacent, and accepted a whole reader order displaced by a page-1
overflow. That version made `source-registration` regenerate the then-tracked
source projection it changed. Current source-only runs instead check the
outside-Git working source projection during research and the complete browser
descriptor at installation, as the current `proper-study` path above explains.
Every agent's brief says it is the whole of its dispatch and spawns
nothing, after a lane that fanned out inside itself exhausted a host's budget
and took four siblings down with it. And `author-proper` and
`derive-synthesis` declare the component manifest in the profile's reader
order, the disagreement between the profile and `check-proper-components`
having been settled on 2026-09-06 in the profile's favour.

A run seeded against `proper` 26 or `proper-finish` 4 fails closed and is
seeded again.

Version 26 sequences the two editions largest first, and stops an advisory
from being a queue.

Until now `author-proper` wrote the canonical guide and the synthesis
companion together, and `content-evaluation` judged both at once. Every lane
read two documents, every finding was repaired in two places, and a class of
defect existed that cannot exist under a sequence: a claim corrected in one
edition and left published and wrong in the other, because the reviser
repaired the file the finding named and not its twin. The canonical content
loop now settles the larger edition alone. Only when it passes does
`derive-synthesis` write the companion from it, and `synthesis-evaluation`
— two lanes, `derivation-fidelity` and `companion-conformance` — judges the
companion against the settled canonical edition, routing repairs to
`synthesis-revision` under the single owner `derivation`. Neither the
canonical prose nor the brief may be touched from there.

That sequence also gives an owner to a class nothing owned. Prose duplicated
between the two editions was recorded as an unowned observation at six
consecutive iterations of run `e4aebcbd941b6b1a`, by two different lanes, both
saying plainly that no criterion reached it. It is decidable only when one
edition is fixed and the other is being derived from it, which is exactly
where `derivation-fidelity` now stands.

Version 26 also forwards advisory findings. `ADVISORY_FINDINGS` is a third
packet header beside `PRIOR_FINDINGS` and `CARRIED_FINDINGS`: it carries the
findings an evaluation chose not to block on, to whichever stage the route
sent the repair. They gate nothing, spend no iteration budget, and are owed no
entry in `finding_dispositions`; naming one there is refused exactly as a
finding the engine never forwarded is. Before this, an advisory reached
nobody, and a lane holding a real defect it did not want to block on had one
way to be heard: raise it as blocking a round later. Lanes did. In run
`e4aebcbd941b6b1a`, 19 of 62 blocking findings — 31% — were the raising lane's
own advisory from an earlier round, promoted a mean of 1.1 rounds later, and
the blocking counts read 18, 12, 10, 8, 7, 5, 7 while the backlog behind them
refilled every round. `common/result-format.md` now states that severity is a
verdict and not a queue position, and that promoting an advisory to blocking
is forbidden.

Version 26 and `proper-finish` 4 also encode two findings from run
`efff3a6f73c1f451`, which blocked at `content-evaluation`'s absolute ceiling
with four of five lanes passing. Criterion 12 now states the conforming form
of an evidence bound — witness, text or reading as the subject, with a worked
example — and says that a criterion 12 repair which removes such a bound, its
qualifying adjective included, trades this criterion's defect for criteria 1
and 2's; that oscillation cost that run three regressions, the last of which
stopped it. Criterion 12's out-of-scope list gains `Generation Metadata`,
which the profile mandates and whose content the metadata standard fixes, so
a lane is no longer left to decide unaided whether a profile-mandated section
is a defect from its first word. And the id-stability instruction is
reconciled with the engine: a fan-out lane's packet carries an empty
`PRIOR_FINDINGS` by design and it may not read earlier results, so it cannot
recover the ids it minted before; the ids it can recover, and must reuse, are
the standing blocking findings in the leaf's own
`evaluations/blocking-findings-v1.toml`.

Version 25 moves the iteration budget onto the reviser's own report. A stage
declaring `reports_repairs` returns `finding_dispositions`, one entry per
blocking finding it was given; where such a report exists it displaces the
comparison of finding ids, and where none does -- a fan-out `research`
re-entry has no author to speak for it -- the comparison stays, now refined
by version 24's rule that an id returning under a different owner is
progress. A gate keeps the comparison whatever a reviser says, because a
gate's ids are its own check ids and a repeat there is the tool re-running.

It also declares `document_root` on both pipelines, so the packet header
carries `DOCUMENT_ROOT` and `REPAIR_TARGETS`; gives `content-evaluation`
`records_standing_findings`, so an evaluation's blocking findings and its
lanes' observations reach a tracked file instead of only ignored output; and
adds the `house-voice` and `proposal-fields` prose screens to
`content-preflight`, taking it to thirteen checks after the merged
`chronology-annotations-current` contract.

A run seeded against `proper` 24 or `proper-finish` 2 fails closed and is
seeded again.

The convergence branch first called its change version 23; main independently
used that number before the branches met. Runs `ca03f1b357e7ec25` and
`90dcdddcb6780e60` asked for the convergence-branch form, which changed the
content loop in five places.

Both pipelines declare `document_root`, `src/{provider}/{proper}`, and the
packet header carries the resolved path as `DOCUMENT_ROOT`, where the hash
covers it. The arguments already decided that path, and a worker asked to
assemble it from `ARGS` makes one inference too many where a leaf of the same
name exists under more than one provider: a max-effort evaluation lane swept
`src/gpt/...` to completion against a packet reading `"provider": "claude"`,
and an unrelated `git status` is what caught it.

The five bounded-revision stages declare `reports_repairs` and return
`finding_dispositions`, one entry per blocking finding they were given,
`repaired` or `not-repaired`. That is what the repeat budget reads where it
exists; Iteration bounds above says what still reads finding ids and why. The
declaration is per stage because not every repairing stage can make the
report — a fan-out `research` re-entry returns a result the engine composed
from its lanes, and no agent wrote it.

`content-evaluation` declares `records_standing_findings` and writes the
blocking findings and observations standing against the leaf to
`<document_root>/evaluations/blocking-findings-v1.toml` after each evaluation,
terminal ones included. Only that stage writes it: every evaluator used to, so
a `web-evaluation` asking for changes could replace a leaf's content findings
with findings about generated HTML. Nothing reads the file back into a run.
Carrying it forward is owed work, on the terms the run-state section above
sets out.

`content-preflight` gains `house-voice` and `proposal-fields`, making eleven
checks. Both are prose screens and both sit in the gate rather than in the
evaluation behind it because the evaluation demonstrably cannot afford them:
three successive max-effort evaluations of one leaf spent an entire iteration
budget draining the house-voice class one layer at a time, and a proposal that
substituted a heading of its own for one the profile fixes was located by four
separate max-effort sweeps and reported by none, because it sat between two
lanes' criteria.

Evaluator results may carry `observations`, and the content lanes gain owners
for three classes that had none: the mandated proposal fields to criterion 5,
stated counts to criterion 7 — now "Citations and stated counts" — and the
appointed Latin's orthography against `propers/verified.md` to criterion 2.
Criterion 12's scope ambiguity is settled in favour of its governing sentence,
with the enumerated sections demoted to a checklist that is explicitly not the
boundary.

`proper-finish` version 2 takes the same `document_root`, the same two
preflight checks, the same five `reports_repairs` declarations and the same
`records_standing_findings` on its own `content-evaluation`. A run seeded
against `proper` version 22 or `proper-finish` version 1 fails closed and is
seeded again.

Mainline version 24, developed independently before the merge, closes the
structural-label gap in the reader-first and declarative-discipline contracts.
A thesis may
open a thematic section directly as prose, but a reader-facing `Governing
thesis`, `Thesis`, `Key takeaway`, `Argument map`, or `Reading order` heading,
box title, run-in label, or table heading is editorial scaffolding rather than
substance. One is a categorical defect; it does not inherit the recurrence
threshold that distinguishes a process-prose habit from a necessary local
qualification.

The author now audits every structural label in both editions, the
profile-conformance lane routes one forbidden structural label to authoring as
a blocking finding, and precedent search may reuse a prior leaf's substantive
movement only after current guidance permits its scaffold. The
`structural-meta-labels` check enforces the five named
forms on structural surfaces without treating their appearance in ordinary
prose as a hit. The contract binds from `proper` v24 and `proper-finish` v2;
both gates also run `provenance-matches-run`, so a current run cannot escape
the check by carrying an older version in the leaf. Historical publications
remain out of scope until substantive revision. A run seeded against `proper`
version 23 or earlier or `proper-finish` version 1 fails closed; seed it again.

The `proper-finish` workflow is at version 7. Version 1 remains the historical
authoring-to-publication rescue contract; version 2 changes no topology or
repair ownership, but adopts the same authoring fragment, structural preflight,
profile evaluator, and fail-closed version interlock as `proper` v24. Version 4
takes `proper` v26's edition sequence and its advisory forwarding: the
canonical guide is settled before `derive-synthesis` writes the companion, and
`synthesis-evaluation` judges the companion against it. Because this pipeline
begins after research, it admits `authoring` for the canonical loop and
`derivation` for the companion, and no other owner.

Mainline version 23 did two things, both about what a run leaves behind rather
than how far it gets.

The first was the source library. Research lanes retrieved whole works and left
them in scratch with nothing recording where they came from, so a source the
run had read in full could not afterwards be registered: the bytes survived and
the URL did not. Every research finding now carries a `retrievals` list — url,
sha256, byte size, media type, path, date and measured extent — and a new
`source-registration` stage runs between `research-synthesis` and
`author-proper`, reading those receipts and writing `src/sources/`. It is the
only stage of a run that may write the library, and it exists so that the
author binds records that are there rather than reporting registrations nobody
in the run could perform.

The second was the same budget version 22 widened, read from the other side.
`CON-CIT-007` was raised naming `research`, research recorded the evidence it
asked for, and the next evaluation raised the same id naming `authoring`
because the leaf had still not cited it. Version 22 bought that run a fourth
allowance so the route could be taken. Version 23 stops the charge being made
at all: a standing id that comes back naming a *different* repair owner is not
a repeat, because the defect moved rather than survived. The same id to the
same owner still is, so an evaluation that keeps failing still blocks on
exactly the failure it always did. A run seeded against version 22 or earlier
fails closed; seed it again.

The `proper` workflow was at version 22. Version 22 gave
`content-evaluation` four repeat-budget slots for its three ordered repair
owners. The first failed evaluation spends one slot before any repair owner has
run, so the former ceiling of three could stop a defect before its third owner
was dispatched. Run `ce4ecd514b64d2f9` demonstrated the failure: its fourth
content evaluation found that research had supplied the evidence requested by
`CON-CIT-007` and assigned the remaining bibliography correction to
`authoring`, but the evaluator reached 3/3 repeats before `tpt` could take the
declared route to `content-revision`. Four retains a hard repeat bound while
admitting the initial finding and one visit to each declared owner. The
regression replays that run's four evaluation results and requires the fourth
to emit the authoring packet rather than `BLOCKED`. A run seeded against
version 21 or earlier fails closed; seed it again.

The `proper` workflow was at version 21. Version 21 closes the citation-handoff

Version 21 closes the citation-handoffgap proved by run `dae51f4a7715c7f9`. The cultural-afterlife lane had gathered
exact titles, institutions, stable URLs and loci for the retained online
witnesses. Synthesis reduced those records to generic labels in the immutable
brief while directing the author to carry stable links "from this brief". The
citation evaluator then combined leaf omissions with those absent brief values
in one `authoring` finding and said the brief held details it did not hold. The
author correctly refused to retrieve around its immutable input and the run
ended `BLOCKED`.

The cultural lane now returns a complete citation bundle for every retained
online witness and corroborant; synthesis must preserve each bundle in
`research/scope.md` and compare it with the lane finding before `PASS`;
content evaluation must find every requested value in the brief before naming
`authoring`, and must split a mixed evidence-and-leaf defect by repair owner.
The regression checks both the source fragments and the packets workers
receive. A run seeded against version 20 or earlier fails closed; seed it
again. A terminal v20 run is evidence, not a resumable v21 run, and a terminal
v21 run is evidence, not a resumable v22 one.

The `proper` workflow was at version 20. Version 20 closes the fresh-leaf gap in
`resolve-context`. That stage runs before `source-audit`, which is ordinarily
the first stage to create a new provider leaf. Version 19 invoked
`proper-chronology record --write` while the leaf did not exist, treated the
writer's refusal as an answer, and could report `PASS`; `source-audit` then
created the leaf, leaving `research/chronology.toml` absent until
`research-synthesis` correctly stopped the run.

`resolve-context` now creates `src/<provider>/<proper>/research/` before
invoking the chronology writer and verifies that the generated record exists.
Directory creation, writer refusal, and a missing record are required-work
failures: the stage returns `BLOCKED`, never `PASS`. The regression starts
with no provider leaf, materializes only that directory, runs the real writer,
and proves the record can be created. A run seeded against version 19 or
earlier fails closed; seed it again.

The `proper` workflow was at version 19. Version 19 told the content evaluation
that the leaf builds two documents. It always had: `main.tex` builds the
canonical guide, `synthesis.tex` builds the synthesis edition beside it, and
which prose reaches which reader is decided by `\ifdefined` branches and by
section files only one of them inputs. The visual evaluator was told this from
the beginning — its inspection method says in as many words to inspect both the
canonical and synthesis PDFs — and the content evaluator was told the opposite
by omission, being sent to read "the canonical proper leaf".

Run `ca03f1b357e7ec25` shows the cost. Three content evaluations across five
lanes read the canonical build, raised findings against sections by name, and a
reviser repaired the file each finding could be read as naming. The same claims
stood uncorrected in the synthesis edition's own section files, which no lane
had opened, and nothing downstream would have caught it: the mechanical gates
measure rendered pages, and both editions render.

Two rules answer it, and neither is a hint. `content-evaluation` now opens with
how to find out what a leaf builds — list the top-level `.tex` files, follow the
inputs and the branches both ways, and write down what each document puts in
front of a reader — and requires every finding to name the file the defect is
in rather than the section it belongs to, because two files answer to "the
detailed commentary" and a reviser told only the section repairs one of them.
Each of the five content lanes carries what its own criteria must do with that:
a rendering composed in the edition nobody opened is still composed, a short
form reaching only the synthesis can stand flat a lead the canonical prose
bounded, reader order is a property of a built document so a second edition has
its own, voice and disagreement live in prose written at two lengths on two
passes, and the synthesis lane can leave the very synthesis it judges unread.
`content-revision` is told that a repair to one edition's prose is not a repair
to the other and that it re-reads both after every edit, and `author-proper` no
longer describes the synthesis as mechanically derived — it is the same build,
and the prose that reaches one edition alone is prose the author wrote for that
edition and must keep true.

Version 19 also owns the process fact behind that repair, since the fragments
are where a rule has to go. During the run a lane needed the two-editions rule,
and it reached the lane as an instruction added to a brief at the console
rather than as a fragment. Nothing in the packet carried it, the digest did not
move, and the run cannot be replayed into the state it actually ran in. A lane
that needs something its packet does not carry has found a fragment defect, and
it is repaired here, at a version, or escalated — never supplied beside the
packet.

The same version closes the last input a console still owned: how hard the
dispatched model thinks. Every other dispatch decision was already declared and
hashed — which stage runs, by one agent or by five lanes, on which fragments,
against which schema — while the reasoning effort was whatever the driver
picked. Two hosts could answer identical packet bytes at two levels and the run
recorded neither.

Stages now declare `effort`, resolved most specific first: the lane's own, then
the stage's, then the workflow's `default_effort`. It rides in the packet
header, where the packet hash covers it, and it is printed in the driver
instructions beside the lane it belongs to. A gate declares none and is
refused if it tries: tpt runs a gate, no agent does. The levels are `low`,
`medium`, `high`, `xhigh` and `max`, and a word outside that set fails the
workflow at load rather than reaching a host that would ignore or guess at it.

What `proper` declares, and why:

- `xhigh` is the default, and what the long-horizon stages run at: seed
  through the brief, the authoring, and every revision. It is the level tuned
  for work that has to hold a whole document in view.
- `max` is paid for at one judgment, in the two places that judgment is made:
  deciding what this repository does not hold. `source-audit` collates the
  appointed text against the controlling witness, and the research lane
  `source-citation-coverage` decides what is attested and what is still a
  lead; `content-evaluation` is then the pass that gates publication on the
  scholarship, and all five of its lanes run there. This is where the corpus
  actually fails — the Fourteenth Sunday spent three revision rounds stripping
  claims resting on witnesses the repository does not hold — and it is the
  only place the extra cost buys anything.
- `high` covers the mechanical stretch, where the answer is checkable rather
  than judged: `build-artifacts` and `artifact-revision`, the page-by-page
  `visual-evaluation` and its revision, `publish-artifacts`, the web
  conversion, evaluation and revision, and `install-publication`.
- `low` is declared by no stage. It is the level for a single locus or a
  single hash check, and no stage of this workflow is one; a driver's own
  narrow lookups are not stages and are not governed here.

Raising a level is a version bump like any other, because it moves the digest
and invalidates every run in flight. That is the intended cost: an effort
level chosen per run, at the console, is exactly the unrecorded input this
version exists to remove.

A run seeded against version 18 or earlier fails closed; seed it again.

The `proper` workflow was at version 18. Version 18 settled who owes a source
record, because a run had just ended over one nobody owed. Run
`5f2d2447ee8d4445` reached `author-proper` with a complete brief — five
audited gallery entries carrying both texts, exact loci, wording checks and
rights status, and a page-2 dossier resting on witnesses the lanes had
opened — and blocked, correctly under the instructions it had, because the
brief told it to register and bind those witnesses before publishing them.
Nothing in this workflow may register a source: `src/sources/` is written
outside a run, the research lanes are read-only, and the author may not
retrieve. Another pass through the lanes could not have met the request
either, so the run had one disposition available and took it.

The demand starts in `source-citation-coverage`, a diagnostic lane, so the
correction is in what that lane may call a defect. A witness no lane reached
is missing evidence, and the lanes can be sent back for it. A witness a lane
checked, whose work, edition and locus are known, is a claim the guide may
print on that citation, and that the library holds no record for it is a
provenance note rather than a bar. `guidance/sources.md` had said so all along
— a schema version 1 binding file requires no machine ID for every sentence,
and stable ids do not replace intelligible citations — and this Sunday's own
published gallery was printed on exactly such citations: its three entries
name Milton, Burnett and Keynes by work and locus, while the leaf's binding
file holds thirteen entries, not one of them a cultural witness. The lane, the
brief and the author now each carry that distinction in those words, so a
coverage finding can no longer reach the author as a bar it is forbidden to
clear.

Version 18 also gives `research/source-bindings.toml` a producer. The source
system requires the file of a publication and `content-preflight`'s
`restricted-not-reproduced` reads it to hold the guide's own text against the
rights recorded in `src/sources/`, but no stage was told to write it and no
fragment has ever named the file. Every leaf that carries one got it beside
the run rather than from it, and a leaf this workflow produced from scratch
would have failed that check with no repair target able to fix it.
`author-proper` now owns the file, bound twice over. It binds only ids
`tools/source-library fingerprint` resolves, taking the fingerprint from the
tool rather than typing one, and its `states` and `verified_on` may go no
further than the brief and the leaf's own `propers/verified.md` provenance
support. Registering a source stays outside the run.

`content-preflight` carries a ninth check for the same reason.
`bindings-valid` runs the source library's own validator and reports the lines
naming this leaf's file: every id one the library registers, every role and
state a word the schema knows, every reviewed state carrying the fingerprint
its bound record computes to now. Until this version the only thing in a run
that read the file was `restricted-not-reproduced`, which reads two of its
fields, and the tree shows what that costs — a published leaf carries a
binding whose fingerprint moved with its source and which no gate saw. An
error in another publication's file is counted and left to it, because failing
a production over a defect it did not write and may not repair is not a check;
and a fingerprint the validator refuses is not a value to paste back, since it
says the bound record moved and what the leaf rests on it for is read again.

Two things stay outside the run, and the second is worth saying because the
file is new to it. Registering a source in `src/sources/` is one. The
inventory sequence `guidance/sources.md` prescribes for a source-bearing
change is the other — `tools/tpt source-inventory refresh`, the provider's
classification review, `source-family-migration refresh`, then `make
check-sources` — and no stage runs any of it. That was already true of every
source surface a run writes, `main.tex` included; the binding record joins
them, and the refresh is the maintainer's after a production, not the
production's.

A run seeded against version 17 or earlier fails closed; seed it again.

The `proper` workflow was at version 17. Version 17 wired the propers to the
Scripture chronology corpus, which is now the only place a proper guide may
get a biblical date from. `guidance/scripture-chronology.md` §14 states the
rule — a publication that needs biblical chronology MUST read the corpus and
MUST NOT independently infer, research, harmonize or assign a replacement —
and until this version nothing carried it into a proper. Each guide found its
own dates, from whichever commentary or chronological table a research lane
reached, and a wrong year read exactly like a right one on the page.

`resolve-context` now writes the corpus's answer for the formulary's own
appointed verses to `src/<provider>/<proper>/research/chronology.toml`,
through `tools/tpt proper-chronology record --write`. The record is generated
from the calendar's citation encoding and `scripts/_chronology.py`, and it
carries the stable ids §14 asks a consumer to hold — event or
composition-unit id, relation, profile — beside the source's own label.
`research-scripture-context` reads it instead of researching a date;
`research-synthesis` restates it in the brief as the
`Scriptural chronology audit`; `author-proper` prints from it through two
macros, `\chronology{subject}{relation}{label}` for one assertion and
`\chronodate{element-keys}{content}` for one dossier row's date cell.

`content-preflight` carries two further checks, making eight, and version 18's
`bindings-valid` a ninth. Version 24 adds both
`chronology-annotations-current` and `structural-meta-labels`, making eleven;
the two prose screens described below bring it to thirteen.
`chronology-record-current` regenerates the record from the corpus and
refuses a leaf whose copy has drifted — the record is generated, so the
repair is to rewrite it and re-read the prose that rested on it, never to
edit it toward the guide. `chronology-claims-supported` refuses a
`\chronology` claim the corpus does not make at the verses that element
appoints, and, from this version, refuses a date cell that prints any figure
outside such a claim or an appointed Scripture with no cell at all. Where the
corpus answers `undated-in-tradition` or `research-pending` there is nothing
to print, and the guide states the absence rather than filling it.

The contract binds from v17 and the leaf says which version produced it, so
the five leaves published before this wiring — which state `proper` v11 or
`unknown` — are reported out of scope rather than refused for work that was
correct when it was done. The two checks interlock with
`provenance-matches-run`: a stage cannot dodge the chronology contract by
understating its version without failing the check that holds that version
against the run driving it. A leaf that carries a chronology record is held
to it whatever version it states, so deleting the record is not an escape
either. A run seeded against version 16 or earlier fails closed; seed it
again.

The `proper` workflow was at version 16. Version 16 gave that producer a
verifier. Version 15 told `author-proper` to copy the run's identity off its
own packet header into the `\AIGenerationProvenance` record, and nothing read
what it wrote: an instruction obeyed and an instruction ignored left the same
tree, and the one leaf that already had a record stated the version of the run
before the one that wrote it, because a `v10` in the prose of an
`\AIModelContribution` survived a v11 pass and became a structured fact.
`content-preflight` now carries a sixth check, `provenance-matches-run`, which
holds the record's workflow, version, source digest, run id and seed commit
against the run driving the stage; any one of them wrong fails the gate to
`content-revision` with the mismatch named. `install_commit` is not compared —
it is legitimately `unknown` while the document is being written, since the
commit the artifact enters the tree on does not exist yet.

Only the run can settle this, and until now a gate command could not name the
run at all: a check command was substituted from the run's normalized
arguments and nothing else. Gate commands are now substituted from those
arguments *and* the run's own identity, under a reserved `run.` namespace —
`{run.workflow_id}`, `{run.workflow_version}`, `{run.workflow_digest}`,
`{run.run_id}`, `{run.repo_commit}`. The dot is what keeps the two apart: an
argument name is a plain identifier, so a workflow that declares an argument
called `run_id` still gets `{run_id}` for its value and `{run.run_id}` for the
engine's, and an argument in the reserved namespace is refused when the
definition loads and again when a gate runs. Run facts are shell-quoted
exactly as arguments are, and substitution is now a single pass, so no
supplied value can smuggle a placeholder into what a later name expands to. A
run seeded against version 15 or earlier fails closed; seed it again.

The `proper` workflow was at version 15. Version 15 gave the workflow a
producer for the record every document is required to carry. The
`\AIGenerationProvenance` record states which workflow, at which version and
which source digest, under which run and from which seed commit, produced a
document; `check-generation-metadata` requires exactly one of them in every
leaf; and nothing wrote it. The engine held all five facts from the moment a
run was seeded and handed the worker four of them in the packet header, so
`author-proper` — and `content-revision`, which quotes the same fragment — now
names the header fields to copy and forbids taking any of them from the leaf's
existing record or from the prose of an earlier contribution, which is how the
one leaf that had a record came to state the version of the run before the one
that wrote it. The fifth fact, the run id, was the one the header did not
carry, so the packet header now carries `RUN_ID`; it is the engine's own hash
of the workflow, version, seed commit and arguments the header already states,
so it adds no input and no packet's determinism changes. `install_commit`
stays `unknown` at authoring time: the commit an artifact enters the tree on
does not exist while the artifact is being written.

The `proper` workflow was at version 14. Version 14 made `seed` refuse an
identity the 1962 calendar does not register, by giving `document_discovery` a
`validator` the engine runs before a run exists. Discovery answers which
documents are authored; it cannot answer whether an unauthored identity is
real, and `authorize-target` — the stage that writes the scope ledger — runs
before the `scope-gate` that used to be the first deterministic refusal. So a
mistyped or invented id could get a worker as far as recording an
authorization for a proper that does not exist. The registry decides, the
workflow keeps no list of its own, and a registered but unauthored identity
still seeds exactly as before.

The `proper` workflow was at version 13. Version 13 made `publication-gates`
verify the publication rather than its shape. The gate had twelve checks and
every one of them asked whether a file was in place; nine more now ask whether
what is in place is right. `installed-pdf-matches-accepted` compares each
installed PDF byte for byte against the build artifact `final-acceptance`
accepted, which `publish-artifacts` used to ask a worker to confirm.
`release-record-valid` reads both release records and holds their
`schema_version`, `id`, `catalog`, `status` and `authorization` against this
publication instead of testing that the files exist.
`catalog-read-link-resolves` binds the catalog's `Read` link to a reader the
site builds — since 2026-11-04 `web/<provider>/<proper>.html` is converted from
the leaf's TeX at site-build time and no Markdown copy is tracked, so the check
proves the leaf's outputs convert — and requires the link to sit in the same row
as this provider's PDF link. `other-provider-cell-unchanged` requires this
identity to own exactly one catalog row, exactly one cell in it to name this
provider, and every other provider's cell in that row to hold its own
well-formed state: the bare word `Planned` or links of its own.
`publication-marker` requires the row's stable marker in the form the release
tooling reads, the bare leaf id for the manifest's primary provider and the
`<provider>:` prefixed form for any other. And four site checks —
`check-release-bindings`, `check-public-alpha`, `check-document-catalogue` and
`check-web-editions-current` (since 2026-11-04 `web-edition check --leaf`) —
are now gate checks judged by exit code rather
than steps `install-publication` asked a worker to run and report on. The
fragment keeps the one thing in that step that writes,
`make refresh-release-bindings ADOPT=1`. No stage, lane or transition changed;
what changed is that no worker's account of a check now stands between a run
and `ACCEPTED`.

The `proper` workflow is at version 12. Version 12 put the house voice into
the fragments a worker is handed: `author-proper` now carries the declarative
and tradition-inhabiting rules that `guidance/editorial.md` owns,
`content-revision` says a voice finding is repaired by rewriting the sentence
and never by deleting what the sentence was about, `content-evaluation` gained
criteria 11 and 12 and rewrote criterion 6 so it asks whether a disagreement is
present and attributed rather than whether the guide says it preserved one, and
the two lanes that own those criteria say so. Four instructions that were
producing the defect went with it: the research lane's "bounded and
correctable", which was right for a `notes` field and reached the printed page
in seven places; the afterlife lane's limiting qualification, which both
providers printed as a per-entry block; the synthesis brief's register, which
the author was inheriting along with the conclusions; and the profile's
requirement that a signpost-only scan recover the principal limits, which a
guide can satisfy only by printing the limits as signposts. It changed no
stage, no lane and no transition, and it needed no repair target of its own. A
voice defect is `authoring`: the material was researched and the prose is what
mishandled it. The one case the author cannot repair — a passage the evidence
gives no Catholic reception for at all — is `research`. Version 10's third
owner, `brief`, does not arise for criteria 11 and 12: a reception that was
swept and never carried into the brief is a criterion 3 defect, and the
ordinary discriminator already routes it.

The `proper` workflow is at version 11. Version 11 is what two production runs
driven to completion asked for, and it changes the content loop in five places.

`content-evaluation`'s iteration budget now charges repetition rather than
failure. `max_iterations` bounds the number of failures that re-raise a
blocking finding the stage already had standing; the first failure of a streak
is charged too, because it has nothing to repeat and because exempting it would
loosen every declared limit by one. An evaluation that raises different ids has
found different work and costs nothing against that budget. A second bound,
`max_total_iterations`, defaults to twice `max_iterations` and caps consecutive
failures however novel they are, so a stage that finds something new forever
still terminates: at this version `content-evaluation` declared
`max_iterations: 3`, so its ceiling was six. (Version 22 raised the repeat
allowance to four and the ceiling with it to eight; six is now
`proper-finish`'s figure, that pipeline's `content-evaluation` still declaring
three.) Run
`b68cca80edb75854` blocked at three under the old rule with four of five lanes
passing and one finding standing, which the lane that raised it recorded as its
own miss at the earlier iterations rather than a regression.

A blocking finding now reaches its owner even when a different owner wins the
route. Each repairing stage declares the targets it owns in a `repairs` list —
`research` for `research`, `research-synthesis` for `brief`, and both
`author-proper` and `content-revision` for `authoring`, because either may be
the next to write the leaf — and a finding whose owner did not win the route is
carried in a new `CARRIED_FINDINGS` packet header to whichever owner runs next.
Routing itself is unchanged. Before this, one `brief` finding sent the run to
`research-synthesis` and seven `authoring` findings raised in the same
evaluation reached nobody; the author re-authored from an empty packet and the
next evaluation rediscovered them.

Findings carry a third severity, `escalation`, for a defect in an artifact no
stage of the workflow may write — repository guidance, the source library, the
tools. It takes no `repair_target`, and the engine refuses one that claims
both: having no owner is what makes it an escalation. It does not block, does
not spend the budget, and does not stop acceptance; it is recorded in a run
escalation ledger keyed by finding id, and reported in `status` and in the
terminal message. `profile-conformance` found a genuine contradiction in the
propers profile's macro-order and could only file it advisory, where it was
restated every iteration and acted on in none.

`content-preflight` gained a fifth check, `restricted-not-reproduced`, the
first in the pipeline that reads `src/sources/` rights at all. It refuses a
leaf that binds a `storage = "restricted"` artifact as its `translation-control`
and a leaf that attributes a set passage to a bound source whose bytes are
restricted. `unquoted-not-quoted` is a self-consistency check and always was:
an earlier production reproduced a restricted NABRE verbatim at ten loci and
passed every gate. The same change taught both checks to read a leaf's own
aliases of the printed-passage environments; six of the twenty published
propers wrap `sourcecard` in a local name, and `unquoted-not-quoted` had been
seeing no printed passages at all in those six.

And `research-synthesis` must now carry a prior production's standing findings
into the brief, under a `Prior-production carry-forward` heading, or state that
there was no prior production. Re-seeding starts a run with an empty history —
the run id is derived from workflow version, commit and arguments — and one
re-seed dropped fourteen standing findings, five recovered by hand and one
surviving verbatim into the next production because nobody carried it.

Version 10 changed two things about the
content loop. `content-evaluation` gained a third repair owner, `brief`, which
routes to `research-synthesis`: a defect the brief already holds the evidence
for is one sentence of `research/scope.md`, and sending it to `research`
discarded a sound brief and re-ran seven lanes to arrive back at the same
writer. And a programmatic `content-preflight` gate now sits between
`author-proper` and `content-evaluation`, running four checks a shell can
decide — that every References entry is cited in the body, that every source
identifier the leaf prints is registered, that every component-manifest
relation's element keys are claimed by the unit carrying its evidence, and that
no source the References declare unquoted is credited with a quotation. Its
failures go to `content-revision` and never to research: they are mechanical
defects in the leaf. Nothing else changed; research, the lanes, the other
evaluators and the publication phase are as they were at version 9.

Version 9 gave the workflow the whole
lifecycle: an `authorize-target` stage and a terminal-on-failure `scope-gate`
in front of the production phase, and `publish-artifacts`, `generate-web`,
`web-evaluation` with its `web-revision` loop, `install-publication`, and the
terminal `publication-gates` with its `publication-revision` loop behind it.
`final-acceptance` kept its id and its four checks and now passes to
`publish-artifacts`; the run is accepted by `publication-gates`, because the
acceptance audit requires every other evaluator and gate to have passed and
so the accepting gate can only be the last one. Nothing about research,
authoring, the lanes, the two evaluation fan-outs, or the mechanical gates
changed. Version 8 declared
`document_discovery`, so `tools/tpt proper list` can name the documents the
workflow runs and a unique tail of an id stands for the id; it changed no
stage, no packet and no transition, but the declaration is part of the bound
workflow source like everything else in the definition. Version 7 made
`research-synthesis` an evaluator stage, so research too thin to author a
safe brief from re-enters the seven lanes instead of ending the run at that
commit. Version 6 added the
`cultural-afterlife` and `precedent-search` research lanes, made
`research-synthesis` a pure integrator of what those and the other five lanes
returned, and gave `content-evaluation` a result schema of its own and the
repair routes that let a `CHANGES_REQUIRED` evaluation re-enter `research`. The
content and visual evaluation lanes, the gates, and every other `single` stage
are as they were at version 5. A run seeded against version 12 or any earlier
version is bound to that source and fails closed rather than continuing under
fragments it never started with; seed it again.

`content-preflight` is a gate like any other: advance it with
`tpt proper <id> advance <run-id> --run-gate <doc>`. Each of its thirteen checks
is one invocation of `tools/tpt check-content-preflight --check <name>`, judged
by exit code, and the tool prints what it counted on a pass and names the
entry, identifier, relation, quotation, restricted reproduction, invalid
binding, provenance or chronology mismatch, structural meta-label, house-voice
site, or missing proposal field it refused on a failure. It was four until
version 11 added `restricted-not-reproduced`, version 16 added
`provenance-matches-run`, version 17 added the first two chronology checks,
version 18 added `bindings-valid`, version 24 added both
`chronology-annotations-current` and `structural-meta-labels`, and version 25
added `house-voice` and `proposal-fields`. Twelve of the thirteen read
only the repository and can be run over a published leaf at any time;
`provenance-matches-run` also takes the run's identity, which the gate supplies
from the engine, so running the tool with no `--check` runs the twelve and
never passes the thirteenth for want of an answer.

The two most recent are prose screens, and they are here rather than in the
evaluation behind them because the evaluation demonstrably cannot afford them.
`house-voice` refuses the lexically marked forms of the defect
`guidance/editorial.md` names — the guide, its sweep, its apparatus or this
repository as a grammatical subject, retrieval mechanics in the body, a count
labelled instead of stated — after masking the regions that rule protects.
Three successive max-effort evaluations of one leaf spent an entire iteration
budget on that single class, each pass clearing the sites it named and the
next finding a fresh subset; a gate loop drains it at no evaluator cost.
`proposal-fields` refuses a proposal that substitutes a heading of its own for
one the profile fixes, which is a defect four separate max-effort sweeps
located and none reported, because it fell between two lanes' criteria.

Both are partial, and `house-voice` most of all: a leaf it accepts has not
been found compliant, only found to carry none of the forms it knows. It also
refuses most leaves in the corpus today, which is a finding about the corpus
rather than a settled verdict — see `PROJECT-WORK.md`. What either reports is
a sentence to rewrite and never a sentence to delete: every difference,
negative result, bound and attribution stands after the repair. It
exists so the five-lane evaluation behind it spends its budget on judgment
rather than on things grep can settle; it does not replace any of that
judgment. A failed check sends the run to `content-revision` with the check's
own output as findings, and that loop is bounded at three consecutive failures
like every other.

Artifact acceptance is a gate, not a stage any agent is asked about. Advance
it with `tpt proper <id> advance <run-id> --run-gate <doc>` like any other
gate. It rechecks, on the artifacts as they now stand, the four things the
stage used to ask a worker to confirm:

- `build/{provider}/{proper}.pdf` exists;
- `build/{provider}/{proper}-synthesis.pdf` exists;
- `tpt check-proper-components --aux` passes, so the component manifest matches
  the built artifacts and the brief synthesis occupies exactly two pages; and
- `tpt check-generation-metadata --pdf` passes, so the tracked revision and AI
  provenance in the source agree with the rendered PDF.

A failed check sends the run to `artifact-revision` with the check's own output
as findings, and the revised artifacts come back through the mechanical gates
and visual evaluation before acceptance is attempted again. That loop is
bounded: three refusals block the run.

`publication-gates` is the terminal gate and the only stage that can produce
`ACCEPTED`. On the publication as it now stands it verifies that the scope
authorization still holds; that both PDFs are installed under
`pdf/<provider>/`; that `check-proper-components --aux` and
`check-generation-metadata` still pass, the latter against the installed
canonical PDF rather than the build tree; that the leaf declares a web
edition and `check-web-edition` accepts it; that the canonical web edition
and its companions convert from current sources (until 2026-11-04: that the
canonical edition was tracked at `web/<provider>/<proper>.md`); that no
separate `-synthesis` web leaf exists, because the synthesis is a derived
companion and not a second prose authority; that a per-publication
release record exists for the canonical publication **and** for the
synthesis; and that this provider's catalog cell links all three published
artifacts.

Since version 13 it also verifies that each installed PDF is byte-identical to
the accepted build artifact; that both release records name this leaf, this
catalog, status `alpha` and a standing authorization; that the catalog's `Read`
link sits in this provider's own row and the tracked Markdown the site renders
it from exists; that this identity owns exactly one row, that exactly one cell
in it names this provider, and that every other provider's cell in that row
still holds `Planned` or links of its own; that the row carries this
publication's stable marker; and that `check-release-bindings`,
`check-public-alpha`, `check-document-catalogue` and
`check-web-editions-current` all pass. Those four are whole-repository checks,
so the terminal gate refuses a publication that is wired correctly into a site
that is not.

A failed check sends the run to `publication-revision`, which
repairs the wiring at `install-publication` and re-gates, and that loop is
bounded at three refusals as well.

Passing the checks is necessary, not sufficient. Before it records `ACCEPTED`
the engine audits the run: every evaluator and gate that ran must last have
recorded `PASS`, every recorded result and packet must still be present and
hash as recorded — lane packets and lane results included — and no stage's
latest result may carry a standing blocking finding. A run whose files were
edited cannot be accepted; discard it deliberately before seeding anew.
