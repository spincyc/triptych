# Repair the source library

The three documents are accepted, and the check that builds the whole source library
for reading has failed. `PRIOR_FINDINGS` carries its message. Find the cause and
repair only that, so that the accepted documents and their evidence stay as they were
reviewed.

This is the check. It reads every record in the library, so run it again only to
confirm a repair:

```sh
tools/tpt source-reader structure --strict
```

| Cause | Repair |
| --- | --- |
| A file that Git ignores is missing from this checkout | `tools/artifact-store hydrate <path> --fetch`, or fetch it from the address in its record; compare its SHA-256 with the record |
| A record this leaf binds is malformed | Correct its form, then run `tools/source-library validate --bindings src/{provider}/{proper}/research/source-bindings.toml` |
| A record of another guide, or one this leaf does not bind | Leave it. Return `BLOCKED` with the path and the exact message |

If the true correction changes a place, wording, hash or right that a reviewer
accepted, make it and say so in `summary`: the engine has that review done again. Read
`guidance/sources.md` before you change a record.
