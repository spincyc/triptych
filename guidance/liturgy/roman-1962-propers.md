# Roman Missal 1962 Proper-Guide Profile

This profile holds what is particular to a guide for a Mass of the 1962 *Missale
Romanum*, whether temporal, ritual or votive: which Mass it is, which words the
book appoints, how those words are checked, what may be printed, and what this
form asks of the research.

Everything the guides share is elsewhere. Read
[Three documents from one Sunday's propers](propers-three-documents.md) for the
study, concise study and homily, and the file under `guidance/liturgy/propers/`
for the work in hand. [Editorial](../editorial.md), [sources](../sources.md) and
[repository](../repository.md) guidance apply throughout.
[Assembly](roman-1962-assembly.md) owns how the books are combined on a given
day, [calendar computation](calendar-computation.md) the dates, and [Ordinary
expositions](ordinary-expositions.md) the fixed parts of the Mass. No
appointment, text, rubric or interpretation comes from a postconciliar guide,
even for the same civil Sunday.

A good 1962 guide is a companion to a hand missal. The reader can follow the
day's texts in order as one act of worship, trusts that every Latin word is the
book's, and can always tell the appointed text from its history, from what a
Father taught about it, and from the editor's own synthesis. The guide is not an
official text, a critical edition or a substitute for its sources.

## Identity and calendar

Identify the Mass by the 1962 edition, the printed heading and rank, its place in
the book, and the rule that says when it is used. A filename or a modern civil
date identifies nothing. Never merge two formularies. Record seasonal
substitutions, ritual additions, blessings and alternate conclusions wherever
they govern the guide, and in a dated guide record the commemoration the rubrics
require that day.

An identity is permanent, but it is not permission to write. The collection is
closed except for the provider and identity pairs authorized in [the production
plan](propers-production-plan.md); an identity without a guide is the normal
state.

### Canonical temporal registry

This profile owns the series. The production plan and the reader catalog follow
it and may not infer, rename or renumber an entry; the catalog departs from its
order only as [reader lists](propers/1962-reader-lists.md) states. Any change to
the series needs the maintainer's explicit approval.

| IDs | Formularies, in order |
| --- | --- |
| 01–04 | First through Fourth Sundays of Advent |
| 05–06 | Vigil of the Nativity; Nativity of the Lord |
| 07–12 | Sunday within the Octave of the Nativity; Octave of the Nativity; Most Holy Name of Jesus; Epiphany of the Lord; Holy Family (First Sunday after the Epiphany); Baptism of the Lord |
| 13–17 | Second through Sixth Sundays after the Epiphany |
| 18–20 | Septuagesima; Sexagesima; Quinquagesima |
| 21–26 | First through Fourth Sundays of Lent; First Sunday of the Passion; Second Sunday of the Passion (Palm Sunday) |
| 27–29 | Mass of the Lord's Supper; Solemn Liturgical Action of the Passion and Death of the Lord; Easter Vigil |
| 30–38 | Easter Sunday; Low Sunday; Second through Fifth Sundays after Easter; Ascension of the Lord; Sunday after the Ascension; Pentecost Sunday |
| 39–40 | Trinity Sunday; Corpus Christi |
| 41–63 | Second Sunday after Pentecost; Most Sacred Heart of Jesus; Third through Twenty-third Sundays after Pentecost |
| 64–68 | Resumed Third through Sixth Sundays after the Epiphany; Twenty-fourth and Last Sunday after Pentecost |

The numbers are catalog identities in liturgical-year order, not the schedule of
any civil year. The English names identify the edition's formularies and do not
bring the postconciliar taxonomy into the 1962 books.

- **Resumed Sundays, `64`–`67`.** Each is a full identity and a complete,
  separately sourced formulary: the orations, Epistle and Gospel of its Epiphany
  Sunday with the chants appointed for resumed use after Pentecost. Calendar
  computation decides how many a year resumes; the Missal's rubric decides which,
  and in what order.
- **`F`, feasts that can take a Sunday** without having a fixed place in the
  series. `F01` is Our Lord Jesus Christ the King. `F02` is All Saints, *In Festo
  Omnium Sanctorum*, I classis, printed pp. 702–703 (facsimile PDF pp. 783–784).
  `F03` is the Immaculate Conception, *In Conceptione Immaculata Beatae Mariae
  Virginis*, I classis, 8 December, printed pp. 437–438 (PDF pp. 518–519), which
  takes precedence over an occurring Sunday of Advent (`RG 15`, `RG 91`). All
  three stand in the Sanctorale. Verify a feast's printed place and occurrence
  rule, and never invent a Sunday number for a fixed-date, movable or local
  feast.
- **`M`, ritual, votive and other non-Sunday Masses.** The prefix says nothing
  about rank, permission or the right to replace an occurring Mass.

A guide's numeric path prefix is its identity here. The `registry` field of the
Mass entry in `src/sources/calendars/roman-1962/propers.yaml` is kept equal to it
so that `tools/check-proper-identity` can check a path. That field is not a
second authority: no path is derived from it, and a disagreement is a defect to
settle in this profile.

### Reader list presentation

[How reader lists present the 1962 Sundays](propers/1962-reader-lists.md) owns
the order, marks and notes of the catalog, web and terminal lists. Authors of
guides do not need it.

## Source records and text control

Two records beside `main.tex` hold the appointed text:

- `propers/retrieved.txt` is a focused machine-readable pull, OCR errors
  included, with enough text at each end to identify the formulary. It is a
  finding aid, unedited and never publication text.
- `propers/verified.md` is the appointed text in liturgical order, collated with
  the facsimile, seasonal and ritual variants included. It gives the edition,
  printed heading and rank; the source identifier, retrieval URL and date, and
  checksum where available; printed pages and digital leaves; the verification
  status and date; and every unresolved discrepancy.

The research records, the source pack and the chronology record are shared by all
guides. Leave retrieval mechanics, checksums, query detail, discarded leads, and
operational audit in the records; the printed scope appendix states only what a
reader needs.

### Governing witnesses

1. The CMAA [1962 *Missale Romanum*
   facsimile](https://media.churchmusicassociation.org/pdf/missale62.pdf)
   controls the Latin, rubrics, rank, references and formulary boundaries. Cite
   the printed page, not only the digital one.
2. The Internet Archive [full-text
   OCR](https://archive.org/download/MissaleRomanum1962RomanMissalColorLatin/Missale-Romanum-1962-Roman-Missal-color-latin_djvu.txt)
   locates headings and passages. It never controls published wording.
3. The Internet Archive [image
   item](https://archive.org/details/MissaleRomanum1962RomanMissalColorLatin) is
   a second image witness for an unclear reading. Its OCR and its images are one
   witness, not two.

Use a different witness only when it is better, identified by edition, and
documented. Collate by eye, against the controlling facsimile, every published
Latin form, rubric, citation and boundary. Check an unclear reading in the second
image witness, disclose any substitution or disagreement, and never blend
witnesses silently. Keep only focused extracts in the repository.

Follow the texts the Mass actually has. Tracts, Sequences, ritual prayers,
blessings, a proper Preface or *Communicantes* are appointed elements like any
other, and no guide is forced into a ten-row Sunday template. Cite psalms by the
Missal's Vulgate number first, with the common modern number in parentheses where
it differs.

### Finding-aid coverage boundary

`src/sources/calendars/roman-1962/propers.yaml` helps you find a text. It is not a
transcription of the Missal or the source of record for its words.
`tools/tpt mass-propers census --json` reports which rows are represented
directly, which are placeholders and which are references; that describes storage
only. A represented row does not prove a complete formulary, and no total of rows
says what the edition should contain.

`src/sources/inventories/roman-1962-finding-aid-coverage-v1.toml` records the
evidence, open limitations and remaining source requirements. The page-image
collations it lists are bounded; none is a whole-book or element-by-element
collation of the 1962 Missal. Never fill the difference by inference or generated text.

## Published text and English

A study normally prints the whole appointed text and declares
`appointed_text_completeness = "complete"`. Declare `rights-limited` only where an
actual rights limit prevents that.

### The Latin

Textual coverage and the right to publish are separate questions. The facsimile
is a collation witness, not a licence. The Latin of a 1962 guide travels on 17
U.S.C. 103(b), under which a new edition's copyright reaches only what it added,
together with a public-domain witness that prints the same words.
`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml` owns that
holding for the repository and names the seasonal orations among the material the
1962 book inherited.

That antecedent is a route, not a barrier. For each text:

1. Read it on the facsimile's page images at 200 and 400 dpi.
2. Find it in a tracked public-domain witness: `pustet-ratisbon-1862` first, then
   `vatican-typica-1604` and `venice-1570`. Search for the words, since a text may
   stand under another day.
3. Corroborate it word for word and record the locus. A text so corroborated is
   publishable.

Do not type `rights-withheld` against the 1962 edition for a text you have not
looked for in those witnesses. [Propers for
agents](../propers-for-agents.md#the-witnesses-and-the-procedure-that-has-already-been-run)
has the full procedure and its known failure mode.

The 1955 Holy Week, the 1960 revisions, additions after 1920 and the 1962 front
matter need their own lawful basis. For Holy See matter first published in
1931–1975, `src/sources/inventories/holy-see-twenty-year-term-rights-v1.toml` owns
the basis the repository recognizes, its limits and the visible token
`qualified-public-domain` it must carry.

### The English

A guide never composes, translates, adapts or paraphrases English for an
appointed text. It quotes a registered public-domain witness, attributed at first
use and in the references:

- **Scriptural elements** (Introit, Epistle, Gradual, Alleluia, Tract, Gospel,
  Offertory, Communion) take the Douay–Rheims (Challoner), the English of the
  Vulgate the Missal prints. Find psalm verses by the Missal's Vulgate number;
  crossing the two numberings silently publishes the wrong verses.
- **Orations and other non-scriptural texts** take a registered public-domain hand
  missal, cited by formulary rather than by page. Where its Sunday numbering or
  formulary boundaries differ from the 1962 books, resolve the difference and
  disclose it.

Where no public-domain English exists, say so at that element, and give the Latin
incipit with a description of what the prayer asks. Copyrighted translations (the
ICEL Missal; the Knox, Jerusalem and New Jerusalem Bibles; the RSV, NRSV and
NABRE; the Grail psalms) are never reproduced at a length that would substitute
for the book. ICEL's postconciliar permission and exemplar analysis supply no
English for this Missal. Historical English stays attached to the edition that
prints it, and aligning it with a 1962 text never makes it an approved
translation.

### Authorized reference-only studies

A reference-only study gives original commentary with a precise locator for each
appointed element instead of the full Latin and English. It is an exception for
one provider and one identity, and it needs this exact line in [the production
plan](propers-production-plan.md) besides the ordinary authorization:

```text
- Authorized reference-only YYYY-MM-DD: provider `<provider>`, identity `<canonical-id>`.
```

Only what is printed and retained changes. The texts are still examined at the
cited witness, every element is still covered, and research, chronology and review
are unchanged. The first line of `research/context.md`, `research/scope.md`,
`propers/retrieved.txt` and `propers/verified.md` is
`appointed_text_completeness = "reference-only"`; the manifest agrees; and the last
two hold locators and honest inspection outcomes, not transcription. No
translation or close paraphrase stands in for the omitted text, and a tool's
refusal to produce a text is not a rights finding. `reference_only_contract` in
`scripts/_proper_study.py` refuses a run that does not match.

## Published text in Spanish (es-US)

A Spanish 1962 guide lives at
`src/<provider>/liturgy/roman-rite/1962/es-us/propers/<calendar-family>/<slug>/`
([language paths](../repository.md#language-paths)) and is listed in
`es/library/traditional-latin-mass.md`. It has the identity defined above, its own
research, `research/renderings.toml` and reviews, and nothing from the
postconciliar family. It is held to the same extent as an English guide.

The rules both families share are in the postconciliar profile's [Published text
in Spanish (es-US)](postconciliar-propers.md#published-text-in-spanish-es-us):
the relation to the provider's English guide, quotations and renderings, citation
style, screens and print. The [Spanish standard](../editorial/spanish.md) owns the
prose. What differs for 1962:

- **Appointed text.** Print the verified 1962 Latin on the basis stated
  [above](#the-latin), with a clear Spanish description of each oration. Where no
  lawful public-domain Spanish hand missal is held, never reproduce a copyrighted
  one, and never compose or translate a prayer for vocal use ([Rights, quotation,
  and received prayer](../editorial.md#rights-quotation-and-received-prayer)).
- **Scripture.** The study text is the registered Torres Amat Bible (Barcelona
  1883–84, Emendatio CC0 transcription), with its standing notice where Scripture
  first appears and in the scope appendix. Cite psalms by Vulgate number first and
  Hebrew in parentheses: *Sal 24 (25)*.
- **Names of the parts.** Use the traditional forms under `[[mass_parts_1962]]` in
  `src/sources/inventories/liturgical-terms-es-us-v1.toml`: *Introito*,
  *Colecta*, *Epístola*, *Gradual*, *Aleluya*, *Tracto*, *Secuencia*,
  *Evangelio*, *Ofertorio*, *Secreta*, *Prefacio*, *Comunión*, *Poscomunión*,
  *Último Evangelio*.

## What a 1962 Mass asks of the research

[Research](propers/research.md) owns the method. For this form:

- Study every appointed text, and read each biblical passage in its whole literary
  context, not only the verses sung or read.
- Give every distinct appointed passage, and every scriptural adaptation in a
  chant or oration, its own search for direct exegesis, Greek and Latin where both
  are relevant, and then for medieval and later saintly reception. In
  `research/scope.md`, name every proper that uses the passage, what was searched,
  and what was not found.
- Chants are usually psalm verses, so a psalm commentary is often their most direct
  witness.
- Establish the appointments of this Mass from the 1962 Missal and calendar.
  Earlier books often set the same chant, prayer or Gospel on another Sunday.
  Match an older missal or commentator by the elements he names, never by the
  Sunday's number.
- The Missal has one yearly cycle. The premise that readings and prayers follow
  independent courses belongs to postconciliar Ordinary Time; do not assume it
  here.

### Evidence and claim discipline

[Editorial](../editorial.md#evidence-and-claims) sorts claims by the evidence behind
them. In the records of a 1962 guide, keep these kinds apart:

1. **Textual observation**, verifiable in the appointed text and its context.
2. **Documented historical orientation**: a sourced judgment of authorship, date,
   place, audience or setting, with real alternatives kept.
3. **Documented reception**: what an identified and checked Father, saint,
   theologian or liturgical commentator explicitly teaches.
4. **Source-grounded synthesis**: a restrained conclusion the first three support.

A connection between two elements of the Mass is the fourth kind unless a witness
draws it. The limits of what was established belong in `research/scope.md`. In the
guide itself they are met by not making the claim, never by telling the reader that
it is not being made.

### Page 2: Scriptural date and location

Nobody writes the dates of Scripture. The document type generates the `Scriptural
Date and Location` page of the concise study, and the matching appendix of the
expansive study, from `research/chronology.toml`, which `tools/tpt
proper-chronology record` produces from the chronology corpus. That record is the
only source of a biblical date in a 1962 guide, and [Scripture
chronology](../scripture-chronology.md#141-the-propers-wired) governs it. The
researcher checks that it covers every appointed passage and keeps the author, the
setting, the narrated event and the composition distinct, with traditional and
critical answers both kept. Correct a wrong date in the corpus, never on the page.

### Ritual Masses

When a ritual Mass is celebrated with or for a sacrament other than the Eucharist,
the study imports that sacrament's one-page summary from
`src/<provider>/theology/sacraments/summaries/` as a `Sacramental Appendix`,
immediately before the scope appendix. Research from the full sacramental treatise
and its sources; the summary is a retrieval aid. Do not infer the formulary's
historical intent from general sacramental theology.

## Guides on the older two-document contract

These rules apply only to an existing guide, in either Roman Rite collection,
whose `proper-components.toml` says `schema = 1` or that has no such file. They let
it be corrected without breaking it, and it stays valid until its next substantial
revision. A new guide, or a substantial revision of an old one, follows the
three-document standard instead, and nothing below applies to it.

An older guide is a full edition and, in most cases, a mechanical `-synthesis`
companion made from the same source. Its reader-facing order in the 1962
collection is below; the postconciliar profile states [how its own
differs](postconciliar-propers.md#guides-on-the-older-two-document-contract).

1. Page 1: propers map, then four rows for the literal, allegorical, moral and
   anagogical senses.
2. Page 2: the generated `Scriptural Date and Location`, alone. Its evidence notes
   stand as an appendix before the terminal ones.
3. Pages 3 and 4: `The Propers: Themes and Movement`.
4. From page 5, full edition only: the appointed text.
5. `The Propers: Detailed Commentary`, element by element. The companion prints
   here what its manifest declares: an `integrated-commentary`, the same
   commentary, or nothing.
6. `Source-Grounded Synthesis Across the Propers`.
7. `The Propers: Notable and Quotable`.
8. `The Propers: Interpretive Possibilities`.
9. Any sacramental appendix, `Appendix: Scope and Qualifications`, `References`,
   and the generation record.

`tools/check-proper-components` enforces this order, the brief-synthesis page
markers and the manifest's relations. It exempts the guides it recognizes through
`legacy_reader_order`; leave their order alone.

Two sections exist only here. A correction to either keeps its form:

- **Notable and Quotable** has three to five documented later uses of wording from
  the scriptural propers that change its force: comic, ironic, political,
  literary, commercial and the like. Exegesis, devotion, a chance resemblance or a
  bare title does not qualify. A secular or hostile use is the point of an entry
  and is not removed for being secular. Each is verified in a primary source and
  audited in `research/scope.md`.
- **Interpretive Possibilities** opens with a notice that its contents are
  exploratory editorial or AI proposals. Each of its four to six proposals joins
  at least two named elements and states the connecting mechanism, the fruit, what
  the element-by-element reading misses, and its strongest limit, alternative or
  disconfirming condition. `research/scope.md` records the search for precedent as
  `precedent located`, `near analogue located` or `not located in the checked
  corpus`; no proposal is called unprecedented.

## Before review

Besides the shared checks, confirm for a 1962 guide that:

- its identity, heading, rank, occurrence rule, variants and boundaries come from
  the book and not from inference;
- every published Latin form was collated by eye with the facsimile and has its
  public-domain locus or other recorded basis;
- every English text names the witness that prints it, and every gap is stated at
  its element;
- every appointed element, including those outside the ordinary Sunday pattern, is
  in the inventory and explained; and
- nothing in the guide depends on a postconciliar appointment or guide.
