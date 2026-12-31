# Repository Instructions

## Project

This repository contains **Triptych: AI Driven Studies in Catholic Faith, Worship, and Law** (`triptych`), a source-first collection of liturgical, theological, and canonical study documents.

`guidance/the-shape.md` states the few ideas the rest of this guidance keeps
applying, and the incidents that produced them. It governs nothing on its own and
is the shortest way to understand why the rules below are shaped as they are.

Read these files before changing document content, structure, or build behavior:

1. `README.md` for the landing page, which is also the catalog index, `ABOUT.md` for the consumer overview, and the section pages under `library/` for publication listings and supporting records.
2. `CONTRIBUTING.md` for the public contribution paths and ordinary-language agent workflow.
3. `LICENSE` and `THIRD_PARTY.md` for the applicable license boundary and excluded source material.
4. `guidance/editorial.md` for the universal evidence, attribution, metadata, review, and publication standard, and the pages under `guidance/editorial/` that its opening table assigns to your task.
5. `guidance/repository.md` for source ownership, target paths, mirrored publications, and build rules.
6. `guidance/document-schemas.md` for the publication manifest, semantic roles, and declared outputs.
7. The one or more profiles that govern the requested document.

A worker dispatched with a workflow packet reads what the packet names, which is
chosen from these documents for its stage; the driver of the run reads this list
and `workflows/OPERATOR.md`.

Read `guidance/sources.md` before adding, migrating, storing, or reusing a
repository-wide external source, corpus, edition, artifact, passage record, or
publication binding.

Papal-document catalogues and mechanical source reading editions additionally
follow `guidance/papal-documents.md`. These provider-neutral external editions
remain distinct from AI-authored studies and their provider publications.

The documents above govern publications. A second family governs the tracked
data and the apparatus over it, and nothing else routes to them — read the one
that owns what you are about to touch, **before** touching it, because each is
largely a register of how that data has already gone wrong:

| Before you touch | Read |
| --- | --- |
| a task requiring external visual, product, source, architectural, or acceptance review | `guidance/external-review-handoffs.md` |
| a mass, proper, or rubric in `src/sources/calendars/` | `guidance/propers-for-agents.md` |
| generated browser data, its canonical inputs, `make/browser-data.mk`, or `build/browser-data` | `guidance/web-data.md` |
| the site layout template, `assets/site.css`, `src/web/browser/shared/`, site navigation, route generation in `tools/public-alpha`, or any web surface outside liturgy | `guidance/corpus-browser-implementation.md`, `guidance/corpus-browser-master-plan.md` |
| producing a print edition or changing a print template | `docs/printing.md`, `guidance/document-schemas.md`, and the owning genre profile |
| non-liturgy corpus browser work: Home or Publications routes; the web publication Reader; Catena or Sources routes; or shared non-liturgy shell, navigation, search, context, responsive, or print presentation | `guidance/corpus-browser-master-plan.md`, `guidance/corpus-browser-vision.md`, `guidance/corpus-browser-roadmap.md`, `guidance/corpus-browser-implementation.md`, plus the existing universal, profile, and owning-surface guidance as applicable — including `guidance/web-editions.md` for the Reader, the Catena guidance below, `guidance/sources.md` for Sources, and `guidance/web-data.md` for fetched data |
| liturgy browser HTML, CSS, or JavaScript; Day or Propers routes; shared liturgical rendering; modes or navigation; responsive or print presentation; calendar or source apparatus; comparison views; or browser-visible recension coverage | `guidance/liturgy-browser-vision.md`, `guidance/liturgy-browser-roadmap.md` |
| a bible edition, its index, or its chapter fragments | `guidance/bibles-for-agents.md` |
| a verse or chapter numbering question across editions | `guidance/versification.md` |
| when a biblical text was written, when what it narrates happened, or any other biblical date | `guidance/scripture-chronology.md` |
| commentary fragments, the harvest, or the catena page | `guidance/catena.md`, `guidance/reading-plan-for-agents.md` |
| a liturgical act history or its stations and lines | `guidance/act-histories.md`, `guidance/time-machine.md` |
| whether a liturgical text may be published here, whose right it is, or under what basis — in any language, on any surface | `guidance/liturgical-text-publication-policy.md` |
| why that publication policy says what it does, or what the maintainer originally asked for | `guidance/liturgical-corpus-brief-2026-08-21.md` (the warrant; the policy governs) |
| a missal witness, its rights, its acquisition state, or a missal's display name | `guidance/missals.md` |
| a calendar recension and its departures from a base | `guidance/recensions.md` |
| whether a publication's research has gone stale | `guidance/staleness.md` |
| a promised deliverable and whether it is met | `guidance/promised-deliverables.md` |
| the terminal reader, `tools/lectern` and `scripts/lectern/` | `scripts/lectern/README.md`, then the guidance of the surface it reads (the rows above) |

The non-liturgy corpus browser route does not govern the Liturgy browser or
relax its dedicated routing and protections.

The remaining production plans and handoffs are maintainer records, linked from
the profile or registry that owns their subject rather than from here.

The user's request takes priority when it deliberately changes a project convention. Record the new convention in the correct universal or profile guidance rather than leaving the implementation and guidance inconsistent.

## Profile routing

Select profiles by the document's actual genre and sources, not by superficial similarity:

- 1962 Roman Rite temporal, ritual, votive, or other proper guides: `guidance/liturgy/roman-1962-propers.md`
- edition-specific references for assembling the Ordinary and propers under the 1962 calendar and rubrics: `guidance/liturgy/roman-1962-assembly.md`
- handbooks for a liturgical season of the 1962 Roman Rite (history, Mass and Office, Fathers, popes and spiritual writers, and readings and prayers for each week and day): `guidance/liturgy/roman-1962-seasonal-handbooks.md`
- handbooks for a season of the postconciliar Roman Rite, with the territorial Lectionary, Mass, Hours and daily prayer: `guidance/liturgy/postconciliar-seasonal-handbooks.md`
- 1962 Roman Rite altar-server response, pronunciation, memorization, and ceremonial training guides for Low Mass, Missa Cantata, and Solemn Mass: `guidance/liturgy/roman-1962-server-training.md`
- postconciliar Roman Rite altar-server gesture, movement, cue, and ceremonial training guides for Simple Mass, Sung Parish Mass without a Deacon, and Solemn Mass with a Deacon, edition- and territory-scoped: `guidance/liturgy/postconciliar-server-training.md`
- comprehensive and use-derived pictorial dictionaries of Roman sanctuary composition, objects, linens, vessels, books, vestments, insignia, and related ceremonies at the 1962 horizon: `guidance/liturgy/roman-1962-pictorial-dictionaries.md`
- comprehensive and use-derived illustrated dictionaries of the postconciliar Roman sanctuary, edition- and territory-scoped with explicit 1962 counterpart relations: `guidance/liturgy/postconciliar-pictorial-dictionaries.md`
- self-paced Ecclesiastical Latin curricula centered on the 1962 Missal, including modular teaching packets, reference, practice, assessments, and keys: `guidance/curriculums/ecclesiastical-latin.md`
- edition-specific histories and complete normative inventories of Roman calendars: `guidance/liturgy/roman-calendar-references.md`, plus the profile for the identified edition where its rules are used
- recurring Roman calendar arithmetic used by any liturgical document — movable anchors, the Sunday `A`/`B`/`C` and weekday `I`/`II` Lectionary cycles, postconciliar Ordinary Time week numbering, and the 1962 resumed-Sunday mechanism: `guidance/liturgy/calendar-computation.md`
- postconciliar Roman Rite proper guides: `guidance/liturgy/postconciliar-propers.md`, with permanent IDs, keys, slugs, counts, and occurrence grammar in `guidance/liturgy/postconciliar-propers-registry.md` and edition dispositions under the selected `<edition-locale>/propers/registry/`
- expositions of the Ordinary or Order of Mass in either form: `guidance/liturgy/ordinary-expositions.md`
- the sacramental treatise, at-a-glance companion, or their shared fragments: `guidance/theology/sacramental-reference.md`
- the comprehensive reference on theological, cardinal, intellectual, and annexed virtues: `guidance/theology/virtues.md`
- the comprehensive Thomistic reference on the angels, with the *Celestial Hierarchy* and the patristic, magisterial, and liturgical witness: `guidance/theology/angelology.md`
- the Rosary, Marian-apparition judgment studies, or other repeatable Mariological reference works: `guidance/theology/mariology.md`
- historical and hagiographic lives in the biographies collection: `guidance/biographies.md`
- comprehensive historical reference works on heresies, censured propositions, and ecclesial responses: `guidance/theology/heresies.md`
- novenas and other works in the numbered novena collection: `guidance/devotions/novenas.md`
- repeatable source-first histories of texts, institutions, events, or reception: `guidance/history/historical-accounts.md`
- discursive articles on faith, theology, canon law, or Scripture: `guidance/articles.md`

A document may require more than one profile only when it truly combines genres. For example, a canonical article about a liturgical question follows the articles profile for its argument and the relevant liturgical profile for edition-specific textual claims. State which profile governs each part rather than merging their templates.

The sacramental treatise and its at-a-glance companion are established theological reference works with shared canonical fragments. Follow the universal guidance, their sacramental-reference profile, and their local research scope; do not impose a Mass-propers or discursive-article template on them.

If no profile fits a requested repeatable series, add or revise a profile before multiplying documents. Keep universal guidance genre-neutral. Put rite-, edition-, locale-, calendar-, jurisdiction-, page-, and section-specific rules in the appropriate profile, not in this file or the universal editorial standard.

## Codex sessions

A Codex session may work directly in the current checkout, including the primary
checkout, within the authority granted for its task. Inspect and preserve
unrelated changes before mutation.

Direct sessions have standing authority to create ordinary coherent commits for authorized work and to push validated checkpoints regularly to `origin/main`. Before each push, verify the exact outgoing range, confirm that every newly reachable object is intended for public disclosure, and run the checks required by the affected guidance. A push to `origin/main` triggers the GitHub Pages workflow and therefore authorizes that automatic deployment attempt. This standing authority does not permit force-pushing, rewriting published history, integrating retained workers, changing remotes, or triggering any other deployment.

An assigned workspace branch and explicit task limits control the session.
In a `wt` workspace, stay on its declared branch; the standing `main` workflow
does not authorize switching branches or publishing a different ref.

## Claude sessions

A Claude session works in its own full checkout on its own branch, never in a
checkout another agent holds, and commits there as ordinary implementation.
Any branch an agent pushes is named as `guidance/repository.md` § Branches
requires.

On 2026-08-08 the maintainer granted one narrower standing authority: **a bug
fix found against `main` may be merged to `main` and pushed, provided the merge
is a clean rebase and a genuine fast-forward.** It is bounded in four ways, and
the bounds are the reason it was granted.

- **Bug fixes only.** Feature branches, redesign lanes, and anything awaiting
  independent review still go to a feature branch and stop there.
- **Fast-forward only.** If a rebase is not clean, or `main` is no longer an
  ancestor, stop and report. Never force, never rewrite published history.
- **The deploy gates run first, locally.** `make check-deployment-sources`,
  `make public-site`, and `public-alpha verify --deployment-target github-pages`
  run exactly the gates, build and verification the Pages workflow runs (Pages
  runs the first two together, gates beside the build, as `make pages-site`);
  run all three and the fix's own tests before pushing.
- **The push is the deployment.** A push to `origin/main` triggers the Pages
  workflow, so pushing authorizes that publication. Verify the run afterwards
  rather than assuming it.

Inherited failures are not a reason to stop: `make check` is red at the base for
reasons no bug fix causes. Compare failure sets, not exit codes, and say which
set you compared against.

## Work sequence

Before editing:

1. Inspect the worktree and preserve unrelated user changes.
2. Identify the document's provider, collection, genre, rite, edition, language or locale, jurisdiction, and as-of date where applicable.
3. Read the applicable profile completely and inspect the document's source and research records.
4. Confirm whether the request authorizes content changes, structural moves, print output, commits, integration, updating another local target, pushing a named ref, deployment, or history rewriting; do not infer broader authority from a narrower request.

During research and drafting:

- verify claims from primary, official, edition-identified sources wherever available;
- treat OCR, searchable transcriptions, aggregations, and secondary citations as leads until checked as the profile requires;
- keep verified source text, checked quotation or paraphrase, source-grounded synthesis, original editorial or AI proposal, and unverified leads distinct;
- preserve material disagreement, uncertainty, jurisdiction, and currentness rather than silently harmonizing sources;
- update the repository-owned source and research records required by the profile;
- cite only sources actually used and do not invent a search, verification event, quotation, attribution, doctrine, law, or historical fact;
- keep third-party quotations focused, record their known rights status, and comply with copyright and redistribution limits;
- write from within the Catholic tradition in plain, read-aloud, pedagogically ordered prose free of AI jargon, secular-audience apologetics, and internal pipeline/audit leakage across body, notes, web alt text, scope appendices, and references, and complete an independent blind-reader cold review before release under `guidance/editorial.md`;
- never put credentials, tokens, hostnames, usernames, machine-specific paths, network addresses, hardware identifiers, or session identifiers into tracked sources or metadata.

When legal rules, current discipline, translations, software, or other mutable facts matter, verify their present state. Canon-law work must name the governing body of law, jurisdiction, promulgating authority, effective or as-of date, and material amendments or authentic interpretations. It remains a study aid, not legal advice.

## Repository and build discipline

Preserve the provider hierarchy under `src/<provider>/`; the present providers
are `gpt`, `claude`, and `gemini`. Every publication leaf owns a `publication.toml`
under `guidance/document-schemas.md`: its document type and ordered section
list, and the records nothing else derives; its kind, outputs and entrypoints
follow from its path and records. Existing TeX is authoritative plaintext;
preserve its content, imports, and canonical typed data without a lossy format
conversion.

- Tracked inputs and audit records belong under `src/`.
- Provider-neutral reusable external-source records and textual payloads belong
  under `src/sources/` and follow `guidance/sources.md`; exact binary evidence
  is resolved through its hash-bound delivery sidecar.
- Web editions are generated from the same canonical TeX when the site is
  built and are never tracked; `guidance/web-editions.md` governs them.
- PDFs are downstream print outputs generated on demand from the selected
  canonical sections and current shared styles. The web action uses browser
  native TeX; `tools/print-document` builds one local edition. No maintained PDF
  corpus, in Git or elsewhere, is a normal deployment input. Follow
  `guidance/repository.md` for source assembly and disposable cache identities.
- Reproducible build output belongs under ignored `build/`; task-created logs,
  review output, caches, and experiments belong under `.scratch/` in a workspace.
- Browser JSON formerly under `src/web/data/` is generated outside Git from
  canonical inputs by deterministic GNU Make targets under
  `make/browser-data.mk` (`make browser-data` / `make browser-data-<family>`).
  In a workspace set `TRIPTYCH_BROWSER_DATA_ROOT=.scratch/browser-data`. The
  existing `src/sources/bibles/` chapter fragments remain in place.
- Corpus and reader discovery indexes (formerly tracked under `src/index/`)
  are generated outside Git under `build/corpus-index/` (overridable via
  `TRIPTYCH_CORPUS_INDEX_ROOT`). `tools/lectern` builds and incrementally
  refreshes the local index lazily on startup, and `tools/corpus-index
  refresh --readers` / `make check-corpus-index` remain available for explicit
  local checks; `check-corpus-index` is not a Pages deployment gate.
  `guidance/web-data.md` owns the contract.
- Shared theological or typesetting text has one authoritative source and is imported by its consumers; do not create drifting copies.
- Never treat generated print output, `build/`, or `.scratch/` as an authoritative input.

Use `rg` or `rg --files` first for repository search. Use history-preserving moves for tracked paths, and update imports, build dependencies, manifests, catalogs, links, and attributes coherently. Existing relative TeX imports and shared-fragment consumers must be checked before moving a source directory.

Validate affected manifests, source/evidence records, and web conversions.
Source approval and print-layout approval are separate facts. When producing
or revising a print edition, build and inspect the selected edition under
`guidance/repository.md` and its profile; exact page and duplex requirements
remain binding. Run the profile's source and content gates for every affected
consumer even when no PDF is requested.

## Commits and history

Keep structural refactors separate from substantive document revisions when the requested order permits it. Stage only the coherent files requested, verify the staged diff, and use a concise commit subject plus the `AI summary:` body required by `guidance/repository.md`. Commit canonical sources, manifests, and durable review records together; keep generated PDFs out of Git.

Do not amend, rebase, filter, force-update a ref, or otherwise rewrite history unless the user explicitly requests history rewriting and its consequences have been assessed. A project rename normally belongs in a new commit; local checkout and hosted-repository names are external operations.

<!-- tmt:agents v1 -->
Before writing any script, read tmt.json and prefer a listed tool
(`tools/<id> --help`). After deriving anything repeatable, run
`tmt note <slug>`; at two notes build it with `tmt new <slug>`.
Keep the registry honest with `tmt check`.
<!-- /tmt:agents -->
