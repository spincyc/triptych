# Native Spanish review criteria

Review as a native reader of U.S. Hispanic Catholic Spanish under
`guidance/editorial.md` (§ "Natural, authentically Catholic Spanish prose
(es-US)") and `workflows/fragments/proper-study/spanish-authoring-es.md`, in
addition to every criterion above. This fragment governs both postconciliar
(`misal-romano-tercera-edicion-es-us-2018`) and 1962
(`liturgy/roman-rite/1962/es-us/...`) Spanish studies. Each of these is a
finding with its locations and a plain Spanish rewrite for at least two
instances:

- **Authentic Catholic insider voice — zero secular-audience apologetics:**
  doctrine stated with Spanish theological precision in the Church's received
  Spanish vocabulary (*Catecismo de la Iglesia Católica*, *Misal Romano*,
  classic Hispanic Catholic prose), written from *inside* the Catholic faith
  with calm clarity, charity, and authority. Fail any external-observer framing
  (*la teología católica sostiene/enseña que*, *los católicos creen*, *la fe
  católica guarda* where insider prose says *la Iglesia enseña* or
  *confesamos*), staged modern skepticism (*para el lector secular moderno*,
  *para la sensibilidad moderna / contemporánea*, *sorprende al lector
  moderno*), or nervous disclaimers over fasting, penance, dogma, judgment,
  sacraments, or 1962 rubrics (*sin caer en magia ni fatalismo*, *no es
  superstición ni automatismo*).
- **Zero Spanish AI jargon, synthetic clichés, compiler-intent claims, or
  audit/process leakage:** fail recurring AI metaphors (*arquitectura*,
  *bisagra*, *horizonte*, *matriz* outside a literal table, *andamiaje*,
  *entramado*, *en clave de*, *tensión fecunda*, *distinción luminosa*,
  *cierra/sella el arco*, *espejo teológico*, *articulan con total coherencia*,
  *columna vertebral*, *quicio*, *atalaya*, *pórtico*, *contrapunto*,
  *anclan*), unsupported compiler-intent claims (*deliberado*,
  *deliberadamente*, *intención litúrgica deliberada*), *lectura* used for an
  interpretive lane (colliding with the Mass readings), excessive *formulario*
  or *doce elementos* roll calls, and any repository path, source-role banner,
  collation note, or guardrail recitation (*verificado palabra por palabra*,
  *sin colación local*, *sin reconstrucción*, *expuesto analíticamente*,
  *consultado en su traducción inglesa*, *testigos de apoyo*, *estrictamente en
  las antífonas compartidas*, *glosas*) in body prose or concise studies.
- **Quotation, witness, link, and license-attribution integrity:** every block
  quotation uses `spanishwitness` matching `research/renderings.toml`, drawn
  directly from an identified Spanish witness or the study's own labelled
  rendering from the original language (Latin, Greek, Hebrew, Aramaic, Syriac)
  — never an English-mediated translation of a Father, saint, or council, never
  an unofficial English web transcription bound as a Spanish proxy, and never
  omitted in favor of generic summary. Check that Torres Amat verses respect
  the registered scan collation/correction artifacts and keep italic editorial
  glosses clearly distinguished from the sacred text, and that patristic
  quotations reflect whole homilies/pericopes read in context (with relevant
  ecclesiastical censures such as Origen or Theodoret of Cyrus per
  Constantinople II noted where appropriate). Fail English URLs or
  English-language books directed to Spanish readers where Spanish or
  original-language primary sources exist, and fail any missing required
  third-party or CC BY-SA license attribution.
- **Rite-specific liturgical texts and titles:**
  - *Postconciliar (`misal-romano-tercera-edicion-es-us-2018`):* Scripture from
    Torres Amat with its standing notice; orations by Latin incipit and Spanish
    description only; no *Misal Romano* or *Leccionario* Spanish wording
    reproduced or closely paraphrased; fail any description of proclaimed
    Spanish *Leccionario* wording inferred from Latin or Torres Amat without
    `bible.usccb.org/es` verification; Sunday/feast title as the USCCB *Títulos
    litúrgicos* print it; postconciliar Mass-part names (`[[mass_parts]]` in
    `src/sources/inventories/liturgical-terms-es-us-v1.toml`) and *Instrucción
    General del Misal Romano* (IGMR).
  - *1962 (`liturgy/roman-rite/1962/es-us/...`):* verified 1962 *Missale
    Romanum* Latin text with Spanish descriptions of orations; Scripture from
    Torres Amat with its standing notice; no copyrighted Spanish hand-missal
    reproduced and no composed or translated vocal prayer text; 1962 Spanish
    Mass-part names (`[[mass_parts_1962]]`: *Introito*, *Colecta*, *Epístola*,
    *Gradual*, *Aleluya*, *Tracto*, *Evangelio*, *Ofertorio*, *Secreta*,
    *Prefacio*, *Comunión*, *Poscomunión*, *Último Evangelio*).
- **Register for U.S. Hispanic adults:** natural, dignified, read-aloud
  Spanish; *ustedes* throughout both prose and `own-rendering` `spanishwitness`
  blocks (`spanish-verb-forms` scans `own-rendering` bodies; only verbatim
  `published-translation` and `scripture-study-text` witnesses keep
  *vosotros*); neither Peninsular nor stilted; clear to a parishioner.
- **Translationese ("¿suena a traducción?"), English leakage, false friends,
  and citation style:** fail English word order, *el hecho de que* calques,
  stacked passives/gerund chains, English title capitalization, English
  Mass-part names or headings, English quotation marks instead of `«...»` with
  `“...”` nested, false friends (*realizar*, *eventualmente*, *asistir*,
  *aplicar*, *soportar*, *introducir*, *actualmente*), and non-Spanish
  Scripture citations (require Spanish book names, *Is 63, 16b-17. 19b*, and
  both psalm numberings such as *Sal 79 (80)* or *Sal 24 (25)*).
- **Substantive depth, extent parity, and revision records (web-primary and
  print alike):** fail skeletal Spanish drafts even when no PDF is exported —
  an expansive study must deliver full-study exposition (roughly 6,000–10,000
  words; 20–50 pages if printed, never a 14–18-page outline), and a concise
  study must deliver genuine interleaved comparison (roughly 3,200–4,500 words;
  10–12 pages if printed, never a 6–8-page abstract). Across revision cycles,
  verify that `generation-metadata.tex` preserves prior iteration labels and
  `production-review.md` preserves recorded word counts.

The section architecture matches the counterpart's by gate; judge the Spanish
as Spanish, never by comparison with the English prose, which you do not read.
