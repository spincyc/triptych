# Finish the publication

`publish` converts the three pages and writes their records, the release records and
the catalog row. It has stopped at something it could not decide, or a later check has
refused its work; `PRIOR_FINDINGS` says which. Settle that one point, then run it again
until it exits 0. It is safe to repeat.

```sh
python3 scripts/_proper_study.py publish --provider {provider} --document {proper} --run-id <RUN_ID>
```

The point is usually the catalog row:

- The catalog is `library/traditional-latin-mass.md` for a 1962 Mass and
  `library/novus-ordo-liturgy.md` for a postconciliar one.
- Use the row this Mass already has, and in a cyclic calendar the cell of its cycle.
  Change only this provider's links: study, concise study and homily, each to its web
  page, in the form of the neighbouring rows. Link no PDF.
- Where one cell holds several providers' links, each label names its provider.
- The page carries one line `<!-- triptych-publication-id: <id> -->` for this guide.
  `<id>` is `{proper}` for the provider named under `provider` in
  `release/public-alpha.json`, and `{provider}:{proper}` for any other.

The accepted documents, their evidence and other providers' entries stay as they are.
If the obstacle lies in one of them, return `BLOCKED` with the exact message. Site,
browser-data and release builds cover every guide and run once, at the push.
