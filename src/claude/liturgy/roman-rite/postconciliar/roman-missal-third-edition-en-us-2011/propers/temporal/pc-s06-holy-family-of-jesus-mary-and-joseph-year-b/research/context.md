# Celebration context and complete appointed inventory

Resolved on 16 December 2026 for the `proper-study` v22 production of this new
Claude postconciliar leaf, run `d970b2ffa223b599`, seeded at commit
`833c623ec62c468d3a28093e13252e653609cd28`, by `claude-opus-5-5` in a fresh
Claude Code harness subagent. This is the leaf's first resolution. No research
handoff was supplied.

The form of this record follows the Claude records for the Sundays of Advent in
this same edition. Every authority was read for this feast, and no conclusion
rests on those leaves. No other provider's leaf, shared owner, production record
or release record was opened, and nothing here comes from the 1962 calendar,
Missal or propers. This record settles what is studied. Research collates the
sources and may correct it from evidence.

**Correction by research, 16 December 2026 (iteration 0).** The two Alleluia
keys of rows 6a and 6b were `gospel-acclamation-colossians` and
`gospel-acclamation-hebrews`. The chronology tool reads every key beginning
`gospel` as a Gospel and refuses one it does not list, so the keys are now
`acclamation-colossians` and `acclamation-hebrews`, here and in every record of
the leaf. Nothing else in this record was changed; research checked its
boundary statements and found them exact.

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-b`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`: parent `PC-S06`, Holy Family of Jesus, Mary, and Joseph; keys `PC-S06-A`, `PC-S06-B`, `PC-S06-C`, all at Lectionary no. 17; separately listed December 30 occurrence keys `PC-S06-A-O-DECEMBER-30`, `PC-S06-B-O-DECEMBER-30`, `PC-S06-C-O-DECEMBER-30` |
| Formula key and slug | `PC-S06-B`; the slug is the stem plus `-year-b`. The registry's occurrence rule is "Sunday occurring from December 26 through December 31; if none occurs, December 30". A Sunday falls in that span this year, so the December 30 key does not apply (branch `december-30-occurrence`). The common-versus-Year-B readings, the shorter Colossians, the two Gospel lengths and the three Prefaces are branches inside this one target, never further keys |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), row `PC-S06-B`, and [2026 occurrences](../../../registry/occurrences-2026.md), row `PC-S06-B` with the Octave's adjacent-day note, both added at this resolution and noted in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it |
| Canonical Missal owner | [The Holy Family of Jesus, Mary and Joseph](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md), at the registry-fixed path, opened at this resolution and shared with Years A and C and the December 30 occurrences. It alone carries the formulary's witnesses, locators, variation check and rights disposition; this record cites it |
| Build edge | Declared in the collection Makefile against `$(POSTCONCILIAR_US_ROOT)` for this identity's study, `-synthesis` and `-homily` PDFs. On 16 December 2026 `make -n -p PROVIDER=claude` resolved all three to the owner above. No Makefile change is needed |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, Volume I, no. 17; based on the *Ordo lectionum Missae*, editio typica altera (1981) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below; *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2026 and for 2027 |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied |
| Language | The approved United States English governs the celebration. This production is not to print it or paraphrase it closely: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Prefaces and the *Communicantes* by Latin incipit and description. The approved English of the two antiphons was seen in the ICEL excerpt the owner cites; none of it is retained. The approved English of the orations, Prefaces and *Communicantes* has not been read, so no description in the records has been compared with it |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md` (the line for this exact identity, under the maintainer's request of that day for Claude's Christmas studies). The plan's reference-only scope authorizes no target, so this leaf is not reference-only |
| Requested study cycle | Year B, stated by the identity |
| Cycle appointed on the date | Year B. 27 December 2026 falls in the liturgical year that began on 29 November 2026 and ends in 2027; `2027 mod 3 = 2`. The requested and appointed cycles coincide. The principal readings of no. 17 serve every year; only the Gospel and the optional Year B set are proper to Year B |
| Homily audience | Adult parish assembly |

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml` carries
this Mass as `holy-family`. Its Year B citations, its principal and Year B
reading paths, and its two antiphon locators agree with the sources read below.
It says itself that neither antiphon was read when it was written, and it gives
the Preface as Nativity I only, where the formulary leaves I, II and III open.
It is a lead; this record controls.

## Occurrence on 27 December 2026

**Computation (finding aid only).** Run on 16 December 2026. `tools/tpt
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
place 9. No. 60 (pp. 71–72): the higher place is celebrated, and the other
celebrations are omitted that year. The *Calendarium Romanum generale* (p. 81)
inscribes Saint John on 27 December as a feast and prints, below the December
list, the Holy Family on the Sunday within the Octave or on 30 December. The
formulary stands on pp. 107–108 (owner). Saint John's feast is therefore
omitted in 2026, without commemoration or transfer.

**Dated official witnesses.**

| Witness | Identity and check (16 December 2026) | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; a fresh copy matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 13 (PDF p. 15), text layer: 27, SUN, The Holy Family of Jesus, Mary and Joseph, white, Feast; Sir 3:2-6, 12-14 / Col 3:12-21 or 3:12-17 / Lk 2:22-40 or 2:22, 39-40, "or, in Year B", Gn 15:1-6; 21:1-3 / Heb 11:8, 11-12, 17-19 / Lk 2:22-40 or 2:22, 39-40; (17); Pss Prop. No other celebration that day. Its table on printed p. 5 (PDF p. 7) gives Year B from 29 November 2026 to 21 November 2027 |
| USCCB *Liturgical Calendar* 2026 | `…2026.usccb-pdf-4bd9add0`; a fresh copy matched SHA-256 `4bd9add0…` and 839,777 bytes. Restricted; not retained | Printed p. 47 (PDF p. 49), text layer: the same entry, word for word in its citations |
| USCCB readings page for 27 December 2026, `https://bible.usccb.org/bible/readings/122726.cfm` | Direct request, HTTP 200, 62,806 bytes, SHA-256 `e1be67ee8a4453bafae6b2c11e75b5ad4cfe51febab7c8c826767e49c3770584`, hashed before reading. A state of 14 December 2026 is registered as `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-14-page-for-2026-12-27.lectionary-17-02d10071` with a normalized-text hash; this stage's extraction did not reproduce that hash, so no byte identity is claimed and the raw state is listed for registration under *Sources read*. Restricted; no wording retained | The Holy Family of Jesus, Mary and Joseph; Lectionary 17. Reading 1: Sirach 3:2-6, 12-14, or Genesis 15:1-6; 21:1-3. Responsorial Psalm: Psalm 128:1-2, 3, 4-5, response (cf. 1), or Psalm 105:1-2, 3-4, 5-6, 8-9, response (7a, 8a). Reading 2: Colossians 3:12-21, or 3:12-17, or Hebrews 11:8, 11-12, 17-19. Alleluia: Colossians 3:15a, 16a, or Hebrews 1:1-2. Gospel: Luke 2:22-40, or 2:22, 39-40 |

Computation and the dated witnesses agree on celebration, cycle, number and
boundaries. Nothing fails closed. The calendars print two complete reading sets
and omit the psalms and Alleluia verses; the readings page prints the
alternatives unit by unit, with "or", and states no pairing. The printed United
States Lectionary volume was not inspected.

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
(the *Communicantes*) only with Eucharistic Prayer I. Four places carry closed
alternatives, and each alternative text has its own key, so the inventory has
twenty keys. Missal elements are cited to the owner. Lectionary boundaries were
read in the witnesses above and in the *Ordo lectionum Missae* (1981), no. 17,
printed pp. 13–14, artifact pp. 67–68, in page images at 110 dpi, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading on
16 December 2026). The *Ordo* prints its psalms in Vulgate numbering, Ps 127 and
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
| 3b | `first-reading-genesis` | Genesis 15:1–6; 21:1–3; no. 17, Year B set | First reading, in two segments. The word of the Lord comes to Abram in a vision: fear not, I am your shield and reward; Abram's complaint that he is childless and his servant will be his heir; the promise of an heir from his own body and of offspring like the stars; Abram believed, and it was reckoned to him as righteousness (15:1–6). Then the Lord visits Sarah as he promised; she conceives and bears a son in Abraham's old age, at the time God had said; Abraham names him Isaac (21:1–3). Not read: the covenant between the pieces (15:7–21), Hagar and Ishmael and everything to 20:18, Isaac's circumcision and Sarah's laughter (21:4–7) | appointed alternative |
| 4a | `responsorial-psalm-128` | Psalm 128 (127):1–2, 3, 4–5, response cf. v. 1; no. 17, principal set | After the first reading. The whole psalm except its last verse: blessed the one who fears the Lord and walks in his ways; he eats the labour of his hands; his wife a fruitful vine within his house, his children like olive shoots around his table; so the man who fears the Lord is blessed; may the Lord bless him from Sion and may he see Jerusalem's good all his days. Not sung: v. 6, his children's children and peace on Israel, and the title. The response is the plural *Beati omnes qui timent Dominum, qui ambulant in viis eius*; the *Nova Vulgata*'s v. 1 is singular | appointed alternative |
| 4b | `responsorial-psalm-105` | Psalm 105 (104):1–2 (*Ordo* 1b–2), 3–4, 5–6, 8–9, response vv. 7a, 8a; no. 17, Year B set | After the first reading. Four strophes: give thanks and make his deeds known; glory in his holy name, seek the Lord and his face; remember his wonders, you offspring of Abraham his servant, sons of Jacob his chosen; he remembers his covenant for ever, made with Abraham, his oath to Isaac. Not sung: the Vulgate title *Alleluia* (hence *Ordo* 1b), v. 7 except in the response, and the history from v. 10 onward. Response: *Ipse Dominus Deus noster, memor fuit in saeculum testamenti sui*, joining v. 7a to v. 8a | appointed alternative |
| 5a | `second-reading-colossians` | Colossians 3:12–21; no. 17, principal set, longer form | Second reading. Put on, as God's chosen, holy and beloved, compassion, kindness, humility, meekness and patience; bear with and forgive one another as the Lord forgave you; over all, love, the bond of perfection; let the peace of Christ rule in your hearts and the word of Christ dwell in you richly, with psalms, hymns and spiritual songs; do everything in the name of the Lord Jesus, giving thanks (vv. 12–17). Then the household instruction: wives be subject to husbands, husbands love wives, children obey parents, fathers do not provoke children (vv. 18–21). Not read: vv. 22–25, to slaves and masters, and 4:1 | appointed alternative |
| 5b | `second-reading-colossians-short` | Colossians 3:12–17; United States Lectionary no. 17, principal set, shorter form | As 5a, ending before the household instruction. The 1981 *Ordo* prints Colossians 3:12–21 only; this shorter form stands in both United States calendars and on the readings page. Its source in the United States Lectionary is for research (*What remains*) | appointed alternative |
| 5c | `second-reading-hebrews` | Hebrews 11:8, 11–12, 17–19; no. 17, Year B set | Second reading, in three segments. By faith Abraham obeyed the call to go out, not knowing where he was going (v. 8); by faith the power to conceive offspring was received beyond the age for it, though Sarah was barren, because the one who promised was held faithful, and from one man, as good as dead, came descendants as many as the stars and the sand (vv. 11–12; the Latin texts differ on whether Abraham or Sarah is the subject); by faith Abraham, tested, offered Isaac, his only son, the son of the promise, reasoning that God could raise even from the dead, and so received him back as a figure (vv. 17–19). Not read: the tents and the city with foundations (vv. 9–10), those who died in faith as strangers seeking a homeland (vv. 13–16), and the faith of Isaac, Jacob and Joseph (v. 20 onward). The subject of v. 11 differs between the Latin texts (*Boundary checks*) | appointed alternative |
| 6a | `acclamation-colossians` | Alleluia with Colossians 3:15a, 16a; no. 17, principal set | Before the Gospel. *Pax Christi dominetur in cordibus vestris; verbum Christi habitet in vobis abundanter*. Joins the first clause of v. 15 to the first of v. 16 | appointed alternative |
| 6b | `acclamation-hebrews` | Alleluia with Hebrews 1:1–2; no. 17, Year B set | Before the Gospel. *Multifariam olim Deus locutus patribus in prophetis, in novissimis his diebus locutus est nobis in Filio*. It omits the *Nova Vulgata*'s *et multis modis* and stops at *in Filio*, before the heir of all things. The *Ordo* prints the same verse as the Alleluia of 1 January (no. 18) | appointed alternative |
| 7a | `gospel-long` | Luke 2:22–40; no. 17, Year B, longer form (*longior*) | Gospel. When the days of purification were completed, the parents bring Jesus to Jerusalem to present him to the Lord, as the law prescribes for every firstborn male, and to offer a pair of turtledoves or two young pigeons (vv. 22–24); Simeon, righteous and devout, awaiting Israel's consolation, to whom the Spirit had revealed that he would see the Lord's Christ, takes the child in his arms and blesses God: now you let your servant go in peace, for my eyes have seen your salvation, a light for revelation to the Gentiles and glory for Israel (vv. 25–32); the father and mother marvel; Simeon blesses them and tells Mary that the child is set for the fall and rise of many and a sign contradicted, and a sword will pierce her own soul (vv. 33–35); Anna the prophetess, a widow of great age, gives thanks and speaks of him to all awaiting Jerusalem's redemption (vv. 36–38); having fulfilled the law, they return to Nazareth, and the child grows strong, filled with wisdom, and God's favour is upon him (vv. 39–40). Not read: the circumcision and naming (v. 21), the finding in the Temple (vv. 41–52), which is Year C's Gospel | appointed alternative |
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
were read at Ecclesiasticus 3:2–3, 7–8, 13–14, 17–18; Psalms 127:1, 5–6 and
104:1, 7–10; Genesis 15:1, 6 and 21:1, 3; Colossians 3:12, 15–18, 21;
Hebrews 1:1–2 and 11:8, 11–12, 17, 19; Luke 2:16, 22, 33, 39–40; Baruch
3:37–38. The *Nova Vulgata* on the Holy See's site was read at Sirach 3, Psalms
127 (128):1–3 and 104 (105):1–9, Genesis 15:1–4 and 21:1–6, Colossians
3:14–16, Hebrews 1:1–3 and 11:8–19, Luke 2:16, 22, 33, 39–40 and Baruch
3:36–38. All three number every appointed verse as the *Ordo* does; the
Douay–Rheims and Clementine Ecclesiasticus is in the Vulgate numbering, so the
Lectionary's Sirach 3:2–6, 12–14 is their 3:3–7, 14–17a. The King James Version
was not read.

- *Sirach 3.* The Clementine and *Nova Vulgata* agree in numbering; the
  *Ordo*'s incipit *Deus honoravit patrem in filiis* is v. 3 in both. The *Nova
  Vulgata* reads *mater sine honore* at v. 13, the Clementine *pater*; v. 13 is
  not read.
- *Psalm 128 (127):1.* The Clementine includes the title *Canticum graduum* in
  v. 1; the Douay–Rheims does not. The response's plural is the Clementine's;
  the *Nova Vulgata* has *Beatus omnis, qui timet … qui ambulat*.
- *Psalm 105 (104):1, 9.* The Clementine opens v. 1 with *Alleluja*, which the
  *Ordo*'s "1b" excludes. At v. 9 the Clementine has *ad Abraham*, the *Nova
  Vulgata* *cum Abraham*.
- *Luke 2:22.* The Clementine reads *purgationis ejus*, whence "her
  purification" in the Douay–Rheims; the *Nova Vulgata*, the *Ordo*'s incipit
  and the United States text have the plural, "their". The *Ordo*'s incipit
  also names *Iesum parentes eius* where the verse has *illum*. Say at the verse
  that the study translation's "her" is not the proclaimed sense.
- *Luke 2:33 and 40.* All three Latin texts and the Douay–Rheims have "his
  father and mother" at v. 33. At v. 40 the Clementine and Douay–Rheims have the
  grace of God "in him", the *Nova Vulgata* *super illum* and the United States
  text "upon him".
- *Colossians 3:15.* The Clementine has *pax Christi exsultet*, whence
  "rejoice" in the Douay–Rheims; the *Nova Vulgata*, the *Ordo*'s Alleluia verse
  and the United States text have *dominetur*, "control" or "rule". Say so at
  the verse and at the Alleluia.
- *Hebrews 11:11.* The Clementine and Douay–Rheims make Sarah the subject who
  received strength to conceive; the *Nova Vulgata* sets *et ipsa Sara sterilis*
  between dashes, leaving Abraham the subject, and the United States text has
  Abraham as subject with Sarah's barrenness as a parenthesis. Say so at the
  verse.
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
| Lectio I, Year B | « *Qui egredietur de visceribus tuis, ipsum habebis heredem* » | Genesis 15:4 |
| Lectio II, Year B | *Fides Abrahae, Sarrae et Isaac* | Editorial heading |

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `principal-reading-set` | *Ordo* no. 17 (artifact p. 67); both national calendars; readings page | appointed alternative | 3, 4, 5, 6 | Unselected. Sirach, Psalm 128, Colossians (either form) and the Colossians Alleluia. Studied in full |
| `year-b-reading-set` | *Ordo* no. 17, *Ad libitum, pro anno B*; decree of 1981, item 5; both national calendars ("or, in Year B") | appointed alternative | 3, 4, 5, 6 | Unselected. Genesis, Psalm 105, Hebrews 11 and the Hebrews 1 Alleluia. Studied in full. Not to be narrated with the principal set as one enactment |
| `colossians-length` | Both national calendars and the readings page (3:12–21 or 3:12–17); not in the 1981 *Ordo* | appointed alternative | 5 | Unselected, within `principal-reading-set` only. The shorter form omits the household instruction |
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

The loci were read in the registered Internet Archive captures, fetched on
16 December 2026; each response's decompressed bytes matched the registered
hash and length before reading.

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
  Hebrews 11:11 Sarah as subject), say so at the verse. Quote only the bound
  Challoner text.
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

**16 December 2026.** Fetched whole into ignored scratch space and matched to
their registered hashes and lengths before reading: both national calendars,
the 2002 Missal
(`artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`;
read at pp. 52, 64–65, 67, 70–72, 80–81, 103–108, 312–315, 349, 370 and
685–686, in page images at pp. 107–108 and in the text layer elsewhere), the
1981 *Ordo* (page images at artifact pp. 9, 41, 67, 68 and 151; optical text
layer, a discovery aid only, at pp. 36–37, 40 and 49), the *Notitiae* issue
(`artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174`,
text layer at artifact pp. 52 and 54), the ICEL Antiphonary excerpt (artifact
p. 21), the three General Instruction captures, and the *Nova Vulgata* states
of Luke (`…evangelium-secundum-lucam-e87c89af`), Baruch
(`…liber-baruch-b09e9ca6`), Genesis (`…liber-genesis-c7a864d1`) and the Psalms
(`…liber-psalmorum-e508ed1c`). The tracked Clementine and Douay–Rheims were read
in the repository at the verses listed under *Boundary checks*.

States read on 16 December 2026 that the library does not hold, for
registration at the source-registration stage:

| Source | State of 16 December 2026 |
| --- | --- |
| USCCB readings page for 27 December 2026, `https://bible.usccb.org/bible/readings/122726.cfm` | Raw response 62,806 bytes, SHA-256 `e1be67ee8a4453bafae6b2c11e75b5ad4cfe51febab7c8c826767e49c3770584`. Its title, Lectionary number, unit headings, citations, response citations and "or" alternatives are those reported above. The registered state of 14 December (`…lectionary-17-02d10071`) is a normalized text whose hash this stage did not reproduce. Restricted; no wording retained |
| *Nova Vulgata*, Sirach, `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_ecclesiasticus_lt.html` | 171,549 bytes, SHA-256 `8b4dc5819d84e510a7153d386c43724498f0dd0e6e2e760722e6a20de2e8543b`; chapter 3 read |
| *Nova Vulgata*, Colossians, `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_epist-colossenses_lt.html` | 16,000 bytes, SHA-256 `377d2812ab9298e6005b26ee5415c0e31114f37a56082280476ff86c37f091c9`; 3:14–16 read |
| *Nova Vulgata*, Hebrews, `https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_epist-hebraeos_lt.html` | 42,204 bytes, SHA-256 `35c3de463524bb90d16c7d6df1ec0fea49199cea6e83cf247ced20edfb5201d9`; 1:1–3 and 11:8–19 read |

Nothing fetched is retained in the repository. No printing of the United States
English altar book or Lectionary was read.

## What remains for research

- **Missal texts.** The early sources of the Collect, the two other orations and
  both antiphons, and the relation of the Prayer over the Offerings and Prayer
  after Communion to their forms in the Mass *Pro familia* (owner, finding 3 and
  *Outstanding*). The three Nativity Prefaces and the *Communicantes* belong to
  the Order of Mass and serve the whole Octave; their history is research's
  only where a claim needs it.
- **Texts that carry weight.** Sirach 3 in its Greek and Latin forms and
  numbering, including where the *Ordo*'s titulus (Vulgate 3:8) stands in the
  Greek; Psalm 128's omitted v. 6; Psalm 105's omitted v. 7b and its continuation
  through Jacob; Genesis 15:7–21 and 21:4–7 against the verses read; Hebrews
  11:11's subject and the omitted vv. 9–10 and 13–16; Colossians 3:18–21 and the
  shorter form's omission of it; Luke 2:22's "their" and "her", 2:35's sword
  and the omitted 2:21 and 2:41–52; Baruch 3:38's subject in Greek and Latin and
  its patristic reading.
- **The shorter Colossians.** Its authority in the United States Lectionary is
  attested here only by the dated national witnesses; the printed Lectionary
  volume, its *Introduction* or a confirmation record would show its source.
- **The Year B set.** Whether anything beyond the 1981 decree's item 5 explains
  its choice and its relation to the Luke Gospel.
- **Chronology.** Inputs for the generated Scriptural Date and Location page
  from the edition's verified appointments, keeping both reading sets, the
  shorter Colossians and both Gospel lengths as alternatives.
- **Instance, audit and dependencies.** `instance/manifest.md`,
  `propers/verified.md` and `research/review-dependencies.toml`, which must
  declare the owner above and the registry records as source dependencies.
- **Registration.** The four unregistered states above, and any read in
  research, as metadata only, with their bindings.
