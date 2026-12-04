# `PC-S03-B` — Target Composition Audit (Claude edition)

**Formula:** `PC-S03-B`, Third Sunday of Advent, Year B
**Canonical Missal owner:** [Third Sunday of Advent](../../shared/formularies/pc-s03-third-sunday-of-advent/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-03, research stage (iterations 0 and 1) of the `proper-study` v20 production, run `6ebc2e3cd4749e63`
**Provider:** Anthropic Claude

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions.
The Missal formulary's witnesses belong to the owner. The Lectionary witnesses,
with hashes and page locators, are in
[`research/context.md`](../research/context.md).

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Sunday, cycle, occurrence, Lectionary no. 8 and every reading boundary | `research/context.md`. Its receipts were hashed again on 3 December 2026 and all match it. The readings page (`5b57ea68…`) was read again for the findings below; its wording is described, not transcribed |
| Missal elements | The owner. The Latin formulary, Preface I and the Advent blessing were read again in the 2002 artifact's text layer (`0b458944…`, physical pp. 92–93, 311 and 370–371); nothing differs from the owner's table |
| Lectionary Latin | The *Nova Vulgata* on the Holy See's site: Isaiah 35:4–7 and 61:1–62:8 (`9c9c78c4…`), Luke 1:46–56 and 4:18–22 (`e87c89af…`), John 1:6–33 (`bea22a15…`), 1 Thessalonians 5:16–28 (`b0f61575…`) and Philippians 4:4–8 (`3ffa8bf1…`). |
| Study text | The tracked Douay–Rheims (Challoner) and Clementine Vulgate at the same places |
| Branch rubrics | `research/context.md`; not read again |

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Gaudete in Domino semper*. Philippians 4:4–5, abridged (owner findings 1 and 4) | required | Latin incipit and original description. Douay–Rheims Philippians 4:4–5 may stand beside it as the identified source, with v. 5a marked as not sung; no English is composed for the antiphon |
| 2 | `collect` | *Deus, qui conspicis populum tuum*; long conclusion | required | Latin incipit and original description (owner finding 6) |
| 3 | `first-reading` | Isaiah 61:1–2a, 10–11; one form, two segments; vv. 2b–9 omitted (finding 1) | required | Douay–Rheims (Challoner), labelled as study text; v. 2 shown as partial |
| 4 | `responsorial-psalm` | Luke 1:46–48, 49–50, 53–54; response Isaiah 61:10b (finding 2) | required | Douay–Rheims; the narrative words of v. 46 and vv. 51–52 and 55 marked as not sung; no English is composed for the response |
| 5 | `second-reading` | 1 Thessalonians 5:16–24 (finding 3) | required | Douay–Rheims |
| 6 | `acclamation` | Alleluia verse, Isaiah 61:1 as cited in Luke 4:18 (finding 4) | required | Douay–Rheims Luke 4:18, with the words not sung marked; no English is composed for the verse |
| 7 | `gospel` | John 1:6–8, 19–28; one form, two segments; vv. 9–18 omitted (finding 5) | required | Douay–Rheims |
| 8 | `prayer-over-offerings` | *Devotionis nostrae tibi, Domine*; short conclusion | required | Latin incipit and original description (owner finding 7) |
| 9 | `preface` | Preface I of Advent, *De duobus adventibus Christi* | required | Latin incipit and original description |
| 10 | `communion-antiphon` | *Dicite: Pusillanimes, confortamini*. Cf. Isaiah 35:4 (owner findings 2 and 5) | required | Latin incipit and original description. Douay–Rheims Isaiah 35:4 may stand beside it as the identified source, with the differences stated |
| 11 | `prayer-after-communion` | *Tuam, Domine, clementiam imploramus*; short conclusion | required | Latin incipit and original description (owner finding 8) |
| 12 | `solemn-blessing` | Solemn blessing *In Adventu* | optional | Latin incipit and original description (owner finding 9) |

No Offertory antiphon, Sequence, proper Eucharistic Prayer insert, prayer over
the people, second Communion antiphon or reading alternative is appointed. The
approved United States English of the Missal and of the Lectionary is
reproduced nowhere in this leaf.

Two prayers have a wider lawful route. The Prayer over the Offerings may be
quoted in Latin from Feltoe's public-domain text, which agrees with the Missal
word for word, beside the reviewed project translation in
`src/sources/inventories/postconciliar-proper-translations-v1.toml`. The same
inventory carries Cummiskey's public-domain English (1861) of the older form of
the Prayer after Communion, which differs from the Missal in the word order of
its opening; if used, it is labelled as the older prayer's. The default above
stands if a study needs neither.

## Findings of this stage

1. **Isaiah 61 in the Lectionary's Latin.**
   - *V. 1, to whom.* The *Nova Vulgata* has *mansuetis*, the meek, as the
     Clementine and the Douay–Rheims do. The United States reading has the
     poor, as Luke's citation and the Septuagint do. Jerome gives both,
     *pauperibus, sive mansuetis*. At the United States Mass the first reading
     and the Alleluia verse therefore name the same people; in the Latin they do
     not.
   - *V. 2, the day.* The *Nova Vulgata* and the Clementine have *diem ultionis*,
     a day of vengeance. The United States reading gives the day the sense of
     justice done for the wronged. A reader of the Douay–Rheims meets a harsher
     word than the assembly hears. An argument about the two halves of the verse
     must hold with either.
   - *V. 10, the bridal pair.* *Quasi sponsum decoratum corona et quasi sponsam
     ornatam monilibus suis* stands alike in the *Nova Vulgata* and the
     Clementine. Augustine's Latin has a headdress for the bridegroom (*mitram*)
     and ornament for the bride. His reading rests on the two figures in one
     mouth, which every text has.
   - *Who speaks.* The text changes speaker without saying so. The one sent by
     God speaks in vv. 1–3, the Lord in v. 8, and the one clothed in salvation in
     v. 10. Because vv. 2b–9 are not read, the two first persons stand side by
     side at Mass and sound like one speaker.
2. **The Magnificat as responsory.** The response is *Exsultabit anima mea in Deo
   meo* (Isaiah 61:10b). Luke 1:47 has *exsultavit spiritus meus in Deo salvatore
   meo*. The two lines share their verb and *in Deo … meo* in the Latin. The
   Lectionary prints the canticle under the heading of a psalm. Left out are the
   scattering of the proud and the casting down of the mighty (vv. 51–52) and
   the promise to Abraham (v. 55).
3. **1 Thessalonians 5:23.** *Integer* stands with *spiritus* in the Latin; the
   United States reading applies the wholeness to all three nouns. *Servetur*
   is one verb for spirit, soul and body. The *Ordo*'s titulus keeps the three
   nouns, the coming and the verb. The reading leaves out the fainthearted of
   v. 14 (*consolamini pusillanimes*), the word the Communion antiphon sings.
4. **The Alleluia verse** joins *evangelizare pauperibus* to *misit me* and does
   not sing the anointing. The *Nova Vulgata* and the United States verse join
   the good news to the anointing. An argument from the anointing may use the
   first reading, which names it in every text.
5. **The Gospel.**
   - *V. 26.* *Stat* in the *Nova Vulgata*, *stetit* in the Clementine and in the
     Latin Fathers read here. The United States reading has the present, and its
     last verb has the sense of knowing who someone is. Gregory's and Augustine's
     explanations turn on *medius* and on not knowing, which every text has.
   - *V. 27.* The Clementine and the Douay–Rheims add *qui ante me factus est*.
     The *Nova Vulgata* and the United States text do not. No interpretation here
     rests on those words.
   - *V. 21.* The United States reading asks about one definite Prophet. The Latin
     has no article; Aquinas (on John 1:21) notes that the Greek has one.
   - *Vv. 9–18* are not read: the true light, the world that did not know him,
     and the Word made flesh. The Gospel reaches *quem vos non scitis* without
     the Prologue's own explanation of not being known (v. 10).

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| First reading, second reading and Gospel to the season | seasonal or ritual | *Praenotanda* nos. 67 and 93 (`research/context.md`) |
| Canticle to first reading | responsorial; textual observation; documented reception | GIRM 61. The response is the reading's own v. 10b, and Luke 1:47 shares its words. Lapide, on Luke 1:47, says that Mary's words allude to Isaiah 61:10 |
| Alleluia verse to first reading | textual observation | Luke 4:18 cites Isaiah 61:1; Jesus says it is fulfilled in him (Luke 4:21, not read) |
| Alleluia verse to Gospel | acclamatory | GIRM 62 |
| John's cry (John 1:23) to Isaiah 61:10 | documented reception | Cyril of Jerusalem, *Catechesis* 3.2, sets John's "Make straight the way" beside Isaiah 61:10 and addresses both to those preparing for baptism |
| John's sandal (John 1:27) to the bridegroom | documented reception | Gregory, *Hom. in Ev.* 7.3, with John 3:29; Aquinas reports it on John 1:27. Neither cites Isaiah 61:10. Its bridegroom is joined to theirs by this editor |
| Entrance antiphon to second reading | textual observation; documented reception | *Semper* and *gaudete* in both. Aquinas cites 1 Thessalonians 5:16 on Philippians 4:4 |
| Communion antiphon's verse to the year and the day (Isaiah 61:2; Luke 4:19) | documented reception, of the verse and not of the antiphon | Lapide, on Luke 4:19, quotes Isaiah 35:4 to explain the day of vengeance |
| Communion antiphon to the second reading's context | documented reception, outside the appointed verses | Aquinas cites Isaiah 35:4 on *consolamini pusillanimes* (1 Thessalonians 5:14, not read) |
| Preface I to John's denial that he is Elijah | source-grounded synthesis | Augustine (*Tract. in Ioh.* 4.5–6) and Gregory (*Hom. in Ev.* 7.1) explain the denial by the two comings the Preface names. Neither speaks of the Preface |
| Every other join among the Missal texts and the Year B readings | source-grounded synthesis or editorial or AI proposal | `research/interpretations.md` labels each |

## Branches

The branch IDs and resolutions of `research/context.md` stand unchanged:

| Branch ID | Status | Places affected | Resolution |
| --- | --- | --- | --- |
| `preface-ii-of-advent` | not applicable | 9 | Not said on 13 December. Its lines on John and on rejoicing carry no argument here |
| `eucharistic-prayer-with-appointed-preface` | permitted | 9 and the Eucharistic Prayer | Unselected |
| `eucharistic-prayer-iv-with-preface` | not applicable | 9 and the Eucharistic Prayer | GIRM 365 d's conditions are not met |
| `entrance-or-communion-chant-substitution` | permitted | 1, 10 | Unselected. Where another chant is sung, no claim resting on the antiphon holds |
| `psalm-or-acclamation-chant-substitution` | permitted | 4, 6 | Unselected. Where a common psalm is sung, the Magnificat is not heard |
| `offertory-chant` | permitted | preparation of the gifts | Unselected. The Missal prints none |
| `sprinkling-rite` | ritual substitution | Introductory Rites | Unselected |
| `ritual-or-various-needs-mass` | not applicable | whole Mass | Excluded on the Sundays of Advent |
| `concluding-blessing-form` | permitted | 12 | Unselected |
| `local-proper-calendar` | not applicable | whole Mass | No local celebration displaces this Sunday |
| `advent-wreath` | not applicable | before Mass or before the Collect | Adds no text |

## Outstanding

The printed United States Lectionary volume and a named altar-book printing were
not collated.
