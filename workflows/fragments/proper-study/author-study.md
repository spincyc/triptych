# Write the expansive study

A reader opens this study at one text to learn what it means, or reads an interpretation
through to follow an argument. It succeeds when someone who has never read a Father can
say what question the words raise, how this author answered it, and what his answer
changes. One argument followed to its end does more for that reader than six authorities
cited in passing.

Read `guidance/liturgy/propers-three-documents.md`, `guidance/editorial.md`, the profile of
this leaf's rite (`guidance/liturgy/roman-1962-propers.md` or
`guidance/liturgy/postconciliar-propers.md`), and, in `guidance/liturgy/propers/`,
`study.md`, `models.md` and `manifest.md`.

Follow the plan in `research/interpretations.md`, and write with
`research/source-pack.toml` open. Report a passage from its `original`, not from memory or
from its summary, and mark each report with the key of its passage. Rest nothing on a
source that is not in the pack.

Write 6,000 to 10,000 words of exposition: the opening, the texts one by one, the
interpretations and the comparison, without the appointed texts or the apparatus. End when
the argument is complete. A text named only so that it is mentioned, or a point made
twice, costs the reader more than a gap would.

## The files

- `proper-components.toml` holds the components, interpretations and pins. Declare the
  concise study's and the homily's components too, at the paths they will use; those files
  need not exist yet.
- `publication.toml` holds the titles and the reading order. Leave out the
  `chronology-inputs` entry for a 1962 Mass. The later authors add their own tables.

```toml
[[structure]]
role = "source-bindings"
source = "research/source-bindings.toml"

[[structure]]
role = "review-dependencies"
source = "research/review-dependencies.toml"

[[structure]]
role = "chronology-inputs"
source = "research/chronology-inputs.toml"

[document]
type = "proper-study-v1"

[document.main]
pdftitle = "<the Mass, its Missal, and the kind of document>"
pdfsubject = "<one sentence on what the document holds>"
title = "<the Mass>"
subtitle = "<its Latin title>"
source-line = "<the Missal, and the Lectionary number if it has one>"
occasion-line = "<what this study finds, in a phrase>"
body = [
  { component = "opening" },
  { component = "appointed-texts" },
  { component = "<the texts one by one>" },
  { component = "<each interpretation, in order>" },
  { component = "<the comparison>" },
]
apparatus = [{ component = "study-apparatus" }]
```

- Put each appointed text's `\label{proper-<element-key>}` directly after a heading that
  names only that text, or directly before its paragraph.
- `generation-metadata.tex` begins with one line about this run, taken from the header.
  Replace the line an earlier run left. In a new file, add a contribution line for each
  earlier stage in `research/production-review.md`.

```tex
\AIGenerationProvenance{proper-study}{<version in WORKFLOW>}{<WORKFLOW_DIGEST>}{<RUN_ID>}{<COMMIT>}{unknown}
```

- In a new leaf, write `web-edition.toml`:

```toml
schema = 1
record_type = "web-edition"
document = "{proper}"
eligibility = "eligible"
blocking_constructs = []
reviewed = "<today, YYYY-MM-DD>"
```

## Before you return

Run these and repair what they report; the next gate runs the same checks. Then read the
worksheet through, each sentence against its passage. Record the word count of the
exposition.

```sh
tools/tpt document-types refresh --leaf {provider}/{proper}
python3 scripts/_proper_study.py check --provider {provider} --document {proper} --date {date} --phase content --edition research --require-presentation --require-format --require-authority --require-coverage --require-orientation --require-orientation-v4 --mode source
tools/tpt check-content-preflight --provider {provider} --document {proper} --edition research --check-set content --run-workflow proper-study --run-workflow-version <version> --run-workflow-digest <WORKFLOW_DIGEST> --run-id <RUN_ID> --run-seed-commit <COMMIT>
python3 scripts/_source_pack.py check --provider {provider} --document {proper} --phase content --edition research
python3 scripts/_proper_study.py convert --provider {provider} --document {proper} --edition research --run-id <RUN_ID>
python3 scripts/_source_pack.py worksheet --provider {provider} --document {proper} --edition research --output build/tpt-runs/<RUN_ID>/artifacts/<STAGE>-<ITERATION>/worksheet.md
tools/tpt check-content-preflight --provider {provider} --document {proper} --edition research --count
```
