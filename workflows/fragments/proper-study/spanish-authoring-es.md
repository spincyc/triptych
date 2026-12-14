# Spanish authoring standard (es-US)

This shared fragment governs the prose, voice, quotation discipline, and
substantive depth of every Spanish (`es-US`) three-document proper study —
expansive study, concise study, and homily — in both the postconciliar Roman
Rite (`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/...`)
and the 1962 Roman Rite (`liturgy/roman-rite/1962/es-us/...`). It applies
[Natural, authentically Catholic Spanish prose (es-US)](../../../guidance/editorial.md#natural-authentically-catholic-spanish-prose-es-us)
together with the rite-specific rules in
`guidance/liturgy/postconciliar-propers.md` (§ "Published text in Spanish (es-US)"),
`guidance/liturgy/roman-1962-propers.md` (§ "Published text in Spanish (es-US)"),
`guidance/liturgy/propers-three-documents.md`, and
`src/sources/inventories/liturgical-terms-es-us-v1.toml`.

## Voice, register, and Catholic elegance

- Write natively in classic, warm, reverent, dignified U.S. Hispanic Catholic
  Spanish for adult parishioners — never as translated English prose. Address
  readers and listeners with *ustedes* throughout both the study's own prose
  and its own labelled renderings (`own-rendering` `spanishwitness` blocks are
  the study's own Spanish and are checked by `spanish-verb-forms`); only
  verbatim published Spanish translations and Scripture (`published-translation`
  and `scripture-study-text`, such as Torres Amat) keep *vosotros*. Do not wrap
  an entire `own-rendering` block in outer `«...»`; reserve `«...»` inside an
  `own-rendering` for genuine inner quotations.
- Use RAE orthography, angular quotation marks `«...»` with `“...”` nested
  inside (and `‘...’` inside those), and Spanish liturgical citations
  (*Is 63, 16b-17. 19b; 64, 2b-7*; psalms with both numberings, e.g.,
  *Sal 79 (80)* or *Sal 24 (25)*).
- Draw naturally on the received Spanish of the *Catecismo de la Iglesia
  Católica*, the *Misal Romano*, and classic Hispanic Catholic prose. Eliminate
  English word order, stacked passive/gerund chains, *el hecho de que* calques,
  and false friends (*realizar*, *eventualmente*, *asistir*, *aplicar*,
  *soportar*, *actualmente*, *introducir*).

## Banned Spanish AI jargon, compiler-intent claims, and process leakage

- **Zero Spanish AI jargon and synthetic clichés.** Never use *arquitectura*
  (*teológica*, *litúrgica*, *del rito*, *de los doce elementos*, *eclesial*,
  *venerable*), *bisagra* (*textos bisagra*), *horizonte* / *doble horizonte* /
  *horizonte hermenéutico*, *matriz* (outside a literal comparison table),
  *andamiaje*, *entramado*, *en clave de* (*en clave trinitaria / misionera /
  penitencial / mariológica / combativa y relacional*), *tensión fecunda*,
  *diálogo fecundo*, *distinción luminosa*, *espejo teológico*, *arco* (*arco
  litúrgico / pastoral / transparente*, *cierra el arco*, *sella el arco*),
  *articulan con total coherencia*, *columna vertebral* (*lírica*), *quicio*,
  *atalaya*, *pórtico*, *contrapunto*, *eje vertebrador*, *itinerario
  hermenéutico*, *mapa conceptual*, *nudos exegéticos*, *esculpir un contraste
  microscópico*, *tejer / entrelazar / hilvanar* clichés, or *anclan*.
- **Zero unsupported compiler-intent claims.** Never write *deliberado*,
  *deliberadamente*, *intención litúrgica deliberada*, or *paradoja
  deliberada* about a Lectionary cut, psalm order, or formulary juxtaposition
  unless a cited historical witness proves that intent; state plainly what the
  text keeps, omits, or sets side by side.
- **Zero *lectura* lane collisions.** Never use *lectura* to name one of the
  study's interpretive lanes (which collides with the Mass readings, *las
  lecturas*); write *interpretación*, *vía*, or the Father's name.
- **Zero production, repository, or audit self-narration in reader prose.** Do
  not repeat *formulario* or *los diez/doce elementos* where *la Misa*, *las
  lecturas*, *los cantos*, or *las oraciones* read naturally. Never print
  repository file paths, collation notes, source-role banners, or guardrail
  recitations (*verificado palabra por palabra*, *sin colación local*, *sin
  reconstrucción*, *expuesto analíticamente*, *consultado en su traducción
  inglesa*, *testigos principales / testigos de apoyo*, *estrictamente en las
  antífonas compartidas*, *glosas*) in body prose, concise studies, or
  homilies; record verification limits and censures once, concisely, in the
  scope appendix or `\section*{Referencias}`.

## Zero secular-audience apologetics or external-observer framing

- Write from *inside* the Catholic faith with calm clarity, charity, and
  authority — never from a defense dock.
- Never stage modern skepticism or secular readers (*para el lector secular
  moderno*, *para el lector moderno*, *para el oído moderno*, *para la
  sensibilidad moderna / contemporánea*, *sorprende al lector moderno*, *puede
  parecer duro o arcaico*).
- Never hedge dogma, fasting, penance, judgment, hierarchy, sacraments, or
  1962 rubrics with nervous disclaimers (*sin caer en magia ni fatalismo*, *no
  es superstición ni automatismo*, *no pretende imponer*, *lejos de ser un mero
  rito*).
- Never narrate the Church from outside (*la teología católica sostiene/enseña
  que*, *los católicos creen*, *la fe católica guarda*) where insider Catholic
  prose says *la Iglesia enseña*, *confesamos*, or *santo Tomás muestra*.

## Primary-source witnesses, links, rights, and rite-specific texts

- Quote Fathers, Doctors, Councils, popes, and saints directly inside
  `\begin{spanishwitness}{<label>}{<key>}` backed by `research/renderings.toml`
  — never through English-mediated translations and never reduced to thin
  summary without primary-source quotations. Prefer published Spanish
  translations (Holy See Spanish or identified published editions) first, or
  render directly from the registered original language (Latin, Greek, Hebrew,
  Aramaic, Syriac) labelled *traducción propia del latín/griego*.
- Do not send Spanish readers to English URLs or English books when Spanish or
  original-language primary sources exist.
- Preserve every required third-party license attribution — including CC BY-SA
  attributions where applicable — in `research/scope.md`, local notices, and
  `\section*{Referencias}`.
- **Postconciliar (`misal-romano-tercera-edicion-es-us-2018`):** Latin incipits
  with Spanish descriptions of orations; no *Misal Romano* or *Leccionario*
  Spanish text reproduced or closely paraphrased; never describe what the
  proclaimed Spanish *Leccionario* says by inferring from Latin or Torres Amat
  — verify on `bible.usccb.org/es` or state the limitation explicitly; USCCB
  *Títulos litúrgicos* for celebration titles; Mass-part names from
  `[[mass_parts]]` in `liturgical-terms-es-us-v1.toml` (*Instrucción General
  del Misal Romano*, IGMR).
- **1962 (`liturgy/roman-rite/1962/es-us/...`):** Verified 1962 *Missale
  Romanum* Latin text with Spanish descriptions of orations; Torres Amat study
  text with its standing notice; no copyrighted Spanish hand-missal text and no
  composed or translated vocal prayer text; 1962 Mass-part names from
  `[[mass_parts_1962]]` in `liturgical-terms-es-us-v1.toml` (*Introito*,
  *Colecta*, *Epístola*, *Gradual*, *Aleluya*, *Tracto*, *Evangelio*,
  *Ofertorio*, *Secreta*, *Prefacio*, *Comunión*, *Poscomunión*, *Último
  Evangelio*).
- **Torres Amat collation, patristic context, and revision records:** check
  Torres Amat verses against the registered scan collation and correction
  artifacts (`scan-collation-*`, `scan-corrections-*`) and preserve italic
  editorial glosses without attributing them to the sacred text; read whole
  patristic homilies and pericopes in context (noting ecclesiastical censures
  such as Origen or Theodoret of Cyrus per Constantinople II where relevant);
  never bind English web transcriptions as proxies in Spanish leaves; and
  preserve prior iteration labels in `generation-metadata.tex` and word counts
  in `production-review.md` across revision cycles.

## Substantive depth and extent parity (web-primary and print alike)

Do not ship skeletal Spanish editions, whether or not a PDF is exported:

- **Expansive study:** full substantive exposition with primary-source
  quotations and developed patristic/exegetical reasoning — roughly 6,000–10,000
  words of exposition (20–50 physical pages if printed), never a thin 14–18-page
  outline.
- **Concise study:** genuine interleaved comparison of the interpretations'
  actual exegetical reasoning after the four-page opening — roughly 3,200–4,500
  words (10–12 physical pages if printed), never a 6–8-page abstract.
- **Homily:** 1,300–1,700 spoken words (~10–12 minutes at an unhurried parish
  pace), ready to preach aloud verbatim.
