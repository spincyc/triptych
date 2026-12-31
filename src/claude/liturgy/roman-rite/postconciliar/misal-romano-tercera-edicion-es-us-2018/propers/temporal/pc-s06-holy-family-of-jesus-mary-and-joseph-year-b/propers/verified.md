# `PC-S06-B` — Target Composition Audit (Claude edition, es-US)

**Formula:** `PC-S06-B`, Sagrada Familia de Jesús, María y José, Year B
**Canonical Missal owner:** [The Holy Family of Jesus, Mary and Joseph (es-US)](../../shared/formularies/pc-s06-holy-family-of-jesus-mary-and-joseph/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-30, research stage (iteration 0) of the `proper-study` v26 production, run `14aab741725684c4`
**Provider:** Anthropic Claude (Claude Opus 5.6)

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions. The
Missal formulary's witnesses, locators, incipits and variation check belong to
the owner and are not restated. The Lectionary witnesses, with their hashes and
page locators, are in [`research/context.md`](../research/context.md); this
record states what the research stage checked and found.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Date, rank, Lectionary no. 17 and every reading boundary | `research/context.md` (the two national calendars, the 1981 *Ordo lectionum Missae*, the day's Spanish readings page), read on 30 December 2026 by context resolution. This stage fetched only the readings page again: HTTP 200, and the same SHA-256 as the context records |
| Missal elements, their order and rubrics | The owner, written from the 2002 Latin and the 2008 corrections. Not fetched again |
| Lectionary Latin | The *Nova Vulgata* at every appointed locus, beside the tracked Clementine verse files, because the Torres Amat and the Latin authors follow the older Latin |
| Greek and Hebrew | Nestle's text of 1904 for Luke, Colossians and Hebrews; Swete's Septuagint for Sirach, Genesis, the two psalms and Baruch; the Westminster Leningrad text for Genesis and the two psalms. No Hebrew of Sirach was read (`research/scope.md` section 2.2) |
| Spanish study text | The Torres Amat verse files at every appointed verse and at the two antiphons' sources, compared word by word with the page image on 30 December 2026 (twelve leaves; `research/scope.md` section 2.3) |
| United States General Instruction in Spanish | Chapters II, VII and VIII in the registered captures: nos. 48, 51, 53, 61, 62, 66, 68, 74, 87, 363-365 and 372-375. This closes the gap that `research/context.md` marks under "General Instruction states read" |
| The Spanish *Misal* and the printed *Leccionarios* | Not held and not read. No Spanish of either book is reproduced here |

## Ordered textual units

"Principal" and "option" are the *Ordo*'s two sets. The principal set serves
Years A, B and C. The option belongs to Year B alone. The Gospel is Year B's in
either set.

| Order | Key | Unit and boundary | Status | Rights disposition |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Venerunt pastores festinantes*; Lc 2, 16, adapted | required | Latin incipit; Spanish by description. Torres Amat Lc 2, 16 as labelled source |
| 2 | `collect` | *Deus, qui praeclara nobis sanctae Familiae* | required | Latin incipit; Spanish by description |
| 3a | `first-reading-sirach` | Eclo 3, 3-7. 14-17a | appointed alternative (principal, every year) | Torres Amat, labelled as study text; no *Leccionario* text |
| 3b | `first-reading-genesis` | Gn 15, 1-6; 21, 1-3 | appointed alternative (option, Year B) | Torres Amat |
| 4a | `responsorial-psalm-128` | Sal 127 (128), 1-2. 3. 4-5; R. cf. 1 | appointed alternative (principal, every year) | Torres Amat; no Spanish composed for the response |
| 4b | `responsorial-psalm-105` | Sal 104 (105), 1b-2. 3-4. 5-6. 8-9; R. 7a. 8a | appointed alternative (option, Year B) | Torres Amat; no Spanish composed for the response |
| 5a | `second-reading-colossians` | Col 3, 12-21 | appointed alternative (principal, every year) | Torres Amat |
| 5b | `second-reading-colossians-short` | Col 3, 12-17 | conditional: listed by the two national calendars, not by the 1981 *Ordo* or the Spanish page | Torres Amat; never offered as a form of the Spanish *Leccionario* |
| 5c | `second-reading-hebrews` | Hb 11, 8. 11-12. 17-19 | appointed alternative (option, Year B) | Torres Amat |
| 6a | `acclamation-colossians` | Col 3, 15a. 16a | appointed alternative (principal, every year) | Torres Amat as source, marked as fuller |
| 6b | `acclamation-hebrews` | Hb 1, 1-2, ending at the Son | appointed alternative (option, Year B) | Torres Amat as source, marked as fuller |
| 7a | `gospel-long` | Lc 2, 22-40 | appointed alternative (Year B, longer) | Torres Amat |
| 7b | `gospel-short` | Lc 2, 22. 39-40 | appointed alternative (Year B, shorter) | Torres Amat |
| 8 | `prayer-over-offerings` | *Hostiam tibi placationis offerimus, Domine* | required | Latin incipit; Spanish by description |
| 9a | `preface-nativity-i` | *Quia per incarnati Verbi mysterium* | appointed alternative | Latin incipit; Spanish by description |
| 9b | `preface-nativity-ii` | *Qui, in huius venerandi festivitate mysterii* | appointed alternative | Latin incipit; Spanish by description |
| 9c | `preface-nativity-iii` | *Per quem hodie commercium nostrae reparationis effulsit* | appointed alternative | Latin incipit; Spanish by description |
| 10 | `communicantes` | *Communicantes, et diem sacratissimum celebrantes, quo* | conditional: Eucharistic Prayer I | Latin incipit; Spanish by description |
| 11 | `communion-antiphon` | *Deus noster in terris visus est*; Bar 3, 38, adapted | required | Latin incipit; Spanish by description. Torres Amat Bar 3, 38 as labelled source |
| 12 | `prayer-after-communion` | *Quos caelestibus reficis sacramentis* | required | Latin incipit; Spanish by description |

## Collation, verse by verse

The first column of senses reports what the bishops' Spanish page says, in
English and not in its words. "None" means that no difference which changes the
sense was found among the texts compared. Sirach and the psalms are numbered as
the Vulgate numbers them; the Greek of Sirach counts one or two verses lower.

### Principal set, every year

| Verse | Spanish page, sense | Torres Amat, Latin, Greek or Hebrew |
| --- | --- | --- |
| Eclo 3, 3 | God honours the father and upholds the mother's right over the children | TA and Clementine agree in sense. The Clementine has *judicium matris exquirens, firmavit in filios* |
| Eclo 3, 4 | The one who honours a father is cleansed of sin | **Differs.** TA and Clementine: whoever loves **God**. The Greek (ὁ τιμῶν πατέρα) and the *Nova Vulgata* agree with the page. The TA's own footnote refers the verse to honouring parents |
| Eclo 3, 5 | Honouring a mother is like storing treasure | None |
| Eclo 3, 6 | Joy in one's own children; prayer heard | None |
| Eclo 3, 7 | Long life; whoever obeys **the Lord** comforts his mother | **Differs.** TA, Clementine and *Nova Vulgata*: whoever obeys the **father** comforts the mother. The page follows the Greek |
| Eclo 3, 14 | Care for a father in old age | None |
| Eclo 3, 15 | Though his mind fail, be patient, and do not despise him from your own full vigour | TA and Clementine agree (*in virtute tua*), as does the Greek. The *Nova Vulgata* has "all the days of his life" |
| Eclo 3, 16 | The good done to one's **father** is not forgotten | **Differs.** TA and Clementine put *eleemosyna patris* in v. 15 and here speak of the **mother's** failings. The Greek (alms to a father; in place of sins) has no mother here |
| Eclo 3, 17a | It will be counted against one's sins; **no image of a house** | **Differs.** TA: justice will be the foundation of your house or building; Clementine and *Nova Vulgata*: *in justitia aedificabitur tibi*. The verb of building is in the Greek of v. 16 |
| Sal 127, 1 | Blessed is **the one** who fears the Lord and walks in his ways | Hebrew and *Nova Vulgata* singular; TA, Clementine and Greek plural |
| Sal 127, 2 | Third person | The Hebrew, Greek, Latin and TA turn here to "you" |
| Sal 127, 3 | The wife as a fruitful vine in the middle of the house; children as olive shoots | *In lateribus domus*; the Hebrew has the inner parts. Third person again on the page |
| Sal 127, 4 | So is the one who fears the Lord blessed | None |
| Sal 127, 5 | The Lord's blessing from Sion; to see Jerusalem's prosperity | TA adds a clause of enjoying it, in italics. The page turns here to "you" |
| Col 3, 12 | A list of five virtues for God's chosen | TA «modestia» stands for the Greek πραΰτητα, gentleness |
| Col 3, 13 | As the **Lord** forgave | Greek ὁ Κύριος in Nestle; Chrysostom comments a text with "Christ" |
| Col 3, 14 | Love, the bond of perfection | None |
| Col 3, 15 | Christ's peace is to **reign** | Greek βραβευέτω, to act as umpire; Clementine *exsultet*; *Nova Vulgata* *dominetur*; TA «triunfe» |
| Col 3, 16-17 | The word of Christ dwells in abundance; everything in the name of the Lord Jesus | TA adds glosses, all italic |
| Col 3, 18 | Wives are to **respect the authority** of their husbands, as the Lord wants | Greek ὑποτάσσεσθε, Latin *subditae estote*, TA «estad sujetas»: be subject. The page's sense is milder than the verb |
| Col 3, 19 | Husbands are to love and not be harsh | None |
| Col 3, 20 | Children obey in everything; it pleases the Lord | None |
| Col 3, 21 | Fathers are not to ask too much, or the children will lose heart | Greek μὴ ἐρεθίζετε, do not provoke; ἀθυμῶσιν, lose heart |
| Col 3, 15a. 16a (acclamation) | Peace reigning; the word dwelling richly | The *Ordo* has *dominetur* |

### Option for Year B

| Verse | Spanish page, sense | Torres Amat, Latin, Greek or Hebrew |
| --- | --- | --- |
| Gn 15, 1 | God is Abram's protector; the reward will be very great | The Hebrew, the Greek and the *Nova Vulgata* agree. TA and Clementine can be heard as "I am your protector and your reward" |
| Gn 15, 2-3 | Abram is going to die childless; a servant will be heir; no name | The Hebrew has "I go childless", the Greek "I am dismissed" (ἀπολύομαι), the Clementine *vadam*. All name Eliezer. TA adds «de este mundo» in italics |
| Gn 15, 4 | The heir will come from Abram's own body | None |
| Gn 15, 5 | Count the stars; so will the descendants be | None |
| Gn 15, 6 | Abram believed, and **for that faith** God held him just | The original counts it to him "as righteousness". TA has «su fe» in italics |
| Gn 21, 1 | The Lord had **compassion** on Sarah | Hebrew *paqad*, Clementine *visitavit*, TA «visitó»: visited |
| Gn 21, 2 | A son in old age, with no word on whose | Hebrew, Greek and *Nova Vulgata*: Abraham's old age. The Clementine's *in senectute sua* is open; Lapide takes it of Abraham |
| Gn 21, 3 | Abraham names him Isaac | None |
| Sal 104, 1b-3 | Praise, singing, seeking the Lord | None |
| Sal 104, 4 | Seek the Lord's **power** and his presence | Hebrew and *Nova Vulgata*: his strength. Greek and Clementine: be strengthened; TA «permaneced firmes». The page has no "always" |
| Sal 104, 5-6 | Descendants of Abraham, his servant | Hebrew: Abraham is the servant. TA and Clementine make the descendants the servants |
| Sal 104, 8-9 | He never forgets the covenant with Abraham and the oath to Isaac | The page does not render the word commanded in v. 8 |
| Sal 104, 7a. 8a (response) | The Lord never forgets his promises | *Ordo*: *Ipse Dominus Deus noster. Memor fuit in saeculum testamenti sui* |
| Hb 11, 8 | By faith Abraham obeyed **God's call** and left, not knowing where | *Nova Vulgata* and Greek "called". Clementine *qui vocatur Abraham* and TA explain the name instead |
| Hb 11, 11 | **Sarah** believed and conceived past the age | Clementine and TA agree. The *Nova Vulgata* sets Sarah's barrenness between dashes, so that Abraham is the one who believed. Nestle 1904 prints a dative, αὐτῇ Σάρρᾳ |
| Hb 11, 12 | From one man, already old, countless descendants | None |
| Hb 11, 17-18 | Abraham was ready to sacrifice Isaac, his only son, the guarantee of the promise | The Greek and Latin say "offered" and "was offering". TA opens «Por la fe de Abraham»; the page image reads so |
| Hb 11, 19 | God can raise the dead; so he received Isaac back, as a prophetic symbol | Greek ἐν παραβολῇ; Clementine *in parabolam*; TA «como figura de otra cosa», partly italic |
| Hb 1, 1-2 (acclamation) | God spoke in the past in many parts and ways by the prophets; now by the Son | The *Ordo* omits *et multis modis*; the page keeps both. TA adds «Jesu-Christo» in italics and runs on past the end |

### The Gospel, Year B, in either set

| Verse | Spanish page, sense | Torres Amat, Latin, Greek |
| --- | --- | --- |
| Lc 2, 22 (both forms) | **Mary's** purification | **Differs.** Greek αὐτῶν and *Nova Vulgata* *eorum*: **their** purification. Clementine *ejus*; TA «de la madre» |
| Lc 2, 23 | Every firstborn male is consecrated | Page and TA leave out "that opens the womb", which the Greek and both Latin texts have |
| Lc 2, 24 | Two turtledoves or two young pigeons | None |
| Lc 2, 25 | Just and God-fearing, awaiting Israel's consolation | *Timoratus*. TA adds «ó la venida del Mesías» in italics |
| Lc 2, 26-28 | He will not die before seeing the Lord's Messiah; he takes the child in his arms | None |
| Lc 2, 29-32 | He may die in peace, for he has seen the **Saviour**, prepared for all peoples | *Salutare tuum*, σωτήριον: salvation. TA also has the Saviour |
| Lc 2, 33 | The father and the mother marvel | None |
| Lc 2, 34 | Set for the ruin and the rising of many; a sign that provokes contradiction | None |
| Lc 2, 35 | The thoughts of all hearts laid bare; and a sword will pierce **Mary's soul** | The order is turned round: in the Greek and Latin the sword comes first. The *Nova Vulgata* and Nestle set the sword between dashes or as an aside. TA makes the contradiction itself the sword, which is an interpretation |
| Lc 2, 36-37 | Anna, a widow, **eighty-four years old** | The Greek can also mean eighty-four years a widow, as Ambrose takes it. TA agrees with the page |
| Lc 2, 38 | The liberation of **Israel** | Clementine and TA Israel; Greek and *Nova Vulgata* **Jerusalem** |
| Lc 2, 39 (both forms) | All was done according to the law; they return to Nazareth | None |
| Lc 2, 40 (both forms) | The child grew and was **being filled** with wisdom; God's grace was with him | The Greek participle is also progressive (πληρούμενον). Clementine and TA: full. Grace is "upon him" in the Greek and *Nova Vulgata*, "in him" in the Clementine and TA |

### The two antiphons

| Element | Source verse | Finding |
| --- | --- | --- |
| Entrance, Lc 2, 16 | *Venerunt festinantes: et invenerunt Mariam et Ioseph, et infantem* | The Missal names the shepherds, who are the unexpressed subject in Luke. TA agrees with the Latin |
| Communion, Bar 3, 38 | *Post haec in terris visus est* | "Our God" comes from v. 36. The Clementine and the antiphon have the masculine *visus*, "he was seen"; the *Nova Vulgata* has the feminine, said of wisdom; the Greek ὤφθη does not decide |

## Findings of this stage

1. **The study text cannot carry four arguments.** At Eclo 3, 4. 7. 16 and 17
   the Torres Amat says something else than what the assembly hears. A document
   that quotes it there must say so in the same place.
2. **The cautions of the English record do not carry over.** Its warnings about
   a missing soul at Lc 2, 35, the just man's fear at 2, 25, grace at 2, 40,
   Abraham as subject at Hb 11, 11 and the dashes at Lc 2, 35 belong to the
   English Lectionary. The Spanish page has different ones: Mary's purification,
   the Saviour, the order of 2, 35, Anna's age, Israel, the respected authority
   of Col 3, 18 and the compassion shown to Sarah.
3. **Simeon's canticle and Abram's complaint share a Greek verb.** Gn 15, 2 has
   ἀπολύομαι, "I am dismissed", in the Septuagint; Lc 2, 29 has ἀπολύεις.
   Augustine notes the sense of the verb at Num 20, 29 and Chrysostom at Gn 15,
   2. No author read compares the two verses for it. The likeness is not in the
   Hebrew, the Latin or the Spanish, and nothing is built on it.
4. **Lc 2, 22 has two honest readings.** The Greek has "their" purification.
   The Law purified the mother. The documents explain the proclaimed sense and
   may name the other once.
5. **United States General Instruction.** The Spanish text confirms the branches
   of `research/context.md`: four options at the Entrance (48) and at Communion
   (87); the approved seasonal texts at 61; the preference for Eucharistic
   Prayer III on Sundays and the aptness of Prayer I on days with a proper
   *Communicantes* (365); and no mention of feasts of the Lord or Sundays of
   Christmas in 372 and 374.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| The principal readings to the feast | seasonal or ritual | *Praenotanda* 95: the Gospel is of the infancy of Jesus and the other readings of the virtues of domestic life. It does not describe the option |
| Psalm 127 to Sirach; Psalm 104 to Genesis | responsorial | General Instruction 61. The shared fear of the Lord (Eclo 3, 8 is in the titulus, not in the reading) and the shared name of Abraham are textual observations |
| Each acclamation to the Gospel | acclamatory | General Instruction 62 |
| Obedience at the Presentation to obedience in a family | documented reception | *Directorio homilético* 121, on this feast and naming Year B |
| Lc 2, 22-24 to Gal 4, 4-5 (under the Law, to redeem) | documented reception | Cyril, Bede (homily I.15), Augustine (*Exp. Gal.* 30), Thomas (III.37.3). Gal 4 is not read at this Mass |
| Eclo 3 to the Presentation | documented reception for one verse | Bede quotes Eclo 3, 20 of Mary at the Temple. That verse lies outside the reading |
| Gn 15, 5 to Lc 2, 29-32 | documented reception | Irenaeus IV.7.1 |
| Gn 15; 21 and Hb 11, 17-19 | documented reception | Clement of Rome 10, 6-7; Hb 11 itself; CEC 1819 |
| Hb 11, 17-19 to the Father's gift of the Son | documented reception | Irenaeus IV.5.4; Chrysostom; Augustine; CEC 2572 |
| Hb 1, 1 to Bar 3, 38 | documented reception | Bernard, *Dom. I Nov.* I.2; Albert on Bar 3, 38 |
| Lc 2, 34 to Bar 3, 38 | source-grounded synthesis | No witness read joins them |
| The orations, Prefaces and *Communicantes* to the readings | source-grounded synthesis or editorial or AI proposal | `research/interpretations.md` labels each. These prayers serve all three years |

## Branches

The branch IDs of `research/context.md` stand unchanged and unselected. No mixed
set is composed.

## Chronology

`research/chronology-inputs.toml` gives the twenty keys in order with the es-US
owner as `shared_owner`. Its findings are in `research/scope.md` section 9.

## Outstanding

The printed Spanish *Misal* and *Leccionarios* are not held. The owner keeps its
own open questions, the older Latin sources of the antiphons and prayers among
them.
