# Review the homily

Decide whether this homily is true, and whether a parish could follow it at one hearing.

Read `guidance/liturgy/propers-three-documents.md`, `guidance/editorial.md`, and, in
`guidance/liturgy/propers/`, `homily.md` and `models.md`. For a postconciliar Mass read also
"Published text and English" in `guidance/liturgy/postconciliar-propers.md`: the speech never
presents the Douay–Rheims as the words just proclaimed.

```sh
python3 scripts/_source_pack.py worksheet --provider {provider} --document {proper} --edition homily --output build/tpt-runs/<RUN_ID>/artifacts/<STAGE>-<ITERATION>/worksheet.md
```

The page to read is `build/tpt-runs/<RUN_ID>/web/{provider}/{proper}-homily.md`. Read the
speech straight through at speaking pace, without the note, before you study its parts. The
listener has no note, so a report that only the note corrects is wrong.

Apply the reading test in `homily.md`, and ask besides:

- **What does it show?** Write in `summary` the one question or scene it works through, what
  the listener sees at the end, and the words of the text that make him see it. A speech that
  would survive a change of readings blocks.
- **Can every sentence be followed at one hearing?** Look for a sentence that needs a second
  reading, a pronoun or an image whose person is not clear, and a step left out.
- **Is it preaching?** A speech that hands each point to a named authority, or stops without
  concluding, is a lecture.
- **Is anything invented** about the speaker, the people or the saints, or any prayer
  composed?
- **Is the note truthful**, within its length, and free of production facts?

Use `HOM-` ids. The repair target is `research` when a record or passage is wrong, `study`
when the homily faithfully repeats a fault of the study, and `homily` for its own writing.
