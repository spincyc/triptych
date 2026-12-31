# `PC-S07-ABC` — Target Composition Audit (Claude edition, es-US)

**Formula:** `PC-S07-ABC`, Solemnidad de Santa María, Madre de Dios
**Canonical Missal owner:** [Mary, the Holy Mother of God (es-US)](../../shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-30, research stage (iteration 0) of the `proper-study` v26 production, run `71cd26158a656fc3`
**Provider:** Anthropic Claude (Claude Opus 5.6)

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions.
The Missal formulary's witnesses, locators, incipits and variation check belong
to the owner and are not restated. The Lectionary witnesses, with their hashes
and page locators, are in [`research/context.md`](../research/context.md); this
record states what the research stage checked and found.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Date, rank, Lectionary no. 18 and every reading boundary | `research/context.md` (the 2027 national calendar, the 1981 *Ordo lectionum Missae*, the day's Spanish readings page), read on 30 December 2026 by context resolution and not fetched again at this stage |
| Missal elements, their order and rubrics | The owner, written the same day from the 2002 Latin and the 2008 corrections. Not fetched again |
| Lectionary Latin | The *Nova Vulgata* at the six loci, as context resolution compared it. This stage used the tracked Clementine verse files beside it, because the Torres Amat and the Latin authors follow the older Latin |
| Greek and Hebrew | SBLGNT at Luke 1:33 and 2:16-21; the Byzantine text of Gal 4:4-7, whose file notes the critical readings; the Westminster Leningrad text of Ps 67. No Greek text of Hebrews and no Hebrew text of Numbers is registered in a form this stage could use; there the authors who quote the Greek or report the Hebrew are the evidence, and `research/scope.md` section 2 says so |
| Spanish study text | The Torres Amat verse files at Nm 6, 22-27; Sal 66, 1-8; Is 9, 2. 6-7; Lc 1, 31-33 and 2, 15-21; Gal 4, 3-7; Hb 1, 1-2 and 13, 8, each compared word by word with its page image on 30 December 2026 (eight leaves; `research/scope.md` section 2.3) |
| United States General Instruction in Spanish | Chapters II and VII, read in the registered captures (nos. 48, 51, 53, 61, 62, 66, 68, 74, 87, 365-367). This supplies what `research/context.md` marked "Not read again". The one repeat request for the chapter VIII capture answered HTTP 503, so nos. 372, 374 and 376 rest on the Latin and on the Holy See's Spanish text |
| The source of *Salve, sancta Parens* | Sedulius, *Carmen paschale* II.63-64, read in Huemer's critical edition (CSEL 10, 1885, p. 48), text and apparatus, on the page image |
| The Spanish *Misal* and the printed *Leccionarios* | Not held and not read. No Spanish of either book is reproduced here |

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon-a` | *Salve, sancta Parens*; no biblical citation; from Sedulius (owner finding 4) | appointed alternative | Latin public domain (owner finding 6); Spanish by description only |
| 2 | `entrance-antiphon-b` | *Lux fulgebit hodie super nos*; Cf. Is 9, 1. 5 (Vulgata 9, 2. 6); Lc 1, 33 | appointed alternative | Latin public domain (owner finding 6); Spanish by description only. The Torres Amat at Is 9, 2. 6 and Lc 1, 33 may stand as its identified source, labelled, never as the antiphon |
| 3 | `collect` | *Deus, qui salutis aeternae*, with the close corrected in 2008 | required | Latin public domain (owner finding 6); Spanish by description only |
| 4 | `first-reading` | Nm 6, 22-27 | required | Torres Amat, labelled as study text; no *Leccionario* text |
| 5 | `responsorial-psalm` | Sal 66 (67), 2-3. 5. 6 y 8; R. 2a | required | Torres Amat at Sal 66, both numberings; vv. 1, 4 and 7 marked as not sung; no Spanish composed for the response |
| 6 | `second-reading` | Gal 4, 4-7 | required | Torres Amat |
| 7 | `gospel-acclamation` | Hb 1, 1-2, ending at *in Filio* and without *multisque modis* in the *Ordo* | required | Torres Amat Hb 1, 1-2, marked as the fuller source |
| 8 | `gospel` | Lc 2, 16-21 | required | Torres Amat |
| 9 | `prayer-over-offerings` | *Deus, qui bona cuncta inchoas benignus et perficis* | required | Latin incipit and Spanish description only |
| 10 | `preface` | *Praefatio I de beata Maria Virgine*, *De maternitate beatae Mariae Virginis*, with *Et te in maternitate* | required | Latin incipit and Spanish description only |
| 11 | `communicantes` | The *Communicantes* proper to the Nativity and its octave | conditional | Latin name and Spanish description only |
| 12 | `communion-antiphon` | *Iesus Christus heri et hodie*; Hb 13, 8 | required | Latin incipit and Spanish description only; Torres Amat Hb 13, 8 as source |
| 13 | `prayer-after-communion` | *Sumpsimus, Domine, laeti sacramenta caelestia* | required | Latin incipit and Spanish description only |
| 14 | `solemn-blessing` | *Initio anni*, *Deus, fons et origo totius benedictionis* | optional | Latin incipit and Spanish description only |

## Findings of this stage

1. **The first antiphon and its poem.** Huemer prints *Salve, sancta parens,
   enixa puerpera regem, / qui caelum terramque tenet per saecula*. The Missal
   has *regit* and *in saecula saeculorum*. For *tenet* his apparatus reports
   *regit* from the old edition of Parrhasius and from Poelmann's notes, and
   says of it that it is Remigius's paraphrase. So *regit* is not a change made
   by the Missal alone: it stood in the poem's printed tradition. The close is
   the liturgy's. The critical edition answers the first open question of the
   owner; how old the antiphon is remains open.
2. **The psalm echoes the blessing in the texts, not by a rubric.** Ps 66
   (67), 2 asks for what Nm 6, 24-25 gives: blessing, mercy and the shining of
   God's face. In the Hebrew and the *Nova Vulgata* v. 2 names mercy once. The
   older Latin, the Greek and the Torres Amat name it twice; Eusebius says the
   second plea is not in the Hebrew, and Bellarmine reports the same.
3. **The psalm's salvation and the Gospel's Name.** V. 3 has *salutare tuum*,
   Hebrew *yeshu'atekha*. Hilary says this word is, in Hebrew, *Jesus*. Jerome
   says the same in his homily on the psalm, and both quote the angel's word
   to Joseph (Mt 1, 21). That makes the join documented reception and not only
   an editor's observation. The Hebrew word is a common noun of the same root
   as the Name; the two authors say more than the grammar does.
4. **The second reading's Greek.** The same participle, γενόμενον, stands twice
   in 4, 4, and the Latin keeps both as *factum*. The proclaimed Spanish and the
   Torres Amat each vary it. At 4, 6 the witnesses divide between "your hearts"
   and "our hearts"; at 4, 7 between "heir through God" and "heir of God through
   Christ". No reading in this leaf rests on either difference.
5. **Luke 2, 17.** The Greek ἐγνώρισαν is "they made known". The older Latin
   and the Torres Amat have the shepherds recognize or make sure of the word.
   Lapide knows both senses. The documents explain the proclaimed sense and may
   name the other.
6. **Study-text additions.** The translator's italic words are at Nm 6, 25
   «apacible»; Sal 66, 3 «oh Señor», v. 4 «mio», v. 6 «mio»; Gal 4, 6 «esto es»
   and «mio», v. 7 «por Christo»; Hb 1, 2 «Jesu-Christo» and «y cuanto ha
   existido en ellos»; Hb 13, 8 «de los siglos»; Lc 2, 20 «por el Ángel»; Is 9,
   6 «ó la divisa del rey», v. 7 «reinar» and «es el que». They are omitted or
   marked when quoted. «Por Christo» at Gal 4, 7 is italic in the print although
   part of the Greek tradition reads it.
7. **The Collect is old on this day.** The Hadrianum already has *Deus, qui
   salutis aeternae* for the octave of the Lord at Saint Mary, closing *per quam
   meruimus auctorem vitae suscipere* (Wilson, p. 16). The close restored in
   2008 is therefore the older form. This bears on the owner's open question on
   early witnesses, which stays the owner's to settle.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| The three readings to the day | seasonal or ritual | *Praenotanda* 95 a: the readings treat of the Virgin Mother of God and of the giving of the Name of Jesus. It does not say which reading carries which |
| Psalm to first reading | responsorial | General Instruction 61. The shared words are a textual observation; Lapide says Ps 66 repeats the blessing of Numbers, and that is documented reception |
| Acclamation to Gospel | acclamatory | General Instruction 62 |
| The Name put on Israel (Nm 6, 27) and the Name of the child (Lc 2, 21) | source-grounded synthesis | The pairing of the two verses is the study's own. Benedict XVI, homily of 1 January 2012, says that the blessing comes from God's Name, Jesus, and from his human face. That is documented reception of the blessing (he quotes Nm 6, 24-26), but he quotes neither Nm 6, 27 nor Lc 2, 21. Cyril of Alexandria, *De adoratione* XI, explains the lifting of the face in Nm 6, 26 as the Father's glorifying the Son with the Name above every name (Phil 2, 9), but does not name Lc 2, 21. No older author read joins Nm 6, 27 to the circumcision |
| Nm 6, 22-27 to adoption in the Spirit | documented reception | Cyril, the same place, with Eph 1, 3-5. He does not cite Gal 4, so the step to the second reading is the study's own |
| Nm 6, 25 to the Incarnation | documented reception | Cyril, *De adoratione* XI: the Father's face is the Son, who has shone on us; Theodoret, *Quaest. in Num.* 11 |
| Sal 66 to the Name and to the Incarnation | documented reception | Name or saving name: Hilary, Jerome (*Tractatus*), Cassiodorus. Incarnation: Cyril, Theodoret, Bellarmine. The earth of v. 7 as Mary: Jerome, in both his works on the psalm; v. 7 is not sung at this Mass |
| Gal 4, 4 to the circumcision (Lc 2, 21) | documented reception | Augustine, *Exp. Gal.* 30; Ambrose on Luke II.55; Bede, Homily I.10; Cyril on Luke; Thomas, III.37.1 |
| Lc 2, 19 to the hearer | documented reception | Jerome, homily on the Nativity: as she compared in her heart, let us ponder in ours. Bede tells his hearers to imitate the Lord's Mother in keeping his words, but at Lc 2, 51 |
| Hb 1, 1 to Mary | documented reception | Bernard, *Super missus est* IV.11, which cites the verse's words of her consent, not of her pondering |
| Hb 1, 2 to the Virgin's childbearing, to "of a woman" and to Hb 13, 8 | documented reception | Cyril in the Greek catena on Hebrews (Cramer VII, p. 122). One witness |
| Hb 1, 1 to Gal 4, 4 | documented reception | Leo, Sermon 25, 4, with words that recall Hb 1, 1 and do not name it |
| Hb 13, 8 to the day | documented reception | Bernard, *In vigilia nativitatis* VI.3 (with Is 9, 6); Gregory of Nazianzus, *Oration* 38, 2 (with Is 9, 6, at the Nativity); Athanasius, *Ad Epictetum* 5 (the circumcised body); Lapide on the verse (the Name given at the circumcision) |
| *Salve, sancta Parens* to Gal 4, 4 or Lc 2 | source-grounded synthesis | Sedulius writes of the Virgin Mother; no witness read joins the antiphon to these readings |
| The orations, Preface and blessing to the readings | source-grounded synthesis or editorial or AI proposal | `research/interpretations.md` labels each |

## Branches

The branch IDs of `research/context.md` stand unchanged and unselected. The
United States Spanish General Instruction confirms the resolutions that rest on
nos. 48 and 87 (four options each for the Entrance and the Communion chant), 61
(the psalm's approved alternatives, and no song in its place) and 365 a-d.

## Chronology

`research/chronology-inputs.toml` gives the fourteen keys in order with the
es-US owner as `shared_owner`. Its findings are in `research/scope.md` section 9.

## Outstanding

The printed Spanish *Misal* and *Leccionarios* are not held. The chapter VIII
capture of the United States Spanish General Instruction was not reached. The
owner keeps its own open questions.
