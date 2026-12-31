# Your result

Write one JSON object to the path the driver gives you.

```json
{
  "stage": "<STAGE>",
  "iteration": 0,
  "disposition": "CHANGES_REQUIRED",
  "summary": "What you checked against its source, what you did not check, and the verdict.",
  "findings": [
    {
      "id": "STU-003",
      "severity": "blocking",
      "location": "sections/40-first.tex:118",
      "problem": "What is wrong.",
      "required_result": "What would resolve it.",
      "repair_target": "study"
    }
  ],
  "observations": [
    {"location": "sections/50-second.tex:12", "note": "Something real that your criteria do not reach."}
  ]
}
```

- `stage` and `iteration` repeat the header exactly; `iteration` is a number.
- `PASS`: no blocking finding. `CHANGES_REQUIRED`: at least one. `BLOCKED`:
  revision cannot resolve it, and the run stops.
- `findings` is always present, empty if there are none. `observations` is
  optional.
- `REVIEW_INPUTS` names the sealed list of the files under review. You need not
  open it, and it does not go in your result.

## Findings

Every finding has `id`, `severity`, `location`, `problem` and `required_result`.
Ids are unique within the result. `location` starts with the file's path
relative to `DOCUMENT_ROOT`.

| Severity | Use it when | Also carries |
| --- | --- | --- |
| `blocking` | the defect must be repaired before this stage passes | `repair_target`: its owner, one of the header's `REPAIR_TARGETS` |
| `advisory` | it is worth fixing and not worth a round | nothing |
| `accepted` | it is real, repair would cost settled prose, and no reader is misled | `accepted_because` |
| `escalation` | no stage of this run may repair it, as with guidance or a tool | `escalated_to` |

Decide the severity once, on the evidence, when you first see the defect, and
report every blocking defect now, however many there are.

## Second and later rounds

`EARLIER_FINDINGS` holds your stage's own earlier findings: the last blocking
ones with the `outcome` the author reported, the last advisories, and all that
were accepted. Check each blocking one in the text itself, whatever the outcome. Use its id again only if
the same defect stands, and give a new defect an unused id. An earlier
`advisory` or `accepted` finding is never raised as blocking; if accepting it
was wrong, escalate it.

`REVIEW_SCOPE` lists the files that changed since your stage last judged this
work. Without that header, read everything. With it, read those files and the
passages your earlier findings name. It can list research records or library
files and none of the work you are judging: that work was not rewritten, because
no finding was addressed to its author. Then ask of each statement that rests on
a changed file whether it is still true.

A new blocking finding whose `location` names none of the listed files also needs
`out_of_scope_reason`: what makes it true now, and why it was not raised before.

The engine refuses a result that breaks these rules and changes nothing.
Correct it and submit it again.
