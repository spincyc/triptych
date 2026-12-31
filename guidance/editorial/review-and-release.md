# Review and Release

For the cold reviewer, for whoever prepares a release, and for anyone changing
a mechanical screen.

## The cold review

The reviewer has not seen the authoring conversation. Read the whole work as
its intended Catholic reader would: body, notes, web alt text, scope appendix
and references.

Judge fidelity first. Take each sentence that reports a source to its passage
and test it against [the four forms of
misreport](../editorial.md#report-each-source-exactly). Then judge the prose
on four points:

1. production vocabulary, AI jargon, or audit and pipeline detail on a reader
   surface;
2. apology to an imagined secular audience, or defensive hedging;
3. a voice that speaks as a Catholic from within the faith; and
4. teaching order, how the prose sounds aloud, and strong moments in the
   sources that the work missed.

Report each defect by exact file and line, and name the fault as the editorial
standard names it. The six faults of plain prose are judgements about what a
sentence tells the reader, so an isolated word from an example is not a
finding: the Gospel's own antithesis stands, one "formulary" in a definition
is accurate, and a homily may open on the question the Gospel asks. Report
flat prose as readily as ornament.

When the work under review is a repair, check the attribution and
qualifications of every rewritten sentence against the source and the earlier
form.

When sections of a longer work were drafted separately, make one pass over the
whole before review. Give each major quotation one home, unify the names of
biblical books and the style of divine pronouns, and standardize quotation
environments and attributions.

## Mechanical screens

A screen refuses forms that can be recognized without judgement.

| Screen | Applies to | Refuses |
| --- | --- | --- |
| `tools/tpt check-content-preflight --check house-voice` | proper guides | the guide, its apparatus or its caution as the subject of a sentence; retrieval and production detail in the body |
| `--check structural-meta-labels` | proper guides | headings and labels that name the argument's packaging |
| content phase of `tools/document-schema check` | every genre | production vocabulary; a printed "(gloss: …)" label |

`scripts/_house_voice.py` defines the first, including the sections it leaves
unread because they qualify by design: the references, the scope appendix, the
page-2 sheet, a homily's terminal note, and the notice and limit fields of
exploratory proposals. The other two are defined in
`tools/check-content-preflight` and `scripts/_document_schema.py`.

Acceptance means that the text has none of the forms the screen knows. An
instruction addressed to a future writer, or a sentence about the guide that
does not name it, passes and is still a defect.

To repair a refused sentence, make its subject the source, text, witness or
fact it is about. Do not credit that source with the work's own inference in
doing so, and drop nothing the sentence reported. A negative result is stated
of the witnesses actually read ("Jerome, commenting on this verse, does not
mention the Virgin"); the search and its bounds go to the scope appendix.

Add a rule to a screen only together with the prose it must not refuse, as a
negative case in its tests (`tools/tests/test_house_voice.py`). Do not write a
screen for the six faults of plain prose: writers route around fixed phrases,
and the fault remains.

## What a public alpha requires

A publication may enter the public alpha when it satisfies six concerns:

1. source integrity;
2. rights and lawful distribution;
3. safety;
4. reproducibility, and identity between source and reader edition;
5. mechanical validity; and
6. basic visual usability on the released surface.

It needs no specialist, clerical, intended-reader, physical-use or
ecclesiastical review. Do not create deferred gates, pending-review
placeholders or repeated qualifications for reviews that are not part of the
current workflow. An external review confers a status only once such a system
has been deliberately defined and a completed event is recorded.

Generation provenance, source audit, production validation, alpha eligibility
and deployment are separate states:

- `source-audited` is used only when the corresponding source event is
  recorded.
- `alpha` means that the six concerns pass for the current artifact. It does
  not mean complete, final, official or approved by an outside authority.
- `published` means that a verified alpha artifact has been deployed. It is
  not a higher editorial or ecclesiastical state.

## Before a source or web release

- Verify the reader-first order, the terminal apparatus, every material claim
  and citation, and the boundary between source and proposal. Remove unused
  references and padding.
- Confirm that rights, attribution, edition, jurisdiction, as-of, review and
  generation records describe the declared source and the actual release
  surface.
- Validate the publication manifest, role coverage, entrypoints, dependency
  graph and the profile's own source and content requirements.
  [`document-schemas.md`](../document-schemas.md) owns the manifest. Its checks
  establish structure, not theological fidelity, sufficient evidence or visual
  approval.
- Review an eligible web edition against its canonical source, including
  tables, apparatus, revision stamp and rights notices.

No generated PDF, and no comparison with old PDF bytes, is needed for a source
or web release. Profile-specific gates remain mandatory.

## When a print edition is reviewed

Compile enough passes to settle references and contents, inspect the logs, and
reject fatal errors, undefined references, overflow and unresolved layout
warnings. Apply the print-review contract in
[`repository.md`](../repository.md) and every pagination, duplex, paired-page
and physical-use rule in the profile: inspect every page where the profile
requires it, check structure, fonts, metadata and text, and confirm that the
final-page colophon is legible and has not created a spill page.

Record the exact output and what was actually inspected. A review of a print
template and an inspection of one rendering are separate facts, and neither is
a review of sources or evidence, which identifies its own exact inputs. Keep
PDFs and review rasters under ignored paths; no generated PDF enters Git.
