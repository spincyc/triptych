# Spanish context

Write `research/context.md` in English or Spanish as you prefer; it is a
research record. Record the edition and rite specifics for this identity:

- **For postconciliar (`misal-romano-tercera-edicion-es-us-2018`)**:
  - the Sunday's Spanish title exactly as the USCCB calendar's appended
    *Títulos litúrgicos* list prints it (edition
    `edition.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027`,
    the liturgical year that opens on 29 November 2026; the list begins on
    printed p. 54, PDF p. 56, and its first entry gives the Advent Sundays).
    Reuse an existing registered passage under `usccb/liturgical-calendar-2027`
    (such as `titulos-liturgicos-*`) before registering a new one.
    Never choose between «I Domingo» and «Primer Domingo» by preference: the
    USCCB readings pages' own heading is quoted only as that page prints it.
    The rights position is `[celebration_titles]` in
    `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`;
  - each reading's *Leccionario* number and exact boundaries, in the Spanish
    citation style the profile names, with the USCCB Spanish readings link for
    the date (`https://bible.usccb.org/es/bible/lecturas/MMDDYY.cfm`), and the
    psalm numbering stated;
  - the Spanish book names and Mass-part names used, from
    `src/sources/inventories/liturgical-terms-es-us-v1.toml`;
  - the *Misal Romano*'s rights state: orations by Latin incipit and Spanish
    description only, no Spanish *Misal* or *Leccionario* text;
  - the Torres Amat verse texts available for each appointed passage and any
    that are missing, as an honest gap;
  - the registry, shared formulary owner and edition disposition under
    `src/{provider}/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/`.

- **For 1962 (`liturgy/roman-rite/1962/es-us/propers/...`)**:
  - the celebration's Latin title from the 1962 *Missale Romanum* and its
    established Spanish liturgical title (matching
    `es/library/traditional-latin-mass.md`), with its 1962 class, color, and
    calendar rank;
  - every appointed element of the 1962 formulary (*Introito*, *Colecta*,
    *Epístola*, *Gradual*/*Aleluya*/*Tracto*/*Secuencia*, *Evangelio*,
    *Ofertorio*, *Secreta*, *Prefacio* where proper, *Comunión*, *Poscomunión*)
    with its verified 1962 Latin witness, exact scriptural boundaries in
    Spanish liturgical citation style, and Vulgate psalm numbering stated
    (printing dual numbering such as *Sal 79 (80)* in Spanish prose);
  - the Spanish book names and Mass-part names used, anchored in
    `src/sources/inventories/liturgical-terms-es-us-v1.toml`;
  - the rights state: verified public-domain 1962 *Missale Romanum* Latin text
    per `guidance/liturgy/roman-1962-propers.md`, Spanish descriptions of the
    Latin orations (never reproducing a copyrighted Spanish hand-missal or
    composing a translation for vocal prayer), and the Torres Amat Bible
    public-domain study text available for each appointed passage (including
    the scriptural chants) with any missing verses recorded as an honest gap.

Read `ARGS.research_handoff`, when supplied (`!= "none"`), as the tracked
dossier for this identity: its counterpart records, section architecture and
claim skeleton are leads.
