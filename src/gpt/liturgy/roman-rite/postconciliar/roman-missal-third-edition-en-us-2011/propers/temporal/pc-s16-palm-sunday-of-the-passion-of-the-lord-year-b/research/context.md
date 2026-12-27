# Palm Sunday of the Passion of the Lord · 21 March 2027 · Year B

## Identity and governing books

The authorization of 27 December 2026 in
`guidance/liturgy/propers-production-plan.md` covers GPT, U.S. English,
`pc-s16-palm-sunday-of-the-passion-of-the-lord-year-b`. The study,
synthesis and homily for an adult parish assembly use the
`rights-limited` mode. The [edition registry](../../../registry/README.md)
[adopts](../../../registry/formula-dispositions.md) `PC-S16-B`
under `PC-S16` in `guidance/liturgy/postconciliar-propers-registry.md`.
The [national occurrence](../../../registry/occurrences-2027.md)
is the sixth Sunday of Lent, opening Holy Week, red. Precedence
is I.2 in the [Universal Norms, n. 59](https://media.musicasacra.com/books/latin_missal2002.pdf#page=70).
No diocesan, religious, church or parish overlay is specified.

Gregorian Easter falls on 28 March. Seven days earlier is 21 March.
The liturgical year runs from 29 November 2026 through 27 November
2027. The ending year divided by three leaves remainder two.
The requested Sunday cycle B agrees with the appointment. Weekday
Cycle I applies independently to Ordinary Time ferias and has no
role here. I checked this computation under
`guidance/liturgy/calendar-computation.md` against the [USCCB calendar
for 2027, p. 5](https://www.usccb.org/resources/2027cal.pdf#page=7)
and [p. 21](https://www.usccb.org/resources/2027cal.pdf#page=23)
(PDF SHA-256 prefix `d7997b57`). Page 5 ends its range of B Sundays
with the last Sunday, 21 November, and starts C on 28 November.
Page 21 confirms the title, color, both entrance Gospels, readings
and both lengths of Mark’s Passion. “Pss II” concerns the Office.

The U.S. English *Roman Missal*, Third Edition (2011, as corrected),
rests on the third Latin typical edition, emended reprint of 2008.
The [single shared Missal owner](../../shared/formularies/pc-s16-palm-sunday-of-the-passion-of-the-lord/propers/verified.md)
supplies every lettered locus below and records the edition checks
and gaps. The [dependencies](review-dependencies.toml) include that
owner and all three registry records. Makefile rules
`REGISTER_FORMULARY` and `REGISTER_POSTCONCILIAR_EDITION` apply
these dependencies to all three outputs.

The English *Lectionary for Mass for Use in the Dioceses of the United
States of America*, Second Typical Edition, vol. I, with the 2017
Supplement where applicable, controls proclamation. I checked the
[USCCB readings for 21 March](https://bible.usccb.org/bible/readings/032127.cfm)
(complete HTML `7e6b1b14`, lines 654–710) against the calendar and
the [1981 *Ordo lectionum Missae*](https://archive.org/download/OLM1981/Ordo%20lectionum%20Missae%20%28editio%20typica%20altera%2C%201981%29.pdf#page=80)
(`ed4bc14e`, image 80, printed p. 26, nn. 37–38). The shorter title
on the U.S. reading page identifies the same day. The date page
presents both alternatives at each Gospel position. The choice at
37 has no effect on 38.

## Ordered inventory

The three entrance forms are mutually exclusive. Use the
conditions in the shared owner, n. 1. No selection is documented for a
particular celebration. Psalm numbers below give Hebrew first and
Vulgate in parentheses.

| Place | Locus, status and alternatives |
| --- | --- |
| `procession` | P1–P8. Gathering chant, sign and greeting, address, either blessing of branches, entrance Gospel, optional brief homily and optional invitation with two forms. Processional chants P6a–c and entry responsory P7 have open sung alternatives. Abbreviated arrival. |
| `solemn-entrance` | S1. Opening chant, sign and greeting, address, either blessing, entrance Gospel and chant on the way to the altar. No separate P5–P6 sequence. |
| `entrance-gospel` within P4 or S1 | No. 37 B, HTML 670–675. Required in those forms. Mk 11:1–10 ends with the crowd’s acclamation before entry into the Temple. Jn 12:12–16 ends with the disciples’ later recollection. These are appointed alternatives. |
| `simple-entrance` | E1. Own composite antiphon and psalm or same-theme chant. Follow E1 if unsung. Neither blessing nor Lectionary 37. Usual Penitential Act and Kyrie, with Sunday sprinkling permitted in place of the Penitential Act (U.S. GIRM 51–52). |
| Collect | M1 required. Gloria omitted (GIRM 53). |
| First reading | No. 38, HTML 676–682. Is 50:4–7, required on the full path. |
| Responsorial Psalm | No. 38, HTML 683–689. Ps 22 (21):8–9, 17–18, 19–20, 23–24, response 2a. Required psalmody with preceding lesson, subject to sung options below. |
| Second reading | No. 38, HTML 690–696. Phil 2:6–11, required on the full path. |
| Verse before the Gospel | No. 38, HTML 697–703. Phil 2:8–9, appointed Lenten verse. The hyperlink starts at v. 6, but the displayed citation and text begin within v. 8 at obedience. No Alleluia or Sequence. |
| `passion` | M2 and no. 38 B, HTML 704–710. Required. Mk 14:1–15:47 from the plot through burial and the women’s observation, or Mk 15:1–39 from the morning council through the centurion’s confession. Both mark kneeling and a pause after 15:37. |
| After the Passion | M3. Homily, optional silence, required profession and Universal Prayer. |
| Preparation of gifts | Chant permitted. No local text selected. |
| Prayer over the Offerings | M4 required. |
| Eucharistic Prayer | M5 required, with a compatible Eucharistic Prayer. No proper insert identified. |
| Communion | M6, the Missal antiphon from Matthew even in Year B. See sung and unsung paths below. |
| Prayer after Communion | M7 required. |
| Conclusion | M8 required before the blessing. No distinctive dismissal appointed. |

## Branches at Mass

- **`reading-reduction`.** Prefer the full readings and full Passion
  (*Paschale solemnitatis* 33). The final rubric of no. 38 on p. 26
  and the [USCCB explanation under Good Friday](https://www.usccb.org/prayer-and-worship/liturgical-year-and-calendar/triduum/questions-and-answers)
  (`8e4b4e3c`, paragraph on Palm Sunday) grant an exception only
  at Mass with a congregation. Considering that congregation, the
  priest may keep Isaiah alone or Philippians alone before the
  Passion. If necessary he may proclaim only the Passion, even in
  the short form. In this last case there is no earlier lesson to
  which a responsorial psalm could reply. No. 38 gives no separate
  rubric there for the Gospel verse. Neither reduction alters no. 37.
- **`psalmody` and `gospel-verse`.** [U.S. GIRM II](https://www.usccb.org/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-2)
  (`2964fda5`), 61–63. Sing with a response or continuously,
  reciting if singing is impossible. Permitted sung substitutes
  include seasonal psalmody, the Roman Gradual, the applicable
  Simple Gradual psalm and approved psalm collections. A hymn may
  not replace the psalm. In Lent the Gradual’s psalm or tract may
  replace the Gospel verse. With one lesson before the Passion,
  use psalm and verse or psalm alone. An unsung verse may be omitted.
- **`passion` and `profession`.** See M2–M3, the
  [USCCB on readers](https://www.usccb.org/prayer-and-worship/the-mass/order-of-mass/liturgy-of-the-word/proclamation-of-the-gospel-by-the-laity)
  (`cd75a235`, citing n. 33) and GIRM 66, 68–71. The traditional
  three parts are Christ, narrator and people. A Sunday homily with
  a congregation requires grave reason for omission. The Apostles’
  Creed may replace the Nicene Creed (Order of Mass 19, Latin PDF
  p. 308). Intentions remain open.
- **`offertory` and `communion`.** GIRM 48, 74 and 87–89
  distinguish Gradual chants, approved psalm collections and other
  suitable approved chants. Singing may accompany preparation even
  without a procession. At Communion one may sing M6. If unsung,
  the faithful or a reader may recite it. Otherwise the priest does
  so after receiving and before distributing Communion. A subsequent
  psalm, canticle or hymn of praise is optional.
- **`proper-preface`.** [U.S. GIRM VII](https://www.usccb.org/prayer-and-worship/the-mass/general-instruction-of-the-roman-missal/girm-chapter-7)
  (`b499af0e`), 357, 360–362, 365. I, II or III may use M5.
  IV has an invariable Preface and is excluded. The rubric before
  Reconciliation I (Latin PDF p. 390) allows another Preface
  concerning penance and conversion. No determination that M5
  meets that condition and no substitution or selection is assumed.

## Text control and further work

The [U.S. publisher’s Lectionary sample](https://b2c-cbp-assets.s3.amazonaws.com/pdfs/9780899420318.pdf#page=8)
(`cc966bd4`, p. 259) and HTML line 689 agree. Both print 17–18
but stop the stanza with counting bones, as the Latin 17–18a indicates.
In the registered Douay–Rheims, Challoner revision
(`challoner-gutenberg-1581`, Psalms TSV `578f023d`), end Ps 21:18
after the first sentence. The actors counting the bones differ.
The final appeal to Israel in the U.S. stanza falls in Douay 21:25a,
before the reason introduced by “because”. Keep that clause with
23–24. Distinguish the response from the additional words of Douay
21:2. For processional study omit the headings in Douay 23:1 and 46:1.
Keep the P6a citation at Ps 24 (23):1–10. Follow the shared audit at
v. 3. Mark the break after the mountain question (3a), then resume
with the answer in v. 4. If printing the second question in Challoner
(3b), label it as additional biblical context. This boundary follows
the two English excerpts. The U.S. altar-book page remains unchecked.

Use this public-domain Bible for the biblical study passages.
Identify the U.S. Lectionary as the proclaimed English at first use
and again in the scope appendix. Check each cut and adaptation
before quotation. Give the owner’s short Latin prayer identifiers,
locators and original commentary. Indicate each gap where it occurs.
Do not reconstruct or reproduce protected Missal, Lectionary, refrain,
psalm or chant texts. A full authenticated U.S. Lectionary comparison
and the edition checks in the shared audit remain open.

For permitted singing, collate the registered *Graduale Romanum*
(Solesmes 1979, Palm Sunday including pp. 138–149 and referrals) and
*Graduale Simplex* (1975, 2007 reprint, *Dominica in palmis* from
p. 115) separately. Check the order and selectable verses. The
[Roman Gradual finding aid](https://media.churchmusicassociation.org/pdf/propers1974.pdf#page=3)
(PDF `1d5f6da6`, p. 3) lists the processional chants, tract
*Deus, Deus meus*, gradual *Christus factus est*, offertory
*Improperium exspectavit* and Communion *Pater, si non potest*.
These are leads only. No inspection of the two Graduals or use by
a particular choir is claimed.
