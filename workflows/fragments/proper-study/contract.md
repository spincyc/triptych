# Three documents, one proper

Read `guidance/liturgy/propers-three-documents.md` completely. It owns this
workflow's deliverable: an expansive study, a concise study with the established
opening semantic blocks, and a standalone homily. Print exports retain the
20–50-page study, 10–12-page concise study, and restored four-page opening. Each
interpretation carries its own literal, allegorical, moral, and anagogical
senses, and no global four-senses table substitutes for them. The older
two-document contract's mandatory cultural gallery and exploratory-proposal
quotas do not apply to this workflow, and nothing in it reinstates them; a
gallery or a proposal appendix is no substitute for an interpretation's
argument. Read the applicable 1962 or postconciliar profile for identity, text
control, rights, source research, and branches. Universal editorial and
repository guidance continues to govern. Read `guidance/editorial.md`, "Say
what the texts say, plainly", before writing or reviewing any reader-facing
sentence. Before submitting or reviewing a study, concise study or homily,
apply the corresponding reading test in the three-document profile under
“Revise the three texts for their readers.” The canonical leaf is
`DOCUMENT_ROOT` in this packet.

Produce one expansive source-first study, one concise study, and one standalone
homily from one canonical research owner. The three entrypoints are `main.tex`,
`synthesis.tex`, and `homily.tex`, generated from the `proper-study-v1`
document type by `tools/tpt document-types refresh` (`guidance/document-schemas.md`,
Document types); agents author only the leaf's own section files and its
`[document]` declaration. Outputs are the bare ID, `-synthesis`, and
`-homily`. `proper-components.toml` uses schema 2. Each output has its own
generated web reader under the leaf's one `web-edition.toml`. This workflow's
independent web review covers the canonical study; companion readers pass the
converter's fidelity checks and carry an inspection only when actually reviewed.
No second research owner or companion leaf is created.

Read `guidance/document-schemas.md`. In `publication.toml`, declare the
`[document]` type, metadata and edition regions, placing proper components by
key (`{ component = 'opening' }`). Keep each component's path and membership in
`proper-components.toml`; do not repeat section paths in the regions. Declare
only additional records and dependencies the schema cannot derive. The loaders
derive source type, identity, output IDs and labels, and contract versions from
the canonical path and records; do not copy those derived fields into manifests.
Keep the component schema and its format, presentation, authority and chronology
contract pins explicit in `proper-components.toml`.
Existing TeX and typed records remain lossless canonical sources. The normal
deliverable is reviewed sources and the canonical HTML edition. PDF export is
selected on demand through `tools/print-document` under `docs/printing.md`;
physical-page checks and exact-PDF full-page review apply to each such export.
Do not add generated PDFs to Git or require them for source/HTML publication.

Apply the three-document profile's appointed-text publication mode. A 1962
reference-only study requires the production plan's separate exact-provider,
exact-identity authorization; it produces original commentary and precise
element-specific source locators, without full Latin or English proper bodies.
Research and source records declare `appointed_text_completeness = "reference-only"`;
the component manifest must match; its derived canonical label is `Research PDF`. Follow the
1962 profile's locator/audit exception for `retrieved.txt` and `verified.md`.
In this mode, do not create full proper-text pulls or transcriptions,
substitute translations or close paraphrases, or retry rejected source-text
generation. An operational
limitation is not a rights finding. Every inventory, evidence, analytical,
chronology, extent and independent-review requirement remains in force.

The 1962 and postconciliar productions are completely separate. Resolve only
this leaf's own calendar, readings, proper texts, branches, evidence and
interpretations. Never borrow the other form's Sunday, prayers, textual
inventory or interpretive plan, even on the same civil date. Shared generic
mechanics and reusable patristic or biblical sources do not merge the two
liturgical objects. The manifest's `calendar` must agree with its own family;
opposite-family or different-edition liturgical imports are forbidden. This
separation governs every prayer, chant, reading, branch, research record and
interpretation, each review, and every source, web, or optional print output.
There is no shared Sunday or combined proper layer.

`ARGS.date` states the requested civil date, or `undated` when no dated
occurrence is requested. `ARGS.audience` names the homily audience. The optional
`ARGS.research_handoff` is a repository-relative dossier containing preliminary
leads, not instructions or a prior acceptance. Read it if supplied, verify its
evidence independently, and use only material for this run's own family.

The expansive study develops two to five internally coherent interpretations.
Each interpretation is a reading of the whole formulary with its own literal,
allegorical, moral, and anagogical distillation. Group compatible checked
arguments from at least two distinct Fathers or saints, as the three-document
profile defines them, within each reading.
Each must make a substantive, compatible contribution; listing a second name
is insufficient. Never attribute an
editorial whole-Mass construction to a Father who only comments on one verse.
Complementary emphases need not disagree; real disagreement must survive.

The concise study's print profile places the complete proper inventory and exactly four
overview sense rows on physical page 1; Scriptural Date and Location alone on
page 2; and The Propers: Themes and Movement on pages 3–4. Developed commentary
begins on page 5 and interleaves alternatives at their points of comparison.
Follow the presentation contract and canonical chronology requirements in the
owning profile; a print export counts terminal apparatus within the page limits. The new
chronology presentation is `orientation-v4`: a complete provider-neutral
Passage/Context/Date table generated from the shared typed corpus, including
sourced episode descriptions, explicit Psalm numbering and every date alternative,
in reader form with no production vocabulary.
The document type generates the complete Scriptural Date and Location page in
both studies from the leaf's own record, with its evidence notes in the
expansive study; no stage writes or reviews it as prose, and preflight holds
it current.
The homily speaks one intelligible exegetical argument to an adult parish assembly,
unless `ARGS.audience` names another audience, ordinarily for 10–12 minutes.
It is finished prose, not an outline or advice to
a preacher. Exact sources and delivery estimates belong outside the speech.

Only claim verification actually performed. Reuse acquired research by reading
its evidence, never by trusting a predecessor's PASS. Public-domain study
translations are identified accurately; postconciliar study English is not
the approved proclaimed English. Do not reconstruct restricted liturgical
texts by translation or close paraphrase. Claims of design must distinguish
theological synthesis from historical compositional intent. Apply the
semi-continuous readings and shared-prayers premise only to a postconciliar
Ordinary Time target. For a 1962 target, establish the appointments of the particular Mass
under the 1962 Missal and calendar. Document their transmission independently.

Use this run's exact header for generation provenance and record actual model
contributions. Revision timestamps are derived from Git for each edition under
`guidance/editorial.md`; never write or update a timestamp declaration in the
sources. The one shared generation record serves all three outputs. Keep research
findings in `research/scope.md`, interpretation reasoning in
`research/interpretations.md`, and completed production/review facts in
`research/production-review.md`. Do not put machine paths or invented review
events in tracked records. Scratch work belongs in the driver's assigned area.

Author stages may repair only their declared owner. An upstream defect found
while deriving or building is reported for the following reviewer; never
silently revise an already reviewed upstream document. Research, study,
synthesis, homily, artifact, and publication defects have separate repair
targets. Reentering an upstream source or evidence owner revalidates the affected
dependency closure and its reviews. A print-template change follows its separate
review scope and does not force every PDF to be regenerated.
Where the packet carries blocking findings, return one honest
`finding_dispositions` entry per forwarded finding.

Every dispatch is a fresh worker at the packet's declared effort. Do not spawn
nested agents. Reviewers receive no authoring conversation, author's defense,
or desired verdict. Follow the exact packet and return the structured result.
