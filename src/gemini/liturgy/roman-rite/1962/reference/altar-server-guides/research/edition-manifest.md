# Edition Manifest — 1962 Roman Rite Altar Server Guides

## Governing Liturgical Edition

- **Typical Edition:** *Missale Romanum ex decreto SS. Concilii Tridentini restitutum, Summorum Pontificum cura recognitum, editio typica* (Vatican City: Typis Polyglottis Vaticanis, 1962).
- **Tracked Repository Edition Root:** `src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-1962/`
- **General Rubrics (1960):** `src/sources/works/catholic-church/rubricae-breviarii-et-missalis-romani/editions/latin-missale-romanum-vatican-typica-1962/` and `latin-aas-52-1960/` (Sacred Congregation of Rites, *Rubricarum instructum*, 25 July 1960, AAS 52 [1960] 593–740).
- **Sacred Music & Sung Mass Instruction (1958):** Sacred Congregation of Rites, *De musica sacra et sacra liturgia* (3 September 1958, AAS 50 [1958] 630–663), specifically nn. 28–34 (chants, choir responses, dialogue participation, and *Missa Cantata* norms).
- **Ceremonial Companion for Solemn Mass:** *Caeremoniale Episcoporum*, tracked edition `src/sources/works/catholic-church/caeremoniale-episcoporum/editions/marietti-third-after-typical-1948/`.

## Tracked Public-Domain Textual Witnesses for Latin Responses

Every Latin server response in `shared/response-reference.tex` (`A1`–`A22`) is verified against the tracked 1962 *Ordo Missae* passage records and collated directly against tracked pre-1931 public-domain Missal witnesses:

| Witness ID | Repository Path | Role |
| --- | --- | --- |
| `vatican-typica-1962` | `src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-1962/passages/ordo-missae-*.toml` | Governing 1962 rubrical and orthographic norm |
| `mame-1922` | `src/sources/works/catholic-church/missale-romanum/editions/1922-tours-mame-editio-quarta-iuxta-typicam/` | Pre-1931 PD witness after the 1920 typical edition |
| `pustet-1862` | `src/sources/works/catholic-church/missale-romanum/editions/pustet-ratisbon-1862/` | Pre-1931 PD Roman Missal witness |
| `desclee-1889` | `src/sources/works/catholic-church/missale-romanum/editions/1889-tournai-desclee-leo-xiii-recognitum/` | Pre-1931 PD Roman Missal witness |
| `vatican-typica-1920` | `src/sources/works/catholic-church/missale-romanum/editions/vatican-typica-1920/` | Pre-1931 typical edition witness |

## Orthographic Normalization Policy

1. Consonantal `i` (`Iudica`, `Ioanni`, `Ioannem`, `Iesu`, `Adiutorium`, `iustum`) follows the 1962 Vatican typical edition (replacing older `J`/`j` glyphs found in 19th-century printings without altering any Latin word).
2. Digraphs `ae`/`oe` are printed expanded (`laetificat`, `caelum`, `saeculorum`, `aeternam`, `Ecclesiae`) rather than ligatured `æ`/`œ` so young readers parse syllables reliably.
3. All English translations of the 22 Latin responses are original plain-English pedagogical renderings prepared directly for this suite; no copyrighted modern English liturgical translation is reproduced.

## Secondary Ceremonial Reference Controls

- A. Fortescue and J. B. O'Connell, *The Ceremonies of the Roman Rite Described* (12th revised edition, London: Burns & Oates, 1962) — consulted solely as a secondary sanctuary-traffic and choreography control; wherever ceremonial commentary diverges from the 1962 *Ritus servandus* or 1960 *Rubricae generales*, the Missal governs.
