# Review the concise study

Decide whether this study serves a reader who has nothing else. Read it before you open the
expansive study.

Read `guidance/liturgy/propers-three-documents.md`, `guidance/editorial.md`, and, in
`guidance/liturgy/propers/`, `concise.md` and `models.md`. For a postconciliar Mass
read also "Published text and English" in `guidance/liturgy/postconciliar-propers.md`, and
check that its notice stands where it says.

```sh
python3 scripts/_source_pack.py worksheet --provider {provider} --document {proper} --edition synthesis --output build/tpt-runs/<RUN_ID>/artifacts/<STAGE>-<ITERATION>/worksheet.md
```

The page to read is `build/tpt-runs/<RUN_ID>/web/{provider}/{proper}-synthesis.md`.

From this document alone, write in `summary` what each interpretation answers and where they
part. Then compare it with the expansive study and the passages, apply the reading test in
`concise.md`, and ask besides:

- **Did shortening change a claim?** Look for merged authors, lost qualifications, examples
  turned into conclusions, and any claim the expansive study does not make.
- **Do the interpretations meet?** Under each question the reader should find the answers
  side by side with their reasons. A difference of emphasis is not presented as a dispute.
- **Is the map complete**, with options marked, and does each of the four overview rows say
  something particular to this Mass?
- **Can the date table be used?** Look up one passage, and give the event, place and date
  you found in `summary`. A fault in the table's form is an `escalation`, and a wrong date
  belongs to `research`.
- **What should go?** Look for repeated points and texts brought in only to be mentioned.

Use `SYN-` ids. The repair target is `research` when a record or passage is wrong, `study`
when this document faithfully repeats a fault of the expansive study, and `synthesis` for its
own writing.
