# Your result

Write one JSON object to the path the driver gives you.

```json
{
  "stage": "<STAGE>",
  "iteration": 0,
  "disposition": "PASS",
  "summary": "One or two sentences: what you did, and what you did with each carried finding.",
  "notes": "Optional: what a later worker needs to know and the leaf does not say.",
  "finding_dispositions": [
    {"id": "STU-003", "outcome": "repaired"},
    {"id": "STU-007", "outcome": "not-repaired", "note": "What stopped you."}
  ]
}
```

- `stage` and `iteration` repeat the header exactly; `iteration` is a number.
- `PASS` means the stage's work is done. `BLOCKED` means it cannot be done:
  `summary` says what is missing, and the run stops.

## Findings you were given

| Header | Repair it | List it in `finding_dispositions` |
| --- | --- | --- |
| `PRIOR_FINDINGS` | yes | every id, exactly once, copied exactly |
| `CARRIED_FINDINGS` | yes | never; report it in `summary` |
| `ADVISORY_FINDINGS` | where you are already editing | never |

When `PRIOR_FINDINGS` is empty, leave `finding_dispositions` out. `outcome` is
`repaired` or `not-repaired`. If you are unsure that a repair worked, report
`not-repaired` with a note: it costs you nothing, and only you can tell the run
that a repair is failing.

Repair the cause wherever it occurs, not only at the line cited, and leave sound
work as it stands. Compare each sentence you change with its source again.

## When the evidence does not support the plan

Write what it does support: narrow the claim, rest it on another passage, or
leave the point out. Files that an earlier stage owns stay as they are. If one
of them is wrong, say which and why in `notes`: the next reviewer reads it and
can send the file back.

## Record of the work

Add an entry for this stage and iteration to `research/production-review.md`:
the model and effort you run at, what you wrote or changed, any word count your
stage asks for, and limits a later worker should know. If
`generation-metadata.tex` exists, add one line to it as well:

```tex
\AIModelContribution{<model id>}{<settings you can see; unexposed: the rest>}{<harness; stage and iteration; what you wrote>}
```

The engine refuses a result that breaks these rules and changes nothing.
Correct it and submit it again.
