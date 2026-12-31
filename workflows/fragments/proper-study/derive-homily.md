# Write the homily

Write the words to be spoken at this Mass to the audience named in `ARGS`: 1,300 to 1,700 of
them, ten to twelve minutes without hurry. The listeners hear them once, with no page in
front of them. The homily succeeds when they go home having seen something in the Gospel
that they had not seen, and knowing one thing to do about it.

Read `guidance/liturgy/propers-three-documents.md`, `guidance/editorial.md`, and, in
`guidance/liturgy/propers/`, `homily.md`, `models.md` and `manifest.md`. Then read the
expansive study, and keep `research/source-pack.toml` open. The concise study may be in the
making at the same time, and you do not need it.

- **Follow one interpretation**, or two that plainly agree. Bring in another reading, a chant
  or a prayer of this Mass where it moves the question forward.
- **Report exactly.** "As Augustine says" is heard as fact, with no note to correct it, so
  check each report against its passage. Speak a connection of the preacher's own as his own.
- **Recall what they heard.** At a postconciliar Mass the assembly has just heard the approved
  Lectionary, not the Douay–Rheims. Recall its images and events in your own words; if you
  quote the Douay–Rheims, do not call it what was read. The note carries the notice in
  "Published text and English", `guidance/liturgy/postconciliar-propers.md`.
- **Say who the images stand for.** A listener who hears of the light, the king or the
  shepherd should also hear the name of Jesus.

The speech has no headings, stage directions or citations. Read it aloud, or as if aloud,
before you finish, and mend each sentence that needs a second hearing.

In the speech and the note, mark each report with the key of its passage.

## The files

Write the two components in `sections/homily/` and declare `[document.homily]` in
`publication.toml`: the speech in the `homily` region, the note in `apparatus`. In
`proper-components.toml`, set the homily's `element_keys` to the texts it uses.

In the files you share with the concise study, edit only your own tables and lines, and read
the file again before each edit.

## Before you return

Run these and repair what they report; the next gate runs the same checks. Then read the
worksheet through, each sentence against its passage. Record the spoken word count that the last command prints, the
estimated minutes, and the detail of the text on which the speech turns.

```sh
tools/tpt document-types refresh --leaf {provider}/{proper}
python3 scripts/_proper_study.py check --provider {provider} --document {proper} --date {date} --phase content --edition homily --require-presentation --require-format --require-authority --require-coverage --require-orientation --require-orientation-v4 --mode source
tools/tpt check-content-preflight --provider {provider} --document {proper} --edition homily --check-set content --run-workflow proper-study --run-workflow-version <version> --run-workflow-digest <WORKFLOW_DIGEST> --run-id <RUN_ID> --run-seed-commit <COMMIT>
python3 scripts/_source_pack.py check --provider {provider} --document {proper} --phase content --edition homily
python3 scripts/_proper_study.py convert --provider {provider} --document {proper} --edition homily --run-id <RUN_ID>
python3 scripts/_source_pack.py worksheet --provider {provider} --document {proper} --edition homily --output build/tpt-runs/<RUN_ID>/artifacts/<STAGE>-<ITERATION>/worksheet.md
tools/tpt check-content-preflight --provider {provider} --document {proper} --edition homily --count
```
