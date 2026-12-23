# Celebration context and complete appointed inventory

First resolved on 16 December 2026 for the `proper-study` v22 production of
this new Claude postconciliar leaf, run `d970b2ffa223b599`, seeded at commit
`833c623ec62c468d3a28093e13252e653609cd28`, by `claude-opus-5-5`. That run ended
unfinished after its first research review.

Resolved again on 23 December 2026 for the v23 production, run
`58f4a59d93749888`, seeded at commit
`81414be0951a4ed6344517e23035ef869cfa700e`, by `claude-opus-5-6` in a fresh
Claude Code harness subagent. No research handoff was supplied. This stage
opened the witnesses again and checked the earlier record against them. What
follows is the corrected record; the corrections are listed next.

Every authority was read for this feast. No other provider's leaf, shared
owner, production record or release record was opened, and nothing here comes
from the 1962 calendar, Missal or propers. This record settles what is studied.
Research collates the sources and may correct it from evidence.

## Corrections of 23 December 2026

1. **Psalm 105 as the United States Lectionary prints it.** The heading cites
   vv. 1–2, 3–4, 5–6, 8–9, as the *Ordo* does, but the third strophe printed
   beneath it is vv. 6–7. The assembly therefore hears v. 7 whole and does not
   hear v. 5. The earlier record said the reverse. See row 4b and *Boundary
   checks*.
2. **The titulus of the Year B first reading** is *Qui egreditur*, present
   tense, in the *Ordo*. The earlier record printed *egredietur*, which is the
   verb of Genesis 15:4.
3. **The shorter Colossians** now has a source: both national calendars state
   that their citations are those of the 1998/2001 United States Lectionary,
   and a compiler who compared the editions records the short form as new there.
4. **Further differences between the study translation and the proclaimed
   text** are added to *Boundary checks*: Sirach 3:4 and 3:16 (Vulgate),
   Genesis 21:2, Psalm 105:4, Luke 2:38 and Hebrews 11:19.
5. **Six places, not four,** carry closed alternatives.
6. **Build edge, calendar index and registrations** are restated as they now
   stand on the repository's current `main`.

Research had renamed the two Alleluia keys on 16 December, from
`gospel-acclamation-*` to `acclamation-colossians` and `acclamation-hebrews`,
because the chronology tool reads every key beginning `gospel` as a Gospel.
Those keys stand.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S06`, Holy Family of Jesus, Mary, and Joseph; keys `PC-S06-A`, `PC-S06-B`, `PC-S06-C`, all at Lectionary no. 17; separately listed December 30 occurrence keys `PC-S06-A-O-DECEMBER-30`, `PC-S06-B-O-DECEMBER-30`, `PC-S06-C-O-DECEMBER-30` |
| Formula key and slug | `PC-S06-B`; the slug is the stem plus `-year-b`. The registry's occurrence rule is "Sunday occurring from December 26 through December 31; if none occurs, December 30". A Sunday falls in that span this year, so the December 30 key does not apply (branch `december-30-occurrence`). The common-versus-Year-B readings, the shorter Colossians, the two Gospel lengths and the three Prefaces are branches inside this one target, never further keys |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S06-B`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S06-B` with the Octave's adjacent-day note, both added on 16 December 2026 and noted in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it. The dispositions row was amended on 23 December for the Psalm 105 text |
| Canonical Missal owner | [The Holy Family of Jesus, Mary and Joseph](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md), at the registry-fixed path, opened on 16 December 2026 and shared with Years A and C and the December 30 occurrences. It alone carries the formulary's witnesses, locators, variation check and rights disposition; this record cites it |
| Build edge | The root `Makefile` discovers every postconciliar leaf and asks the registered-target resolver (`registered_target`) for its owner, so no hand-written rule is needed. On 23 December 2026 the resolver returned the owner above for this identity, and `make -n -p PROVIDER=claude` listed the leaf in `POSTCONCILIAR_LEAVES`, with its owner prerequisite left to that resolver. The rule attaches it to the study, `-synthesis` and `-homily` PDFs once those entrypoints exist. The leaf also declares the owner in `research/review-dependencies.toml` |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition (1998/2001), Volume I, no. 17; based on the *Ordo lectionum Missae*, editio typica altera (1981) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below; *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027 |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied |
| Language | The approved United States English governs the celebration. This production is not to print it or paraphrase it closely: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Prefaces and the *Communicantes* by Latin incipit and description. The approved English of the readings was read on the official page of the date, to check boundaries and sense, and the approved English of the two antiphons in the ICEL excerpt the owner cites; none of either is retained. The approved English of the orations, Prefaces and *Communicantes* has not been read, so no description in the records has been compared with it |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md` (the line for this exact identity, under the maintainer's request of that day for Claude's Christmas studies). The plan's reference-only scope authorizes no target, so this leaf is not reference-only |
| Requested study cycle | Year B, stated by the identity |
| Cycle appointed on the date | Year B. 27 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2`. The requested and appointed cycles coincide. The principal readings of no. 17 serve every year; only the Gospel and the optional Year B set are proper to Year B |
| Homily audience | Adult parish assembly |

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml` carries
this Mass as `holy-family`. Its Year B citations and reading paths agree with
the *Ordo* read below, and its two antiphon locators with the Missal. It keeps
the *Ordo*'s Psalm 104:5–6 and does not know the United States text's
difference; it carries no shorter Colossians; it says itself that neither
antiphon was read when it was written; and it holds Preface I while stating that
II and III are also permitted. It is a lead; this record controls.

## Occurrence on 27 December 2026

**Computation (finding aid only).** Run on 16 December 2026 and again, with the
same result, on 23 December. `tools/tpt
calendar-days day --calendar postconciliar --date 2026-12-27 --json` returns two
candidates, `holy-family` (temporal, by Universal Norms 6) and
`saint-john-apostle-evangelist` (fixed date, Feast); season Christmas, Sunday
cycle B, weekday cycle I, liturgical year 2027, nothing unresolved.
`tools/tpt calendar-rubrics day` for the same date returns `holy-family` as the
settled winner at place 5, a feast of the Lord, and Saint John at place 7 as
displaced and omitted under Universal Norms 60.

**Precedence.** Read in the Latin printed in the registered 2002 Missal
artifact. *Normae universales* no. 3 (physical p. 64): the celebration of a
Sunday begins on the evening before. No. 5 (pp. 64–65): the Sunday yields only
to solemnities and feasts of the Lord. No. 6 a (p. 65): on the Sunday within the
Octave of the Nativity the feast of the Holy Family is kept, one of four named
exceptions to the rule that the Sunday takes no perpetual assignment. No. 35
(p. 67): the Octave of the Nativity has the Holy Family on the Sunday within
the Octave or, failing one, on 30 December (a); Saint Stephen on 26 December
(b); Saint John, Apostle and Evangelist, on 27 December (c); the Holy Innocents
on 28 December (d); 29–31 December as days within the Octave (e); and the
solemnity of Mary, Mother of God, on 1 January (f). No. 59 (pp. 70–71): feasts
of the Lord inscribed in the General Calendar at place 5; Sundays of Christmas
Time at place 6; feasts of saints at place 7; days within the Octave at
place 9. No. 60 (p. 71): the higher place is celebrated, and the other
celebrations are omitted that year. The *Calendarium Romanum generale* (p. 81)
inscribes Saint John on 27 December as a feast and prints, below the December
list, the Holy Family on the Sunday within the Octave or on 30 December. The
formulary stands on pp. 107–108 (owner). Saint John's feast is therefore
omitted in 2026, without commemoration or transfer.

**Dated official witnesses.**

| Witness | Identity and check (fresh copies, 23 December 2026) | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 13 (PDF p. 15), text layer: 27, SUN, The Holy Family of Jesus, Mary and Joseph, white, Feast; Sir 3:2-6, 12-14 / Col 3:12-21 or 3:12-17 / Lk 2:22-40 or 2:22, 39-40, "or, in Year B", Gn 15:1-6; 21:1-3 / Heb 11:8, 11-12, 17-19 / Lk 2:22-40 or 2:22, 39-40; (17); Pss Prop. No other celebration that day. Its table on printed p. 5 (PDF p. 7) gives Year B from 29 November 2026 to 21 November 2027. The note below that table says that all its citations and Lectionary numbers are from the United States Lectionary, second typical edition (1998/2001), and its Supplement (2017) |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; matched SHA-256 `4bd9add0…` and 839,777 bytes. Restricted; not retained | Printed p. 47 (PDF p. 49), text layer: the same entry, word for word in its citations. The same note on its source stands on printed p. 5 (PDF p. 7) |
| USCCB readings page for 27 December 2026, `https://bible.usccb.org/bible/readings/122726.cfm` | `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2026-12-27.lectionary-17-02d10071`. The page read on 23 December, put through the extraction that record prescribes, reproduced its 8,953 bytes and SHA-256 exactly; the raw state of 16 December (`…lectionary-17-html-e1be67ee`) had done the same. The readings shown have not changed between 14 and 23 December. Restricted; no wording retained | The Holy Family of Jesus, Mary and Joseph; Lectionary 17. Reading 1: Sirach 3:2-6, 12-14, or Genesis 15:1-6; 21:1-3. Responsorial Psalm: Psalm 128:1-2, 3, 4-5, response (cf. 1), or Psalm 105:1-2, 3-4, 5-6, 8-9, response (7a, 8a). Reading 2: Colossians 3:12-21, or 3:12-17, or Hebrews 11:8, 11-12, 17-19. Alleluia: Colossians 3:15a, 16a, or Hebrews 1:1-2. Gospel: Luke 2:22-40, or 2:22, 39-40. Each text was read against its heading. All agree except Psalm 105, whose third strophe is vv. 6–7 under a heading that says 5–6 |

Computation and the dated witnesses agree on celebration, cycle, number and
citations. Nothing fails closed. The calendars print two complete reading sets
and omit the psalms and Alleluia verses; the readings page prints the
alternatives unit by unit, with "or", and states no pairing. The printed United
States Lectionary volume was not inspected. Felix Just's tables compare it with
the *Ordo* and with the 1970 United States edition. They are a private
compiler's index, used only as a second witness to what the volume prints. They
say that the two *ad libitum* sets and the shorter Colossians are new in the
1998 edition, and that at no. 17, Year B, its psalm reference is correct but its
text "prints vv. 6-7 in the 3rd strophe".

**The days around it.** An evening Mass on Saturday 26 December that
anticipates the Sunday uses this formulary and these readings (Norms no. 3); it
is not a Vigil form. On the days of the Octave the calendars give: Saturday
26 December, Saint Stephen, feast, no. 696; Monday 28 December, the Holy
Innocents, feast, no. 698, whose first reading is 1 John 1:5–2:2; Tuesday 29 to
Thursday 31 December, the fifth to seventh days within the Octave, nos. 202–204,
whose Gospels on 29 and 30 December are Luke 2:22-35 and 2:36-40, the two halves
of this Sunday's longer Gospel after its opening verse; Friday 1 January 2027,
the Solemnity of Mary, the Holy Mother of God, no. 18. Saint John's readings,
no. 697 (1 John 1:1-4, as the 2027 calendar gives them for 27 December 2027,
printed p. 48), are not read in 2026. Weekday particulars are in the
occurrence record.

## Appointed inventory

Twelve ritual places carry the elements below: eleven always occupied, one
(the *Communicantes*) only with Eucharistic Prayer I. Six places (first reading,
psalm, second reading, Alleluia, Gospel and Preface) carry closed
alternatives, and each alternative text has its own key, so the inventory has
twenty keys. Missal elements are cited to the owner. Lectionary boundaries were
read in the witnesses above and in the *Ordo lectionum Missae* (1981), no. 17,
printed pp. 13–14, artifact pp. 67–68, in page images (130 dpi, with the Year B
set again at 260 dpi), of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading on
23 December 2026). The *Ordo* prints its psalms in Vulgate numbering, Ps 127 and
Ps 104; the United States witnesses cite them as Psalms 128 and 105. It cites
Sirach in the Vulgate numbering with the Greek in parentheses: *Sir 3, 3-7.
14-17a (gr. 2-6. 12-14)*. The United States witnesses use the Greek numbers.

No. 17 is headed *Dominica infra octavam Nativitatis* / *Sanctae Familiae Iesu,
Mariae, Ioseph*. It prints one principal set (first reading, psalm, second
reading, Alleluia) for every year, a Gospel for each of Years A, B and C, and
then, under *Ad libitum, pro anno B:*, a complete second set of first reading,
psalm, second reading and Alleluia, with the Gospel *Ut supra pro anno B*. (A
like set *pro anno C* follows on p. 14.)

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Venerunt pastores festinantes*, Luke 2:16; owner | Introductory Rites. The shepherds' finding of Mary, Joseph and the Infant in the manger. The Latin and the ICEL excerpt print it without *Cf.*, though it supplies *pastores* from v. 15 (owner, finding 1) | required |
| 2 | `collect` | *Deus, qui praeclara nobis sanctae Familiae*; owner | Concludes the Introductory Rites, after the Gloria. Long conclusion | required |
| 3a | `first-reading-sirach` | Sirach 3:2–6, 12–14 (Vulgate 3:3–7, 14–17a); no. 17, principal set | First reading, in two segments. God has set the father's honour over his children and confirmed the mother's authority; honouring father and mother atones for sins, stores up treasure, brings joy in one's own children, a hearing in prayer and long life (Greek 3:2–6). Then: support your father in old age and do not grieve him; if his mind fails, be patient; kindness to a father will not be forgotten but will stand for you against your sins (Greek 3:12–14). Not read: the greeting to the children (Vulgate 3:1–2), the verse the *Ordo* takes for its titulus (Vulgate 3:8, see *Tituli*), the blessing and curse of parents and the glory of a man from his father's honour (Vulgate 3:9–13), and the close of v. 17 onward | appointed alternative |
| 3b | `first-reading-genesis` | Genesis 15:1–6; 21:1–3; no. 17, Year B set | First reading, in two segments. The word of the Lord comes to Abram in a vision and promises him protection and a great reward; Abram's complaint that he is childless and his servant will be his heir; the promise of an heir from his own body and of offspring like the stars; Abram believed, and it was reckoned to him as righteousness (15:1–6). Then the Lord visits Sarah as he promised; she conceives and bears a son in Abraham's old age, at the time God had said; Abraham names him Isaac (21:1–3). Not read: the covenant between the pieces (15:7–21), Hagar and Ishmael and everything to 20:18, Isaac's circumcision and Sarah's laughter (21:4–7) | appointed alternative |
| 4a | `responsorial-psalm-128` | Psalm 128 (127):1–2, 3, 4–5, response cf. v. 1; no. 17, principal set | After the first reading. The whole psalm except its last verse: blessed the one who fears the Lord and walks in his ways; he eats the labour of his hands; his wife a fruitful vine within his house, his children like olive shoots around his table; so the man who fears the Lord is blessed; may the Lord bless him from Sion and may he see Jerusalem's good all his days. Not sung: v. 6, his children's children and peace on Israel, and the title. The response is the plural *Beati omnes qui timent Dominum, qui ambulant in viis eius*; the *Nova Vulgata*'s v. 1 is singular | appointed alternative |
| 4b | `responsorial-psalm-105` | Psalm 105 (104), response vv. 7a, 8a; no. 17, Year B set. Cited as vv. 1–2 (*Ordo* 1b–2), 3–4, 5–6, 8–9 in the *Ordo* and in the United States heading. Sung in the United States as vv. 1–2, 3–4, 6–7, 8–9 | After the first reading. Four strophes: give thanks and make his deeds known; glory in his holy name, seek the Lord and his face; you offspring of Abraham his servant, sons of Jacob his chosen, he is the Lord our God and his judgments are in all the earth; he remembers his covenant for ever, made with Abraham, his oath to Isaac. Not sung in the United States text: v. 5, the call to remember his wonders, which the citation and the *Ordo* include. Under the *Ordo*'s own verses it is v. 7 that is heard only in the response. Not sung under either: the Vulgate title *Alleluia* (hence *Ordo* 1b) and the history from v. 10 onward. Response: *Ipse Dominus Deus noster, memor fuit in saeculum testamenti sui*, joining v. 7a to v. 8a | appointed alternative |
| 5a | `second-reading-colossians` | Colossians 3:12–21; no. 17, principal set, longer form | Second reading. Put on, as God's chosen, holy and beloved, compassion, kindness, humility, meekness and patience; bear with and forgive one another as the Lord forgave you; over all, love, the bond of perfection; let the peace of Christ rule in your hearts and the word of Christ dwell in you richly, with psalms, hymns and spiritual songs; do everything in the name of the Lord Jesus, giving thanks (vv. 12–17). Then the household instruction: wives be subject to husbands, husbands love wives, children obey parents, fathers do not provoke children (vv. 18–21). Not read: vv. 22–25, to slaves and masters, and 4:1 | appointed alternative |
| 5b | `second-reading-colossians-short` | Colossians 3:12–17; United States Lectionary no. 17, principal set, shorter form | As 5a, ending before the household instruction. The 1981 *Ordo* prints Colossians 3:12–21 only; this shorter form stands in both United States calendars, which take their citations from the 1998/2001 Lectionary, and on the readings page. Just's comparison records it as a new optional form of that edition | appointed alternative |
| 5c | `second-reading-hebrews` | Hebrews 11:8, 11–12, 17–19; no. 17, Year B set | Second reading, in three segments. By faith Abraham obeyed the call to go out, not knowing where he was going (v. 8); by faith the power to conceive offspring was received beyond the age for it, though Sarah was barren, because the one who promised was held faithful, and from one man, as good as dead, came descendants as many as the stars and the sand (vv. 11–12; the Latin texts differ on whether Abraham or Sarah is the subject); by faith Abraham, tested, offered Isaac, his only son, the son of the promise, reasoning that God could raise even from the dead, and so received him back as a figure (vv. 17–19). Not read: the tents and the city with foundations (vv. 9–10), those who died in faith as strangers seeking a homeland (vv. 13–16), and the faith of Isaac, Jacob and Joseph (v. 20 onward). The subject of v. 11 differs between the Latin texts (*Boundary checks*) | appointed alternative |
| 6a | `acclamation-colossians` | Alleluia with Colossians 3:15a, 16a; no. 17, principal set | Before the Gospel. *Pax Christi dominetur in cordibus vestris; verbum Christi habitet in vobis abundanter*. Joins the first clause of v. 15 to the first of v. 16 | appointed alternative |
| 6b | `acclamation-hebrews` | Alleluia with Hebrews 1:1–2; no. 17, Year B set | Before the Gospel. *Multifariam olim Deus locutus patribus in prophetis, in novissimis his diebus locutus est nobis in Filio*. It omits the *Nova Vulgata*'s *et multis modis* and stops at *in Filio*, before the heir of all things. The *Ordo* prints the same verse as the Alleluia of 1 January (no. 18) | appointed alternative |
| 7a | `gospel-long` | Luke 2:22–40; no. 17, Year B, longer form (*longior*) | Gospel. When the days of purification were completed, the parents bring Jesus to Jerusalem to present him to the Lord, as the law prescribes for every firstborn male, and to offer a pair of turtledoves or two young pigeons (vv. 22–24); Simeon, righteous and devout, awaiting Israel's consolation, to whom the Spirit had revealed that he would see the Lord's Christ, takes the child in his arms and blesses God, who now releases him in peace because he has seen the salvation prepared for all peoples, the nations and Israel (vv. 25–32); the father and mother marvel; Simeon blesses them and tells Mary that the child is set for the fall and rise of many and a sign contradicted, and a sword will pierce her own soul (vv. 33–35); Anna the prophetess, a widow of great age, gives thanks and speaks of him to all awaiting Jerusalem's redemption (vv. 36–38); having fulfilled the law, they return to Nazareth, and the child grows strong, filled with wisdom, and God's favour is upon him (vv. 39–40). Not read: the circumcision and naming (v. 21), the finding in the Temple (vv. 41–52), which is Year C's Gospel | appointed alternative |
| 7b | `gospel-short` | Luke 2:22, 39–40; no. 17, Year B, shorter form (*brevior*) | Gospel. The presentation's opening verse, then the return to Nazareth and the child's growth. Omits the law's prescriptions, Simeon and Anna (vv. 23–38) | appointed alternative |
| 8 | `prayer-over-offerings` | *Hostiam tibi placationis offerimus*; owner | Liturgy of the Eucharist; short conclusion. Names the intercession of the Virgin Mother of God and blessed Joseph | required |
| 9a | `preface-nativity-i` | Preface I of the Nativity of the Lord, *De Christo luce*; owner | Opens the Eucharistic Prayer. The formulary names *Praefatio de Nativitate* without choosing; Order of Mass nos. 35–37 (2002 artifact pp. 312–315) assign all three to Masses within the Octave | appointed alternative |
| 9b | `preface-nativity-ii` | Preface II of the Nativity of the Lord, *De restauratione universa in Incarnatione*; owner | As 9a | appointed alternative |
| 9c | `preface-nativity-iii` | Preface III of the Nativity of the Lord, *De commercio in Incarnatione Verbi*; owner | As 9a | appointed alternative |
| 10 | `communicantes` | Proper *Communicantes*, *In Nativitate Domini et per octavam*, day form; owner | Within Eucharistic Prayer I only, in place of the ordinary *Communicantes*. The day form, *et diem sacratissimum celebrantes, quo*, is directed until the Octave Day inclusive (rubric after each Nativity Preface) | conditional |
| 11 | `communion-antiphon` | *Deus noster in terris visus est*, Baruch 3:38; owner | At Communion. One antiphon only. Printed without *Cf.*, though *Deus noster* replaces *Post haec* (owner, finding 2) | required |
| 12 | `prayer-after-communion` | *Quos caelestibus reficis sacramentis*; owner | Concludes the Communion Rite. Addressed to the *clementissime Pater*; short conclusion | required |

The formulary prints no Offertory antiphon, Sequence, prayer over the people or
solemn blessing. No. 17 prints no further form of any reading. The *Ordo*'s
rubric for 30 December, when only one reading precedes the Gospel, does not
apply on this date.

**Reading sets.** The *Ordo*'s two sets are closed paths: principal 3a, 4a,
5a, 6a with the Year B Gospel; Year B 3b, 4b, 5c, 6b with the same Gospel. The
national calendars print them as two complete sets (the second "or, in Year
B"), with 5b as an option inside the first. Neither the *Ordo* at no. 17 nor
*Praenotanda* nos. 79–81 (artifact pp. 36–37, optical text layer only), which
govern choices among offered texts, says whether one unit of one set may be
taken with units of the other; the readings page lists the units with "or" and
states no pairing. This record therefore treats the two sets as alternatives
and does not compose a mixed set. Either Gospel length goes with either set.

**Boundary checks.** The tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`) and Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
were read on 23 December 2026 at every appointed verse with its neighbours:
Ecclesiasticus 3:1–18; Genesis 15:1–6 and 21:1–8; Psalms 127 whole and 104:1–11;
Colossians 3:12–21; Hebrews 1:1–2 and 11:8–19; Luke 2:15–16 and 21–42; Baruch
3:36–38. The *Nova Vulgata* was read at the same loci in the seven registered
states listed under *Sources read*. All three number every appointed verse as
the *Ordo* does; the Douay–Rheims and Clementine Ecclesiasticus is in the
Vulgate numbering, so the Lectionary's Sirach 3:2–6, 12–14 is their 3:3–7,
14–17a. "Proclaimed" below means the United States text on the readings page of
the date. Where the study translation departs from it, say so at the verse. The
King James Version was not read.

- *Sirach 3.* The Clementine and *Nova Vulgata* agree in numbering; the
  *Ordo*'s incipit *Deus honoravit patrem in filiis* is v. 3 in both. The *Nova
  Vulgata* reads *mater sine honore* at v. 13, the Clementine *pater*; v. 13 is
  not read.
- *Sirach 3:4 and 3:16 (Vulgate; Lectionary 3:3 and 3:14).* At v. 4 the
  Clementine has *Qui diligit Deum*, "He that loveth God" in the Douay–Rheims;
  the *Nova Vulgata* has *Qui honorat patrem*, and the proclaimed text follows
  it. At v. 16 the Clementine has *pro peccato matris restituetur tibi bonum*,
  "for the sin of thy mother"; the *Nova Vulgata* has *nam pro peccatis ipsa
  plantabitur*, and the proclaimed text makes kindness to a father what is
  planted against one's own sins. Row 3a gives the proclaimed sense.
- *Sirach 3:17.* The reading ends at 17a, *et in iustitia aedificabitur tibi*.
  What follows, the day of tribulation and the sins that melt like ice, is
  outside the reading in the *Ordo* and in the proclaimed text.
- *Genesis 21:2.* The Clementine has *in senectute sua*, Sarah's old age, and the
  Douay–Rheims "her old age"; the *Nova Vulgata* has *peperit Abrahae filium in
  senectute eius*, and the proclaimed text likewise speaks of Abraham's.
- *Psalm 128 (127):1.* The Clementine includes the title *Canticum graduum* in
  v. 1; the Douay–Rheims does not. The response's plural is the Clementine's;
  the *Nova Vulgata* has *Beatus omnis, qui timet … qui ambulat*.
- *Psalm 105 (104):5–7.* The proclaimed third strophe is vv. 6–7, under a
  heading that cites 5–6. The readings page shows it, and Just's comparison
  reports it of the printed 1998 volume. A study text set beside the proclaimed
  psalm needs v. 7 whole and must mark v. 5 as cited but not sung. An argument
  may rest on v. 7b ("his judgments are in all the earth") as heard; none may
  rest on v. 5 as heard in the United States.
- *Psalm 105 (104):4.* The Clementine has *confirmamini*, "be strengthened" in
  the Douay–Rheims; the *Nova Vulgata* has *potentiam eius*, and the proclaimed
  text likewise has the Lord's strength as what is sought.
- *Psalm 105 (104):1, 9.* The Clementine and the *Nova Vulgata* open v. 1 with
  *Alleluia*, which the *Ordo*'s "1b" excludes. At v. 9 the Clementine has *ad
  Abraham*, the *Nova Vulgata* *cum Abraham*.
- *Luke 2:22.* The Clementine reads *purgationis ejus*, whence "her
  purification" in the Douay–Rheims; the *Nova Vulgata*, the *Ordo*'s incipit
  and the United States text have the plural, "their". The *Ordo*'s incipit
  also names *Iesum parentes eius* where the verse has *illum*. Say at the verse
  that the study translation's "her" is not the proclaimed sense.
- *Luke 2:33 and 40.* All three Latin texts and the Douay–Rheims have "his
  father and mother" at v. 33. At v. 40 the Clementine and Douay–Rheims have the
  grace of God "in him", the *Nova Vulgata* *super illum* and the United States
  text "upon him".
- *Luke 2:38.* The Clementine has *redemptionem Israel*, whence "the redemption
  of Israel" in the Douay–Rheims; the *Nova Vulgata* has *redemptionem
  Ierusalem*, and the proclaimed text names Jerusalem. Row 7a gives the
  proclaimed sense.
- *Colossians 3:15.* The Clementine has *pax Christi exsultet*, whence
  "rejoice" in the Douay–Rheims; the *Nova Vulgata*, the *Ordo*'s Alleluia verse
  and the United States text have *dominetur*, "control" or "rule". Say so at
  the verse and at the Alleluia.
- *Hebrews 11:11.* The Clementine and Douay–Rheims make Sarah the subject who
  received strength to conceive; the *Nova Vulgata* sets *et ipsa Sara sterilis*
  between dashes, leaving Abraham the subject, and the United States text has
  Abraham as subject with Sarah's barrenness as a parenthesis. Say so at the
  verse.
- *Hebrews 11:19.* The Clementine has *in parabolam accepit*, "received him for
  a parable" in the Douay–Rheims; the *Nova Vulgata* has *in parabola
  reportavit*, and the proclaimed text speaks of a symbol.
- *Hebrews 1:1–2.* For the Alleluia's abridgment see row 6b. The Clementine
  reads *multisque modis … novissime, diebus istis*.
- *Luke 2:16 and Baruch 3:38.* For the antiphons' Latin against the Clementine
  and *Nova Vulgata* see the owner, findings 1 and 2. The *Nova Vulgata*'s
  Baruch 3:38 has the feminine (*visa est … conversata est*), with wisdom as
  subject; the Douay–Rheims follows the Clementine's masculine, "he was seen".

**Relationship classes, preliminary.** The *Ordo*'s *Praenotanda* control. No.
95 (artifact pp. 40–41, page image of p. 41): on the Sunday within the Octave,
for the feast of the Holy Family, the Gospel concerns the infancy of Jesus and
the other readings the virtues of domestic life. The decree of 21 January 1981
(artifact p. 9, printed p. IX, page image), item 5: for the Holy Family,
Baptism, Ascension and Pentecost, readings *ad libitum* were added so that the
biblical texts of those celebrations, distributed across Years A, B and C in
the Sunday Lectionary, would be complete. All the readings are therefore
`seasonal or ritual`, and none is `semi-continuous`. The psalms are
`responsorial` and the verses `acclamatory` (GIRM 61–62). The decree gives the
Year B set's purpose, not a design linking its texts to one another or to the
Gospel; whether and how the set was chosen is for research. These are
`textual observation`s: the Year B set's first reading, psalm and second reading
all name Abraham, and Genesis and Hebrews name Sarah and Isaac; the Entrance
antiphon is Luke 2:16, from the same chapter as the Gospel, and names Mary and
Joseph; Luke calls Mary and Joseph *parentes* (v. 27) and "his father and
mother" (v. 33); Psalm 128's household and Colossians' household instruction
stand beside Sirach's duties to father and mother; Hebrews 1:1–2 and Baruch
3:38 both speak of God's coming among men. The Missal's texts are shared by all
three cycles, so every connection between them and the Year B readings is
`source-grounded synthesis` or an `editorial or AI proposal`.

**The *Ordo*'s tituli.** *Praenotanda* no. 123 (artifact p. 49, optical text
layer only) says a titulus is chosen, usually from the text's own words, to
show its reading's chief theme and, where needed, the link between the
readings of one Mass. No. 17 prints:

| Reading | Titulus | Source of the words |
| --- | --- | --- |
| Lectio I, principal | « *Qui timet Dominum honorat parentes* » | Sirach 3:8 in the Clementine and *Nova Vulgata* numbering, a verse outside the reading as the *Ordo* bounds it. Its place in the Greek numbering was not checked |
| Lectio II, principal | *De vita domestica in Domino* | Editorial heading, not the text's words |
| Evangelium, Year B | « *Puer crescebat, plenus sapientia* » | Luke 2:40, abridged |
| Lectio I, Year B | « *Qui egreditur de visceribus tuis, ipsum habebis heredem* » | Genesis 15:4 in the *Nova Vulgata*'s words, with the present *egreditur* for its future *egredietur*. The Clementine has *qui egredietur de utero tuo* |
| Lectio II, Year B | *Fides Abrahae, Sarrae et Isaac* | Editorial heading |

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `principal-reading-set` | *Ordo* no. 17 (artifact p. 67); both national calendars; readings page | appointed alternative | 3, 4, 5, 6 | Unselected. Sirach, Psalm 128, Colossians (either form) and the Colossians Alleluia. Studied in full |
| `year-b-reading-set` | *Ordo* no. 17, *Ad libitum, pro anno B*; decree of 1981, item 5; both national calendars ("or, in Year B") | appointed alternative | 3, 4, 5, 6 | Unselected. Genesis, Psalm 105 (with the United States text's vv. 6–7 where the citation has 5–6), Hebrews 11 and the Hebrews 1 Alleluia. Studied in full. Not to be narrated with the principal set as one enactment |
| `colossians-length` | Both national calendars and the readings page (3:12–21 or 3:12–17), from the 1998/2001 United States Lectionary; not in the 1981 *Ordo* | appointed alternative | 5 | Unselected, within `principal-reading-set` only. The shorter form omits the household instruction |
| `gospel-length` | *Ordo* no. 17: *longior* or *brevior* | appointed alternative | 7 | Unselected, with either reading set. The shorter form omits Simeon and Anna |
| `nativity-preface-choice` | The formulary's *Praefatio de Nativitate, pp. 520-522*; Order of Mass nos. 35–37 | appointed alternative | 9 | Unselected among I, II and III; all three are studied. No argument may rest on one Preface as this day's text |
| `roman-canon-communicantes` | The formulary's last rubric and the rubric after each Nativity Preface; GIRM 365 a | conditional | 10 and the Eucharistic Prayer | Said only if Eucharistic Prayer I is chosen, in the day form. Coupled with the next branch |
| `eucharistic-prayer-with-appointed-preface` | GIRM 365 a–c | permitted | 9, 10 and the Eucharistic Prayer | Unselected among I, II and III. No. 365 a calls Prayer I especially suited to days with a proper *Communicantes* and to Sundays, unless Prayer III is preferred for pastoral reasons; c prefers Prayer III on Sundays and festive days; b lets Prayer II take another Preface. Whether Prayer II's own Preface could replace the appointed one is not settled here and not assumed |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | Neither condition is met |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87, four options for each chant | permitted | 1, 11 | Unselected. The Missal antiphons are studied. A sung substitute replaces the antiphon's text at that celebration |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62; *Ordo* nos. 173–174 (printed p. 97, artifact p. 151, page image) | permitted | 4, 6 | Unselected. The common Christmas response is *Hodie vidimus gloriam tuam, Domine*; the common psalm is Psalm 98 (97):1, 2–3ab, 3cd–4, 5–6 with response v. 3c. Where one is sung, neither appointed psalm is heard |
| `offertory-chant` | GIRM 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon |
| `sprinkling-rite` | GIRM 51 | ritual substitution | Introductory Rites | Unselected; it adds no proper of this formulary |
| `concluding-blessing-form` | Opening rubric of the *Benedictiones sollemnes* (2002 artifact p. 370): *ad libitum sacerdotis* | permitted | Concluding Rites | Unselected. The formulary appoints no solemn blessing or prayer over the people, unlike the Masses of the Nativity; any such text is the celebrant's choice and is not studied as part of this formulary |
| `december-30-occurrence` | Formulary heading; Norms 35 a; *Ordo* no. 17's rubric (artifact p. 68); registry key `PC-S06-B-O-DECEMBER-30` | not applicable | whole Mass | A Sunday falls within the Octave in 2026, so the feast is not kept on 30 December and the one-reading arrangement does not arise |
| `saint-john-feast` | Norms 35 c, 59, 60 | omitted | whole Mass | The feast of Saint John (place 7) loses to the Holy Family (place 5) and is omitted in 2026, without commemoration or transfer |
| `ritual-or-various-needs-mass` | GIRM 372 and 374 | conditional | whole Mass | Neither list of excluded days names a feast of the Lord or a Sunday of Christmas Time. No. 372 also defers to the ritual books, which were not read; no. 374 requires the diocesan bishop's direction or permission. No such condition was supplied; none is applied, and no such Mass is studied |
| `local-proper-calendar` | Norms 59, 60 | conditional | whole Mass | No local calendar was supplied. By the table, a proper solemnity (place 4) stands above this feast (place 5); whether one falls on this Sunday anywhere is a local resolution and none is applied |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Dicitur Gloria in excelsis*; GIRM 53 (Sundays outside Advent and Lent, and feasts) | required |
| Creed | *Quando hoc festum celebratur die dominica, dicitur Credo*; GIRM 68 | required |
| Homily; Universal Prayer | Authored or locally composed; GIRM 66 requires the homily | not applicable |
| Sequence; solemn blessing | None appointed | not applicable |

Colour is white, by GIRM 346 a and both national calendars; the formulary
prints no colour rubric.

## General Instruction states read

The loci were read on 16 December 2026 in the registered Internet Archive
captures; each response's decompressed bytes matched the registered hash and
length before reading. On 23 December the captures of chapters VII and VIII were
fetched again, matched and read again at the same loci. The Archive answered the
address of the chapter II capture with a later one, of 4 December 2026 (110,622
bytes, SHA-256
`5636017bac910b65d2b29ab530626d81135ccccb5a21488440a44d48be1614d8`). Its text at
every chapter II locus below bears out what this record says; the registered
capture remains the control.

| Chapter | Registered capture read | Loci |
| --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79`, 108,769 bytes | 48, 51, 53, 61, 62, 63, 66, 68, 74, 87 |
| VII | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f`, 58,095 bytes | 363, 364, 365 a–d |
| VIII | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9`, 53,258 bytes | 372, 373, 374, 375 |

No. 346 a was read in the Latin of the 2002 Missal (p. 52).

## Lawful study-text routes

- **Scripture.** The Douay–Rheims (Challoner) as registered above, labelled as a
  study translation and not the proclaimed text, with the standing notice of
  `guidance/liturgy/postconciliar-propers.md`. Give Sirach as Ecclesiasticus
  3:3–7, 14–17a in the Douay–Rheims, stating that the Lectionary numbers it 3:2–6,
  12–14; give the psalms as Psalm 128 (127) and Psalm 105 (104), whose verse
  numbers need no conversion in the Douay–Rheims. Show the omissions in every
  reading and psalm as omissions. Where the study translation differs from the
  proclaimed sense (Luke 2:22 "her purification"; Colossians 3:15 "rejoice";
  Hebrews 11:11 Sarah as subject; and Sirach 3:4 and 3:16, Genesis 21:2, Psalm
  105:4, Luke 2:38 and Hebrews 11:19, under *Boundary checks*), say so at the
  verse. Print Psalm 105 with vv. 5 and 7 both given, v. 5 marked as cited but
  not sung in the United States text. Quote only the bound Challoner text.
- **Adapted texts.** Both antiphons and the first psalm's response alter their
  sources, and both Alleluia verses cut theirs. Douay–Rheims verses may stand
  beside them as identified sources, with the differences stated, and never as
  the antiphon, response or verse itself. No English is composed for them.
- **Latin comparison.** The Clementine Vulgate, public domain; it is not the
  Missal's or the Lectionary's Latin.
- **Orations, Prefaces and *Communicantes*.** Latin incipit and original
  description, cited to the owner. The description says, in the editor's own
  words and keyed to the Latin, what the prayer asks or proclaims; it is not an
  English rendering of the prayer's clauses (`guidance/liturgy/postconciliar-propers.md`,
  *Published text and English*). A short Latin phrase may be quoted where the
  argument turns on it. The provenance inventory records no public-domain Latin
  route for the three orations (owner, *Rights*).
- **Approved English.** Not to be reproduced or closely paraphrased. The
  orations', Prefaces' and *Communicantes*' approved English has not been read,
  so this record cannot say that a description differs from it; where a
  reviewer reports a coincidence, the description is rewritten from the Latin.
  The controlling rights records are named by the owner.

## Sources read for this resolution

The library's records were read before anything was fetched.

**23 December 2026.** Fetched whole into ignored scratch space and matched to
their registered hashes and lengths before reading:

- both national calendars (text layer);
- the 2002 Missal
  (`artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`),
  text layer at pp. 52, 64–65, 67, 70–71, 81, 107–108, 312–315, 349, 370 and
  685–686, with a literal search of the whole file for the formulary's texts;
- the 1981 *Ordo*, page images at artifact pp. 9, 41, 67, 68 and 151, optical
  text layer (a discovery aid only) at pp. 36–37 and 49;
- the *Notitiae* issue
  (`artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174`),
  text layer at artifact pp. 52 and 54;
- the ICEL Antiphonary excerpt
  (`artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf`),
  artifact p. 21;
- the General Instruction captures of chapters VII and VIII;
- the *Nova Vulgata* states of Sirach (`…liber-ecclesiasticus-8b4dc581`), Genesis
  (`…liber-genesis-c7a864d1`), the Psalms (`…liber-psalmorum-e508ed1c`),
  Colossians (`…epistula-ad-colossenses-377d2812`), Hebrews
  (`…epistula-ad-hebraeos-35c3de46`), Luke (`…evangelium-secundum-lucam-e87c89af`)
  and Baruch (`…liber-baruch-b09e9ca6`);
- Felix Just's table of the Christmas readings in the 1998 United States
  Lectionary
  (`artifact.felix-just.lectionary-for-mass-christmas.2026-12-16-web.catholic-resources-html-505ff05a`,
  15,443 bytes).

The readings page was matched through its registered extraction, as stated above.
The resolution of 16 December had also read the Missal's pp. 107–108 in page
images, its text at pp. 80 and 103–106, and the *Ordo*'s p. 40; those were not
opened again.

The four states listed for registration on 16 December are now registered: the
readings page (`…lectionary-17-html-e1be67ee`) and the *Nova Vulgata* Sirach,
Colossians and Hebrews. Two states read on 23 December are not in the library:

| Source | State of 23 December 2026 |
| --- | --- |
| Felix Just, *Main Differences between the 1970 USA Edition and the 1998 USA Edition of the Lectionary for Mass*, `https://catholic-resources.org/Lectionary/Differences-USA1970-1998.htm` | 45,516 bytes, SHA-256 `53ec590d11c277c31458b83c0de6a699cecab2d993a52eb4dc0cde8f7cb672bc`; read at the notes on new optional readings and shorter forms and at the table of discrepancies between the 1981 *Ordo* and the 1998 edition, no. 17B. The page's footer gives 1 December 2026 as its last update. The registered Christmas table links to it for its note on Psalm 105. For registration, metadata only |
| General Instruction, chapter II, Internet Archive capture of 4 December 2026 | The bytes and hash given under *General Instruction states read*. Read only as a check on the registered capture; no conclusion rests on it alone |

Nothing fetched is retained in the repository. No printing of the United States
English altar book or Lectionary was read.

## What remains for research

- **Missal texts.** The early sources of the Collect, the two other orations and
  both antiphons, and the relation of the Prayer over the Offerings and Prayer
  after Communion to their forms in the Mass *Pro familia* (owner, finding 3 and
  *Outstanding*). The three Nativity Prefaces and the *Communicantes* belong to
  the Order of Mass and serve the whole Octave; their history is research's
  only where a claim needs it.
- **Psalm 105 in the leaf's other records.** `instance/manifest.md`,
  `propers/verified.md` (row 4b and finding 3), `research/scope.md` and
  `research/chronology-inputs.toml` still say or imply that v. 5 is sung and v. 7
  is not. Correct them to row 4b, and check every use of the psalm in
  `research/interpretations.md`. Augustine's comment on v. 7b, already read,
  belongs to a verse the assembly hears.
- **Texts that carry weight.** Sirach 3 in its Greek and Latin forms and
  numbering, including where the *Ordo*'s titulus (Vulgate 3:8) stands in the
  Greek; Psalm 128's omitted v. 6; Psalm 105's unsung v. 5 and its continuation
  through Jacob; Genesis 15:7–21 and 21:4–7 against the verses read; Hebrews
  11:11's subject and the omitted vv. 9–10 and 13–16; Colossians 3:18–21 and the
  shorter form's omission of it; Luke 2:22's "their" and "her", 2:35's sword
  and the omitted 2:21 and 2:41–52; Baruch 3:38's subject in Greek and Latin and
  its patristic reading.
- **The printed United States Lectionary.** The calendars' own note and Just's
  comparison place the shorter Colossians and the Psalm 105 text in the 1998
  edition. The volume itself, or a confirmation record, would settle both
  directly and would give any stated reason for the short form.
- **The Year B set.** Whether anything beyond the 1981 decree's item 5 explains
  its choice and its relation to the Luke Gospel.
- **The three findings of the first research review.** They are recorded in
  `evaluations/blocking-findings-v1.toml` and remained unrepaired on 23 December:
  *Notitiae* 44 and the ICEL Antiphonary have no binding, disposition or declared
  dependency, though the owner's conclusions rest on both (RES-001); nothing in
  the leaf names 1 Paralipomenon 16 for Psalm 105 (RES-002); and the third
  reading's table credits the first reading with "the day of tribulation", which
  is 3:17b and unread (RES-003). For RES-002 this stage read 1 Paralipomenon
  16:7–24 in the Clementine and Douay–Rheims: David makes Asaph and his brethren
  the leaders of praise "in that day", and vv. 8–22 give the matter of Psalm
  104:1–15, with "seed of Israel" at v. 13 where the psalm has "seed of
  Abraham".
- **Chronology.** The shared corpus moved after 16 December, and the leaf's
  generated `research/chronology.toml` no longer matches it; correct the inputs
  first, then regenerate the record and its annotations and table. The inputs for
  the generated Scriptural Date and Location page come from the edition's
  verified appointments and keep both reading sets, the shorter Colossians and
  both Gospel lengths as alternatives.
- **Records of the first run.** `instance/manifest.md`, `propers/verified.md` and
  `research/review-dependencies.toml` exist and the last declares the owner and
  the registry records; bring all three up to this record. In particular
  `propers/verified.md` still says that three *Nova Vulgata* states await
  registration, `instance/manifest.md` that four places carry alternatives, and
  `research/interpretations.md` prints the Genesis titulus with *egredietur*.
- **Registration.** Just's comparison page above, and anything read in research,
  as metadata only, with their bindings. Source records registered on both sides
  of the merge now stand in `main`'s version, and at least one fingerprint in
  `research/source-bindings.toml` no longer matches its record.
