# Natural, authentically Catholic Spanish prose (es-US)

For anyone who writes or reviews a Spanish publication, in any genre.
Everything in [the editorial standard](../editorial.md) applies in full; this
page adds what is particular to Spanish.

A Spanish publication is written in Spanish from its research, for Hispanic
Catholics in the United States. It should sound like a good Catholic book in
their own language: warm, reverent, classic and dignified, drawing on the
received Spanish of the *Catecismo de la Iglesia Católica*, the *Misal Romano*
and the Hispanic spiritual writers. It is an equal and complete companion to
the English corpus. Every genre's standards of depth, prayer text, quotation
and extent apply unchanged, on the web and in print.

## Usage

- **Address.** The work's own prose and its own labelled renderings from
  Latin, Greek or Hebrew use *ustedes*. A published Spanish translation keeps
  its own forms, so Torres Amat's Scripture keeps *vosotros*.
- **Typography.** Follow RAE orthography. Quotation marks are «…», with “…”
  nested inside and ‘…’ inside those. Scripture is cited in the Spanish
  liturgical form: *Is 63, 16b-17. 19b; 64, 2b-7*; *Sal 79 (80)*.
- **Natural syntax.** Avoid English word order, chains of passives or gerunds,
  and *el hecho de que* where a noun or a verb would do.
- **False friends.** *Realizar* is not "realize", *eventualmente* is not
  "eventually", *asistir* is not "assist", *aplicar* is not "apply" (for a
  post), *soportar* is not "support", *actualmente* is not "actually", and
  *introducir* is not "introduce" (a person).
- **Interpretations.** Call a study's interpretation an *interpretación* or a
  *vía*, or name the Father. *Lectura* already names the Mass's readings.
- **The Mass.** Write *la Misa*, *las lecturas*, *los cantos*, *las
  oraciones*; *formulario* and *los diez elementos* are production words.

## Faults that Spanish drafts fall into

These are the Spanish forms of faults the core standard names. The examples
show the habit; the test is what the sentence tells the reader.

**Workshop metaphors.** *Arquitectura*, *bisagra*, *horizonte*, *andamiaje*,
*eje vertebrador*, *arco*, *en clave de*, *tensión fecunda*, *tejer* and their
kin stand where a statement about the text should be. *Matriz* is accurate
only for a literal comparison table that a profile names.

> *Antes:* El doble horizonte de la Misa se articula con total coherencia en
> clave penitencial.
>
> *Después:* El Evangelio anuncia la venida del Juez, y la Colecta pide al
> Señor que despierte su poder y venga.

**Unsupported intent.** *Deliberado* and *intención litúrgica* need a cited
historical witness. Otherwise say what the text keeps, omits or sets side by
side.

> *Antes:* Con una omisión deliberada, el Introito calla que somos sacerdotes.
>
> *Después:* El Introito no recoge la frase de Ap 1, 6 sobre el reino y los
> sacerdotes.

**A voice from outside.** *La teología católica sostiene*, *los católicos
creen*, *para el lector moderno*, *puede parecer duro*, *lejos de ser un mero
rito*, *sin caer en magia*. Write from inside the faith, with calm and
charity: *la Iglesia enseña*, *confesamos*, *santo Tomás muestra*. Dogma,
fasting, penance, judgment, hierarchy and rubrics need no apology.

> *Antes:* La teología católica sostiene que el ayuno, lejos de ser un mero
> rito, conserva su valor para el lector moderno.
>
> *Después:* Con el ayuno la Iglesia hace penitencia y se dispone para la
> fiesta.

**The audit in the prose.** *Verificado palabra por palabra*, *sin colación
local*, *consultado en su traducción inglesa*, *testigos de apoyo*. Record
verification bounds and historical censures once, concisely, in the scope
appendix or the *Referencias*.

## Quotations and links

Quote an identified Spanish witness first: the Holy See's Spanish, or a
published Spanish translation with its translator, edition and rights. Where
there is none, translate directly from the registered original (Latin, Greek,
Hebrew, Aramaic or Syriac) and label the rendering, as *traducción propia del
latín*. Where the profile uses it, that rendering stands in a
`spanishwitness` environment backed by `research/renderings.toml`. A Spanish
version of an English translation is refused, by [the general
rule](../editorial.md#rights-quotation-and-received-prayer). Do not replace a
primary quotation with a thin paraphrase to avoid the work.

Send Spanish readers to Spanish or original-language pages and books wherever
they exist. Keep every third-party license attribution, CC BY-SA included, in
the source record, the local notice and the *Referencias*.

## Checks and review

For proper studies, `tools/tpt check-content-preflight` runs
`spanish-verb-forms`, `english-leakage`, `citation-format` and
`quotation-sources` over a Spanish leaf; `scripts/_spanish_screens.py` says
what each reads. They do not judge whether the prose sounds translated. The
[cold review](review-and-release.md#the-cold-review) does, and it reads the
Spanish on its own terms, not against an English counterpart.
