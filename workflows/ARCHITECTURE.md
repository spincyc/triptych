# TPT Deterministic Guidance Workflow Engine — Architecture Note

## Purpose

This note describes the architecture of the deterministic AI-guidance workflow
engine implemented behind `tools/tpt`. The engine owns the guidance sequence
so that no AI agent decides what instructions its successor receives.

The invariant:

> Given the same repository commit, workflow version, document type,
> arguments, workflow state, and prior structured results, `tpt` must emit
> the same next AI guidance packet byte-for-byte.

## Directory structure

```
workflows/
  ARCHITECTURE.md              # this note
  OPERATOR.md                  # operator documentation
  fragments/                   # inert instruction fragments (not agent guidance)
    common/                    # shared across workflows
      agent-brief.md
      result-format.md
    propers/                   # propers-specific fragments
      seed.md
      resolve-context.md
      source-audit.md
      research.md
      research-synthesis.md
      author-proper.md
      content-evaluation.md
      content-revision.md
      build-artifacts.md
      artifact-revision.md
      visual-evaluation.md
      visual-revision.md
      lanes/                   # one fragment per fan-out lane
        research-*.md
        content-*.md
        visual-*.md
  pipelines/                   # machine-readable workflow definitions
    proper.json
  schema/                      # machine-enforced contracts
    worker-result.json
    research-result.json
    evaluator-result.json
    content-evaluation-result.json
    gate-result.json
scripts/
  _workflow.py                 # workflow engine core (shared module)
tools/
  tpt                          # launcher (extended with workflow dispatch)
  tests/
    test_workflow_determinism.py
    test_workflow_engine.py
    test_workflow_execution_policy.py
    test_workflow_adversarial.py
    test_workflow_seed_idempotency.py
    test_workflow_research_fanout.py
    test_workflow_brief_ownership.py
    test_workflow_repair_routing.py
    test_workflow_synthesis_retry.py
```

## Why workflow files cannot become ambient agent guidance

Fragments live under `workflows/fragments/`, never under `guidance/`. The
repository's agent guidance is served from `guidance/` and referenced by
`AGENTS.md`. No `AGENTS.md` or agent instruction file references
`workflows/fragments/` as ambient guidance. Fragments are read only by the
workflow engine when it compiles a packet, and they reach an AI worker only
as part of that compiled packet. A developer browsing the repository will
never read them as instructions unless they are inside a run.

## State model

Each run has a state directory, and nothing about it is durable — `/build/` is
the first line of `.gitignore`, `make clean` is `rm -rf build`, and `wt tidy`
sweeps it without asking:

```
build/tpt-runs/<run-id>/
    manifest.json          # immutable run metadata
    bootstrap.json         # immutable canonical seed response bytes
    state.json             # mutable run state
    events.jsonl           # append-only event log
    packets/               # compiled guidance packets
    results/               # submitted structured results
    artifacts/             # worker-produced artifacts (by reference)
    interventions/         # recorded manual interventions
```

### manifest.json (immutable)

Written once at seed time. Contains:

- `run_id`: deterministic identifier
- `workflow_id`, `workflow_version`: workflow definition reference
- `workflow_digest`: digest of the workflow source the run is bound to
- `repo_commit`: repository commit SHA at seed time
- `normalized_args`: sorted, string-valued argument map
- `created_at`: human-readable timestamp (NOT used in packet hashes)
- `bootstrap`: fixed path, format version, and SHA-256 of the exact canonical
  bootstrap bytes

Every load of `state.json` checks it against this manifest and recomputes the
run id from the manifest's own inputs. A hand-edited state, a half-written
state, a run directory renamed or copied under another id, and a missing
manifest are all errors rather than runs that quietly claim to be something
else.

### bootstrap.json (immutable)

The first seed stores the exact UTF-8 JSON bytes that the launcher emits. The
response binds the run id, workflow id/version/source digest, repository
commit, normalized arguments, original stage and iteration, initial packet
hash and repository-relative path, and the exact controller instructions. Its
serialization is canonical and ends in one LF; it contains no timestamp,
absolute checkout path, hostname, user, process id, or environment-derived
formatting.

An identical later `seed` loads state and the bound workflow, verifies the
manifest bootstrap hash, the canonical response, and the recorded initial
packet, then writes the already-verified bytes directly to stdout. It never
derives seed output from current mutable state and never writes a packet,
event, result, transition, counter, or state. Consequently the response remains
byte-identical after any amount of run progress.

Missing bootstrap evidence is not reconstructed. A pre-fix run remains usable
through `status`, `replay`, and `advance`, but `seed` reports that the run
predates replayable bootstrap evidence. Corrupt evidence and workflow-source
or identity mismatches likewise fail closed.

### state.json (mutable)

Updated after every transition. Contains:

- `workflow_id`, `workflow_version`, `workflow_digest`, `repo_commit`,
  `normalized_args`: copied from the manifest and checked against it
- `current_stage`: stage id or `ACCEPTED` / `BLOCKED`
- `iteration`: global iteration counter
- `stage_iterations`: per-stage packet counts
- `stage_failures`: consecutive failures per evaluator/gate, reset on a pass
- `packet_hashes`: list of `{stage, iteration, hash, path}`; a fan-out
  stage's record also carries a `lanes` list of `{lane, index, hash, path}`
  in canonical lane order
- `result_hashes`: list of `{stage, iteration, hash, path, disposition}`; a
  fan-out stage's record also carries a `lanes` list of
  `{lane, index, hash, path, disposition}` in canonical lane order
- `transitions`: list of `{from, to, disposition}`
- `disposition`: `null` while running, `ACCEPTED` or `BLOCKED` at terminal

### events.jsonl

Append-only, one JSON object per line. Each event records a state transition,
packet emission, result submission, or intervention. Timestamps are included
for human inspection but are never part of packet hash inputs.

## Packet compilation algorithm

The packet is the complete instruction set given to a fresh AI worker. It is
compiled deterministically from the workflow definition and the current run
state.

1. **Select stage**: look up `current_stage` in the workflow definition.
2. **Select fragments**: the stage declares an ordered list of fragment paths.
   Read each file from `workflows/fragments/` in the declared order, and
   substitute `{argument}` placeholders from the run's normalized arguments.
   A packet is the whole instruction; nothing in it is left for a worker to
   interpolate.
   A stage may also declare `fragments_when`: a list of
   `{"when": {<argument>: <value>, ...}, "fragments": [...]}` entries. An entry's
   fragments are appended, in declared order, after the stage's own fragments
   whenever every named argument has exactly that value. This is how one
   pipeline compiles different instructions for a run in another language
   (`proper-study` v22 attaches its Spanish fragments when `language` is
   `es-US`), while a run outside every condition compiles the bytes it
   compiled before. The digest covers every conditional fragment, whether or
   not a given run matches it.
3. **Build header**: a deterministic preamble containing:
   - `WORKFLOW`: workflow id and version
   - `WORKFLOW_DIGEST`: digest of the workflow source (below)
   - `RUN_ID`: the run's deterministic identifier. It is derived from the
     workflow, version, seed commit and normalized arguments the header
     already states, so it restates hashed bytes rather than adding an input,
     and a worker required to record what produced the document it is writing
     can read the whole of it off the packet
   - `COMMIT`: repository commit
   - `STAGE`: stage id
   - `ITERATION`: iteration number for this stage
   - `EXECUTION`: the stage's execution policy — `single`, `program`, or
     `fanout/host-max`
   - `EFFORT`: the reasoning effort the dispatched agent runs at, resolved
     lane before stage before the workflow's `default_effort`, and absent from
     a gate's packet because tpt runs a gate itself
   - `LANES`: the stage's lane ids in canonical order as compact JSON, on a
     fan-out stage's packets only
   - `LANE`, `LANE_INDEX`: the lane's own id and canonical index, on a lane
     packet only
   - `ARGS`: normalized arguments as sorted JSON
   - `DOCUMENT_ROOT`: the repo-relative root of the thing under work,
     resolved from the workflow's own `document_root` template against those
     arguments, and omitted entirely by a workflow that declares no template.
     The arguments already decide this path; a worker asked to assemble it
     makes one inference too many where a leaf of the same name exists under
     more than one provider directory, and one evaluation lane swept the
     wrong provider's leaf to completion before an unrelated `git status`
     caught it
   - `REPAIR_TARGETS`: the repair owners this run's own result schema admits,
     as compact JSON, on a stage whose schema constrains them and absent
     otherwise. A shared fragment names every owner that exists and a pipeline
     may admit fewer, so the packet states what this run will accept rather
     than leaving a worker to infer it from a route table it cannot see
   - `PRIOR_FINDINGS`: findings forwarded from the preceding stage — an
     evaluator's or gate's blocking findings into the packet of the stage that
     repairs them, filtered to the repair owners whose routes lead to the
     stage the chosen route names where the evaluator routes by owner, or a
     linear fan-out stage's joined lane
     findings into its successor's packet, and empty otherwise — serialized as
     sorted JSON on one line. A fan-out successor carries the same line on
     every one of its lane packets.
   - `CARRIED_FINDINGS`: blocking findings raised earlier in this run against
     work the stage about to run owns, which reached no owner at the time
     because another owner won the route. Always present, `[]` where there are
     none. It is a separate line from `PRIOR_FINDINGS` because the two are
     different things and a worker acts on them differently; see repair
     ownership and carried findings below
4. **Assemble**: join header and fragments with a fixed separator.
5. **Encode**: UTF-8, no BOM, LF line endings.
6. **Hash**: SHA-256 of the exact bytes.

Compilation writes nothing. The compiled bytes are written to
`packets/<stage>-<iteration>.txt` by the commit that also records the state
they belong to, so a packet exists if and only if the run reached it.

### Derived arguments

An argument whose schema entry declares `derived` is never supplied. At seed,
after defaults, the engine runs the declared command from the repository root
with the run's arguments substituted. It requires exit status 0 and a single
token on stdout (`[A-Za-z0-9][A-Za-z0-9._-]{0,63}`), which it stores as the
argument. A seed that supplies the argument is refused, and so is a failing
command or a malformed value. A derived argument may not also be required or
defaulted, and it may not be the document argument.

The value is then an ordinary normalized argument. It enters the run id and
every packet's `ARGS`, which binds it to the run at seed. A gate that depends
on it re-derives it rather than trusting it: the `proper-study` scope gate
refuses a run whose `language` no longer matches the identity. The command is
part of the pipeline JSON and so of the digest. The launcher's `--help` lists
derived arguments as such and refuses their flags.

### Document discovery

A workflow may declare `document_discovery`: a repo-relative `search` glob, an
optional `marker` file, and `id_drops_leading`, the number of leading path
components an id omits. `list_documents` returns every matching directory that
holds the marker, with those components dropped, sorted and deduplicated —
`proper` searches `src/*/liturgy/roman-rite/1962/propers/*/*` for `main.tex`
and drops `src/<provider>`, so one id covers every provider that holds the
leaf. `resolve_document` accepts a full id unchanged and resolves a bare token
against that list, refusing an ambiguous one with its candidates rather than
guessing.

The workflow declares it because the workflow is what knows where its
documents live; a launcher that knew would be a launcher with one workflow's
conventions compiled into it. The declaration is part of the workflow source
and therefore of its digest, so adding or changing it is a new version, like
any other change to the definition. That is the price of one binding rule
rather than two: nothing in the definition is outside what a run is bound to,
including the parts that only a person reads.

### Workflow-source digest

The digest covers the canonicalized pipeline JSON plus the bytes of every
fragment and schema the pipeline references. It therefore covers the parts of
the guidance no packet quotes: transitions, iteration limits, gate commands,
result contracts, and the parts of an execution policy no single packet
carries — a fan-out stage's declared join, and the fragments of every lane
but the one a given lane packet quotes.

That last clause was, until the `DIGEST_RECIPE = 2` bump, a claim the code did
not keep. The digest walked `stage["fragments"]` and never
`execution.lanes[*].fragments`, so the pipeline JSON covered the lane
fragments' *names* while nothing covered their *bytes*: sixteen files, holding
the most substantive instructions in the propers pipeline, could be rewritten
under a live run without the digest moving. Confirmed by perturbation before
the fix and after. The recipe number is what makes the change legible — the
digest is now computed over different material, not over the same material
that happens to have changed, and every recorded digest is invalidated
deliberately rather than as a side effect.

A run records the digest at seed time, in both the manifest and the state, and
every `advance` and `replay` recomputes it. If the workflow source has changed
since the run was seeded, the run fails closed rather than continuing under
guidance it never started with. A changed workflow means a new run. The
`proper` workflow is at version 29 and `proper-finish` at version 7.

Both were retired on 2026-11-04 in favour of `proper-study`. Retirement is a
`retired` object in the definition — the date, the successor and the reason —
and not a deletion. `seed` refuses a retired workflow, because the engine has
no historical-version resolver and loads only the definition on disk: deleting
it would leave `tpt <workflow> <doc> status` and `replay` of the runs it already
started with no workflow to dispatch to. Adding the object moves the digest, so
a run still active under either definition fails closed, as any changed
definition makes it. The engine's own suite still drives both definitions,
through a test-only subclass that admits retired seeds.

Version 29 and `proper-finish` 7 are what a cold review of the pipelines asked
for, after a run spent three of its four synthesis rounds draining one class of
defect a site at a time. They add `synthesis-preflight`, a program gate between
the companion's writers and its evaluation, running seven of the thirteen
preflight checks under a new `--edition` scope; they make the standing-findings
record schema 4, so a write replaces only the recording stage's entries instead
of deleting the other evaluator's; and they tell the four revising stages that
version 27 left out that `generation-metadata.tex` exists. What the new gate
does not reach is the class that prompted it, which is a semantic claim about a
References entry's own prose and wants a check of its own.

Version 28 and `proper-finish` 6 are what one run's instrumentation asked for.
Run `6fb5fba4867eb8cf` blocked with its leaf in good shape after eight
consecutive content evaluations: eight failures, a repeat budget of 1 of 4,
and `unrepaired_for` empty at every round -- the reviser repaired everything it
was ever handed, and seven of the eight rounds still raised findings no earlier
round had seen. The document was converging; the review was not terminating,
and the engine already held the two counters that tell those apart while
nothing acted on the difference.

So a third counter, `stage_novel`, counts consecutive failures that repeated
nothing and left nothing unrepaired, and `max_novel_iterations` stops a stage
on the fourth with a message that says a person has to decide, not that the
leaf failed. Evaluations after the first carry `REVIEW_SCOPE`, the leaf-relative
files that moved since that stage last read the document, so the cold full read
happens once instead of once a round; a blocking finding outside it, whose id
is not already standing, carries `out_of_scope_reason` or the submission is
refused. A fourth severity, `accepted`, records a defect as real and not worth
a repair round, with the reason, and binds the rest of the run against
re-raising it. The standing findings record rises to schema 3 and carries
`[[accepted]]` and `[[advisories]]`, because a verdict that died with its run
was met again by the next cold read as though nobody had weighed it. And
`synthesis-evaluation` gains a second repair owner, `seam`, for defects in the
canonical prose both editions input that only the companion's form makes
visible -- twenty-four dangling locators reached `synthesis-revision` with no
stage permitted to repair them, and it correctly reported them unrepaired.

Version 27 and `proper-finish` 5 are what three productions that reached the content
loop's absolute ceiling, or died at a host limit one lane short of finishing
it, asked for. `content-evaluation` gains two criteria — fidelity to the
appointed texts, owned by the evidence-discipline lane, and fidelity to the
guide's own statements about itself, owned by profile-conformance — because
three false assertions about what a Collect says stood through four
evaluations of one leaf as observations nobody owned; criteria 4 and 5 regain
the profile clauses they had dropped (one fullest home, not a recap), criterion
1 asks that a bound be stated at one strength wherever a claim recurs, and
criterion 7 binds a collection-wide count to the sweep that produced it.
`proper-finish` gains a `brief-revision` stage, the brief's one writer in that
pipeline, so a `brief` finding found after research has an owner and is
corrected in place before `content-revision` receives the leaf's own findings;
its content loop widens to the same four repeats and an explicit ceiling of
eight, and `proper`'s ceiling is declared at ten. The standing findings record
carries the run's escalation ledger under `[[escalations]]`, so a decision
asked of a maintainer outlives the run directory. `content-revision` revises
the canonical edition alone, brings `generation-metadata.tex` forward, makes
the smallest change and sweeps a class that has survived a site-by-site
repair; `derive-synthesis` and `synthesis-revision` bring the metadata forward
too, and the companion-conformance lane owns the statements the canonical
edition makes about the companion. `check-proper-components --aux` now
requires the brief synthesis to begin on page 3, since adjacency alone
accepted a reader order displaced by a page-1 overflow. Every agent is told it
is the whole of its dispatch. Version
26 produces the two editions in sequence, largest first: `author-proper` and
the content loop settle the canonical guide alone, `derive-synthesis` then
writes the synthesis companion from it, and `synthesis-evaluation` — two
lanes, routing the single owner `derivation` to `synthesis-revision` — judges
the companion against the settled canonical edition before the artifacts are
built. Authoring and evaluating both at once cost run `e4aebcbd941b6b1a` its
whole iteration ceiling: every lane read two documents, every finding was
repaired in two places, and prose duplicated between the editions was recorded
as an unowned observation at six consecutive iterations because no criterion
could reach it while both were in flight. Version 26 also adds the
`ADVISORY_FINDINGS` packet header, which carries an evaluation's non-blocking
findings to whichever stage the route sent the repair; before it an advisory
reached nobody, and 31% of that run's blocking findings were the raising
lane's own advisories promoted a round later in order to be heard. 
Version 26 also reconciles criterion 12 with criteria 1 and 2, exempts the
profile-mandated `Generation Metadata` from criterion 12, and reconciles the
id-stability instruction with the fan-out design that makes a lane's own
prior ids unrecoverable. Version 25 moves the repeat budget onto the
reviser's own report where one exists,
declares `document_root` on both pipelines so the packet header can carry
`DOCUMENT_ROOT` and `REPAIR_TARGETS`, gives the five bounded-revision stages
`reports_repairs` and `content-evaluation` `records_standing_findings`, and
adds the `house-voice` and `proposal-fields` prose screens to
`content-preflight`, taking it to thirteen checks after the merged
`chronology-annotations-current` contract; `workflows/OPERATOR.md`
states the rest. Before it: version 10 gave `content-evaluation` a
third repair owner and inserted the `content-preflight` gate between
`author-proper` and `content-evaluation`, version 11 made the iteration
budget charge repetition rather than failure, carried a blocking finding to its
owner when another owner wins the route, added the `escalation` severity for a
defect no stage may repair, and gave `content-preflight` a rights check,
version 12 put the house voice into the authoring, revision, evaluation and
lane fragments a worker is handed, and version 13 gave `publication-gates` nine
further checks so that the terminal gate verifies the publication rather than
its shape, taking the installed-PDF byte comparison and the four site checks
back from the workers that had been attesting to them, and version 14 gave
`document_discovery` a `validator` so an unregistered identity is refused at
`seed`, before the stage that writes the scope ledger can run, and version 15
gave the required `\AIGenerationProvenance` record a producer: the packet
header carries `RUN_ID` beside the workflow, digest and seed commit it already
carried, and `author-proper` names those header fields as the only source for
the record it writes, and version 16 gave that producer a verifier by
extending gate substitution to the run's own identity and giving
`content-preflight` a sixth check that holds the record against the run, and
version 17 wired the propers to the Scripture chronology corpus so that a
biblical date reaches a guide from `src/sources/chronology/` or does not
reach it: `resolve-context` writes the corpus's answer for the formulary's
appointed loci to the leaf's `research/chronology.toml`, the research lane
and the brief carry its stable ids rather than researching a date, and
`content-preflight` gained a seventh and eighth check that regenerate the
record from the corpus and refuse any printed figure with no corpus assertion
behind it, and version 18 settled who owes a source record: an unregistered
source is a provenance note the coverage lane, the brief and the author each
carry as one, never a condition of publishing, since no stage of a run writes
`src/sources/`, and `author-proper` now produces the leaf's
`research/source-bindings.toml`, which `content-preflight` had read from
every leaf while nothing was told to write one, and version 19 told the
content evaluation that the leaf builds two documents rather than one:
`content-evaluation` now derives from the leaf's own `.tex` files and
`\ifdefined` branches what each edition renders, each content lane says what
its criteria owe the edition the canonical build does not show, every finding
names the file it is in rather than the section, and `content-revision`
re-reads both editions after each edit — the visual evaluator had inspected
both PDFs since it existed, while the content evaluator was sent to "the
canonical proper leaf" and repaired one edition of a claim stated in two — and
version 19 also gave the reasoning effort of a dispatched agent the same
standing every other dispatch decision has: a stage or a lane declares
`effort`, resolved lane before stage before the workflow's `default_effort`,
carried in the packet header where the hash covers it and printed in the
driver instructions beside the lane it belongs to, so that the one input a
console still owned is recorded like the rest, and version 20 made
`resolve-context` materialize the new leaf's `research/` directory before its
required chronology write and fail closed if that write does not produce the
record, and version 21 made the online-citation evidence handoff lossless from
the cultural-afterlife lane through synthesis, required evaluators to verify
that every requested citation value is really in the immutable brief before
assigning it to authoring, and required mixed-owner defects to be split. A run
seeded against version 20 or earlier fails closed and is seeded again, and
version 22 raised `content-evaluation`'s repeat allowance in `proper.json`
from three to four, taking its absolute ceiling to eight.
That evaluator has three ordered repair owners, and its initial failure spends
the first allowance before any owner has run; a ceiling equal to the owner
count could therefore block a standing defect before its newly selected last
owner received it. Run `ce4ecd514b64d2f9` reached exactly that state when
`CON-CIT-007` progressed from missing citation evidence to the authoring repair
made possible by the retrieved evidence: the fourth evaluation selected
`authoring`, but the three-repeat ceiling stopped the transition to
`content-revision`. A run seeded against version 21 or earlier cannot continue
under the changed budget and is seeded again.

Version 23 gave the research lanes a retrieval receipt -- url, digest, size,
media type, path, date and measured extent on every finding -- and added the
`source-registration` stage between `research-synthesis` and `author-proper`,
the only stage of a run that writes `src/sources/`. It also stopped the budget
charging a standing id that comes back naming a *different* repair owner: v22
bought that run its fourth allowance, and this stops the second phase of a
two-owner repair spending an allowance at all. The same id to the same owner is
charged exactly as before. A run seeded against version 22 or earlier fails
closed and is seeded again.

Version 24 makes reader-facing rhetorical meta-labels a categorical structural
contract instead of leaving them inside the recurrence judgment for process
prose. The author audits both editions; the profile-conformance lane treats one
forbidden heading, box title, run-in label, or table heading as blocking
authoring work; precedent search cannot promote an inherited scaffold into a
current recommendation; and `content-preflight` mechanically refuses the five
exact labels the guidance names only on those structural surfaces. The check is
bound from `proper` v24 and from the parallel `proper-finish` v2 contract, with
`provenance-matches-run` in both gates so a live run cannot escape it by
understating the leaf's version. Earlier published leaves remain valid until a
substantive revision binds them to one of those versions. A run seeded against
`proper` version 23 or earlier, or `proper-finish` version 1, fails closed and
is seeded again.

`workflows/OPERATOR.md` carries the version history in full.

### Iteration budgets

A looping stage carries two bounds, and they answer different questions.

`max_iterations` bounds **repair that was attempted and failed**, wherever the
run can see that. A failure charges it when the stage this stage's findings
were routed to declares `reports_repairs` and reported at least one of them as
`not-repaired`, and when it is the first failure of a streak — that one has no
repair report behind it, and exempting it would silently loosen every declared
limit by one iteration. A failure whose predecessor's repairs all succeeded
charges nothing: different work was found against a changed document, which is
progress and not a loop.

The budget read repetition off finding ids alone until run
`90dcdddcb6780e60`, and where an AI evaluator mints the ids that rule cannot
work. A fan-out evaluator's lane packets carry an empty `PRIOR_FINDINGS` by
design and lanes are told not to read earlier results, so **no lane can know
which ids an earlier iteration used**; collision across iterations is
guaranteed by the architecture rather than caused by any lane. That run
converged the whole way — seven blocking findings, then eleven, then seven,
each iteration clearing the set before it — and blocked at 3/3 naming four ids
as still unrepaired, every one of which named a different defect in a
different file each iteration while the earlier ones were gone from the
document. An id there is a handle a lane minted for its own report; it is not
an identity for a defect.

The reviser is the only actor that can hold the signal in that case: it was
given the findings, it attempted them, and it knows which it could not clear.
It reports that per finding in `finding_dispositions`,
`_record_repair_outcomes` charges the report to the stage whose findings were
routed there, and `_failure_budget_spent` reads it back.

**The id comparison survives where no such report exists, and that is
deliberate.** `reports_repairs` is a per-stage declaration because not every
repairing stage can report: a fan-out `research` re-entry returns a result the
engine composed from its lanes, so no agent wrote it and no lane can speak for
the whole. On `content-evaluation`'s `research` and `brief` routes there is no
report, and the budget there still charges a blocking id the stage already had
standing. Removing the comparison everywhere would leave such a stage bounded
by `max_total_iterations` alone, silently doubling every limit an operator
declared. Ground truth displaces the heuristic exactly where it exists and
nowhere else, and the way to retire it for a route is to make that route's
repairing stage able to report.

**A gate keeps the id comparison whatever a reviser reports**, and there it is
not a heuristic. `_failure_budget_spent` reads the report only when the stage
is not a gate, so `content-revision`'s account of what it repaired charges
`content-evaluation` and never `content-preflight`. What makes an id
untrustworthy is that an AI evaluator minted it for its own report and cannot
know what an earlier iteration used. A gate's findings are a program's: the id
is a check id, the same check refusing the same leaf produces it again, and a
repeat is the tool re-running and refusing again after a repair was claimed.
That is better evidence of a loop than the claim is of progress, and it is the
one place where a reviser's word should not displace a measurement.

`max_total_iterations` bounds **consecutive failures** whatever they name, and
defaults to twice `max_iterations`. It exists only for a stage that keeps
finding genuinely new blocking work, which the repeat budget cannot stop.
Twice is the choice: the repeat budget already terminates anything that stops
converging, so this ceiling grants a stage that is demonstrably still working
as many iterations again as the operator declared, and no more.

`max_total_iterations` is therefore the bound that catches an optimistic
reviser, which is the failure mode this design accepts in exchange for never
again mistaking a fresh defect for an unrepaired one.

Both counters, and the standing finding ids the comparison reads, reset when
the stage passes. All three live in the run state (`stage_failures`,
`stage_repeats`, `stage_blocking_ids`) and the run audit replays them through
the engine's own function rather than recomputing them, because two
implementations of one rule are two rules.

### Repair ownership and carried findings

`repair_routes`, declared on an evaluator, says where a run goes next when a
blocking finding names an owner. `repairs`, declared on the stage that does the
work, says which targets that stage owns. They are the two halves of one fact,
and the loader refuses a route pointing at a stage that does not declare the
target it is pointed at for.

A target may have more owners than the routes name. `authoring` is owned by
`content-revision`, which the route points at, and also by `author-proper`,
because both write the leaf and either may be the next to run.

Routing selects one owner. Everything else a `CHANGES_REQUIRED` evaluation
raised used to stop there: `_extract_prior_findings` keeps only the findings
whose route leads where the winner's does, so with three owners a `brief`
finding sent the run to `research-synthesis` and the `authoring` findings
raised alongside reached nobody. The engine now derives, for each stage about to run, the blocking
findings it owns that no owner of that target has yet seen, and emits them in a
`CARRIED_FINDINGS` packet header beside `PRIOR_FINDINGS`. Two headers, because
they are two different things: one came from the transition that produced this
packet, the other was raised earlier and never delivered.

The carried list is derived from the recorded run and never consumed. Nothing
marks a finding delivered; what stops it being outstanding is an owner of its
target producing a result, which is already in the record. A store that emptied
as packets were compiled would make every packet that read it unreplayable.

### Escalation

A finding's severity is `blocking`, `escalation`, or `advisory`.

`escalation` is for a defect in an artifact no stage of the workflow may write:
repository guidance, the source library, the tools, the workflow itself.
Blocking is untrue of it, because the document under production is not at fault
and no revision of it could help; advisory is untrue of it, because something is
wrong and someone must fix it. An escalation takes no `repair_target` and the
engine refuses one that carries both, since having no owner in this run is what
makes it an escalation.

It does not block, does not spend an iteration budget, and does not stop
acceptance. It is written to `state["escalations"]`, keyed by stage and finding
id so a lane restating it every iteration occupies one slot, and reported in
`status` and in the terminal message of an accepted or blocked run.

That ledger is part of the run state, and the run state is under `build/`.
Since `proper` version 27 the stage that records standing findings writes the
whole ledger — every stage's escalations, not only its own — into the tracked
record below under `[[escalations]]`, keyed and sorted as the ledger is, so
that the decision an escalation asks of a maintainer outlives the run
directory. Before that the only part of an escalation that reliably left a run
was the terminal message a person read, and seven escalations of one
production survived only because a driver copied them into a handoff by hand.

### The standing findings record

An evaluator that declares `records_standing_findings` writes, after each of
its evaluations, the blocking findings still standing against the document and
the observations its lanes recorded, to
`<document_root>/evaluations/blocking-findings-v1.toml` beneath the repository
root. Each write replaces that stage's own entries whole, so the record states
what stands now rather than accumulating history, and leaves every other
stage's alone; a `PASS` writes that stage's header with no entries rather than
deleting the file, because "this leaf was evaluated and nothing stands" and
"nobody has looked" are different facts. It exists because a run's own results live under
`build/`, which is ignored, which `make clean` and `wt tidy` delete without
asking, and which nothing preserves between productions.

Four things about it are load-bearing.

It is declared per stage. Every evaluator wrote this path at first, which meant
a `web-evaluation` asking for changes replaced a leaf's content findings with
findings about generated HTML, and a `research-synthesis` running before the
author overwrote the previous production's record with defects in the brief.
The file says what stands against the document, so only a stage that
evaluates the document itself may write it. Both propers pipelines set the key
on `content-evaluation` and, since the edition sequence split the two
evaluations apart, on `synthesis-evaluation`; `web-evaluation` and
`visual-evaluation` set it on neither, which is why their verdicts do not
outlive the run directory.

Two writers to one path is what made the merge necessary. The synthesis
evaluation always runs after the content evaluation has passed, so while a
write replaced the file whole it deleted every content-lane advisory, accepted
finding and observation on every run that got that far -- the v25
`web-evaluation` failure recreated by giving a second stage the same
declaration. One production lost an advisory that way: a defect in
`research/scope.md` that the run had correctly declined to repair, because no
stage of that pipeline may write the brief, and which afterwards stood nowhere
in the tree. Entries are therefore keyed by the stage that raised them, and a
write supersedes only its own.

It is written before the run's commit, and on terminal transitions too. Before,
because a write that raised after the commit reported failure on a run that had
already advanced, and the obvious retry then failed on a stage mismatch;
failing first leaves nothing recorded and a retry that works. On terminal
transitions, because a run that blocks is exactly the run whose findings have
nowhere else to go, and writing only on transitions that continue left the last
evaluation — the one that spent the budget — unrecorded.

The path is a template filled from command-line arguments and `provider` is
free text no validator constrains, so the write refuses a target that resolves
outside its root or passes through a symlink. The root is settable
independently of the repository, so a test harness writes to disposable storage
and never into `src/`.

**Nothing reads it back into a packet.** It was briefly read at seed, to give a
pipeline that begins after research the carry-forward it has no stage for, and
a cold review found that wrong three ways at once. The pristine recompile in
`_load_verified_bootstrap` knew nothing of the extra argument, so a run seeded
against a non-empty record could never be seeded again — which breaks the seed
idempotency `OPERATOR.md` promises in terms and a whole suite exists to
protect, and which every driven test missed because they point the record at an
empty scratch directory. The file is untracked working-tree state that no
`repo_commit` moves with and no `workflow_source_digest` covers, so one run id
could produce different bootstrap bytes and the seed packet stopped being a
function of run identity. And on the full pipeline the findings reached only
the `seed` stage's packet, unfiltered by `repair_target`, so a record last
written by `research-synthesis` would have handed `brief`-owned findings to a
stage that repairs only `authoring`.

Carrying findings between productions is therefore still owed, and it is owed
somewhere the run's identity can cover it. Two designs would: an operator
subcommand whose output is committed, so that `repo_commit` moves with the
findings as it moves with everything else a run is bound to; or the record's
own hash in `compute_run_id` and in the acceptance audit, so that a run seeded
against one set of standing findings is a different run from one seeded against
another. Until one of them exists this is a record for a person to read, and
the format such a record has.

### Hashing boundary

The hash covers the packet bytes only. It does NOT cover:
- timestamps (nondeterministic)
- absolute or otherwise machine-specific paths — the repository root, a home
  directory, a scratch directory
- the state file itself (contains timestamps)
- the events log, the gate logs, or anything else the run writes beside the
  packet

The hash DOES cover:
- workflow id and version, and the workflow-source digest
- repository commit
- the run id. It is the engine's own digest of the workflow, version, seed
  commit and normalized arguments the header already carries, so it restates
  hashed bytes rather than adding an input; it is in the header because a
  worker required to record what produced the document it is writing cannot
  otherwise read the run off its packet
- stage id and iteration
- the stage's execution policy, and a fan-out stage's lane roster in
  canonical order
- the reasoning effort the packet's agent is dispatched at, so that raising or
  lowering a level invalidates the runs it would otherwise have changed
  silently
- a lane packet's own lane id and canonical index
- normalized arguments
- `DOCUMENT_ROOT`, the repo-relative root the workflow's `document_root`
  template resolves from those arguments. It is a path and it is hashed: it is
  a function of the run's identity and of nothing about the machine, which is
  the distinction the excluded paths above fail
- `REPAIR_TARGETS`, the repair owners the stage's schema admits
- forwarded findings, for a revision packet and for the successor of a linear
  fan-out stage, and the carried findings line beside them
- all fragment contents in declared order, with arguments substituted

Gate findings quote what a check printed, so that output is hashed guidance.
It is made portable first: the repository root and home directory are replaced
with `<repo>` and `<home>`, line endings normalized, trailing whitespace
dropped. The untouched output of every check is kept under the run's
`gate-logs/`, which nothing hashes.

Host-varying output a check itself emits — a wall-clock time, a random
temporary path outside the repository — would still reach the packet. Gate
commands should not print such things.

## Every result answers one packet

A result must repeat the `stage` and `iteration` of the packet the engine last
emitted. The engine rejects anything else. Without that binding it could not
tell a fresh result from the previous one resubmitted, from a result produced
for another stage, or from one written before the run advanced — and each of
those would move the run without a worker having done the stage's work.

A result becomes part of the run only when the transition it produced is
committed. Until then it is a file the operator happens to have on disk: the
engine reads it, and copies it into `results/` and its hash into
`result_hashes` only alongside the state that acts on it.

Gate results are produced by the engine and carry the same two fields.

## Execution policy

Every stage declares, as workflow data, how its work is dispatched. The
`execution` object is required on every stage and validated by
`_validate_execution`:

- `{"mode": "single"}` — exactly one fresh subagent runs the stage, and the
  object declares nothing but `mode`.
- `{"mode": "program"}` — `tpt` runs the stage itself. It is required on every
  `gate` stage and permitted on no other: a gate whose result the engine
  composes from checks it ran may not have a subagent standing between it and
  those checks.
- `{"mode": "fanout", "parallelism": "host-max", "join": "strict-union",
  "lanes": [...]}` — exactly those four keys. `parallelism` must be
  `host-max`, `join` must be `strict-union`, and `lanes` declares at least two
  lanes, each an object with an `id` and optionally its own `fragments`. Lane
  ids are nonempty lowercase-kebab strings, unique within the stage. One lane
  would be a `single` stage, so two is the minimum.

Before this, the host decided whether a stage ran as one subagent or as five of
its own invention, and nothing in the run recorded which had happened. What
work is dispatched to whom is the decision the engine exists to own, so it is
workflow data now: covered by the workflow-source digest and named in every
packet's `EXECUTION` line. The host's one remaining choice is how many lanes
run at once.

### Which mode a stage gets

What a stage does to the repository decides how it is dispatched:

```
independent discovery    -> host-max fan-out
single synthesis owner   -> single
authoritative mutation   -> single
independent evaluation   -> host-max fan-out
programmatic validation  -> program
```

Fan-out is the mode for work that mutates nothing: lanes that only discover or
only judge write no artifact a sibling could conflict over, and the scratch
files they do write go in disjoint working areas the controller assigns (see
controller guidance below), so the only cost of running them at once is host
capacity. Everything that writes — authoring,
revision, retrieval, and the one stage that integrates many lanes into one
brief — is `single`, because an authoritative artifact has exactly one owner at
a time and a synthesis reconciled by two agents is two syntheses. Checks a
program can run are `program`, so no agent stands between the engine and the
output it hashes into guidance.

The rule is about the work, not the stage type. `research` is a linear stage
that fans out and `content-evaluation` is an evaluator that fans out; both are
read-only, which is why both may.

### One writer per authoritative artifact

`single` decides how many agents run a stage; ownership decides which stage may
write a given file. Every authoritative intermediate artifact has exactly one
owning stage: that stage writes it, and every other stage reads it as immutable
input. Two stages writing one artifact in sequence is the same defect as two
agents writing it at once, and harder to see — each packet has one writer, so
nothing in the record shows that the artifact has two.

`research/scope.md` is owned by `research-synthesis`. The `research` lanes
write nothing, `research-synthesis` writes the reception matrix, the two audits
the profile keeps in that file, and the brief, and `author-proper` reads the
brief without editing, appending to, or regenerating it. Giving the file one
writer moved work rather than dropping it: the notable-and-quotable and
interpretive-proposal audits used to reach it through authoring's second write,
and they are now the owner's. The searches behind those audits are two research
lanes of their own, `cultural-afterlife` and `precedent-search`, and the owner
of the file selects its entries from what those lanes returned. Writing the
brief and gathering the evidence it rests on are different jobs, so
`research-synthesis` does no original research at all: its fragment forbids web
search, repository precedent search, new source acquisition, afterlife hunting,
finding new witnesses, and supplementing thin lane output from model memory. A
stage that may not repair the research it reads may not quietly replace it
either; when the joined seven-lane research will not support a safe brief the
integrator says so in its own disposition, naming what is missing and which lane
owes it, and the engine decides from that disposition whether the lanes sweep
again or the run ends — see the research sufficiency loop below.
Authoring adds no audit record of its own, because the profile keeps
operational audit in that record and has the Scope and Qualifications appendix
of `main.tex` point at it rather than repeat it.

A stage that cannot use what the owner wrote does not repair it:
`author-proper` returns `disposition: "BLOCKED"` naming what the brief lacks,
which is terminal on a linear stage, so the deficiency is on the record instead
of being patched where nothing would record it.

The rule extends past the leaf to everything a run writes. The scope entry in
`guidance/liturgy/propers-production-plan.md` is owned by `authorize-target`;
in the retired `proper` pipelines, the installed PDFs under `pdf/<provider>/`
by `publish-artifacts`; the
generated edition under `build/web/<provider>/` by `generate-web`; and (until
2026-11-04, when web editions stopped being tracked) the tracked edition under
`web/<provider>/`, the per-publication release records,
and this provider's catalog cell by `install-publication`. Each of those
stages is `single` for the same reason authoring is: what it writes is
authoritative, and an authoritative artifact has one owner. A publication
defect is repaired by `publication-revision` at the owner that installed it,
never by sending a broken catalog link back through research or authoring.

### The mechanical preflight

`content-preflight` is a `program` gate between `author-proper` and
`content-evaluation`, and `synthesis-preflight` is its counterpart between
`derive-synthesis` or `synthesis-revision` and `synthesis-evaluation`, running
the seven of its checks that an `--edition synthesis` scope actually narrows to
bytes the companion prints. Both exist because a fan-out AI evaluation was
twice spent discovering things a shell can decide: References entries the body
never cites, a cited source identifier that resolves to nothing, a
component-manifest relation whose element keys the unit carrying its evidence
does not claim, a witness credited with a quotation in a guide that declares it
quotes that witness not, and — since version 11 — a restricted artifact whose
bytes the leaf reproduces. Each is one check, one command,
`tools/tpt check-content-preflight --check <name>`, judged by exit code like
every other gate check.

Since version 16 there is a sixth, and it is the one check here that the tree
cannot answer alone. `provenance-matches-run` holds the leaf's
`\AIGenerationProvenance` record — the workflow, version, source digest, run
id and seed commit it states — against the run driving the stage. A leaf
compared against itself is consistent with whatever it says, so the run has to
be an input, and a gate command could not name the run: check commands were
substituted from `normalized_args` and nothing else. Gate substitution now
covers a reserved `run.` namespace as well — `{run.workflow_id}`,
`{run.workflow_version}`, `{run.workflow_digest}`, `{run.run_id}`,
`{run.repo_commit}` — the same five facts the packet header states to the
worker that writes the record. Argument names are plain identifiers, so the
dotted names cannot collide with one; an argument declared in the namespace is
refused when the definition loads and again when a gate runs; run facts are
shell-quoted exactly as arguments are, because a value's provenance is not a
security property; and substitution is a single pass, so a supplied value can
never smuggle a placeholder into what a later name expands to.
`install_commit` is not compared, being legitimately `unknown` while the
document is written.

Since version 17 there are eight, and the last two hold the leaf against the
Scripture chronology corpus. Version 18 makes nine: `bindings-valid` holds
the leaf's `research/source-bindings.toml` against the source library's own
schema, because that version is where an authoring stage started writing the
file and nothing else in a run reads more of it than two fields. `guidance/scripture-chronology.md` §14 forbids a
proper to infer, research, harmonize or recall a biblical date, and until
that version nothing in this workflow carried the rule.
`chronology-record-current` regenerates `research/chronology.toml` from the
corpus — through `scripts/_proper_chronology.py`, which resolves the
formulary's appointed verses with the calendar's own machinery and asks
`scripts/_chronology.py`, the corpus's whole seam — and refuses a leaf whose
copy has drifted from what the corpus answers now.
`chronology-claims-supported` refuses a `\chronology{subject}{relation}{label}`
the corpus does not assert at the verses that element appoints, and refuses a
date cell holding any figure that is not inside such a claim, or an appointed
Scripture with no cell at all.

Since `proper` version 24 and `proper-finish` version 2 there are two more
checks, making eleven. `chronology-annotations-current` holds the generated
reader-facing projection byte for byte and requires each Date cell to carry
its matching generated annotation through the canonical pass-through wrapper.
`structural-meta-labels` inspects section headings, the titles of known boxes,
paragraph-opening run-in labels, and table headings for the exact rhetorical
meta-labels the editorial guidance names. It is not a blanket word scan: the
same words in ordinary prose are outside its scope, and equivalent scaffolding
still requires the author's and evaluator's semantic audit. One exact label on
one structural surface fails. Like chronology, the check is version-bound for
historical-leaf compatibility and relies on `provenance-matches-run` in the
same gate to make the live contract fail closed.

The second half is the one that catches recall, and it needs the macro
discipline because a well-formed year is indistinguishable on the page from a
right one: there is no way to tell a remembered date from a sourced one by
reading it, so the leaf states which assertion each figure rests on and the
check resolves that assertion. The contract binds from `proper` v17 and the
leaf's own `\AIGenerationProvenance` record says which version produced it, so
leaves published earlier are out of scope — and cannot claim to be, because
`provenance-matches-run` holds that same version against the run.

Two more make thirteen, and both are prose screens rather than structural ones.
`house-voice` refuses the lexically marked forms of the defect
`guidance/editorial.md` names — the guide, its sweep, its apparatus or this
repository standing as a grammatical subject, retrieval mechanics in the body,
a count labelled rather than stated — after masking the regions that rule
protects. `proposal-fields` refuses an exploratory proposal that substitutes a
heading of its own for one the profile fixes. Both are partial: a leaf
`house-voice` accepts has not been found compliant, only found to carry none of
the forms the screen knows. They sit in the gate rather than in the evaluation
behind it for the reason the whole gate exists — three successive max-effort
evaluations of one leaf spent an entire iteration budget draining the
house-voice class one layer at a time, each pass clearing the sites it named
and the next finding a fresh subset, and a gate loop drains it at no evaluator
cost.

Its `fail_transition` is `content-revision` and never `research`. These are
defects in the leaf: none of them says anything about whether the evidence
under the leaf was gathered, so sending one to `research` would re-run seven
lanes over something grep found. The gate does not weaken the evaluation
behind it — it removes from that evaluation's budget the questions that were
never judgment.

The gate is reached from `author-proper` and from `content-revision`, whose
`next` it is, so a leaf that fails it loops preflight, revision, preflight
until it passes or the gate's own three-failure budget is spent. That budget is
the gate's alone, and it is charged by comparing check ids: a gate's findings
are a program's, so a repeat there is the same check refusing the same leaf
again after a repair was claimed — see iteration budgets above. Once the gate
passes, the run goes on to `content-evaluation`.

### One repair owner per defect

Execution mode decides how many agents run a stage and ownership decides which
stage may write a file. The third question is where a defect goes:

```
independent evidence discovery  -> seven-lane host-max research
research-synthesis              -> pure integration, no searching
research/scope.md               -> one writer per run: research-synthesis in
                                   proper, brief-revision in proper-finish
authoring                       -> single owner
content evaluation              -> classifies repair owner
research defect                 -> research, synthesis, authoring, fresh evaluation
brief defect                    -> research-synthesis, authoring, fresh evaluation
authoring defect                -> content-revision
```

`content-evaluation` finds three kinds of defect: evidence that was never
gathered, evidence that was gathered and is written down wrongly in the brief,
and prose that does not use a brief that is right. They are repaired in three
different places by three different stages, so the evaluator names the owner of
each defect and the engine routes on the name. The field is the whole
of the decision: nothing reads a finding's prose, a filename, a finding-id
prefix, or a controller's judgment, because a route chosen from any of those is
a route the engine does not own.

`content-evaluation-result.json`, used by that stage alone, requires
`repair_target` on every blocking finding and admits `research`, `brief` or
`authoring` as its values. It declares that through two schema keys the engine now honours
generally: `blocking_finding_fields` names fields required only of a finding
whose `severity` is `blocking`, and `finding_enums` names the allowed values of
a field wherever it appears. A field the engine branches on is required where
it is read and nowhere else — demanding it of an advisory note would reject a
legitimate finding, and accepting a blocking one without it would leave the
engine to guess at the one thing it must not guess at.

The stage declares `repair_routes`, an ordered list of objects carrying exactly
`repair_target` and `transition`. `_validate_repair_routes` admits the field on
an evaluator stage only and requires the targets to be unique, and every
declared transition is checked against the stage ids like any other, including
the rule that no agent-answered stage may name `ACCEPTED`. Declaration order is
priority order: `_repair_route` collects the repair targets named by the
result's blocking findings and returns the first declared route any of them
names, so a single `research` finding among a dozen `authoring` ones sends the
whole run to `research`. Defective research makes the prose written on top of
it unsafe to trust whatever else is also wrong with that prose, so the earlier
owner is corrected first and everything downstream of it is regenerated.
`fail_transition` remains the route when the blocking findings name no declared
target.

The middle owner exists because the outer two are not exhaustive and rounding a
defect up to `research` is expensive. A brief that holds the right witness and
prints the wrong locus for it needs no sweep; it needs one sentence changed by
the one stage allowed to change it. `research/scope.md` has a single writer, so
`brief` routes to `research-synthesis` and names a stage that already exists
rather than inventing one. Routing such a defect as `research` discards a sound
brief, re-runs seven lanes, and arrives back at the same writer with the same
evidence — which is what version 9 did, and what cost a production run a full
research round to correct one page number.

Only the findings whose own route leads where the chosen one does travel it.
`_extract_prior_findings` filters the forwarded blocking findings to the
repair targets routed to the chosen stage, which is usually the chosen
`repair_target` alone. `synthesis-evaluation` is the exception: `derivation`
and `seam` both route to `synthesis-revision`, so a round with both kinds
forwards both. Otherwise the seam findings arrived only as carried findings,
owed no disposition, and a failing seam repair never charged the repeat
budget. The filter still means that a
research-owned finding cannot arrive at `content-revision`, which could not
repair it, a brief-owned finding is not carried into the research lanes, which
do not write the brief, and an authoring-owned finding is not carried across a
regeneration that rewrites the prose it describes. The fresh evaluation afterwards raises it
again if it still holds, which is what a fresh evaluation is for.

The forwarded findings reach every lane packet of the re-entered `research`
stage on the ordinary `PRIOR_FINDINGS` header line, so each lane resweeps
holding the evaluator's own words. Nothing summarizes them on the way, and no
controller decides which lane needs to see which.

The loops this opens — `content-evaluation`, `research`, `research-synthesis`,
`author-proper`, and a fresh `content-evaluation` whose packet carries
`PRIOR_FINDINGS: []`, and the shorter one that re-enters `research-synthesis`
directly — are bounded like the revision loop, by the evaluator's
own `max_iterations` counted in `stage_failures`. Three consecutive
`CHANGES_REQUIRED` results block the run, whichever route they took. The two
loops share that budget deliberately: it bounds how many times a run may be
sent back, not how many times each way.

Two things are checked so that the field can be trusted to decide. A routed
stage's schema and its routes must name the same owners: `load_workflow` reads
the stage's `finding_enums` for `repair_target` and refuses a workflow where
the admitted values and the declared routes are not the same set. They are two
lists in two files, and a value the schema admits with no route would fall
through to `fail_transition` in silence — a defect quietly sent to the wrong
owner is the failure that naming the owner exists to prevent. And a routed
stage's `CHANGES_REQUIRED` must carry a blocking finding, which the engine now
requires of every evaluator and which is stated with the evaluator stage below;
on a routed stage a result carrying none also names no owner.

### The research sufficiency loop

Whether the joined seven-lane research can be authored from is a judgment with
three answers, so `research-synthesis` is an `evaluator` stage validating
against `evaluator-result.json`:

```
research-synthesis PASS             -> author-proper
research-synthesis CHANGES_REQUIRED -> research
research-synthesis BLOCKED          -> terminal BLOCKED
```

`CHANGES_REQUIRED` is a recoverable insufficiency: concrete missing or
inadequate research the existing seven lanes could reasonably supply on another
pass — a thin patristic sweep, absent Scriptural context, too few qualifying
afterlife candidates, conflicting lane findings that need targeted
re-investigation. `BLOCKED` is what is genuinely unrecoverable within this
workflow, where another pass through the same lanes cannot reasonably solve it:
a required source unavailable under current policy, irreconcilable identity or
formulary uncertainty, an authoritative witness that cannot be obtained,
corruption. The stage was linear before, so it had only the second answer, and
an ordinary recoverable thin patch therefore ended the document at that commit
permanently, with a re-seed handing back the same terminal run. Research was the
one place in the pipeline that the iterative method used everywhere else could
not reach.

The correction is a data change, not an engine one: `evaluator` is the type
that already meant a three-way disposition with a bounded failure loop, so
making the stage one is a change to `proper.json`. The type names the shape of
the transition, not a claim that the stage only judges — `research-synthesis`
remains the sole writer of `research/scope.md` and writes the brief on its
`PASS`.

The bound is the stage's own `max_iterations`, enforced by
`_failure_budget_spent` as for any evaluator. `research` declares no
`reports_repairs` and could not honour one, so this stage's budget is charged
by the id comparison: a `CHANGES_REQUIRED` re-raising a blocking id the stage
already had standing costs an iteration, the first failure of a streak costs
one too, and the third such failure blocks the run with an iteration limit
exceeded. A `PASS` resets the count to zero. The budget
belongs to the stage, so it is separate from `content-evaluation`'s — a run the
content evaluator sends back to `research` spends nothing here, and a synthesis
retry spends nothing there.

Forwarding is the ordinary mechanism, unchanged. `_extract_prior_findings`
forwards the blocking findings verbatim on `CHANGES_REQUIRED`, so they reach
the `research` packet's `PRIOR_FINDINGS` line and from there every one of the
seven lane packets. Nothing summarizes them and no controller decides which
lane reads which: each blocking finding names in `location` the lane that owes
the work, and carries the `SYN-` id prefix.

### Lanes and lane packets

A lane is a workflow-defined share of one stage's work, and canonical lane
order is declaration order. `_stage_lanes` returns that list, and it is the
only order anything downstream uses — lane packets, lane results, the join, and
the successor packet all read it, and nothing reads the order lanes happened to
finish in.

`_compile_stage_packets` compiles the stage's own packet and then one packet
per lane, in canonical order, so lane ids, lane ordering, lane packet bytes,
and lane hashes are all fixed before any agent is launched. A lane packet
carries the stage's `EXECUTION` and `LANES` header lines plus its own `LANE`
and `LANE_INDEX`, and its body is the stage's fragments followed by that lane's
own fragments. Lane packets are written to
`packets/<stage>-<iteration>-lane-<index>-<lane-id>.txt` and lane results to
`results/<stage>-<iteration>-lane-<index>-<lane-id>.json`, keyed by lane
identity rather than by arrival, so an auditor reads which lane produced which
bytes without knowing when it finished.

Nothing host-varying reaches lane packet bytes: no worker process id, no launch
or completion timestamp, no scheduler slot, no completion order. Lane identity
comes from the workflow, so a host that runs every lane at once and a host that
runs them one at a time compile the same lane packets, byte for byte, and
record the same hashes.

### Fail-closed lane binding

A fan-out stage is advanced with one `--lane-result <lane-id>=<path>` per
declared lane. `_load_and_validate_lane_results` refuses, with the run
untouched: a lane the stage does not declare, a second result for a lane
already answered, a result whose own `lane` field disagrees with the flag that
carried it, a `lane_packet_hash` other than the one emitted for that lane, and
any declared lane left unanswered. Every declared lane is required — the
controller does not get to judge whether a missing lane was good enough. Each
lane result is also checked against the stage's schema and must name the packet
it answers, like any other result.

The flags are not interchangeable. `--result` on a fan-out stage is refused,
`--lane-result` on a `single` stage or on a gate is refused, and `--run-gate`
on anything but a gate is refused. The stage's declared policy, not the
operator's choice of flag, decides how the stage is answered.

### The strict-union join

`_join_lane_results` is the engine's own reduction over the lane results. The
parent controller is never asked to summarize several lane results into the
next prompt — a summary is guidance, and guidance is the engine's. The join:

- copies each lane's findings verbatim, adding a `lane` key naming the lane
  that raised them, and concatenates them in canonical lane order;
- takes as the joined `disposition` the worst any lane returned, by the fixed
  rank `PASS` < `CHANGES_REQUIRED` = `FAIL` < `BLOCKED`;
- writes as the joined `summary` a deterministic roll-call of
  `lane=disposition` in canonical lane order; and
- records a `lanes` list of each lane's id, canonical index, disposition, lane
  packet hash, and lane result hash.

The joined object is the stage's own result. It takes the stage's transition,
is written to `results/<stage>-<iteration>.json`, and is hashed into
`result_hashes` like the result of any other stage, with the lane results it
was built from written and hashed beside it. The engine composes it rather than
accepting it, so what the stage's schema governs is each lane's submission,
checked before the join. Blocking findings forwarded into a revision packet
keep their `lane` key, so the reviser reads which lane raised each one.

Nothing in the join reads completion order, so lanes finishing C, A, D, B join
exactly as A, B, C, D and the successor packet's bytes are the same either way.
That is why the join is the engine's: were it the controller's, the order its
agents happened to return in would be an input to the next packet that no
recorded state could reproduce, and the run's central invariant would hold only
by the host's good manners.

### Lane evidence

Lane packets and lane results are part of the run's record, and what reads the
record reads them too. `_verify_recorded_lane_files` requires every recorded
lane file to be present, named exactly as its lane id and canonical index
imply, not a symlink, and still hashing as recorded.
`_verify_lane_packet_evidence` compares a recorded lane roster against what the
bound workflow compiles now, so a lane renamed, reordered, added, or dropped
under a live run is an error rather than a run whose results answer packets
nobody can recompile; a seed replay checks the initial packet's roster that
way. `replay` recompiles the lane packets along with the stage's own and
reports a `lanes` list of
`{lane, index, last_recorded_hash, recompiled_hash, deterministic}`, and its
top-level `deterministic` is false if any lane diverges. Acceptance reads the
same evidence — see the audit conditions below.

### Controller guidance

`_driver_instructions` opens with the stage's policy, stated as `EXECUTION
POLICY: SINGLE`, `EXECUTION POLICY: FANOUT / HOST-MAX`, or `EXECUTION POLICY:
PROGRAM GATE`, so a controller is told what to dispatch rather than left to
infer it. The fan-out form lists every lane in canonical order with its packet
path and `lane_packet_hash`, gives the exact `advance` command with one
`--lane-result` flag per lane, and tells the host to run as many lanes at once
as it supports, up to all of them; where host capacity is lower than the lane
count, the lanes are taken in canonical order, one batch at the host maximum at
a time. Batching changes no lane id, no lane order, and no lane packet byte.

The fan-out form also requires the controller to give every lane a working area
of its own, disjoint from every sibling's, and to name it in the lane's
dispatch beside the packet. Lane identity is fixed by the workflow, but where a
lane writes its scripts and intermediate output is not, and concurrent agents
otherwise inherit one default working area from their host: in run
`ca03f1b357e7ec25` a research lane's script was replaced mid-run by a sibling's
under the same name. Only the controller can allocate disjoint areas, because a
lane cannot see its siblings, so the rule is in these instructions rather than
in a fragment. It names no path shape, which is the host's to choose.

Every dispatch line names the reasoning effort the agent runs at: the single
form states it once, the fan-out form states it inside each lane's own roster
entry, and both say the level is workflow data rather than a host choice. A
fan-out stage whose lanes declare different levels must not be levelled to one
because the lanes run together.

The same instructions forbid inventing, omitting, combining, or subdividing
lanes, and forbid the controller summarizing, merging, reordering, editing, or
supplementing any lane's work. A lane that cannot do its work returns `BLOCKED`
in its own structured result, and the workflow decides what that means. For the
seed stage these instructions are part of the canonical bootstrap bytes, so the
policy the first controller is given is as fixed as the packet it accompanies.

## Transition semantics

### Linear stage

A linear stage emits a packet, accepts a worker result, and transitions to
exactly one next stage. `disposition: "PASS"` advances it. A worker that could
not do the work reports `disposition: "BLOCKED"`, which is terminal: the engine
has no other way to tell finished work from unfinished. Any other disposition
fails closed.

A linear stage may fan out. When one does and the join's disposition is `PASS`,
`_extract_prior_findings` forwards the joined lane findings verbatim and in
full into the successor's `PRIOR_FINDINGS`, in canonical lane order, each
keeping the `lane` key the join gave it. Those findings are the whole of what
the stage produced: read-only lanes write no artifact between them, so the
joined result exists only inside the run, and the successor is the only place
it can go. Forwarding it is what makes the integrating worker's material the
engine's own join rather than something a controller retyped. An evaluator's
`PASS` still forwards nothing, because there `PASS` means there was nothing to
report.

A fan-out linear stage's lanes answer to the same two dispositions the stage
itself has. `research-result.json` accepts `PASS` and `BLOCKED` and no third
value: a lane either did its sweep — recording what it did not find as a finding
like anything else — or could not, and a linear stage's `BLOCKED` ends the run.
There is no `CHANGES_REQUIRED` because such a lane judges nothing and sends no
one back to revise.

### Reconstructing forwarded findings

Whatever `_extract_prior_findings` put in a packet has to be rebuildable from
the record alone, or a replay of that packet would recompile different bytes
than the run emitted. `_load_prior_findings_for_current`, which `replay` uses,
rebuilds it by asking that same function the same question: it reads the last
recorded transition and the recorded result that produced it, and calls
`_extract_prior_findings` on them. It does not re-implement the forwarding
rule. One rule decides what a packet forwards and the same rule reproduces
it, so a routed packet — where what is forwarded depends on which repair
target its findings named — replays to the same bytes. Two rules that had to
agree would not stay agreed.

Both paths read through `_read_recorded_result`, which fails closed when the
recorded result file is missing or no longer hashes to what was recorded. A
packet whose forwarded findings cannot be reconstructed is an error, never a
packet recompiled without them.

### Evaluator stage

An evaluator stage emits a packet (the evaluation criteria), accepts an
evaluator result, and transitions based on disposition:

- `PASS` → `pass_transition` target
- `CHANGES_REQUIRED` → the `repair_routes` target its blocking findings name,
  and `fail_transition` when they name none
- `BLOCKED` → terminal `BLOCKED` state

The evaluator's blocking findings are forwarded verbatim into the next packet's
`PRIOR_FINDINGS`, filtered to the repair owner that chose the route where the
stage routes by owner. The parent agent never paraphrases them. A routed
`CHANGES_REQUIRED` re-enters an earlier stage rather than a revision stage, and
spends the same failure budget doing it; see one repair owner per defect above.

A `fail_transition` is usually a bounded-revision stage, but the engine requires
only that it name a declared stage. `research-synthesis` names `research`, so
its failure path re-enters the fan-out that produced the material it judged
rather than sending a reviser to an artifact; see the research sufficiency loop
above. The budget spent is the evaluator's own either way.

A `CHANGES_REQUIRED` carrying no blocking finding is refused at every evaluator.
Asking for a change while naming none is self-contradictory: it spends an
iteration of the budget dispatching workers with nothing to read, and on a stage
that routes a repair by owner it names no owner either.

### Bounded revision stage

A bounded revision stage emits a packet that includes the forwarded findings
and sends the worker back to the revision target's work. After the worker
produces a result, the workflow returns to the evaluator that triggered the
revision. The revision loop is bounded by `max_iterations` on the originating
evaluator. When the limit is reached, the run enters `BLOCKED`.

Such a stage may declare `reports_repairs`. Where it does, its `PASS` must
carry `finding_dispositions`: one entry per blocking finding the transition
forwarded it, `repaired` or `not-repaired`, none missing and none invented.
`_record_repair_outcomes` charges that account to the stage whose findings were
routed there — `findings_forwarded_by` is what remembers who they belonged
to — and the repeat budget reads it. The declaration is per stage rather than
per stage type because a stage that receives blocking findings cannot always
answer for them: a fan-out `research` re-entry returns a result the engine
composed by joining its lanes, so no agent wrote it and no lane can speak for
the whole, and requiring the report there failed every research re-entry
unconditionally. Both propers pipelines declare it on their five
bounded-revision stages and nowhere else.

An evaluator may declare `records_standing_findings`, which is where the
tracked record of what stands against a document is written; see the standing
findings record above.

### Gate stage

A gate stage runs deterministic programmatic checks (shell commands) and
transitions based on the collective result:

- All checks pass → `pass_transition` target
- Any check fails → `fail_transition` target (a bounded-revision stage)

Gate commands are run by `tpt` directly, not by an AI worker. The gate
produces a structured result with blocking findings for each failed check.
Findings are forwarded verbatim into the revision packet. A gate declares
execution mode `program` and may declare no agent mode, and no other stage
type may declare `program` — the stage type and its execution policy have to
agree about who runs the work. For the same reason a gate declares no
`effort`: there is no agent for a reasoning level to describe, and one written
there would be refused at load.

### Terminal states

- `ACCEPTED`: a gate stage whose `pass_transition` is `ACCEPTED` ran its checks
  and every one of them passed, and the run's own record satisfies the
  acceptance audit below.
- `BLOCKED`: an evaluator returns `BLOCKED`, a worker returns `BLOCKED`, an
  evaluator's revision or re-entry loop reaches its `max_iterations` limit, or
  a gate declares `BLOCKED` as its `fail_transition` and one of its checks
  fails. The last is for a refusal no revision can repair: a run whose target
  was never authorized has nothing to revise, and looping it three times would
  say only that it was refused three times.

Both are final: the engine refuses any further `advance` on a terminal run.

## Acceptance

Acceptance is the engine's decision, and only a gate stage may name it.
`_validate_workflow` rejects a workflow in which a linear or evaluator stage
transitions to `ACCEPTED`, because such a stage would let an agent's own
`disposition: "PASS"` end the run — an AI attesting that the work it was asked
to produce is acceptable. It also rejects a workflow from which `ACCEPTED` is
unreachable.

Before recording `ACCEPTED`, `_verify_final_acceptance` re-reads the run's
record and refuses acceptance unless:

- the accepting stage is a gate whose checks all passed just now;
- every other evaluator and gate stage that ran last recorded `PASS`;
- every recorded result file is still present and still hashes to the digest
  recorded when it was accepted;
- no stage's latest result carries a blocking finding;
- every recorded packet file is present and unaltered; and
- every recorded lane packet and lane result file is present and still
  hashes to what was recorded.

A gate's checks speak only for the artifacts they inspect. The audit is what
makes acceptance mean the whole run passed, and it reads only files the engine
itself wrote and hashed, so editing a result or deleting a packet cannot buy an
acceptance — it prevents one.

### The accepting gate is the last gate

The audit's second clause has a consequence for topology: because every other
evaluator and gate must already have run and last recorded `PASS`, the stage
that names `ACCEPTED` can only be the last evaluator or gate in the sequence.
A phase appended after the accepting gate would make that gate refuse every
run, saying that the stage after it has produced no result.

So a workflow that grows a phase at the end moves acceptance to the end with
it. When the propers workflow gained its publication phase, `final-acceptance`
kept its id and its four checks and became the gate that accepts the
*artifacts*, passing to the publication phase instead of ending the run, and
the new terminal `publication-gates` became the gate that accepts the *run*.
Acceptance did not move because publication mattered more; it moved because
the audit reads the whole record, and the whole record now runs further.

## The advance transaction

An `advance` either completes or leaves the run exactly as it was. The engine
validates the submitted result, decides the transition against a copy of the
state, and compiles the successor packet, all without writing anything. Only
then does `_commit` write, in order: the successor packet and, where the
successor is a fan-out stage, its lane packets; the accepted result, and the
lane results a joined one was built from; and last of all the state file,
replaced atomically through a temporary file in the same directory.

Two properties follow, and the adversarial suite holds them:

- A refused submission leaves no trace. A result that is malformed, answers a
  packet the run has moved past, names another stage, duplicates one already
  recorded, or carries a disposition the stage does not admit is never written
  to `results/` and never hashed into `result_hashes`. Nothing downstream can
  read it, and `replay` is unaffected. A refused fan-out submission leaves no
  authoritative trace either, and no lane's result becomes part of the run
  because another lane's was acceptable.
- A run never advances past a packet it could not emit. If the successor packet
  cannot be compiled or written, the stage, iteration counters, transitions,
  packet and result records, and disposition are all untouched, and the result
  that was submitted is not authoritative. The operator repairs the cause and
  submits the same result again; the retry emits the byte-identical packet.

Seeding uses `state.json` as its publication marker. One per-run creation lock
under `build/tpt-seed-locks/` selects a single creator; that creator prepares
the manifest, initial packet, canonical bootstrap, and initial event evidence
before writing state last. A seed that fails before state publication removes
its unpublished directory and leaves no run to resume. A process interruption
can leave an incomplete, unpublished directory; a later seed fails closed until
an operator deliberately discards it. Concurrent or later identical callers
verify and replay the published bootstrap without appending duplicate evidence.

A commit that fails midway can leave a packet file, or a packet and a result
file, that the state does not reference. Nothing reads a file the state does not
record, and a successful retry rewrites both byte for byte.

## Iteration tracking

Each stage tracks its own packet count in `stage_iterations`; the global
`iteration` counter increments on every packet emission for traceability.
Neither bounds a loop.

`max_iterations` bounds *repair that was attempted and failed*, recorded in
`stage_repeats`; `max_total_iterations` bounds *consecutive failures* whatever
they name, recorded in `stage_failures`. Both belong to one evaluator or gate,
both reset whenever that stage passes, and iteration budgets above says how
each is charged. Counting visits instead of failures let a stage spend its own
budget on success: a run that re-entered `mechanical-gates` three times on its
way around the visual revision loop was blocked by that gate's first real
failure, with no revision attempted.

## Downstream gate re-entry

A visual revision's `next` points at `mechanical-gates`, not at
`visual-evaluation`: every visual change re-enters the mechanical gates, and
only a passing gate returns to visual evaluation. The reviser rebuilds, and the
gate's own commands rebuild again and check the result, so no visual change can
reach acceptance without the mechanical invariants being rechecked on the
artifacts that changed.

The publication phase re-enters the same way and for the same reason. A
`publication-revision` returns to `publication-gates`, and a `web-revision`
returns to `web-evaluation` by way of `generate-web`, so a regenerated edition
is judged again rather than installed on the strength of the judgment that the
edition it replaced received.

## CLI integration

The `tpt` launcher's `dispatch()` function is extended: if the first argument
is not a registered tool and not a launcher option, it is checked against
registered workflow identifiers. If it matches, `tpt` dispatches to the
workflow engine in `scripts/_workflow.py`.

```
tpt proper <proper-id> seed [--provider <p>]
tpt proper <proper-id> advance <run-id> --result <path>
tpt proper <proper-id> advance <run-id> --lane-result <lane-id>=<path> ...
tpt proper <proper-id> advance <run-id> --run-gate
tpt proper <proper-id> status <run-id>
tpt proper <proper-id> replay <run-id>
tpt proper <proper-id> intervene <run-id> --text "..."
tpt proper <proper-id> debt <run-id>
tpt workflow list
tpt workflow show <id>
```

Existing tool dispatch (`tpt <tool> [args]`) is unchanged. Workflow
identifiers are checked only after the tool registry lookup fails, so no
existing tool can be shadowed.

Every command after the first names the document as well as the run. The
document is checked against the run's own arguments — the run id alone
identifies a run, so a stale or mistyped document id used to act on whatever
run the id pointed at.

## Identifier collision detection

Before any dispatch, and again under `tpt --check`, the set of workflow ids is
compared against the set of registered tool ids. If any id appears in both, tpt
refuses to run rather than silently resolving the name to the tool and leaving
the workflow unreachable.

## Schema validation

Results are validated against schemas in `workflows/schema/`. Validation is
structural and dependency-free:

- Required fields are present, including the `stage` and `iteration` naming the
  packet answered.
- Enum fields have valid values.
- `findings` is a list of objects with required sub-fields.
- A schema may require a field only of findings at a given `severity`, and may
  fix the allowed values of a finding field wherever it appears; see one repair
  owner per defect above.
- Malformed, missing, stale, duplicate, and wrong-stage results fail closed
  (exit non-zero, no transition).

No JSON Schema library is used; the validator is a small Python function that
checks the required structure. This keeps the engine dependency-free and
deterministic.

## Workflow debt

Manual interventions are recorded via `tpt proper <id> intervene <run-id>
--text "..."`. The intervention is stored under `interventions/` with:

- `stage`: current stage at intervention time
- `text`: the operator's instruction
- `encoded`: `false` (promoted interventions set this to `true`)

`tpt proper <id> debt <run-id>` lists interventions with `encoded: false`,
showing the workflow debt that has not yet been promoted into a reusable
fragment, evaluator criterion, deterministic gate, or document-specific rule.

Promotion is manual: an operator edits the workflow definition or fragments
and marks the intervention as `encoded`. The engine never auto-promotes.
