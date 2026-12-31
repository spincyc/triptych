# Celebration context and complete appointed inventory

Resolved on 30 December 2026 for the `proper-study` v26 production of this
Claude postconciliar leaf in Spanish (es-US), run `14aab741725684c4`, seeded at
commit `d71343b850f82e5fd5706809eac1e8814054546a`. The work was done by Claude
Opus 5.6. This is a research record, written in English.

The handoff that the packet names was read as leads. So were the English
counterpart's `research/context.md`, its shared Missal owner and its registry
rows. The counterpart's context, scope and interpretation files matched the
digests in the handoff; only the context was read. Every locus used here was
read again at its source. The counterpart's study, concise comparison, homily,
evaluations and production records were not opened, nor was any other provider's
guide to this Mass or any 1962 record. This record settles what is studied. It
holds no study prose and no wording of the *Misal* or the *Leccionario*.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`; calendar family `postconciliar`, path family `temporal`; language es-US, derived from the edition-locale |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S06`; keys `PC-S06-A`, `PC-S06-B`, `PC-S06-C`, all at Lectionary no. 17; separate keys for the 30 December occurrence. Slugs stay in English |
| Formula key and slug | `PC-S06-B`; the slug is the stem plus `-year-b`. A Sunday falls within the octave this year, so the 30 December key does not apply. The two reading sets, the Gospel lengths and the three Prefaces are branches inside this one target, never further keys |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S06-B`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S06-B`, both added at this resolution and named in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it |
| Canonical Missal owner | [The Holy Family of Jesus, Mary and Joseph](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md), opened at this resolution at the registry-fixed path and shared with Years A and C. It alone carries the formulary's witnesses, locators, descriptions, variation check and rights disposition. Nothing is imported from the English edition-locale |
| Build edge | The root `Makefile` discovers postconciliar leaves and takes the owner from the registered-target resolver, so no hand-written rule is needed. The resolver was run on this identity after the row was added and returns the owner above |
| Missal | *Misal Romano, tercera edición*, for the dioceses of the United States of America, Spanish (confirmed 1 July 2016, Prot. n. 170/14; required from 2 December 2018). **Not held.** Latin base *Missale Romanum*, editio typica tertia (2002), *reimpressio emendata* (2008), read through the owner |
| Leccionario | The Mexican *Leccionarios* I–III of the Conferencia Episcopal Mexicana (© 1987, fifth edition September 2004), as the USCCB publishes their readings at <https://bible.usccb.org/es>, by the maintainer's choice of 12 December 2026 (registry README). The day's page was read. The printed volumes were not inspected |
| Other controlling books | *Ordo lectionum Missae*, editio typica altera (1981), no. 17, and its *Praenotanda*; the *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the General Instruction (see *General Instruction states read*); the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and 2027 |
| Territory | Dioceses of the United States of America, celebrations in Spanish, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied |
| Publication mode | Full three-document study, authorized for provider `claude` on 16 December 2026 by the line for this identity in `guidance/liturgy/propers-production-plan.md`. It is not reference-only |
| Requested study cycle | Year B, stated by the identity; requested date `2026-12-27` |
| Cycle appointed on the date | Year B: the liturgical year runs from 29 November 2026 into 2027, and the 2027 calendar's table says Year B. Requested and appointed cycles coincide |
| Homily audience | An adult parish assembly in Spanish in the United States, addressed as *ustedes*. The homily adds no text to this inventory |

## The feast's Spanish title

**«Sagrada Familia de Jesús, María y José».** This is the form in the 2027
calendar's *Títulos litúrgicos* list, printed p. 54 (PDF p. 56), third entry of
the group *Tiempo de Adviento y Tiempo de Navidad*. It has no article and no
word for the rank. The appendix says that it gives the titles as the United
States edition of the *Misal Romano* (2018) does (printed p. 51). The registered
passage for that group is
`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.titulos-liturgicos-adviento-y-navidad`;
its stated context covers the Advent entry only. Source registration therefore
gave this title a passage of its own, `titulos-liturgicos-sagrada-familia`, and
that is the one bound.

The USCCB's Spanish readings page heads the day differently: «Domingo dentro de
la octava de Navidad» and «La Sagrada Familia». Quote that heading only as the
page's. The single title may be used as the celebration's name under
`[celebration_titles]` in
`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`; the list is not
reproduced.

## Occurrence on 27 December 2026

**Computation (finding aids only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2026-12-27 --json`, run on 30 December 2026, returns two
candidates: `holy-family`, by Universal Norms 6, and
`saint-john-apostle-evangelist`, a feast fixed to the date. It gives season
Christmas, Sunday cycle B, weekday cycle I, liturgical year 2027, and nothing
unresolved. `tools/tpt calendar-rubrics day` for the same date places the Holy
Family at place 5, a feast of the Lord, and Saint John at place 7, omitted under
no. 60.

**Precedence.** Read in the Latin *Normae universales* of the 2002 Missal
artifact named in the owner (physical pages):

- No. 3 (p. 64): the Sunday's celebration begins on the evening before.
- No. 5 (pp. 64–65): a Sunday gives way only to solemnities and feasts of the
  Lord.
- No. 6 a (p. 65): the feast of the Holy Family is kept on the Sunday within the
  Octave of the Nativity.
- No. 35 (p. 67): the Octave has the Holy Family on its Sunday or, failing one,
  on 30 December (a), and Saint John on 27 December (c).
- No. 59 (pp. 70–71): feasts of the Lord stand at place 5, Sundays of Christmas
  Time at 6, feasts of saints at 7, days within the Octave at 9.
- No. 60 (p. 71): the higher celebration is kept; the others are omitted that
  year.
- The *Calendarium Romanum generale* (p. 81) inscribes Saint John on 27 December
  as a feast, and the Holy Family below the December list.

Saint John's feast is therefore omitted in 2026, without commemoration or
transfer.

**Dated official witnesses.** Each was read on 30 December 2026.

| Witness | Identity and check | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; a fresh copy matched SHA-256 `d7997b57de96fdbf6433af917a65597b108c720c930f3c39356bf0f5058074ce` and 662,348 bytes. Restricted; not retained | Printed p. 13 (PDF p. 15), text layer: 27, Sunday, The Holy Family of Jesus, Mary and Joseph, white, Feast; Sir 3:2-6, 12-14 / Col 3:12-21 or 3:12-17 / Lk 2:22-40 or 2:22, 39-40, or, in Year B, Gn 15:1-6; 21:1-3 / Heb 11:8, 11-12, 17-19 / the same two Gospel forms; (17); Pss Prop. No other celebration. Printed p. 5 (PDF p. 7): Year B from 29 November 2026 to 21 November 2027; the citations are those of the United States **English** Lectionary (1998/2001) and its Supplement. The Spanish proper calendar (printed p. 53) has nothing on 27 December |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; matched SHA-256 `4bd9add07512396a2323aa977bc4816a5fad6348262e12740bcee97c77372d02` and 839,777 bytes. Restricted; not retained | Printed p. 47 (PDF p. 49): the same entry |
| USCCB Spanish readings page, <https://bible.usccb.org/es/bible/lecturas/122726.cfm> | Requested directly; HTTP 200, 60,383 bytes, SHA-256 `6d55eed8ad38df4d6f11f9293fbd96c4a1ff9c9d7df73404b27888b203546451`; read in full. That raw state is not registered. A text state of 15 December 2026 is: `artifact.united-states-conference-of-catholic-bishops.lecturas-del-dia.2026-12-27.lectionary-17-web-text-9a1477b2`; it was not compared. No wording is retained | «Lectionary: 17», with these citations: Sirácida 3, 3-7. 14-17a, or Génesis 15, 1-6; 21, 1-3; Salmo 127, 1-2. 3. 4-5, response cf. 1, or Salmo 104, 1b-2. 3-4. 5-6. 8-9, response 7a. 8a; Colosenses 3, 12-21, or Hebreos 11, 8. 11-12. 17-19; Colosenses 3, 15. 16, or Hebreos 1, 1-2; Lucas 2, 22-40, or 2, 22. 39-40. It states the Mexican source of the readings and warns that a parish may use other psalm texts |

All witnesses agree on the celebration, the cycle, no. 17 and both reading
sets. They part on one point, the shorter Colossians, which only the calendars
list (see 5b below). Nothing fails closed.

**The days around it.** A Mass on the evening of Saturday 26 December that
anticipates the Sunday uses this formulary and these readings; it is not a Vigil
form. The 2027 calendar gives 26 December to Saint Stephen (no. 696) and 28
December to the Holy Innocents (no. 698). The Gospels of 29 and 30 December (nos.
202 and 203) are Luke 2:22-35 and 2:36-40, which together repeat this Sunday's
longer Gospel. Friday 1 January is the solemnity of Mary, Mother of God (no. 18).

## Which readings are appointed and which are options

No. 17 was read in the page images (130 dpi) of printed pp. 13–14, artifact pp.
67–68, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy matched to SHA-256
`ed4bc14e6c5f885be9cb220f4edbdd23c1db749b53c1489058d6e54cfaf7fd0d` and 21,487,058
bytes). It prints:

1. **A principal set for every year**: Sirach 3, Psalm 127, Colossians 3 and the
   Alleluia from Colossians, with a Gospel for each of Years A, B and C. Year
   B's is Luke 2:22-40 or, shorter, 2:22. 39-40.
2. **An optional set for Year B**, headed *Ad libitum, pro anno B*: Genesis 15
   and 21, Psalm 104, Hebrews 11 and the Alleluia from Hebrews. Its Gospel is
   *Ut supra pro anno B*, so the Gospel is the same in either set.
3. An optional set for Year C, which has no place here.

So the Sirach, Psalm 127 and Colossians readings are the appointed ones and are
not proper to Year B. The Genesis, Psalm 104 and Hebrews readings are the
options, and belong to Year B alone. The decree of 21 January 1981, item 5
(artifact p. 9), says that readings *ad libitum* were added for this feast,
among others, so that the biblical texts of Years A, B and C should be complete.
*Praenotanda* 80 and 81 (artifact pp. 36–37) leave the choice of a longer or
shorter form, and between optional texts, to the pastoral good of the assembly.

**Mixing the two sets.** The *Ordo* prints two sets and does not say whether
their members may be exchanged. The Spanish page lists each alternative beside
its counterpart and states no pairing. The study treats them as two sets and does
not compose a mixed one. Either Gospel length goes with either set.

## Appointed inventory

Twelve ritual places carry twenty text-bearing elements. Six places have
alternatives, each with its own key. Missal elements are cited to the owner.
Citations follow the Spanish style of the profile. Psalms carry both numbers,
with the Vulgate number first, as the *Ordo*, the Spanish page and the Torres
Amat number them. **Sirach's verses also follow the Vulgate numbering**, as in
the *Ordo* and the Spanish page: 3, 3-7. 14-17a is the English Lectionary's
3:2-6, 12-14.

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | Antífona de entrada *Venerunt pastores festinantes*; Lc 2, 16; owner | Introductory Rites. The shepherds find Mary, Joseph and the Infant | required |
| 2 | `collect` | Oración colecta *Deus, qui praeclara nobis sanctae Familiae*; owner | Closes the Introductory Rites, after the Gloria. Long conclusion | required |
| 3a | `first-reading-sirach` | Primera lectura: Eclo (Sirácida) 3, 3-7. 14-17a; no. 17, principal set | Two segments. The father's honour and the mother's authority; what honour to each obtains (vv. 3-7). Then the son's care of an aged father whose mind fails, a kindness not forgotten (vv. 14-17a). Not read: vv. 1-2, vv. 8-13 and the rest of v. 17 | appointed alternative (principal) |
| 3b | `first-reading-genesis` | Primera lectura: Gn 15, 1-6; 21, 1-3; no. 17, Year B option | Two segments. The promise to the childless Abram, the stars, his faith (15, 1-6). Then Isaac's conception, birth and naming (21, 1-3). Not read: the covenant rite (15, 7-21), Hagar and Ishmael, and the circumcision and laughter (21, 4-7) | appointed alternative (*ad libitum*) |
| 4a | `responsorial-psalm-128` | Salmo responsorial: Sal 127 (128), 1-2. 3. 4-5; R. cf. 1; no. 17, principal set | Three strophes: the blessing of the one who fears the Lord, the wife as a vine and children as olive shoots, the blessing from Sion. Not sung: v. 6 and the title. The *Ordo*'s response is plural and has two clauses, fearing the Lord and walking in his ways; the Spanish page's is singular and has only the first | appointed alternative (principal) |
| 4b | `responsorial-psalm-105` | Salmo responsorial: Sal 104 (105), 1b-2. 3-4. 5-6. 8-9; R. 7a. 8a; no. 17, Year B option | Four strophes: praise, seeking the Lord, remembering his wonders as Abraham's descendants, the covenant with Abraham and Isaac. The Spanish page's third strophe is vv. 5-6, as cited and as in the *Ordo*; v. 7 is heard only in the response. Not sung: the Vulgate title (1a), and v. 10 onward | appointed alternative (*ad libitum*) |
| 5a | `second-reading-colossians` | Segunda lectura: Col 3, 12-21; no. 17, principal set | The new clothing of God's chosen, forgiveness, love, the peace and the word of Christ, thanksgiving (vv. 12-17). Then wives and husbands, children and parents (vv. 18-21). Stops before the words to slaves (v. 22) | appointed alternative (principal) |
| 5b | `second-reading-colossians-short` | Segunda lectura, shorter form: Col 3, 12-17 | As 5a, ending before the household instruction. **Attested only by the two national calendars**, which cite the English Lectionary. Neither the 1981 *Ordo* nor the Spanish page has it. The key keeps the two languages' inventories parallel; the documents may not offer it as a form of the Spanish *Leccionario* | conditional: only where the Lectionary in use prints it |
| 5c | `second-reading-hebrews` | Segunda lectura: Heb 11, 8. 11-12. 17-19; no. 17, Year B option | Three segments. Abraham goes out not knowing where (v. 8); a son past the age for it, and countless descendants (vv. 11-12); the offering of Isaac (vv. 17-19). Not read: vv. 9-10 and 13-16 | appointed alternative (*ad libitum*) |
| 6a | `acclamation-colossians` | Aclamación antes del Evangelio: Col 3, 15a. 16a; no. 17, principal set | Joins the first clause of each verse: *Pax Christi dominetur in cordibus vestris; verbum Christi habitet in vobis abundanter*. The Spanish page cites 15. 16 without letters | appointed alternative (principal) |
| 6b | `acclamation-hebrews` | Aclamación antes del Evangelio: Heb 1, 1-2; no. 17, Year B option | God spoke of old by the prophets and now by the Son. Ends at the Son, before the heir of all things. The *Ordo* leaves out *et multis modis*; the Spanish page keeps both expressions of manner. The *Ordo* gives the same verse on 1 January (no. 18) | appointed alternative (*ad libitum*) |
| 7a | `gospel-long` | Evangelio: Lc 2, 22-40; no. 17, Year B, *longior* | The presentation and its offering (22-24), Simeon and his canticle (25-32), his word to Mary (33-35), Anna (36-38), the return and the child's growth (39-40). Not read: the naming (21) and the finding in the Temple (41-52), Year C's Gospel | appointed alternative (longer form) |
| 7b | `gospel-short` | Evangelio: Lc 2, 22. 39-40; no. 17, Year B, *brevior* | The opening verse, the return and the growth. Omits Simeon and Anna | appointed alternative (shorter form) |
| 8 | `prayer-over-offerings` | Oración sobre las ofrendas *Hostiam tibi placationis offerimus*; owner | After the preparation of the gifts. Short conclusion | required |
| 9a | `preface-nativity-i` | Prefacio: *Praefatio I de Nativitate Domini*, *De Christo luce*; owner | Opens the Eucharistic Prayer. The formulary names no number; the three are equal options | appointed alternative |
| 9b | `preface-nativity-ii` | Prefacio: *Praefatio II*, *De restauratione universa in Incarnatione*; owner | As 9a | appointed alternative |
| 9c | `preface-nativity-iii` | Prefacio: *Praefatio III*, *De commercio in Incarnatione Verbi*; owner | As 9a | appointed alternative |
| 10 | `communicantes` | Proper *Communicantes*, *In Nativitate Domini et per octavam*, day form; owner | Inside Eucharistic Prayer I | conditional: only with Eucharistic Prayer I |
| 11 | `communion-antiphon` | Antífona de la Comunión *Deus noster in terris visus est*; Bar 3, 38; owner | At Communion. Adapted (owner, finding 1) | required |
| 12 | `prayer-after-communion` | Oración después de la Comunión *Quos caelestibus reficis sacramentis*; owner | Closes the Communion Rite. Short conclusion | required |

These are the handoff's twenty keys, in its order. There is no Sequence, proper
Offertory antiphon, second Collect or prayer over the people.

**The *Ordo*'s tituli and incipits.** *Praenotanda* 123 (artifact p. 49) says
that a titulus points to a reading's chief theme and, where needed, to the link
between readings.

| Reading | Titulus | Note |
| --- | --- | --- |
| Sirach | *Qui timet Dominum honorat parentes* | From 3, 8, a verse the reading omits |
| Colossians | *De vita domestica in Domino* | Not a quotation |
| Gospel, Year B | *Puer crescebat, plenus sapientia* | From 2, 40, which both forms read |
| Genesis | *Qui egreditur de visceribus tuis, ipsum habebis heredem* | 15, 4; present tense, where the *Nova Vulgata* has the future |
| Hebrews | *Fides Abrahae, Sarrae et Isaac* | Names Sarah among the believers |

**Relationship classes, preliminary.** *Praenotanda* 95 (printed p. XLI, artifact
p. 41, page image) says that on this Sunday the Gospel is of the infancy of
Jesus and the other readings of the virtues of domestic life. That is an
official account of the principal set and makes its readings `seasonal or
ritual`. It does not describe the optional sets, which the 1981 edition added.
The psalms are `responsorial` and the Alleluia verses `acclamatory`. A
`textual observation` may note that Genesis, Psalm 104 and Hebrews all name
Abraham. Any link between the readings and the Missal's prayers, which serve all
three years, is `source-grounded synthesis` or an `editorial or AI proposal`.

## Branches and other text-bearing parts

No local choice was supplied and none is inferred. Missal rubrics are those of
the owner. "IG" is the General Instruction, by number.

| Branch ID | Authority and trigger | Status | Places | Resolution |
| --- | --- | --- | --- | --- |
| `reading-set` | *Ordo* no. 17; *Praenotanda* 81 | appointed alternative | 3–6 | Unselected. Both sets are studied; no mixed set is composed |
| `colossians-shorter-form` | National calendars only (see 5b) | conditional | 5 | Not verified for any Spanish *Leccionario* |
| `gospel-length` | *Ordo* no. 17; *Praenotanda* 80 | appointed alternative | 7 | Unselected |
| `nativity-preface-choice` | Formulary rubric; Order of Mass nos. 35–37 | appointed alternative | 9 | Unselected |
| `eucharistic-prayer` | IG 364, 365 a–c. Prayer I is especially apt on days with a proper *Communicantes*, and on Sundays unless III is preferred; II may take another Preface; III is preferred on Sundays and feasts | permitted | 9, 10 | Unselected. Element 10 is said only with Prayer I |
| `eucharistic-prayer-iv` | IG 365 d: its Preface is fixed; for Masses with no Preface of their own and Sundays in Ordinary Time | not applicable | 9 | This Mass has appointed Prefaces |
| `entrance-or-communion-chant` | IG 48 and 87: the *Graduale Romanum* or *Simplex*, or another approved chant; without singing, the Missal's antiphon is recited | permitted | 1, 11 | Unselected. A claim about an antiphon's words holds only where it is used |
| `psalm-or-acclamation-chant` | IG 61 and 62 a. The *Ordo*'s common texts for Christmas Time are the response *Hodie vidimus gloriam tuam, Domine* (no. 173) and Ps 97, 1. 2-3ab. 3cd-4. 5-6 (no. 174), printed p. 97, artifact p. 151, page image | permitted | 4, 6 | Unselected. The Spanish *Leccionario*'s own common texts were not read |
| `offertory-chant` | IG 74 | permitted | preparation of the gifts | Unselected. The Missal prints no antiphon; that does not mean there is no chant |
| `sprinkling-rite` | IG 51: at times on Sundays, in place of the Penitential Act | ritual substitution | Introductory Rites | Unselected. It adds no proper of this Mass |
| `concluding-blessing` | Solemn blessings are at the priest's discretion (2002 Missal p. 370); this formulary prints no rubric for one | permitted | Concluding Rites | Unselected; not an element of this Mass |
| `other-mass-on-the-day` | IG 372 (Ritual Masses), 374 (grave need, by the diocesan bishop's mandate or permission), 375 (votive Masses) | permitted | whole Mass | The Latin lists in 372 and 374 do not name feasts of the Lord or Sundays of Christmas Time, so these Masses are not excluded by those lists. 375 confines votive Masses to weekdays in Ordinary Time. None is assumed |
| `december-30-occurrence` | Universal Norms 35 a; registry | not applicable | whole Mass | A Sunday falls within the octave |
| `local-proper-calendar` | Universal Norms 59–60 | conditional | whole Mass | A proper solemnity (place 4) would outrank this feast. None was supplied |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | Said, by the formulary's rubric; IG 53 | required |
| Creed | Said, because the feast falls on a Sunday; formulary rubric, IG 68 | required |
| Homily; Universal Prayer | No appointed text. A homily is required on Sundays at Mass with the people (IG 66) | not applicable |
| Colour | White (both calendars; IG 346 a) | required |
| Saint John, Apostle and Evangelist | Omitted in 2026; none of its texts enters this Mass | omitted |

## General Instruction states read

The rows above that cite IG rest on the Latin General Instruction in the 2002 Missal
artifact, which is bound (`source-bindings.toml`, first binding). The Holy See's Spanish *Ordenación General del
Misal Romano* was read beside it for comparison only, and no row rests on it
(<https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20030317_ordinamento-messale_sp.html>,
read 30 December 2026, 327,453 bytes, SHA-256
`df7b780f5df7ac17779cc98e083c2a2c678805b62e69106602a62d77cce788e8`; not
registered). Latin nos. read, with physical pages: 48 (p. 17), 51 and 53 (p.
18), 61 (p. 19), 62, 63, 66 and 68 (p. 20), 74 (p. 22), 87 (p. 24), 346 a (p.
52), 363–364 (p. 55), 365 (pp. 55–56), 372–373 (p. 56), 374 (pp. 56–57), 375–376 (p. 57).
On 31 December 2026 the research stage (iteration 2) fetched the Missal again, matched its
registered SHA-256, and read each of these numbers against the rows: the Latin supports them all.

**The United States text.** At context resolution it was not read in either language.
The research stage then read the Spanish of chapters II, VII and VIII in the registered
captures, which are bound (nos. 48, 51, 53, 61, 62, 66, 68, 74, 87, 363–365, 372–375);
[`propers/verified.md`](../propers/verified.md) says what it confirms. The rest of this
paragraph is the state at context resolution. The USCCB's pages for
chapters II, VII and VIII, in Spanish and in English, were each requested once
and answered HTTP 403. The United States adaptations, such as the four options
for the Entrance and Communion chants at 48 and 87 and the wider psalm options at
61, were therefore not verified then. The Spanish landing page did open and gives
Prot. n. 170/14 and the copyright notices.

## Spanish names used

From `src/sources/inventories/liturgical-terms-es-us-v1.toml`, with its recorded
state. Verified there: Antífona de entrada, Oración colecta, Primera lectura,
Salmo responsorial, Segunda lectura, Aclamación antes del Evangelio, Evangelio,
Oración sobre las ofrendas, Prefacio, Oración después de la Comunión, Homilía.
Unverified there: Antífona de la Comunión. It has no entry for the
*Communicantes*, so that text keeps its Latin name with a Spanish description.
The *Misal*'s Spanish titles for the three Nativity Prefaces were not read;
name them in Latin with a description.

Book abbreviations: Gn, Sal and Lc are verified there; Eclo, Si, Bar, Col and
Heb are recorded as unverified conventions. The Spanish page calls the first
reading's book *Sirácida*, the Torres Amat calls it *Eclesiástico*, and *Sir* is
not in the termbase. Cite *Eclo*, and say once that it is the book the
*Leccionario* names *Sirácida*.

## Rights state

- **Misal Romano.** Not printed or closely paraphrased on any surface
  (`liturgical-spanish-us-rights-v1.toml`). Orations, Prefaces and
  *Communicantes* appear by Latin incipit and Spanish description of what they
  ask or proclaim. No project translation of a prayer stands in their place.
  The Latin is limited to incipits and short identifying phrases
  (`postconciliar-latin-rights-v1.toml`).
- **Leccionario.** Its readings and psalms are not reproduced. Cite by no. 17
  and biblical locus, and link <https://bible.usccb.org/es/bible/lecturas/122726.cfm>.
  Never present the page's psalm as what every parish sings (`psalm_caution`).
- **No text for vocal prayer** is composed or translated.

## Torres Amat verse texts available

The study text is the Torres Amat Bible, Barcelona 1883–84
(`edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon`),
public domain. Label it as a study text and **not the text proclaimed at Mass**.
The seven tracked verse files matched their registered hashes. **Every appointed
verse is available; none is missing.** The transcription flattens the printing's
italics, so translators' additions read as Scripture. **None of this Mass's
verses is in the edition's scan-collation tables**, so each must be checked
against the page scan before it is printed.

"Spanish page" below reports sense only, for the places where the study text
could mislead a reader about what is proclaimed.

| Passage | Tracked file | Matters the documents must handle |
| --- | --- | --- |
| Eclo 3, 3-7. 14-17a | `26-eclesiastico` (`76f3e51f`) | V. 4 has «ama á Dios», as the Clementine; the *Nova Vulgata* and the Spanish page have honouring one's father, so an argument must not rest on the study text here. V. 15 speaks of the son's greater vigour, as the Spanish page does; the *Nova Vulgata* has "all the days of his life". V. 16 speaks of the mother's failings; the Spanish page has no mother there. V. 17 goes on past 17a, which in the *Nova Vulgata* is the first clause only (*et in iustitia aedificabitur tibi*). In the study text it ends at «edificio»: stop there and mark the cut. The Spanish page has no image of a house |
| Gn 15, 1-6; 21, 1-3 | `01-genesis` (`52830a88`) | 15, 1 can be heard as making God himself the reward; the Spanish page and the *Nova Vulgata* promise a very great reward. 15, 2 names Eliezer of Damascus; the Spanish page names no one. 21, 1 has «visitó»; the Spanish page has a verb of compassion. 21, 2 does not say whose old age; the *Nova Vulgata* says Abraham's |
| Sal 127 (128), 1-5 | `21-salmos` (`cf02dd5e`) | Plural in v. 1, as the *Ordo*'s response. «Cántico gradual» is the title and is not sung. V. 2 «oh justo» looks like an addition |
| Sal 104 (105), 1b-6. 8-9; 7a. 8a for the response | `21-salmos` | «Aleluya» is 1a and is not sung. V. 4 has «permaneced firmes»; the *Nova Vulgata* and the Spanish page have the Lord's power. V. 6 makes the descendants the servants; the Spanish page makes Abraham the servant |
| Col 3, 12-21 | `58-colosenses` (`c6b18194`) | V. 12 «modestia», where the Greek virtue is gentleness (*mansuetudinem* in the *Nova Vulgata*). V. 15 «triunfe», after *exsultet*; the *Nova Vulgata*, the *Ordo*'s acclamation and the Spanish page have peace ruling. Apparent additions in vv. 15-17 and 21. V. 18 needs the study's comment, not a softened quotation |
| Heb 11, 8. 11-12. 17-19 | `65-hebreos` (`88555682`) | V. 8 explains Abraham's name. V. 11 has Sarah as the one who believes, as the Clementine and the Spanish page; the *Nova Vulgata* sets Sarah's barrenness apart between dashes and leaves the believer to be Abraham. V. 17 opens «Por la fe de Abraham, cuando fué probada su fidelidad»: odd syntax, so check the scan. V. 19 ends with an expanded phrase for *in parabolam* |
| Heb 1, 1-2 | `65-hebreos` | V. 2 adds «Jesu-Christo» and runs past the acclamation's end |
| Lc 2, 22-40 | `49-lucas` (`4892c304`) | V. 22 has the purification of the mother; the *Nova Vulgata* and the *Ordo*'s incipit have "their" purification, and the Spanish page names Mary's. V. 25 adds «ó la venida del Mesías». V. 35 makes the contradiction itself the sword, which is an interpretation; the Spanish page puts the revealing of hearts before the sword and keeps the word for soul. V. 37 takes eighty-four as Anna's age, as the Spanish page does. V. 38 has the redemption of Israel; the *Nova Vulgata* has Jerusalem |
| Antiphon sources: Lc 2, 15-16; Bar 3, 36. 38 | `49-lucas`; `30-baruc` (`e5db5f75`) | Both antiphons are adapted (owner, finding 1). A verse may stand beside each as its source, never as the antiphon's text |

## Lawful study-text routes

- **Scripture:** the Torres Amat, with the standing notice at its first use and
  in the scope appendix, partial verses shown as partial and omissions marked.
- **Adapted texts:** the two antiphons, both responses, the two Alleluia verses
  and the tituli. Give Latin and description; compose no Spanish to stand for
  them.
- **Latin comparison:** the tracked Clementine Vulgate (public domain) for full
  comparison; the *Nova Vulgata* (restricted) in short phrases only.
- **Prayers of the Missal:** Latin incipit and Spanish description, cited to the
  owner.
- **Other authors:** a published Spanish translation first, else the study's own
  labelled rendering from the original language, recorded in
  `research/renderings.toml`. Never from an English translation.

## Sources read for this resolution

All on 30 December 2026; nothing fetched is retained in the repository.

- **Fetched whole and matched to registered hashes:** the 2002 Missal, the 2008
  *Notitiae* issue, the 1981 *Ordo* scan, both national calendars, the
  publisher's sample of the Spanish *Misal*, and the *Nova Vulgata* pages of
  Genesis, Psalms, Ecclesiasticus, Baruch, Luke, Colossians and Hebrews.
- **Tracked files, re-hashed:** the seven Torres Amat verse files. The tracked
  Clementine verse files were read at the same loci.
- **Fetched, not registered in the state read:** the USCCB Spanish readings page,
  the Spanish landing page of the General Instruction, and the Holy See's Spanish
  General Instruction.
- **Repository records:** the stable registry, this edition-locale's registry,
  the Spanish and Latin rights records, the termbase, the production plan, and
  the finding-aid entry `holy-family` in
  `src/sources/calendars/postconciliar/propers.yaml`, which agrees with the
  *Ordo* on the two Year B sets.

## Remaining verification for research

- **Torres Amat.** Collate every verse above with the page scan, including the
  italics, first of all Heb 11, 17 and the additions noted above.
- **Registrations and bindings.** Decide the state of the Spanish readings page
  to bind, and compare the registered text of 15 December with it; the title
  passage for this feast (done at source registration). The Holy See's Spanish General
  Instruction needs no registration, since no row rests on it. Register
  the *Ordo* pages, Missal pages and norms used here where they lack passages.
- **The shorter Colossians.** Whether any Spanish *Leccionario* lawfully used in
  the United States prints 3, 12-17. Until a witness is found, the documents say
  that the national calendars list it and the Spanish page does not.
- **The printed Mexican *Leccionario*** was not inspected: its number for the
  day, its common psalms, and its agreement with the web page are unverified.
- **The United States General Instruction** at nos. 48, 61, 87, 365, 372 and
  374. Done since: read in the registered captures (see *General Instruction states
  read*).
- **Missal prayers.** Early witnesses, through the owner's open list. The
  Spanish altar book stays uncollated while it is not held.
- **Texts to compare in Hebrew and Greek:** Sirach 3 (three textual forms),
  Genesis 15:1-2, Psalm 105:4 and 6, Hebrews 11:11, Luke 2:22, 35, 37 and 38.
- **Files still to be made:** `research/scope.md`, `research/interpretations.md`,
  the source records, `research/chronology-inputs.toml` (twenty keys, with the
  owner as `shared_owner`), `propers/verified.md`, `instance/manifest.md` and
  `research/review-dependencies.toml`. The last must name the owner, this
  registry directory, the two rights records and the termbase.
