# The guide

Triptych publishes this guide for adult Catholics who want to understand the Mass
they are going to hear. The expansive study (`main.tex`) explains every text of the
Mass and argues two to five interpretations of the whole from the Fathers and saints.
The concise study (`synthesis.tex`) compares those interpretations for a reader with
half an hour. The homily (`homily.tex`) works out one argument for the audience named
in `ARGS`.

A good guide lets its reader see what the texts say, what the Fathers and saints found
puzzling in them, and how they answered. Every claim in it can be followed back to words
that someone read.

## What the leaf holds

| File | What it is |
| --- | --- |
| `research/context.md` | which Mass this is: edition, date and options |
| `research/scope.md` | its texts in order, what was searched, and what may be printed |
| `propers/verified.md` | the appointed texts, collated |
| `research/source-pack.toml` | the passages the documents rely on, in their own words |
| `research/interpretations.md` | the plan of the interpretations |
| `research/source-bindings.toml`, `research/source-dispositions.toml` | the registered sources this leaf uses |
| `publication.toml`, `proper-components.toml` | what the documents are made of |
| `sections/` | their prose |
| the three entrypoints, `generated/` | written by `tools/tpt document-types refresh`, never by hand |

Print an appointed text only in a wording `research/scope.md` allows. Describe one it
withholds, without translating or closely paraphrasing it.
