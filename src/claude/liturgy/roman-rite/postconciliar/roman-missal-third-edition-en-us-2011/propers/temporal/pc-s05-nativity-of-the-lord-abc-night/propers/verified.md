# `PC-S05-ABC-NIGHT` — Formulary Collation and Target Composition Audit (Claude edition)

**Formula:** `PC-S05-ABC-NIGHT`, The Nativity of the Lord, Mass during the Night, Years
A, B and C **Canonical Missal owner:** [Nativity of the
Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md) **Collated:**
2026-12-23, context resolution of run `0415b4d7173bfca7` (`proper-study` v24), Claude
Opus 5.6 (`claude-opus-5-6`); corrected on 24 December 2026 by the research stage of the
same run **Provider:** Anthropic Claude

The registry gives the four Masses of the Nativity one Missal owner. That owner
collates the Prefaces, the *Communicantes*, the solemn blessing and the calendar
norms, and this record relies on it for them. It only locates the Night
formulary. The collation of the Night formulary therefore stands here, in the
form the owner uses, until it can be entered there. The Lectionary witnesses,
with hashes and page locators, are in [`research/context.md`](../research/context.md).
Only identifiers, locators, short Latin phrases and original descriptions are
kept. No complete prayer is reproduced, in Latin or in English.

## Witnesses of the Night formulary

Each file was fetched whole on 2026-12-23 and matched its registered SHA-256 and
byte length before any page was read. None is kept in the repository.

| Layer | Witness | What was read |
| --- | --- | --- |
| Latin typical text | *Missale Romanum*, editio typica tertia (2002), *Tempus Nativitatis*, *Die 25 decembris*, *In Nativitate Domini*, *Sollemnitas*, *Ad Missam in nocte*; `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`, SHA-256 `0b458944824d2ee92854b9664f83e553af0342e0b15a9dc14b00e846405523d7`, 3,333,382 bytes | Physical pp. 104–105, in page images (110 dpi) and in the text layer: every element, its order, its printed locator, its rubrics and each conclusion. The formulary begins on p. 104 after the Vigil Mass and ends on p. 105 before *Ad Missam in aurora*. Also read, in the text layer: the Prefaces with their rubrics (pp. 312–315), the *Communicantes* (p. 349) and the blessing (pp. 370–371), which agree with what the owner records |
| Approved English | *The Roman Missal* (United States, 2011), registered third-party file; `artifact.catholic-church.missale-romanum.2011-english-us-unidentified-digital-printing.third-party-pdf-1cf11339`, SHA-256 `1cf11339cb0c3a25d78dd8d1fd94c88a50e7175d7122cd562cfb02863df9cb7b`, 56,408,992 bytes | Printed pp. 172–173 (physical pp. 170–171), in page images (100 dpi) and in the text layer; printed pp. 538, 540, 542, 637 and 674–675 in the text layer. The file's publisher and transmission are unauthenticated. No English wording is retained |
| Approved English antiphons | *Antiphonary: Excerpted from the Roman Missal* (ICEL, 2010); `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf`, SHA-256 `e6b82741acc77fb5e0d7c887813f6f2652b4ec088abc8526f5c77320e9762aca`, 1,120,199 bytes | Physical p. 20 (printed p. 12), and the foreword (physical pp. 6–7, printed pp. iv–v), text layer |
| 2008 emendations | *Variationes et additiones in Missali Romano*, *Notitiae* 44 (2008); `artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174`, SHA-256 `74c8d1740284984d0f4d64b2223edf805dadfa55aec8a92f8cfba9ab901eca0f`, 1,280,566 bytes | Physical pp. 50–55 (journal pp. 368–373), text layer |

The 2002 file is a typeset secondary reproduction whose pages carry no folio, so
page numbers given for it are physical pages of the file. "pp. 520-522" and
"pp. 606-607" are the Missal's own cross-references.

## The Night formulary

| Element | Printed locator | Latin incipit | Description (this audit's own wording, from the Latin) |
| --- | --- | --- | --- |
| Entrance Antiphon, first | Ps 2, 7 (no *Cf.*) | *Dóminus dixit ad me: Fílius meus es tu* | A single speaker, the anointed king of the psalm, reports what God has said to him: that he is God's son, and that God has begotten him *hódie*. Finding 1 |
| Entrance Antiphon, second (*Vel:*) | none | *Gaudeámus omnes in Dómino, quia Salvátor noster* | A summons to a joy everyone shares, with its ground stated in the past tense, the Saviour's birth in this world. A second sentence turns to *hódie* and names what the day brings, *pax vera*, and where it comes from, *de cælo*. Finding 2 |
| Collect | — | *Deus, qui hanc sacratíssimam noctem veri lúminis* | Addresses God as the one who has lit up this night, and calls the light *verum*. The petition pairs two places and two states. What is grasped of the light here is grasped as mystery (*mystéria lucis agnóvimus*); what is asked for hereafter is full enjoyment (*gáudiis perfruámur*). Conclusion *Qui tecum*. Finding 3 |
| Prayer over the Offerings | — | *Grata tibi sit, Dómine, quǽsumus, hodiérnæ festivitátis oblátio* | Asks God to welcome what is offered on this feast. The purpose follows. The holy dealings of the altar (*sacrosáncta commércia*) are to leave those who offer bearing the *forma* of the one in whom human *substántia* is already beside God (*tecum*). Conclusion *Qui vivit et regnat in sǽcula sæculórum*. Finding 4 |
| Preface I, II or III | "pp. 520-522" | — | Collated by the owner. The Latin formulary heads its musical setting *Præfatio: De Christo luce. Tonus sollemnis*, which is Preface I, and then refers for the text without chant to *Præfatio de Nativitate*, all three. The altar book's rubric names I, II or III |
| *Communicantes* | rubric | — | Collated by the owner. Said when the Roman Canon is used. The rubric after each Nativity Preface gives the Night Mass, with the Vigil Mass, the form *noctem sacratíssimam … qua* |
| Communion Antiphon | Io 1, 14 (no *Cf.*) | *Verbum caro factum est, et vídimus glóriam eius* | Two clauses of one verse set side by side: the incarnation of the Word, and a sight of his glory which the speakers claim as their own (*vídimus*). Finding 5 |
| Prayer after Communion | — | *Da nobis, quǽsumus, Dómine Deus noster, ut, qui nativitátem* | Starts from the joy of keeping the Redeemer's birth (*frequentáre gaudémus*) and asks that conduct in keeping with it (*dignis conversatiónibus*) may bring the communicants at last into his company (*consórtium*). Conclusion *Qui vivit et regnat in sǽcula sæculórum* |
| Solemn blessing (optional) | "pp. 606-607" | — | Collated by the owner. Its first invocation prints *hanc noctem (diem) sacratíssimam* |

The formulary's rubrics, in order, are:

1. *In Nativitate Domini omnes sacerdotes tres Missas celebrare vel concelebrare
   possunt, dummodo hæ suo tempore celebrentur*, under the heading.
2. *Dicitur Glória in excélsis*, after the Entrance antiphons.
3. *Dicitur Credo. Ad verba Et incarnátus est genuflectitur*, after the Collect.
4. The two lines on the Preface given in the table, then *Quando adhibetur Canon
   romanus, dicitur Communicántes proprium*.
5. *Adhiberi potest formula benedictionis sollemnis, pp. 606-607*, at the end.

It has no Offertory antiphon, Sequence, proper *Hanc igitur*, prayer over the
people, second Collect or colour rubric.

**Agreement.** The altar book agrees in the order of elements, the two Entrance
antiphons with "Or", both scriptural locators without "Cf.", the Gloria, the Creed with
kneeling, the conclusions and the optional blessing. It prints no musical setting of a
Preface at this place. The ICEL excerpt agrees on the three antiphons and their
locators. It also names a psalm for each, in brackets: under **both** Entrance
antiphons, Psalm 2:1, 6–7 and 9–11, from the *Graduale Simplex*, p. 64; under the
Communion antiphon, Psalm 97 (98), from the *Graduale Simplex*, p. 68, or Psalm
147:12–20. These are the compiler's assignments, made to help composers, and not Missal
text. They matter to what may be sung (finding 14).

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1a | `entrance-antiphon-dominus-dixit` | Psalm 2:7b–c | appointed alternative | Latin as in the Clementine Vulgate, public domain. Douay–Rheims Psalm 2:7 as study text |
| 1b | `entrance-antiphon-gaudeamus` | Composed; no scriptural locator | appointed alternative | Latin incipit and original description. The provenance inventory records its body as removed. No English is composed for it |
| 2 | `collect` | *Deus, qui hanc sacratissimam noctem*; long conclusion | required | Latin incipit and original description; body recorded as removed |
| 3 | `first-reading` | Isaiah 9:1–6 (Vulgate 9:2–7); one form | required | Douay–Rheims (Challoner), 9:2–7, labelled as study text, with the differences of finding 6 stated at the verse |
| 4 | `responsorial-psalm` | Psalm 96 (95):1–2a, 2b–3, 11–12, 13; response from Luke 2:11 | required | Douay–Rheims; the title and vv. 4–10 marked as outside the Lectionary's psalm; no English composed for the response |
| 5 | `second-reading` | Titus 2:11–14; one form | required | Douay–Rheims, with the differences of finding 7 stated at the verse |
| 6 | `acclamation` | Luke 2:10–11, adapted | required | Douay–Rheims Luke 2:10–11 beside it as its identified source, with the differences stated; no English composed for the verse |
| 7 | `gospel` | Luke 2:1–14; one form | required | Douay–Rheims, with the differences of finding 8 stated at the verse |
| 8 | `prayer-over-offerings` | *Grata tibi sit, Domine, quaesumus* | required | Latin incipit and original description; body recorded as removed |
| 9a | `preface-nativity-i` | Preface I | appointed alternative | Latin incipit and original description; owner |
| 9b | `preface-nativity-ii` | Preface II | appointed alternative | As 9a |
| 9c | `preface-nativity-iii` | Preface III | appointed alternative | As 9a |
| 10 | `communicantes` | Night form | conditional | Latin incipit and original description; owner |
| 11 | `communion-antiphon` | John 1:14a and c | required | Latin incipit and description; Clementine John 1:14 supplies its words in the public domain. Douay–Rheims John 1:14 as its identified source, with the omission stated |
| 12 | `prayer-after-communion` | *Da nobis, quaesumus, Domine Deus noster* | required | Latin incipit and original description; body recorded as removed |
| 13 | `solemn-blessing` | *Deus infinitae bonitatis* | optional | Latin incipit and original description; owner |

## Findings of this stage

1. **The first Entrance antiphon is Psalm 2:7, not an adaptation.** The tracked
   Clementine Vulgate and the *Nova Vulgata* both have its words exactly. The
   *Nova Vulgata* puts *Praedicabo decretum eius* before them in the same verse,
   where the Clementine ends v. 6 with *praedicans praeceptum ejus*. The antiphon
   does not carry the clause. No *Cf.* is printed, rightly.
2. **The second Entrance antiphon is a composed text.** Neither the Latin nor the
   altar book gives it a locator. In the 2002 text layer its words after
   *Gaudeamus omnes in Domino* stand nowhere else. Its source is a research
   question. The wording *Hodie nobis de caelo pax vera descendit* also opens a
   responsory of Christmas Matins (Roman Breviary, Ratisbon 1888, winter part, p.
   181). The antiphon stands in the *Missale Romanum* of 1970, p. 155, already as an
   alternative and without a locator. The source of its first sentence was not found
   (`research/scope.md` §3.9).
3. **The Collect's opening is shared with Easter.** *Deus, qui hanc sacratissimam
   noctem* opens the Easter Vigil Collect as well (p. 216), where the light is the
   glory of the Lord's resurrection. The *Homiletic Directory* no. 116 draws the
   comparison. The Hadrianum has this Collect at the night Mass with *cuius lucis
   mysteria* where the present Missal has *cuius … mysteria lucis* (finding 9).
   The older order ties *cuius* to the light. The present order was already printed in
   1970, where the conclusion was *Per Dominum*. The *Qui tecum* of 2002 is older than
   that: the Hadrianum has it (line 2664), and so has the older Missal's text printed by
   Guéranger; the Old Gelasian has *Per*. In the present order *cuius* may be read of God or
   still of the light, and *eius* follows it. Both are possible, so nothing may rest
   on either.
4. **The Prayer over the Offerings shares its ending with one other prayer.** *In
   illius inveniamur forma, in quo tecum est nostra substantia* also ends the
   Collect of Saturday in Christmas Time after Epiphany (p. 119). *Commercia* is
   the word of Preface III (*commercium*), so the exchange is named in this Mass
   whichever Preface is said.
5. **The Communion antiphon leaves out words of its verse without a *Cf.*** John 1:14
   begins, in the Clementine and the *Nova Vulgata* alike, *Et Verbum caro factum est,
   et habitavit in nobis; et vidimus gloriam eius, gloriam quasi Unigeniti a Patre*. The
   antiphon drops the opening *Et*, the dwelling among us, and all that follows *gloriam
   eius*. So an argument about "dwelt among us" rests on the verse and not on the
   antiphon. The clause stands in the Communion antiphon of Saint John on 27 December
   (p. 534), and another Communion antiphon in this Missal (p. 115) keeps *gloriam quasi
   Unigeniti a Patre*.
6. **Isaiah 9:1–6 and its numbers.** The Lectionary's verses are 9:2–7 in the
   Clementine and the Douay–Rheims. In the Vulgate's v. 3 the Clementine says that
   God has *not* increased the joy (*et non magnificasti laetitiam*); the *Nova
   Vulgata* says that he has (*et magnificasti laetitiam*), and so does the United
   States text. The *Ordo* itself legislates the point at no. 14: *Versus 3
   interpretari debet secundum hebraicam veritatem*. In the *Ordo*'s own numbering
   that clause stands in v. 2, and v. 3 is the yoke. The rubric therefore appears
   to use the Vulgate's number. That is this audit's inference; the rubric does
   not say which numbering it follows. The Hebrew itself has *not* in its written
   letters and *to it* in the reading noted in the margin, and the affirmative
   follows the second. The Douay–Rheims "hast not increased the
   joy" must be marked at the verse as contrary to what is proclaimed.
7. **Titus 2:11–14.** The Clementine and the Douay–Rheims make v. 11 "the grace of
   God our Saviour"; the *Nova Vulgata*, the *Ordo*'s incipit and the United States
   text speak of a grace that brings salvation to all (*salutaris omnibus
   hominibus*). In v. 13 the Douay–Rheims "of the great God and our Saviour Jesus
   Christ" can be heard as naming two; the United States text names one, Jesus
   Christ, as both God and Saviour. In v. 14 the Clementine has *acceptabilem*, the
   *Nova Vulgata* *peculiarem*, a people that belongs to him. Each difference bears
   on doctrine and is to be stated at the verse. The Greek has *appearing* in v. 13,
   the noun of v. 11's verb. The United States text keeps it; the Latin and the
   Douay–Rheims have *coming*.
8. **Luke 2:1–14.** The reading ends with the angels' song and stops before the
   shepherds set out (vv. 15–20, the Dawn Mass). At v. 2 the Clementine and the
   Douay–Rheims have the enrolment made *by* Cyrinus; the Greek, the *Nova Vulgata* and
   the United States text place it while he governed Syria. At v. 14 the Clementine and
   the Douay–Rheims give peace "to men of good will". The *Nova Vulgata* has *pax in
   hominibus bonae voluntatis*, and the United States text understands the good will as
   God's. The Greek manuscripts divide there between *of good will* and *good will*. V.
   5 has *uxore* in the Clementine, the *Nova Vulgata* and the Douay–Rheims, and only a
   betrothal in the United States text. "Firstborn" (v. 7) stands in all four.
9. **Early seats of the orations, first soundings.** These were read in the repository's
   tracked witnesses and are for research to verify and complete. (a) Hadrianum (Wilson
   1915,
   `artifact.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.pdf-text-layout-6ca97fd7`,
   lines 2657–2705, printed pp. 9–10), 25 December at Saint Mary Major: the Collect
   (from line 2661), with *cuius lucis mysteria in terra cognouimus*; a *Super oblata*
   beginning *Accepta tibi sit*, of the same body as the present prayer (line 2666);
   Preface I of the Nativity; the *Communicantes* in its night form (line 2695); and the
   Prayer after Communion under *Ad complendum* (lines 2701–2703), with *domini nostri
   iesu christi* for *Redemptoris nostri*, a second *nos*, and *pertinere* for
   *pervenire*. (b) Verona (Feltoe 1896,
   `artifact.catholic-church.sacramentarium-veronense.feltoe-1896.nativity-propers-checked-latin-b18f7ad3`):
   the Prayer after Communion in set I (line 6), and *Grata tibi sit … ut tua gratia
   largiente* in set IIII (line 16), nearer to the present opening than the Hadrianum's.
   (c) Gelasianum Vetus (Wilson 1894,
   `artifact.catholic-church.sacramentarium-gelasianum-vetus.wilson-1894.historical-book-ocr-e4500b54`,
   lines 5547–5556): the Collect at *Item de Vigilia Domini, In Nocte*, with *cuius
   lucis mysterium*, and other prayers for the *Secreta* and Postcommunion.
10. **The older chants of the night Mass.** Notes in the margin of one ninth-century
    copy of the Hadrianum (the owner's finding 6 describes the manuscript) name at this
    Mass *Ant. Dominus dixit ad me*, *Resp. Tecum principium*, *All. Dominus dixit ad
    me*, *Off. Laetentur caeli* and *Com. In splendoribus* (line 2679). The first
    Entrance antiphon is therefore old at this Mass. The Communion antiphon now
    appointed is not the one named there. *Laetentur caeli* are the first words of Psalm
    95 (96):11, which the Lectionary's psalm for this Mass now has. The cue gives first
    words only. The *Graduale Romanum* of 1979 (Solesmes, p. 44) has the Offertory with
    Psalm 95:11 and 13, and still has *In splendoribus* (Psalm 109:3) as this Mass's
    Communion. *Verbum caro factum est* stands at the Communion in the Missal of 1970,
    p. 155. The change is therefore the Missal's, made by 1970. Finding 14 gives the
    psalm verses that the chant books set to these chants.
11. **No repeated texts otherwise.** A literal search of the 2002 text layer finds
    both Entrance antiphons, the body of the Collect and the Prayer after Communion
    only at pp. 104–105. *Grata tibi sit* begins two other prayers (pp. 269 and
    508). These are statements about this Missal only.
12. **The 2008 variations.** The list names no page, locator or word of the Night
    formulary, of its Prefaces, its *Communicantes* or its blessing. It names pp.
    158, 160, 165, 166, 168 and 182 of Christmas Time and pp. 513, 530, 581, 605 and
    616 of the Order of Mass. That shows no listed change; it does not show the 2002
    and 2008 pages to be identical.
13. **The psalm's last verse.** At Psalm 96 (95):13 the Greek, both Latin texts and the
    Douay–Rheims say that the Lord comes to judge; the United States psalm says that he
    comes to rule. The Hebrew verb covers both. An argument from *judge* rests on the
    study text and must say so.
14. **What is printed in the Missal is not all that may be sung.** General Instruction
    nos. 48 and 87, in the United States text, allow at the Entrance and the Communion
    the Missal's antiphon, or the antiphon *with its psalm* from the *Graduale Romanum*,
    or the antiphon and psalm of the *Graduale Simplex*, or another approved chant.
    Three books show what the psalms are. The *Graduale Romanum* of 1979 sets Psalm 2:1,
    2 and 8 to *Dominus dixit ad me* (pp. 41–42) and Psalm 109:1–5 and 7 to its own
    Communion, *In splendoribus* (p. 44). The *Graduale Simplex* (second typical edition
    of 1975, reprinted 2007, pp. 64–69) has one set of chants for the whole day of the
    Nativity: at the Entrance *Dominus dixit ad me* with Psalm 2:1, 6, 8, 9, 10, 11 and
    the close of the psalm; at the Offertory *Laetentur caeli* with Psalm 95:1–3, 8b–9a
    and 13; at the Communion *Viderunt omnes* with Psalm 97. The ICEL *Antiphonary* sets
    Psalm 2:1, 6–7 and 9–11 under *Gaudeamus omnes* as well. So Psalm 2 may be sung
    where the second antiphon is chosen, verse 7 included, and the verse *rejoice unto
    him with trembling* (2:11) may be sung with either antiphon. No record of this guide
    may say without qualification that these verses are not sung or not heard. It may
    say that the Missal does not print them.

## Relationship classes, preliminary

| Join | Class | Basis |
| --- | --- | --- |
| The three readings to the day | seasonal or ritual | *Praenotanda* no. 95: the readings of the Vigil and the three Masses are chosen from the Roman tradition |
| Psalm to first reading | responsorial | GIRM 61 |
| Response to Gospel; Alleluia verse to Gospel | textual observation; acclamatory | Both adapt Luke 2:10–11, which the Gospel then proclaims. The *Ordo* cites Lc 2, 11 and Lc 2, 10-11 |
| Every join between a Missal text and a reading | source-grounded synthesis or editorial or AI proposal, unless research documents it | The Missal's texts and the readings are assigned by different books |

## Branches

The branch IDs and resolutions are those of `research/context.md`, *Branches and
other text-bearing parts of this Mass*, and stand here unchanged. Three of them
govern what may be argued:

- `entrance-antiphon-choice`: no reading may assume that both antiphons are heard,
  or that either one is. Nor may it assume that Psalm 2 is unheard where the second is
  used (finding 14).
- `nativity-preface-choice`: no reading may assume one Preface.
- `nativity-readings-faculty`: the three Masses of the day may exchange readings
  for pastoral reasons. The guide studies no. 14 as appointed.

## Rights and outstanding

The Latin typical text and the approved English are both treated as protected.
The descriptions above were written from the Latin and then compared with the
altar book's English, and none follows its wording. The same comparison falls to
every later description. The governing records are
`guidance/liturgical-text-publication-policy.md` and the Nativity rows of
`src/sources/inventories/postconciliar-proper-latin-provenance-v1.toml` and
`postconciliar-proper-translations-v1.toml`. The first records a public-domain
route for the Latin of *Dominus dixit ad me* only. The second holds renderings
made for this project of the Prayer over the Offerings and the Prayer after
Communion; they are not used here.

Outstanding: page images of the 2008 reprint; a publisher-identified printing of
the United States altar book; the printed United States Lectionary; the source of
the first sentence of *Gaudeamus omnes … quia Salvator noster*; page-image
checks of the tracked sacramentaries; and entry of this collation in the shared
owner.
