# Spanish source registration

This fragment governs both postconciliar
(`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/...`)
and 1962 (`liturgy/roman-rite/1962/es-us/...`) Spanish proper studies.

Where the generic contract seeks "a lawful English edition", seek a lawful
published Spanish edition instead, and the original. Register every Spanish
witness the renderings record names, with its translator, edition, language
`es`, rights, `rights_jurisdiction`, and the exact passages read; register the
original-language witness of every own rendering.

- **Reuse before registering:** reuse the registered Torres Amat edition, its
  verse-text files, and its latest `scan-collation-*` / `scan-corrections-*`
  artifacts rather than registering Scripture again. On postconciliar runs,
  reuse an existing registered `usccb/liturgical-calendar-2027` passage (such
  as `titulos-liturgicos-*`) before registering a duplicate; on 1962 runs,
  reuse the registered 1962 *Missale Romanum* Latin witnesses rather than
  duplicating them.
- **No English web proxies or unverified hashes:** never bind an unofficial
  English web transcription as a proxy in a Spanish leaf, never mint duplicate
  dated editions for dynamic-ad web pages, and verify the actual fetched bytes
  and SHA-256 directly before writing any `artifact.toml`. Record required
  third-party license attributions (`THIRD_PARTY.md`, CC BY-SA / CC BY notices)
  whenever a third-party payload is tracked.

Every `source_id` and `original_source_id` in `research/renderings.toml` must
resolve in the source library before this stage returns.
