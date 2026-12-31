# Review the expansive study

Decide whether this study is true and worth its reader's time. The concise study and the
homily are drawn from it, so what passes here is what they will repeat.

Read `guidance/liturgy/propers-three-documents.md`, `guidance/editorial.md`, and, in
`guidance/liturgy/propers/`, `study.md` and `models.md`. For a postconciliar Mass
read also "Published text and English" and "Appendix: Liturgical Resolution" in
`guidance/liturgy/postconciliar-propers.md`, and check that the notice and the appendix are
printed.

```sh
python3 scripts/_source_pack.py worksheet --provider {provider} --document {proper} --edition research --output build/tpt-runs/<RUN_ID>/artifacts/<STAGE>-<ITERATION>/worksheet.md
```

The page to read is `build/tpt-runs/<RUN_ID>/web/{provider}/{proper}.md`.

Apply the reading test in `study.md`, and ask besides:

- **Is each interpretation an argument?** Write its question and its answer in one sentence
  each. If you cannot, or if two of them come out alike, say where the reasoning is
  missing. Put these sentences in `summary`.
- **Is the reasoning the author's own?** For each interpretation, take one consequential
  difficulty to the place cited, and judge whether the prose teaches the inference he makes
  there. Put the place and the outcome in `summary`.
- **Do both carrying authors contribute reasoning the argument needs?** A real disagreement
  between them stays visible, and a difference of emphasis is not presented as a dispute.
- **Is each appointed text explained fully once**, in its own place, and printed in a
  wording that `research/scope.md` allows, with its translation named?
- **What should go?** Look for the same point made again, authorities who add no reasoning,
  and texts brought in only to be mentioned. When this hides the argument, it blocks.
- **Is the apparatus honest** about editions, translations and limits?

Use `STU-` ids. The repair target is `research` when a record or passage is wrong or
missing, and `study` for how the evidence is chosen, reasoned through or written.
