# Celebration context and complete appointed inventory

Checked for the `proper-study` v24 production of this Claude postconciliar
leaf, run `c3a7f3ae92330242`, on 23 December 2026 at commit
`3e73679d11e48be8cf0720b93dc8f890823ca5c9`, by `claude-opus-5-6` in a fresh
Claude Code harness subagent. The requested civil date, Friday 1 January 2027,
is still to come; the resolution is of that date.

The record was first written on 16 December 2026 by `claude-opus-5-5` for run
`0e0ad05fb611bf9b` (v22), and corrected earlier on 23 December by
`claude-opus-5-6` for run `cc0ceefc7f798c67` (v23). Neither run reached a
study. The second run's stage notes,
`workflows/handoffs/claude-christmas-propers-2026-12-23/s07.md`, are this run's
research handoff. They were read as leads only. For this run every controlling
witness named below was fetched or opened again, its bytes matched to the
registered hash where it has one, and the statements that rest on it checked;
the one exception is one state of General Instruction chapter II, noted where
it is listed. The celebration, the fourteen elements, their order, keys and
status, and the branch IDs stand. The next two sections list what changed.

This is the first leaf of this provider's edition for the Christmas Time parent
`PC-S07`. The form of this record and the names of its branch IDs follow this
provider's record for the Immaculate Conception in the same edition, which was
read for its layout only, and no conclusion rests on that leaf. No other
provider's leaf, shared owner, production record or release record of this
celebration was opened, and no other Claude Christmas leaf was sought. Nothing
here comes from the 1962 calendar, Missal or propers: the 1962 Octave of the
Nativity is another liturgical object and was not opened. This record settles
what is studied. Research collates the sources and may correct it from evidence.

## Corrections for this run

| Place | Before | Now |
| --- | --- | --- |
| Publication mode | Publication to main outside the authorization | The maintainer extended the decision to publication on `main` on 23 December 2026, once the run is accepted, its record archived and the deploy gates pass |
| 2027 national calendar, locus of 1 January | Printed p. 14 given as PDF p. 15 | PDF p. 16; the edition's 2027 occurrence record is corrected with it |
| Numbers 6:26 (boundary checks) | — | The United States text does not name the Lord's face in this verse, where the Douay–Rheims and both Latin texts do |
| `psalm-or-acclamation-chant-substitution` branch | The common psalms and responses only | GIRM 61's further options for the United States added |
| Study-text routes | No English route for the two Entrance antiphons | Each has a registered public-domain English in a historical hand missal |
| General Instruction, chapter II | The registered capture's address redirected to a later state | The address again serves the registered capture, and the nine loci were read there |
| What remains for research | Tasks the research and registration stages have since done | Only what is still open |

## Corrections made for the preceding run, 23 December 2026

| Place | Before | Now |
| --- | --- | --- |
| Psalm (inventory, order 4) | Four strophes | Three. The *Ordo* prints "2-3. 5. 6 et 8": vv. 6 and 8 are one strophe, as the national readings page sets them |
| `nativity-preface` branch, and the owner | The Nativity Prefaces' rubrics except every Mass that has its own Preface | They extend those Prefaces within the octave even to Masses that would otherwise have their own, and except only Masses with a proper Preface of the divine mysteries or Persons. The Marian Preface is said because this formulary's own rubric names it |
| `eucharistic-prayer-with-marian-preface` branch | GIRM 365 c given only as allowing any Preface | 365 c also prefers Prayer III on Sundays and festive days |
| Boundary checks | — | Three differences added between the Douay–Rheims and the proclaimed text: Galatians 4:4 "made", Psalm 67 (66):2 "and may he have mercy on us", Hebrews 1:1 |
| Dated witnesses | The readings page for 1 January 2027 could not be obtained; the 2026 page stood in | The 2027 page was read, and agrees with the *Ordo*, the national calendar and the 2026 page |
| Build edge | A Makefile edge requested | The Makefile no longer carries owner edges; the dependency is declared in the leaf's `research/review-dependencies.toml` |

## Identity, governing books and territory

| Field | Resolution |
| --- | --- |
| Canonical identity | `liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/propers/temporal/pc-s07-mary-holy-mother-of-god-abc`; calendar family `postconciliar`, path family `temporal` |
| Stable registry | `guidance/liturgy/postconciliar-propers-registry.md`, *Canonical Sunday-proper production order*: parent `PC-S07`, Mary, the Holy Mother of God; formula table: one target, `PC-S07-ABC`, Lectionary no. 18; *Weekday spillover*: fixed on 1 January, whether Sunday or weekday, reusing the same target |
| Formula key and slug | `PC-S07-ABC`; the slug is the stem plus `-abc`. The *Ordo lectionum Missae* gives the solemnity one set of readings, no. 18, with no cycle division, so the target is not cycle-dependent and the registry's fail-closed rule is not triggered. Every reading has one form, so the target has no reading branch. A weekday occurrence, as in 2027, changes no treated text and adds no key |
| Edition disposition | [Formula dispositions](../../../registry/formula-dispositions.md), *Evaluated targets*, row `PC-S07-ABC`, and [2027 occurrences](../../../registry/occurrences-2027.md), row `PC-S07-ABC`, both added on 16 December 2026 and noted in the registry [README](../../../registry/README.md). Adopted as the stable registry lists it. The edition had not assessed `PC-S07` before that date |
| Canonical Missal owner | [Mary, the Holy Mother of God](../../shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md), at the registry-fixed path `temporal/shared/formularies/pc-s07-mary-holy-mother-of-god/`, opened on 16 December 2026 and rechecked on 23 December. It alone carries the formulary's witnesses, locators, variation check and rights disposition; this record cites it |
| Owner dependency | Declared: [`review-dependencies.toml`](review-dependencies.toml) lists the owner's `verified.md` and the three edition registry records, and the document schema follows that file into the leaf's evidence closure. The hand-written owner edges that the Makefile once carried were removed for every formulary by commit `ff29e4d351` (16 December 2026), so there is no Makefile edge to add |
| Missal | *Roman Missal, Third Edition, for Use in the Dioceses of the United States of America*, English, implemented 27 November 2011; Latin base *Missale Romanum*, editio typica tertia (2002), in its *reimpressio emendata* (2008) |
| Lectionary | *Lectionary for Mass for Use in the Dioceses of the United States of America*, second typical edition, *Proper of Seasons*, Christmas Time, no. 18; based on the *Ordo lectionum Missae*, editio typica altera (1981) |
| Other controlling books | *General Instruction of the Roman Missal*, United States English edition, in the states listed below; *Normae universales* and *Calendarium Romanum generale* in the Latin printed in the 2002 Missal; the USCCB *Liturgical Calendar for the Dioceses of the United States of America* for 2027 |
| Territory | Dioceses of the United States of America, national calendar only. No diocesan, religious, parish, titular, dedication or patronal calendar was supplied, and none is applied |
| Language | The approved United States English governs the celebration. This production prints none of it: Scripture appears in the public-domain Douay–Rheims (Challoner) as a study translation; orations, Preface, insert and blessing by Latin incipit and description |
| Publication mode | Full three-document study under the postconciliar rights position, authorized for provider `claude` on 16 December 2026 by `guidance/liturgy/propers-production-plan.md`. On 23 December 2026 the maintainer extended the decision from preparation on the feature branch to publication on `main`, once the run is accepted, its record archived and the deploy gates pass. The plan's reference-only scope authorizes no target, so this leaf is not reference-only |
| Requested study cycle | `ABC`, stated by the identity: the formulary and readings serve every Sunday cycle alike |
| Cycle appointed on the date | 1 January 2027 falls in the liturgical year that began on 29 November 2026 and ends in November 2027, Sunday Year B (2027 calendar, cycles table, printed p. 5). No. 18 is the same in every year, so the requested coverage and the appointment coincide; the year's letter selects nothing here. The calendar's weekday Cycle I begins on 11 January 2027 and governs no reading of Christmas Time |
| Homily audience | Adult parish assembly |

The finding-aid index `src/sources/calendars/postconciliar/propers.yaml`
carries this Mass twice: as `mary-mother-of-god` (`registry: pc-s07`) in the
Christmas season, and as `mary-holy-mother-god` (`registry: pc-01-01`) among
the Marian dates. `src/sources/calendars/postconciliar/rubrics.yaml` folds the
second into the first, and the rubrics resolver reports it so. The index is a
lead; this record controls. Three points in it differ from the witnesses read
here. Both entries give the Preface embolism in its 2002 form, *Et te in
sollemnitate*, which the 2008 variation list replaces with *Et te in
maternitate* (owner, finding 4). The first entry's note on *Salve, sancta
Parens* calls it the alternative (*Vel*), where the Missal prints it first and
*Lux fulgebit* under *Vel:*. And neither entry lists the proper *Communicantes*
or the solemn blessing. The index is shared calendar data and is not edited
here; the three points still stood on 23 December and are reported in this
stage's result.

## Occurrence on 1 January 2027

**Computation (finding aid only).** `tools/tpt calendar-days day --calendar
postconciliar --date 2027-01-01 --json` returns the Solemnity of Mary, the
Holy Mother of God, from both index entries (temporal rule "1 January"; fixed
date, rank Solemnity); Christmas season, Sunday cycle B, liturgical year 2027,
nothing unresolved. `tools/tpt calendar-rubrics day` for the same date returns
the solemnity as said, at place 3 of the table, with the Marian index entry
folded into it, and no competitor. The first command was run again for this run.
The second was not, because its generated table is not built in this checkout;
the rows it rests on in `rubrics.yaml` were read and are unchanged. 1 January
2027 is a Friday.

**Precedence.** Read in the Latin printed in the registered 2002 Missal
artifact. *Normae universales* no. 12 (physical p. 65) extends the Nativity
over eight days, ordered by its own laws, and no. 35 (p. 67) orders that
octave: on 1 January, *in octava Nativitatis*, the solemnity of the holy Mother
of God is kept, in which the conferral of the most holy Name of Jesus is also
commemorated (35 f). The *Calendarium Romanum generale* (p. 72) inscribes
1 January *In octava Nativitatis*, *Sollemnitas sanctae Dei Genetricis Mariae*,
*Sollemnitas*. In the table of no. 59 (pp. 70–71) the solemnities of the Blessed
Virgin Mary inscribed in the General Calendar stand at place 3. No. 11 (p. 65)
gives a solemnity First Vespers on the preceding day and says that some
solemnities also have a Vigil Mass; this formulary has none (owner). The date
is fixed and no transfer arises.

**Dated official witnesses.**

| Witness | Identity and check (23 December 2026) | What it states |
| --- | --- | --- |
| USCCB *Liturgical Calendar* 2027 | `artifact.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.usccb-pdf-d7997b57`; a fresh copy matched SHA-256 `d7997b57…` and 662,348 bytes before reading. Restricted; not retained | Printed p. 14 (PDF p. 16), text layer: 1 January, Friday, Solemnity of Mary, the Holy Mother of God, *The Octave Day of the Nativity of the Lord*, white, Solemnity, [Holyday of Obligation]; Nm 6:22-27 / Gal 4:4-7 / Lk 2:16-21; (18); Pss Prop (the proper psalter of the Liturgy of the Hours, not the Mass psalm). The cycles table on printed p. 5 gives Year B from 29 November 2026 to 21 November 2027 |
| USCCB readings page for 1 January 2027, `https://bible.usccb.org/bible/readings/010127.cfm` | Requested directly on 23 December 2026: HTTP 200, decoded 54,907 bytes, SHA-256 `989e8097079b700f2e0ad82ae77103f8a14813bacc922ae2288e676d8b0b35f0`, hashed before reading. The site had answered the 16 December requests, and others on 23 December, with HTTP 403 and a challenge page, which was not circumvented; this was an ordinary request that it served. Registered the same day, after this reading, as `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-12-23-page-for-2027-01-01.lectionary-18-html-989e8097`. A text extraction made on 16 December is a separate record and was not read. Restricted; no wording retained | Solemnity of Mary, the Holy Mother of God, The Octave Day of the Nativity of the Lord; Lectionary 18; Numbers 6:22-27; Psalm 67:2-3, 5, 6, 8 with response (2a), in three strophes, vv. 2-3, v. 5, and vv. 6 and 8; Galatians 4:4-7; Alleluia Hebrews 1:1-2; Luke 2:16-21. One form of every unit, and no "Or" alternative |
| USCCB readings page for 1 January 2026, the same formulary a year earlier | `artifact.united-states-conference-of-catholic-bishops.daily-readings.2026-01-03-page-for-2026-01-01.lectionary-18-ca364e5d`, the Internet Archive replay of 3 January 2026; a fresh copy matched SHA-256 `ca364e5d…` and 60,668 decoded bytes. Not a witness of the 2027 occurrence. Restricted; no wording retained | The same heading, number, citations and readings as the 2027 page |

Computation and the dated calendar agree on celebration, rank, colour and
readings. Nothing fails closed. The calendar does not print the psalm or the
Alleluia verse; they rest on the *Ordo* and on the dated readings page.
The printed United States Lectionary volume was not inspected; the publisher's
sample the library identifies for Volume I has no page of no. 18.

**The obligation.** The 2027 calendar marks the day a holyday of obligation. Its
note 6 d (printed p. 7) records the abrogation of the obligation for All Saints
in 2027 because it falls on a Monday and says nothing of 1 January, which falls
on a Friday. Its note 4 (printed p. 6) records that in Hawaii Christmas and the
Immaculate Conception are the only holydays. The obligation adds no text. Where
it binds, it makes the homily required at every Mass with the people (GIRM 66).

**The days around it.** Thursday 31 December 2026 is the Seventh Day within the
Octave of the Nativity, no. 204, with the optional memorial of Saint Sylvester I
(2027 calendar printed p. 14). The solemnity's First Vespers fall on that
evening (*Normae universales* no. 11). Whether a parish celebrates Mass of the
solemnity that evening is a local schedule, not resolved here; the formulary
has no Vigil Mass, so no other text would be added. Saturday 2 January is the
Memorial of Saints Basil the Great and Gregory Nazianzen, no. 205, and Sunday
3 January the Epiphany of the Lord, no. 20, as the United States calendar
assigns it (printed p. 14). The General Calendar's optional memorial of the
Most Holy Name of Jesus on 3 January is therefore not kept in 2027. The Holy
Family was kept on Sunday 27 December 2026.

## Appointed inventory

Thirteen ritual places carry fourteen proper text-bearing elements: ten
required, two appointed alternatives at one place, one conditional and one
optional. The Gloria and the Creed, said by the formulary's rubrics, are Order
of Mass texts and are listed in the second table under *Branches*. Missal
elements are cited to the owner. Lectionary boundaries were read in the
witnesses above and in the *Ordo lectionum Missae* (1981), no. 18, printed
p. 14, artifact p. 68, in the page image at 150 dpi, read again on
23 December, of
`artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`
(fresh copy, SHA-256 `ed4bc14e…`, 21,487,058 bytes, matched before reading).
The *Ordo* prints the psalm in Vulgate numbering, Ps 66; the United States
witnesses cite it as Psalm 67. The verse numbers are the same in both.

| Order | Key | Element and exact locus | Liturgical place, extent and boundary | Status |
| ---: | --- | --- | --- | --- |
| 1a | `entrance-antiphon-a` | *Salve, sancta Parens*; owner; no locator printed | Introductory Rites. Printed first. A greeting to the holy Mother who bore the King who rules heaven and earth for ever, in two lines of verse adapted from Sedulius, whom neither book names (owner, finding 1) | appointed alternative |
| 1b | `entrance-antiphon-b` | *Lux fulgebit hodie super nos*, Cf. Isaiah 9:1, 5 (*Nova Vulgata* numbering; Vulgate 9:2, 6) and Luke 1:33; owner | Introductory Rites. Printed under *Vel:*. Light today for the Lord born to us, his titles and his unending reign. A free composition from the two passages, also the Dawn Mass's antiphon; the 2008 list corrected its Isaiah numbering (owner, finding 2) | appointed alternative |
| 2 | `collect` | *Deus, qui salutis aeternae*; owner | Concludes the Introductory Rites. Long conclusion. Its relative clause on the author of life stands in its 2008 form (owner, finding 3) | required |
| 3 | `first-reading` | Numbers 6:22–27; no. 18 | First reading, one form. The *Ordo*'s incipit, *Locutus est Dominus ad Moysen, dicens*, is the narrative frame of v. 22. The Lord tells Moses to tell Aaron and his sons how to bless the Israelites (vv. 22–23); the threefold blessing: that the Lord bless and keep, make his face shine and be gracious, turn his face and give peace (vv. 24–26); and the promise that they will put the Lord's name upon the Israelites and he will bless them (v. 27). Not read: the Nazirite law that precedes (6:1–21); the offerings of the chiefs at the tabernacle's dedication that follow (7:1–89) | required |
| 4 | `responsorial-psalm` | Psalm 67 (66):2–3, 5, 6, 8, response v. 2a; no. 18 | After the first reading. Three strophes, as the *Ordo* divides them (2-3. 5. 6 et 8): that God have mercy and bless and let his face shine, so that his way and his salvation be known among all nations (vv. 2–3); that the nations be glad, since he rules the peoples justly and guides the nations (v. 5); that the peoples, all of them, praise him, and that God bless us and all the ends of the earth fear him (vv. 6 and 8). Not sung: the title (v. 1); v. 4, which has the same words as v. 6; and v. 7, the earth that has yielded its fruit. Response: *Deus misereatur nostri, et benedicat nobis*. The *Ordo* and both readings pages mark the response 2a | required |
| 5 | `second-reading` | Galatians 4:4–7; no. 18 | Second reading, one form. When the fullness of time came, God sent his Son, born of a woman, born under the law, to redeem those under the law, that we might receive adoption as sons (vv. 4–5); because they are sons, God sent the Spirit of his Son into hearts, crying *Abba*, Father (v. 6); so the hearer is no longer a slave but a son, and if a son, an heir through God (v. 7). Not read: the heir who as a child differs nothing from a slave, under guardians until the father's appointed time (vv. 1–3), on which v. 4 turns; the return to the weak elements (vv. 8–11) | required |
| 6 | `gospel-acclamation` | Alleluia with Hebrews 1:1–2; no. 18 | Before the Gospel. *Multifariam olim Deus locutus patribus in prophetis, in novissimis his diebus locutus est nobis in Filio*: God who spoke of old to the fathers in the prophets has in these last days spoken to us in the Son. The *Ordo* prints no *Cf.*, but the verse omits *et multis modis* from v. 1 and stops before the Son is named heir and maker of the ages in v. 2. The readings page cites "Hebrews 1:1-2". Hebrews 1:1–6 is the second reading of the Mass during the Day of the Nativity, no. 16 | required |
| 7 | `gospel` | Luke 2:16–21; no. 18 | Gospel, one form. The *Ordo*'s incipit, *In illo tempore: Venerunt pastores festinantes usque Bethleem et invenerunt*, supplies the subject and the place that v. 16 leaves to v. 15. The shepherds come in haste and find Mary and Joseph and the infant lying in the manger (v. 16); seeing, they make known what had been told them about this child, and all who hear wonder (vv. 17–18); Mary keeps all these words, pondering them in her heart (v. 19); the shepherds return glorifying and praising God (v. 20); and when eight days are completed for his circumcision he is named Jesus, the name given by the angel before he was conceived (v. 21). The *Ordo*'s titulus joins v. 16 to v. 21. Not read: the angels' message and the shepherds' decision to go (vv. 8–15); the purification and presentation (vv. 22–40). Luke 2:15–20 is the Gospel of the Mass at Dawn of the Nativity, no. 15 | required |
| 8 | `prayer-over-offerings` | *Deus, qui bona cuncta inchoas benignus et perficis*; owner | Liturgy of the Eucharist. Names the solemnity of the holy Mother of God and asks that, as the people glory in the beginnings of grace, they rejoice in its completion. Short conclusion | required |
| 9 | `preface` | Preface of the motherhood of the Blessed Virgin Mary, sung in the formulary; without chant, Preface I of the Blessed Virgin Mary with the embolism *Et te in maternitate* (2008); owner | Opens the Eucharistic Prayer. The formulary's own appointment; no Nativity Preface is used (owner, *Rubrical dependencies*) | required |
| 10 | `communicantes` | *Communicantes* proper to the Nativity and its octave, day form *et diem sacratissimum celebrantes*; owner | Within the Roman Canon only, at its commemoration of the saints. Names the most sacred day on which Mary's inviolate virginity brought forth the Saviour. Said through the Octave Day inclusive (owner) | conditional |
| 11 | `communion-antiphon` | *Iesus Christus heri et hodie*, Hebrews 13:8; owner | At Communion. The whole verse, in the older Vulgate's wording (owner, finding 5). One antiphon only | required |
| 12 | `prayer-after-communion` | *Sumpsimus, Domine, laeti sacramenta caelestia*; owner | Concludes the Communion Rite. Asks that the sacraments profit for eternal life those who profess Mary Mother of the Son and Mother of the Church. Short conclusion | required |
| 13 | `solemn-blessing` | *Initio anni*, *Benedictiones sollemnes* no. 3; owner | Concluding Rites, in place of the simple blessing. The blessing for the beginning of the year, read from the formulary's cross-reference (owner, *Rubrical dependencies*) | optional |

In liturgical order the keys are `entrance-antiphon-a`,
`entrance-antiphon-b`, `collect`, `first-reading`, `responsorial-psalm`,
`second-reading`, `gospel-acclamation`, `gospel`, `prayer-over-offerings`,
`preface`, `communicantes`, `communion-antiphon`, `prayer-after-communion` and
`solemn-blessing`.

The formulary prints no Offertory antiphon, Sequence, prayer over the people,
second Collect or Vigil Mass. No. 18 prints no shorter form, alternative
reading, second response or second verse.

**Boundary checks.** The tracked Clementine Vulgate
(`edition.catholic-church.vulgata-clementina.ebible-latvuc`) and Douay–Rheims
(`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`)
were read at Numbers 6:21–27, Psalm 66 (67):1–8, Galatians 4:1–8,
Hebrews 1:1–3 and 13:7–9, Luke 2:15–22, Isaiah 9:1–7 and Luke 1:31–33. The
*Nova Vulgata* on the Holy See's site was read at the same places in the
registered states of Numbers, the Psalms, Isaiah, Luke, Galatians and Hebrews
(see *Sources read*). All were read again on 23 December. The
Clementine, Douay–Rheims and *Nova Vulgata* number every appointed verse as the
Lectionary does, except for Isaiah 9 (below).

- *Numbers 6:25.* The Clementine reads *Ostendat Dominus faciem suam tibi*,
  whence the Douay–Rheims "The Lord shew his face to thee"; the *Nova Vulgata*
  reads *Illuminet Dominus faciem suam super te*, the face made to shine, and
  the United States text read on the 2027 page has the face shine. Say so at
  the verse.
- *Numbers 6:26.* Both Latin texts read *Convertat Dominus vultum suum ad te*,
  whence the Douay–Rheims "The Lord turn his countenance to thee". The United
  States text has the Lord look kindly on the people and names no face in this
  verse, so a hearer meets the Lord's face once in the blessing, at v. 25. Say
  so where an argument rests on the face in v. 26.
- *Numbers 6:27.* The three Latin texts agree, *Invocabunt(que) nomen meum
  super filios Israel, et ego benedicam eis*; the *Ordo*'s titulus is this verse.
- *Psalm 67 (66):2.* The Clementine closes the verse with a second *et
  misereatur nostri*, whence the Douay–Rheims "and may he have mercy on us"; the
  *Nova Vulgata* and the United States text read on the 2027 page have no such
  clause. Say so at the verse. Title (v. 1, not sung): the Clementine and
  Douay–Rheims name David; the *Nova Vulgata* has *Magistro chori. Fidibus.
  Psalmus. Canticum*, and names no one.
- *Psalm 67 (66):3.* The Clementine and Douay–Rheims make the people the ones
  who know, *ut cognoscamus in terra viam tuam*, "That we may know thy way upon
  earth"; the *Nova Vulgata* has the way made known, *ut cognoscatur in terra
  via tua*. The Clementine and Douay–Rheims count the title as v. 1, as the
  Hebrew numbering does, so no conversion of verse numbers is needed.
- *Galatians 4:4.* Both Latin texts read *factum ex muliere, factum sub lege*,
  whence the Douay–Rheims "made of a woman, made under the law". The United
  States text read on the 2027 page has "born" in both places. The verse is the
  *Ordo*'s titulus and carries the solemnity's title, and the Latin Fathers and
  Aquinas argue from *factum*; the study must tell the reader that he will hear
  "born".
- *Galatians 4:6–7.* The Clementine has *in corda vestra* and *jam non est
  servus*, whence the Douay–Rheims "into your hearts" and "he is not a
  servant"; the *Nova Vulgata* has *in corda nostra* and *iam non es servus*,
  "our hearts" and "you are not". Say so at the verses, so that the reader does
  not take the study text's persons for the proclaimed ones.
- *Hebrews 1:1–2.* In v. 1 the Clementine has *Deus loquens*, and the *Nova
  Vulgata* and the Alleluia verse *Deus locutus*. In v. 2 the Clementine's
  *novissime, diebus istis* is the *Nova Vulgata*'s *in novissimis his diebus*,
  which the Alleluia verse follows. The Douay–Rheims divides the verses
  differently, with "last of all" closing v. 1.
- *Luke 2:17 and 2:21.* In v. 17 the Clementine has *cognoverunt*, whence the
  Douay–Rheims "they understood of the word"; the *Nova Vulgata* has *notum
  fecerunt*, "they made known", as the United States text read on the 2027 page
  does. Say so at the verse. In v. 21 the Clementine has *ut circumcideretur
  puer*; the *Nova Vulgata* lacks *puer*. In v. 19 both have *conservabat …
  conferens in corde suo*.
- *Hebrews 13:8.* The Clementine and Douay–Rheims, *ipse*, "the same", agree
  with the Communion antiphon; the *Nova Vulgata* has *idem* (owner, finding 5).
- *Isaiah 9 and Luke 1:33, for the alternative Entrance antiphon.* The
  Clementine and Douay–Rheims number the light on those who walked in darkness
  v. 2 and the child born to us v. 6; the *Nova Vulgata* numbers them 9:1 and
  9:5, the numbering of the 2008 correction. Give both numbers. The antiphon's
  wording differs from all three texts (owner, finding 2).

**Relationship classes, preliminary.** The *Ordo*'s *Praenotanda* no. 95 a
(artifact pp. 40–41, printed p. XLI), on the solemnities, feasts and Sundays of
Christmas Time, says that on the Octave of the Nativity and solemnity of the
holy Mother of God the readings treat both of the Virgin Mother of God and of
the conferral of the most holy Name of Jesus. No. 18 is that seasonal
provision, so the three readings are `seasonal or ritual` and none is
`semi-continuous`. No. 95 a states what the readings as a set are about; it
does not say which reading carries which subject, or that any one reading was
chosen for another, and research should not cite it for more. The psalm is
`responsorial` and the verse `acclamatory` (GIRM 61–62; *Ordo* no. 89, artifact
p. 39). The *Ordo*'s tituli, which no. 123 (artifact p. 49) says indicate a
reading's chief theme and, where needed, its link with the others, are:

| Reading | Titulus | Source of the words |
| --- | --- | --- |
| Lectio I | *Invocabunt nomen meum super filios Israel, et ego benedicam eis* | Numbers 6:27 |
| Lectio II | *Misit Deus Filium suum, factum ex muliere* | Galatians 4:4 |
| Evangelium | *Invenerunt Mariam et Ioseph et infantem. Et post dies octo, vocatum est nomen eius Iesus* | Luke 2:16 and 2:21, joined |

These are `textual observation`s: the first and third tituli both turn on a
name; the psalm's response and first strophe repeat the blessing's verbs and
its shining face; Galatians' woman and the Gospel's Mary stand beside orations
that name her Mother of God; the Alleluia verse and the Communion antiphon both
come from Hebrews; the Prayer over the Offerings speaks of beginnings on the
first day of the civil year. No document read here states that any of the
Missal texts was chosen for the readings, so every connection between Missal
texts and readings, and between the readings themselves beyond no. 95 a and the
tituli, is `source-grounded synthesis` or an `editorial or AI proposal`. The
Gospel's vv. 16–20 are also read at the Dawn Mass of the Nativity, no. 15; the
Alleluia verse opens the second reading of the Mass during the Day, no. 16; the
alternative Entrance antiphon is the Dawn Mass's (2027 calendar printed p. 13;
owner). That belongs to the research records and not to the studies.

## Branches and other text-bearing parts of this Mass

No local selection was supplied, and none is inferred. General Instruction loci
are from the United States English, in the states listed below.

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `entrance-antiphon-choice` | The Missal prints *Salve, sancta Parens*, then *Vel:* *Lux fulgebit* | appointed alternative | 1a, 1b | Unselected; both antiphons receive full treatment. The Missal states no preference |
| `eucharistic-prayer-with-marian-preface` | GIRM 365 a–c | permitted | 9, 10 and the Eucharistic Prayer | Unselected among I, II and III. No. 365 a makes Prayer I especially suited to days with a proper *Communicantes*, which this day has; no. 365 b finds Prayer II more suited to weekdays or special circumstances and lets it be used with another Preface than its own; no. 365 c lets Prayer III take any Preface and prefers it on Sundays and festive days. The appointed Preface is said in every case |
| `communicantes-with-roman-canon` | The formulary's rubric; the rubric after Preface I of the Nativity | conditional | 10 | Said if and only if Prayer I is chosen. Unselected with the branch above |
| `eucharistic-prayer-iv-with-preface` | GIRM 365 d: when a Mass has no Preface of its own, and on Sundays in Ordinary Time | not applicable | 9 and the Eucharistic Prayer | Neither condition is met: the formulary appoints its Preface |
| `nativity-preface` | Rubrics of the Nativity Prefaces, nos. 35–37 (2002 artifact pp. 312–314), which within the octave extend them even to Masses that would otherwise have their own Preface, except those with a proper Preface of the divine mysteries or Persons | not applicable | 9 | The formulary's own rubric names the Marian Preface of the motherhood for this Mass, and the particular rubric governs; no Nativity Preface is said. No book read here says whether that Preface counts as one "of the divine mysteries", and nothing depends on it |
| `entrance-or-communion-chant-substitution` | GIRM 48 and 87, four options for each chant | permitted | 1a, 1b, 11 | Unselected. The Missal antiphons are studied. A sung substitute replaces the antiphon's text at that celebration. The ICEL Antiphonary's *Graduale Romanum* sub-lines are not appointments |
| `psalm-or-acclamation-chant-substitution` | GIRM 61 and 62 a; *Ordo* no. 89 (artifact p. 39), which admits common psalms and responses for seasons when the psalm is sung. For the United States GIRM 61 also allows, in place of the assigned psalm, the Responsorial Gradual of the *Graduale Romanum*, the Responsorial Psalm or Alleluia Psalm of the *Graduale Simplex*, or an antiphon and psalm from another approved collection, and excludes songs and hymns. GIRM 62 a takes the Alleluia verse from the Lectionary or the *Graduale* | permitted | 4, 6 | Unselected. Which common text would apply is not settled here. Where one is sung, Psalm 67 is not heard |
| `offertory-chant` | GIRM 74 | permitted | preparation of the gifts | Unselected. The Missal prints no Offertory antiphon |
| `sprinkling-rite` | GIRM 51: "from time to time on Sundays" | not applicable | Introductory Rites | 1 January 2027 is a Friday |
| `concluding-blessing-form` | The formulary's *Adhiberi potest* and the solemn blessings' opening rubric | permitted | 13 | Unselected. Where it is not used, the simple blessing is given |
| `civil-new-year-mass` | Missal, *Missae pro variis necessitatibus* no. 25, *Initio anni civilis*, whose rubric (2002 artifact p. 700) forbids it on this solemnity; GIRM 374 | not applicable | whole Mass | Excluded by its own rubric. Its Communion antiphon is the same verse as this Mass's (owner, finding 6) |
| `ritual-or-various-needs-mass` | GIRM 372 and 374 | not applicable | whole Mass | Excluded on solemnities |
| `vigil-mass` | *Normae universales* 11 | not applicable | whole Mass | The formulary has no Vigil Mass. An evening Mass on 31 December is a local schedule, not resolved; it would add no text |
| `sunday-occurrence` | *Normae universales* 35 f and 59 | not applicable | whole Mass | 1 January 2027 is not a Sunday. In a year when it is, the same formulary and readings are used; the registry gives no occurrence key |
| `local-proper-calendar` | *Normae universales* 59, 60 | not applicable | whole Mass | No local celebration is supplied. A local solemnity (place 4) cannot displace this solemnity (place 3); its date would be a local resolution |

| Place | Text and appointment | Status |
| --- | --- | --- |
| Gloria | *Dicitur Gloria in excelsis*; GIRM 53 | required |
| Creed | *Dicitur Credo*; GIRM 68 | required |
| Homily; Universal Prayer | Authored or locally composed; GIRM 66 requires the homily on holydays of obligation | not applicable as text |
| Sequence | None appointed | not applicable |

Colour is white, by GIRM 346 a (read in the Latin of the 2002 Missal, p. 52)
and the national calendar; the formulary prints no colour rubric.

## General Instruction states read

For this run the registered Internet Archive captures of all three chapters
were fetched again, matched their registered hashes and lengths, and were read
at the loci below. During the preceding run the address of the chapter II
capture had led to a later state (110,622 bytes, SHA-256
`5636017bac910b65d2b29ab530626d81135ccccb5a21488440a44d48be1614d8`, registered
as `…usccb-chapter-ii-html-2026-12-03-5636017b`), and the nine loci were read
there with the same result. The publisher's own address for that state now
answers HTTP 403, so it was not read again. Its artifact record reports a
comparison with a registered capture that found no difference in the text.

| Chapter | Registered capture read | Loci |
| --- | --- | --- |
| II | `artifact.catholic-church.institutio-generalis-missalis-romani.english-us-2011-emended-2021.usccb-chapter-ii-wayback-2026-10-15-b6bc5b79`, 108,769 bytes | 48, 51, 53, 61, 62, 66, 68, 74, 87 |
| VII | `…usccb-chapter-vii-wayback-2026-06-13-e973bb8f`, 58,095 bytes | 365 a–d |
| VIII | `…usccb-chapter-viii-wayback-2026-06-18-dbdf98d9`, 53,258 bytes | 372, 374, 376 |

No. 346 a was read in the Latin of the 2002 Missal (p. 52). No. 376, read for
completeness, forbids Masses for Various Needs and votive Masses in principle on
the Christmas weekdays from 2 January; it governs other days and adds nothing
to this one.

## Lawful study-text routes

- **Scripture.** The Douay–Rheims (Challoner) as registered above, labelled as a
  study translation and not the proclaimed text, with the standing notice of
  `guidance/liturgy/postconciliar-propers.md`. Give the psalm as Psalm 67 (66);
  its verse numbers need no conversion in the Douay–Rheims. Show the psalm's
  omitted vv. 4 and 7 as omissions. Where the study text differs from the
  proclaimed sense (Numbers 6:25 "shew his face" and v. 26 "turn his
  countenance"; Psalm 67 (66):2 "and may he
  have mercy on us" and v. 3 "that we may know"; Galatians 4:4 "made of a woman,
  made under the law", and vv. 6–7 "your hearts" and "he is not a servant";
  Luke 2:17 "they understood"), say so at the verse. Quote only the bound
  Challoner text, and not the 1899 American Douay–Rheims as if it were the same.
- **Adapted texts.** The first Entrance antiphon has no scriptural source. The
  alternative Entrance antiphon recasts Isaiah 9 and Luke 1:33; the Alleluia
  verse abridges Hebrews 1:1–2. Douay–Rheims verses may stand beside them as
  identified sources, with the differences stated, and never as the antiphon or
  verse itself. No English is composed for them. The Communion antiphon is the
  whole of Hebrews 13:8, so the Douay–Rheims verse may be given as its study text.
- **English of the two Entrance antiphons.** The rows `mary-mother-of-god` of
  `postconciliar-proper-translations-v1.toml` record a public-domain English
  for each, from an older printing of the same Latin: *Salve, sancta Parens* in
  the lay missal of Cummiskey, Philadelphia, 1861 (printed p. 507), and *Lux
  fulgebit* in Lasance's *New Roman Missal*, 1945 revision printed in 1946
  (printed p. 140). Either may be quoted from its registered passage, named as
  the English of that book and never as the approved text. Research read both
  printed pages in page images on 23 December: each agrees with the registered
  wording, and its Latin is the antiphon's. The passages are bound in this leaf
  (`source-bindings.toml` 111 and 112; `scope.md` §4). The same file carries an
  English of the Collect made by this project. It is not used: the profile
  forbids a rendering of our own for an oration.
- **Latin comparison.** The Clementine Vulgate, public domain; it is not the
  Missal's or the Lectionary's Latin.
- **Orations, Preface, insert and blessing.** Latin incipit and original
  description, cited to the owner; the Collect described in its 2008 form. The
  Latin of the Collect and of both Entrance antiphons has a recorded
  public-domain route: `postconciliar-proper-latin-provenance-v1.toml`, rows
  `mary-mother-of-god`, which find the Collect in the 1862 Pustet Missal
  (printed p. 30) and the antiphons in the 1922 Mame Missal (printed pp. 49*
  and 21) and mark all three `permitted`. The rows were read on 23 December;
  those Missal pages were not opened. The other prayers have no such route.
- **Approved English.** Not reproduced. The controlling rights records are named
  by the owner.

## Sources read for this resolution

The library's records were read before anything was fetched. Everything below
was fetched whole into the run's ignored scratch space and matched to its
registered hash and length before reading, on 16 December, on 23 December for
the preceding run and again that day for this one, unless a line says otherwise.
Nothing fetched is retained in the repository.

- The 2027 national calendar (`…2027.usccb-pdf-d7997b57`), printed pp. 5–7 and
  12–14. The 2026 calendar (`…2026.usccb-pdf-4bd9add0`), fetched and matched
  again on 23 December, ends on 31 December 2026 and has no entry for 1 January
  2027 (binding 160).
- The 2002 Missal
  (`artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`,
  3,333,382 bytes): pp. 52, 65–67, 70–72, 105, 110–111, 206, 312–314, 332–333,
  349–350, 370–372, 540, 547, 700–701 and 819.
- The 1981 *Ordo* (`…ed4bc14e`): artifact p. 68 in the page image; no. 89
  (p. 39), no. 95 a (pp. 40–41) and no. 123 (p. 49) in the optical text layer,
  a discovery aid, with p. 41 also in the page image on 16 December.
- The *Notitiae* issue (`…official-pdf-74c8d174`), p. 52, and the ICEL
  Antiphonary (`…2010-english-icel-antiphonary.antiphonary-pdf`), pp. 22–23.
- The three General Instruction chapters (see above for chapter II).
- Sedulius, *Carmen paschale* II, in The Latin Library's transcription (the
  owner's finding 1), at lines 63–64 and 67.
- The *Nova Vulgata* on the Holy See's site, all under
  `artifact.catholic-church.nova-vulgata.vatican-official-web.`:
  `liber-numeri-5b4b519f`, `liber-psalmorum-e508ed1c`, `liber-isaiae-9c9c78c4`,
  `evangelium-secundum-lucam-e87c89af`, `epistula-ad-galatas-dac3e5dd` and
  `epistula-ad-hebraeos-35c3de46`.
- The readings pages named under *Dated official witnesses*.
- The tracked Clementine and Douay–Rheims, in the repository, at the places
  listed under *Boundary checks*.

No printing of the United States English altar book or of the printed Lectionary
was read.

## What remains for research

The identity, the inventory and the branches are settled above. These points are
research's; `scope.md` and `interpretations.md` take them up, except the last.

- **Missal texts.** Still without an early source: the Prayer over the Offerings,
  the Prayer after Communion, the Preface, the *Communicantes* and the blessing.
  The first Entrance antiphon is traced to Sedulius (owner, finding 1) and the
  Collect to the Hadrianum (scope §1). The owner's finding 1 adds that another
  Entrance antiphon of this Missal takes the lines that follow in Sedulius.
- **Texts that carry weight.** Numbers 6:22–27, the priestly blessing and the
  putting of the Lord's name on Israel (v. 27), with the face that shines in the
  Hebrew and the face that is shown in the Clementine; Psalm 67 (66) and its
  repeated blessing; Galatians 4:4–7, *factum ex muliere, factum sub lege*,
  adoption and the Spirit's cry, read against the omitted vv. 1–3; Hebrews
  1:1–2 and 13:8; Luke 2:16–21, the shepherds' report, Mary's keeping and
  pondering (v. 19), and the circumcision and naming on the eighth day (v. 21),
  which *Normae universales* 35 f and *Ordo* no. 95 a make part of the day;
  Isaiah 9 and Luke 1:33 for the alternative antiphon. The title *Dei
  Genetrix* in the heading and orations, and *Ecclesiae Mater* in the Prayer
  after Communion, are doctrinal and liturgical matters for research; this
  record establishes only where they stand.
- **The Name.** The commemoration of the conferral of the Name of Jesus on this
  day rests on *Normae universales* 35 f and *Ordo* no. 95 a; the formulary
  itself has no oration for it. Research should keep that distinction.
- **Shared records.** The finding-aid index's three discrepancies (*Identity*)
  are for that file's owner.
