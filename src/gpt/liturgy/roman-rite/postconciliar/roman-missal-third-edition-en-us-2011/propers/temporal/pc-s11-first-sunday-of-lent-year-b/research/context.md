# First Sunday of Lent, Year B · 14 February 2027

## Identity and occurrence

The 21 December 2026 authorization in `guidance/liturgy/propers-production-plan.md`
covers local preparation of the GPT study, concise comparison and homily
for an adult parish assembly in U.S. English. The publication mode is
`rights-limited`. The parent in `guidance/liturgy/postconciliar-propers-registry.md`
is `PC-S11`. The [edition](../../../registry/README.md)
[adopts](../../../registry/formula-dispositions.md) `PC-S11-B`,
`pc-s11-first-sunday-of-lent-year-b`, with [this occurrence](../../../registry/occurrences-2027.md).

The General Roman Calendar as observed in the dioceses of the United States
gives a violet Sunday of Lent, Table of Liturgical Days I.2. It takes
precedence over the memorial of Saints Cyril and Methodius. No particular
church, religious calendar or local observance is specified.

Under `guidance/liturgy/calendar-computation.md`, the interval from
29 November 2026 through 27 November 2027 gives remainder 2 for 2027
divided by three. The requested and appointed Sunday cycles agree on B.
Easter on 28 March gives Ash Wednesday on 10 February and the first Sunday
of Lent six weeks before Easter on 14 February. The
[USCCB 2027 calendar](https://www.usccb.org/resources/2027cal.pdf#page=7),
printed pp. 5 and [18](https://www.usccb.org/resources/2027cal.pdf#page=20),
confirms the anchors, Year B through its last Sunday on 21 November,
color, number and three readings. Weekday Cycle I applies independently
to Ordinary Time ferias. The day's “Pss I” belongs to the Office.

## Books and order of the Mass

The U.S. *Roman Missal*, Third Edition (2011, with subsequent corrections),
rests on the third typical *Missale Romanum*, emended reprint of 2008.
The [sole shared formulary](../../shared/formularies/pc-s11-first-sunday-of-lent/propers/verified.md)
controls each Missal entry below by its named row, including the two
Communion choices, and owns the collation and its limits. The
[research dependencies](review-dependencies.toml) name that owner and
the three edition registry records. The Makefile rules
`REGISTER_FORMULARY` and `REGISTER_POSTCONCILIAR_EDITION` attach them
to all three editions.

The U.S. English *Lectionary for Mass*, Second Typical Edition, vol. I,
no. 23, with the 2017 Supplement where applicable, controls proclamation.
Line references below identify the registered extraction of the
[USCCB readings for 14 February](https://bible.usccb.org/bible/readings/021427.cfm?amp=),
L7–15. The dated set has no alternative lessons, short forms or second
response. Psalm numbers below give Vulgate first and Hebrew in parentheses.
The [ordered inventory](../instance/manifest.md#ordered-appointed-elements)
identifies each Sunday text by key. Its lettered rows give alternatives
at the same point in the Mass. The [branch register](../propers/verified.md#branch-register)
records their conditions and the cuts within the biblical passages.

| Place and unit | Locus and status |
| --- | --- |
| Entrance | Shared Sunday formulary, Entrance, cf. Ps 90 (91):15–16. See `entry` for the usual opening or `station-procession` for the procession. |
| Collect | Shared Collect, required also after a stational procession. Gloria omitted. |
| First reading | Gen 9:8–15, required, L16–40. |
| Responsorial Psalm | Ps 24 (25):4–5, 6–7, 8–9, response cf. 10, L41–59. The Latin *Ordo lectionum Missae* (1981), no. 23, specifies 4bc–5ab, 6–7bc, 8–9. Required psalmody, with the sung alternatives below. |
| Second reading | 1 Pet 3:18–22, required, L60–81. |
| Verse before the Gospel | Mt 4:4b, L82–87, appointed Lenten verse. No Alleluia or Sequence. See sung alternatives below. |
| Gospel | Mk 1:12–15, required, L88–101. No substitution from the later scrutiny Sundays. |
| After the homily | Election is conditional. Otherwise the usual Sunday profession of faith and Universal Prayer follow. |
| Preparation of the gifts | Offertory chant permitted. No local selection established. |
| Prayer over the Offerings | Shared Prayer over the Offerings, required. |
| Eucharistic Prayer | Shared proper Preface of the Temptation of the Lord, required. No Sunday-specific insert identified. |
| Communion | Shared Communion, appointed alternatives `communion-bread` (Mt 4:4) or `communion-wings` (cf. Ps 90 [91]:4). One antiphon on the Missal path. |
| Prayer after Communion | Shared Prayer after Communion, required. |
| Before the final blessing | Shared Prayer over the People, required. The discretionary weekday direction does not govern this Sunday. No special dismissal appointed. |

### Appointed alternatives for singing

The [chant audit](../propers/verified.md#sung-branches-in-place-of-the-corresponding-items)
identifies the texts for this Sunday in the *Graduale Romanum* (Solesmes
1979, pp. 71–77) and *Graduale Simplex* (1975, 2007 reprint, Introduction
15, 19–21 and pp. 60, 90–96). Each column gives options for the indicated
place. The biblical references include the verses offered for singing.
They do not establish which verses a choir used.

| Place | Roman Gradual | Simple Gradual |
| --- | --- | --- |
| Entrance | Ps 90 (91):15–16 with v. 1, pp. 71–72 | Is 58:9a with Ps 90 (91):1–2, 4–5, 8–13 |
| After Genesis | Gradual, Ps 90 (91):11–12, p. 72 | Ps 90 (91):4, 10–16 or Ps 121 (122):1–9 by referral to p. 60 |
| After 1 Peter | Tract, Ps 90 (91):1–7, 11–16, pp. 73–76 | Second psalm, Ps 40 (41):5–10, or acclamation based on Lk 8:10a with at least one verse from that unused psalm, or tract, Ps 40 (41):5–8, 13 |
| Preparation of the gifts | Ps 90 (91):4–5a, pp. 76–77 | Mt 6:3 with Ps 50 (51):3–5 |
| Communion | Ps 90 (91):4–5a with vv. 1–3, 11–16, p. 77 | Ps 5:2 (both numberings) with vv. 2–9, 12–13 |

### Choices that change the inventory

- **`entry`, `offertory` and `communion`.** Under U.S. GIRM 48 and 87
  the Missal, the two Graduals, approved psalm collections and other
  approved suitable chants supply distinct paths. At an unsung ordinary
  entrance a reader or the faithful recite the Missal antiphon. Otherwise
  the priest recites it or adapts it as an introduction. If Communion is
  unsung, the faithful or a reader may recite the antiphon. Otherwise the
  priest does so after receiving Communion and before distributing it.
  A hymn, psalm or canticle after Communion is optional (GIRM 88).
  The preparation chant follows GIRM 74.
  No parish music plan is supplied. In the ordinary opening, the Sunday
  sprinkling rite can replace the Penitential Act (GIRM 51, Appendix II,
  outside Easter Time).
- **`station-procession`.** The shared owner's Seasonal options under
  Lent 1–3 control the gathering prayer choices, sung Litany of the Saints
  and abbreviated arrival. A service of the Word without Mass falls outside
  the target.
- **`psalmody` and `gospel-verse`.** Sing the psalm with a response
  or straight through. If singing is impossible, recite it. GIRM 61 and
  the General Introduction to the Lectionary 89 permit sung seasonal
  psalmody, the Roman Gradual, the Simple Gradual's applicable psalm
  or another approved psalm setting. Before the Gospel, a seasonal
  acclamation may precede and follow the appointed verse (Introduction
  90–91). GIRM 62b also permits a psalm or tract from the Gradual in
  place of that verse. The provision in GIRM 63 for a single reading
  before the Gospel does not apply here.
- **`election`.** For catechumens to be enrolled for Easter initiation,
  retain the Sunday Mass. See the owner's Election section and check the
  U.S. *Order of Christian Initiation of Adults* 118–137. After the homily
  the conditional inventory comprises presentation, testimony of godparents
  and possible participation of the assembly, invitation and enrollment
  with possible singing, election, intercessions for the elect, prayer over
  them and their dismissal or retention. Check the alternatives and effect
  on the profession and general intentions at 129–137 against the current
  ritual before describing an enactment. No enrollment is documented here.
  The separate Ritual Mass for another date is outside this Sunday.
- **`profession` and intercessions.** On the usual path, the Creed is
  required (GIRM 68). The Apostles' Creed may replace the Nicene Creed
  (Order of Mass 19). Petitions remain open under GIRM 69–71, including
  the seasonal examples in the owner's audit.
- **`proper-preface`.** Retain the Sunday Preface with a compatible
  Eucharistic Prayer. GIRM 365 permits I, II or III and excludes IV here.
  See the [composition audit](../propers/verified.md) for the Reconciliation rubric and
  its penitential Preface condition. No Eucharistic Prayer is selected.

## Evidence and study text

On 26 December 2026 I checked the [U.S. calendar](https://www.usccb.org/resources/2027cal.pdf#page=20)
at printed pp. 5 and 18 and the [dated readings](https://bible.usccb.org/bible/readings/021427.cfm?amp=)
at L7–101. The complete PDF and the 109-line extraction matched the
[registered hashes](acquisitions.md). The three lessons, psalm strophes,
adapted response and Gospel verse agree with the inventory above.
I checked the psalm divisions and the reference from no. 23 back to
no. 22 for the Gospel verse on the [Latin page](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=73).
The [Introduction](https://www.liturgyoffice.org.uk/Resources/GIRM/Documents/Lectionary.pdf),
nos. 89–91 and 97, distinguishes seasonal singing options from the
choice of Year A Gospels on the third, fourth and fifth Sundays of Lent.
The chant alternatives here follow the existing page audit. The
[retrieval record](acquisitions.md) distinguishes the earlier inspection of the Sunday headings and
singing options from the new comparison with their biblical sources.

On 21 December 2026 the registered calendar PDF and dated USCCB extraction
matched their artifact hashes. The U.S. Missal comparison PDF also matched
the owner's digest. Its text layer supports the Sunday order, seasonal
opening, GIRM choices and distinction in Ritual Masses I.1. Retain the
owner's outstanding edition checks. The open checks are to collate no. 23
against a current printed Lectionary and check the approved U.S. initiation
book directly. The [FDLC order for 2021](https://fdlc.org/wp-content/uploads/2021/09/Rite-of-Election-Order-of-Service-within-Mass.pdf)
is a finding aid only. Check the alternatives it flags at 131, 132 and
134–136 and the pastoral omission at 137 in the current U.S. book.

Use the registered public-domain Douay–Rheims, Challoner revision,
`challoner-gutenberg-1581`, for Scripture study. Identify the U.S.
Lectionary as the proclaimed text at first use and in the scope appendix.
Keep the response distinct from the stanzas. Comparing L43–59 with the
registered Psalter shows why the heading alone is insufficient. Begin
Douay Ps 24:4 at “Shew”, stop v. 5 before the waiting clause and begin
v. 7 at the petition for remembrance in mercy. Keep any fuller verses
clearly identified as biblical context. Preserve the distinction between
the Gospel verse and the Communion citation, and mark adapted antiphons
as such. See the [audit](../propers/verified.md) for the other study
excerpts and their boundaries.
Use short Latin incipits and analysis for orations. Do not reproduce or
reconstruct the protected Missal, ritual, Lectionary or response texts.
