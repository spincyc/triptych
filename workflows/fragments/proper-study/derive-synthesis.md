# Write the concise study

You are the author of a new piece of writing: 3,500 to 4,500 words for a reader who will
give this Mass half an hour and may never open the expansive study. It succeeds when that
reader can say how the interpretations answer the same question differently, and why each
author reads the words as he does. Take the evidence and the arguments from the expansive
study, and write the sentences afresh.

Read `guidance/liturgy/propers-three-documents.md`, `guidance/editorial.md`, and, in
`guidance/liturgy/propers/`, `concise.md`, `models.md` and `manifest.md`. For a
postconciliar Mass read also "Published text and English" in
`guidance/liturgy/postconciliar-propers.md`, and print its notice here too. Then read the
expansive study, and keep `research/source-pack.toml` open as you write.

Give about 900 of the words to "The Propers: Themes and Movement" and most of the rest to
the comparison. Write its scope appendix and references short.

Errors enter when a longer argument is shortened: two authors' points merge into one, a
"perhaps" drops out, an author's example becomes his conclusion. Compare each paragraph
with the passages it reports before you go on, and mark each report with the key of its
passage.

If the comparison seems to need a claim the expansive study does not make, leave the point
out and say so in `notes`.

## The files

Write the components declared for this document in `sections/concise/`, with the page
markers `manifest.md` lists. Declare `[document.synthesis]` in `publication.toml`: the
inventory and the overview in the `opening` region, everything else in `body`. In
`proper-components.toml`, set the commentary's `element_keys` to the texts it uses.

The homily may be in the making at the same time. In the files you share, edit only your
own tables and lines, and read the file again before each edit.

## Before you return

Run these and repair what they report; the next gate runs the same checks. Then read the
worksheet through, each sentence against its passage. Record the word count that the last
command prints.

```sh
tools/tpt document-types refresh --leaf {provider}/{proper}
python3 scripts/_proper_study.py check --provider {provider} --document {proper} --date {date} --phase content --edition synthesis --require-presentation --require-format --require-authority --require-coverage --require-orientation --require-orientation-v4 --mode source
tools/tpt check-content-preflight --provider {provider} --document {proper} --edition synthesis --check-set content --run-workflow proper-study --run-workflow-version <version> --run-workflow-digest <WORKFLOW_DIGEST> --run-id <RUN_ID> --run-seed-commit <COMMIT>
python3 scripts/_source_pack.py check --provider {provider} --document {proper} --phase content --edition synthesis
python3 scripts/_proper_study.py convert --provider {provider} --document {proper} --edition synthesis --run-id <RUN_ID>
python3 scripts/_source_pack.py worksheet --provider {provider} --document {proper} --edition synthesis --output build/tpt-runs/<RUN_ID>/artifacts/<STAGE>-<ITERATION>/worksheet.md
tools/tpt check-content-preflight --provider {provider} --document {proper} --edition synthesis --count
```
