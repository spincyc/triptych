# `PC-S05-ABC-VIGIL` — Target Composition Audit (Claude edition, es-US)

**Formula:** `PC-S05-ABC-VIGIL`, Natividad del Señor, Misa vespertina de la vigilia
**Canonical Missal owner:** [Nativity of the Lord (es-US)](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-30, research stage (iteration 0) of the `proper-study` v26 run `1b9f16134e98f6db`; the verse table was collated again,
verse by verse, by iteration 2 on the same day; iteration 3 tested again every statement about a word that the page has, lacks or changes; iteration 4 corrected what is said of Torres Amat at Is 54:5
**Provider:** Anthropic Claude

This record verifies the composition of the target: its units, their order and
boundaries, the texts a study may quote for them, and how the texts of each
appointed verse differ. The Missal formulary's witnesses and findings belong to
the owner. Hashes and page locators of the official books are in
[`research/context.md`](../research/context.md).

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Celebration, occurrence, Lectionary number, boundaries | `research/context.md`, not re-fetched here |
| Missal elements, order, rubrics | The owner, not re-fetched here |
| The Spanish readings page | Read again whole at this stage, in the copy context resolution fetched (SHA-256 `1e297542e8cc3c3192dab1e162b6ecd7351a669e8b46f364635021c39f9d0cde`). Every difference context.md reports was confirmed. Iteration 2 fetched the page once more (same bytes) and read it verse by verse as Spanish, beside the original. Iteration 3 checked the same bytes, by reading and by script |
| Latin | The tracked Clementine at every verse; the *Nova Vulgata* of Isaiah, the Psalms, Acts and Matthew, read by iteration 2 in pages fetched again and hash-matched. Its Exodus is given as `research/context.md` has it |
| Greek and Hebrew | The Septuagint (Swete, First1KGreek verse texts), the Hebrew (OSHB, Leningrad Codex text) and Nestle 1904 (fetched and hash-matched), read at this stage |
| Spanish study text | The Torres Amat verse files, compared word for word with the printed leaves at every verse listed below |

## Ordered textual units

No Spanish of the *Misal* or of the *Leccionario* is reproduced anywhere in this
leaf. «Description» means a Latin incipit and a Spanish description of what the
text asks or proclaims.

| Order | Key | Unit and boundary | Status | What the study may print |
| ---: | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Hodie scietis*; Cf. Ex 16, 6-7 | required | Description; Torres Amat Ex 16:6-7 as the scriptural source, labelled |
| 2 | `collect` | *Deus, qui nos redemptionis nostrae* | required | Description |
| 3 | `first-reading` | Is 62, 1-5 | required | Torres Amat, labelled as a study text |
| 4 | `responsorial-psalm` | Sal 88 (89), 4-5. 16-17. 27 y 29; R. 2a | required | Torres Amat, both numbers; vv. 6-15, 18-26 and 28 marked as not sung |
| 5 | `second-reading` | Hch 13, 16-17. 22-25 | required | Torres Amat; v. 22 from «les dió por rey á David», or with its opening shown as unread |
| 6 | `acclamation` | *Crastina die delebitur iniquitas terrae* | required | Description; none of the three books read gives it a biblical source (finding 5) |
| 7 | `gospel-long` | Mt 1, 1-25 | alternative | Torres Amat |
| 8 | `gospel-short` | Mt 1, 18-25 | alternative | Torres Amat |
| 9 | `prayer-over-offerings` | *Tanto nos, Domine* | required | Description |
| 10 | `preface` | Nativity I, II or III | required, three alternatives | Description |
| 11 | `communicantes` | Night form | conditional | Description |
| 12 | `communion-antiphon` | *Revelabitur gloria Domini*; Cf. Is 40, 5 | required | Description; Torres Amat Is 40:5 and Lk 3:6 as labelled sources |
| 13 | `prayer-after-communion` | *Da nobis, quaesumus* | required | Description |
| 14 | `solemn-blessing` | *Deus infinitae bonitatis* | optional | Description |

## Every appointed verse: where the texts differ

«Page» is the USCCB Spanish readings page. «TA» is Torres Amat. «Clem.» is the
Clementine and «NV» the *Nova Vulgata*. Verse numbers coincide in all of them;
in the psalm the Hebrew psalm number is 89.

Each row gives the sense of the page first settled from its own grammar, and
only then compared. Where the row says that there is no difference, the page,
the original and TA were set side by side and none was found. The page is
described; only single words of it are given.

| Verse | Differences of sense |
| --- | --- |
| Is 62:1 | Hebrew and Greek have *righteousness* and *salvation*, things (the Greek, *my* salvation). Clem. and TA have two persons, the Just One and the Saviour. NV returns to things. The page has a person in the first place (*justo*), who arises *in* the city, and a thing in the second. TA adds unceasing prayer |
| Is 62:2 | Hebrew, Greek and NV: *righteousness*, *glory*. Clem.: *thy just one*, *thy glorious one*; TA follows it. The page has things. In the Greek the Lord gives the new name |
| Is 62:3 | No difference that changes the sense. All have a crown and a royal diadem in God's hand |
| Is 62:4 | **The names.** Hebrew: *My delight is in her* and *Married*; NV *Nupta*, and the page agrees. Greek *inhabited*, Clem. *Inhabitata*, TA «la Poblada»: no marriage. **The reason given at the end.** Hebrew and NV: the land *shall be married*, and no husband is named. Greek, Clem. and TA: it shall be inhabited. The page: the Lord himself has already married it. So on the page God is the bridegroom in v. 4 too |
| Is 62:5 | **First half, the comparison.** All have a young man and a virgin, the page included. Hebrew, NV and the page: he marries her. Greek and Clem.: he lives with her. TA: a youth lives with the maiden; «en paz y alegría» and «que se escogió para esposa» are his additions. **First half, what is compared.** Hebrew and NV: *thy sons shall marry thee*. Greek and Clem.: *thy sons shall dwell in thee*; TA follows. The page: her maker (*hacedor*), in the singular, marries her. So on the page both comparisons of the verse speak of God. **Second half.** All: God rejoices as a bridegroom over his bride (Greek, *the Lord*). TA says that the city will be God's joy |
| Ps 88:2a | Hebrew, Greek and Latin: *mercies*, plural, a verb of singing, and *for ever*. The page has the singular, a verb of proclaiming, and an adverb that means *without ceasing*. TA agrees with the Latin |
| Ps 88:4 | Hebrew and NV: *my elect*, singular, and the page agrees (*elegido*). Greek, Clem. and TA: plural. Eusebius reports that the other Greek translators had the singular, and prefers it. The Hebrew, Greek, Latin and TA put the covenant first and the oath second; the page puts the oath first. TA adds that the Lord said it |
| Ps 88:5 | Hebrew, Greek and Latin: *thy seed*; TA «descendencia». The page has *dinastía*, a line of rulers. The throne is *to generation and generation* in the others, for ever on the page. An argument from the word *seed* rests on the original and not on what is heard |
| Ps 88:16 | **First half.** Hebrew: *that know the shout*; Greek and Latin *jubilation*; TA, that know how to rejoice in God. The page: a people that praises him. **Second half.** Hebrew, Greek, Latin and TA: they walk in the light of God's *face*. The page: in his light. It has neither the shout nor the face |
| Ps 88:17 | All: they rejoice in his name all day. Hebrew, Greek, Latin and TA: in his justice they are *exalted*. The page: his justice fills them with *orgullo*, in the good sense of that word, joy in a good that one shares. Augustine sets this verse against pride, so a document that uses him explains the word |
| Ps 88:27 | Hebrew, Greek, Latin and TA: *he shall call upon me*; the page: he will be able to say to me. Hebrew *rock of my salvation*; Greek and Latin *protector* (*susceptor*), NV *refugium*; TA «autor de mi salud», with «diciéndome» added; the page, a God who protects and saves. *Father* stands in all |
| Ps 88:29 | Hebrew, Greek and Latin: I will keep my *mercy* for him for ever; TA «misericordia». The page: God will never take away his *amor*, so the word of the response does not return here. Hebrew, Greek and Latin: *covenant*, *testamentum*, faithful to him; TA «alianza». The page: he will not break the oath, the word it also has in v. 4 |
| Acts 13:16 | The page first says where Paul is, in the synagogue of Antioch in Pisidia. In all he rises, makes a sign with his hand or a sign for silence, and speaks. No other difference of sense |
| Acts 13:17 | Greek and Latin: God *exalted* the people in their exile; TA and the page have *engrandeció*, made it great. Greek and Latin: with an uplifted *arm*, which TA keeps («el poder soberano de su brazo»); the page has the power without the arm |
| Acts 13:22 | Greek, both Latin texts and TA begin with the removal of Saul. The *Ordo* leaves it out and so does the page. Greek and Latin: God *raised up* David as king; TA and the page: he *gave* him. Greek (μαρτυρήσας) and Latin (*testimonium perhibens*): God bears *witness* to David. TA: «á quien abonó diciendo», he vouched for him. The page: God gives him praise (*alabanza*). Greek and Latin: David will do all God's *wills*; the page *designios*, TA «preceptos» |
| Acts 13:23 | Greek (ἤγαγεν) and Latin (*eduxit*): from David's seed God *brought* to Israel a Saviour, Jesus. The page and TA («ha hecho nacer»): he *caused him to be born*. Both have David's *linaje*, his line, for *seed*. The page also names David. Only the second is what is heard; the first is said as the Greek and the Latin. Lapide explains *eduxit* as *raised up* |
| Acts 13:24 | Greek, Latin and TA: John preached *before* the Lord's coming. The page: by his preaching John *prepared* it. Lapide on the verse says both |
| Acts 13:25 | Greek and Latin: when John was finishing his *course*; the page: towards the end of his life. The Greek of Nestle 1904 may be read as one statement or as a question and an answer. NV has the question. Clem., TA and the page have a plain denial. Bede (*Retractatio*) says that the Greek has more fully *I am not the Christ* |
| Mt 1:1–17 | V. 1: Greek and Latin *book of the generation*; TA and the page, a genealogy. V. 6: the Greek has *her of Uriah* and the Latin *her that was Uriah's*, without the noun; TA («la que fué mujer», the noun in italics) and the page supply it. David is called king twice in Clem. and TA, once in Nestle 1904, NV and the page. V. 16: all say that Jesus was born of Mary and none that Joseph begot. The counts of v. 17 agree. TA speaks of the transportation *of the Jews*, his addition. The names vary in spelling |
| Mt 1:18 | Nestle 1904 and NV: *Jesus Christ*. Clem., TA and the page: *Christ* alone. Greek and Latin: *his birth was thus*; the page says that he came into the world. Greek, Latin and TA: before they *came together* she *was found* with child. The page: before they lived together it came about that she was expecting; it has no word for *found* |
| Mt 1:19 | Greek *deigmatisai*, to make a show of her; Latin *traducere*. The page: not to expose her to notice. TA «infamarla», and his note 4 gives two other renderings. The page and TA («dejarla»): he thought of *leaving* her in secret; Greek and Latin, of *sending her away* |
| Mt 1:20 | Greek, Latin: *do not fear to take*. TA «no tengas recelo en recibir». The page: do not *hesitate* to take. It has *dudar en* with an infinitive, which in Spanish is to waver about doing a thing, not to doubt that a thing is true. The phrase gives no reason for the hesitation: suspicion, perplexity and reverence all fit it, as they fit the other three. Greek and Latin: *what is begotten in her*; the page: she has conceived. The page says to take her *into your house*, as TA does in italic; the Greek and the Latin do not. They and TA say that the angel *appeared* in a dream; the page, that he spoke in dreams |
| Mt 1:21 | *He shall save his people from their sins* in all. TA adds «ó librarle». All tell Joseph to give the name; the page stresses it with the pronoun *tú* |
| Mt 1:22 | The page names Isaiah. The Greek and the Latin say *the prophet* |
| Mt 1:23 | The Greek and the page: *the* virgin. TA: «una vírgen». The Latin has no article. For the rest all agree: she will conceive and bear a son, and others will name him Emmanuel, God with us |
| Mt 1:24 | No difference that changes the sense. All: he woke, did what the angel of the Lord had commanded, and took his wife |
| Mt 1:25 | Greek and Latin: he *knew her not until*; the page: without his having had relations with her. Nestle 1904 and NV: a son, without *firstborn*. Clem.: *donec* and *primogenitum*. TA: *primogénito*, no word for *until*. The page has neither. The page says outright that it was *he* who gave the name; the Greek and the Latin leave that to the verb |
| Acclamation (no biblical verse) | *Ordo*: *Crastina die delebitur iniquitas terrae*, iniquity *of* the earth *blotted out*. The page: wickedness *in* the earth *destroyed*. The second line agrees: the Saviour of the world will reign over us |

## Study text against the printed leaves

Every verse of Torres Amat that a study may quote was compared with the printed
page on 30 December 2026: Is 40:3-5; 52:9-10; 54:5; 62:1-5; Ps 88:1-5, 16-18, 27-29;
97:2-3; Ex 16:6-7; Mt 1:1-25; Lk 3:6; Acts 13:16-25. **The words agree
throughout.** The print has *A hijos*, without accent, at Ps 88:2. The
transcription does not show italics, which mark the translator's additions:

| Verse | Italic in the print |
| --- | --- |
| Is 62:1 | *pues*; *sin cesar rogaré*; *brillante* |
| Is 62:2 | *oh Jerusalem*; *Salvador* |
| Is 62:3 | *entonces* |
| Is 62:5 | *en paz y alegría*; *que se escogió para esposa* |
| Is 54:5 (not read at Mass) | *y esposo*; *Señor*, the first time |
| Ps 88:4, 16, 27, 29 | *dijiste*, *diciendo*; *en tí*, *tus hijos*; *diciéndome*; *mia* |
| Ex 16:7 | *brillar* |
| Mt 1:6, 11, 17 | *mujer*; *de los Judíos* (in v. 17 at the first *trasportacion* only) |
| Mt 1:18, 20, 21, 25 | *por obra*; *en tu casa*; *ó librarle*; *ó tocado* |
| Is 40:3, 5 | *Ya oigo la*; *Dios*, *por los profetas* |
| Is 52:9, 10 | *al Señor*; *la gloria de* |
| Ps 97:3; Lk 3:6 | *de sus promesas*; *enviado* |
| Acts 13:18, 19, 20 (not read at Mass) | *perversas*; *en fin*; *ó gobernadores* |

Is 62:4, Ps 88:2, 5, 17, Acts 13:16-17, 22-25 and the other verses of Mt 1 have
none.

## Findings of this stage

1. **The Communion antiphon needs no second verse.** *Et videbit omnis caro
   salutare Dei* is the reading of Is 40:5 itself in the Septuagint, quoted by
   Lk 3:6 and by Jerome's lemma. The Hebrew, the Clementine and the *Nova
   Vulgata* of Is 40:5 lack it, which is why the printed reference looks
   incomplete. Only *nostri* remains; it also stands in Is 52:10 and Ps 97:3,
   and Jerome writes *salutare Dei nostri* in expounding Is 40:5
   (`research/scope.md` section 4).
2. **The older Vigil Mass had both antiphons and the Collect.** The 1862
   Missal prints the same Introit, with *Exod. 16*, the same Communion, with
   *Is. 40*, and the same Collect. Its readings and its other prayers differ
   (`research/scope.md` section 3.7).
3. **The maker of Is 62:5.** The page differs from the other texts in who marries
   the city, and not in the young man and the virgin, whom all have. (An earlier
   state of these records said that the page lacks them. That was wrong.) None of the Hebrew (as pointed), Greek and Latin
   texts of this verse has a maker who marries the city. The unpointed Hebrew
   consonants could carry the word *builder*, which may explain the page; no
   authority for that was read, and no document should assert it. The thought
   itself is Isaiah's: at 54:5 the Hebrew says that the city's husband is her
   maker, and NV has *sponsus tuus*. TA has «dueño *y esposo*», but the husband is there
   his own addition, in italic; his note says that the Hebrew word means *señor*
   and *esposo ó marido*. The Clementine has
   *dominabitur tui* there and the Greek no word for a husband.
4. **An oath at both ends.** On the page the word for the oath of Ps 88:4
   returns at v. 29. Since that page sings vv. 27 and 29 directly after vv.
   4-5, the first two strophes begin and end with it.
5. **The acclamation's source is not known, only its nearest likeness.** The
   *Ordo*, the Spanish page and the 1862 Missal print none. The nearest text
   read is 4 Esdras 16:53, *adhuc pusillum, et tolletur iniquitas a terra, et
   iustitia regnabit in vos*, printed outside the canon (Hetzenauer 1914,
   p. 1233): iniquity is taken from the earth and then something reigns, but it
   is justice. A modern index of chants names that verse as the source and gives
   no reason. Zechariah 3:9 is less near. No document should say that the verse
   quotes Scripture, or that it certainly does not. The older Office has
   the same words many times: the verse of a responsory of 24 December
   (Guéranger, French printing of 1911, p. 597); Lauds, Sext and None of that
   day and first Vespers of Christmas (Roman Breviary of 1888, pp. 176 and
   178). The antiphoner of Compiègne, of the ninth century by its editors'
   account, already has them as an antiphon of the Vigil (PL 78, col. 733).
6. **Older commentators join what this Mass keeps.** Honorius joins the Entrance
   antiphon, this Collect and the Communion antiphon: this life and the life to
   come. Rupert joins the two antiphons: we know today by faith and shall see the glory in the
   morning of the resurrection. Origen joins the exodus and Matthew's
   generations: Christ came down by as many stations as Israel went up. Sicard
   and Durandus join the Alleluia verse and the angel's word at Mt 1:21.
7. **The Roman Office of Christmas sings this psalm with this verse.** The first
   antiphon of the third nocturn is *Ipse invocabit me, alleluia: Pater meus es
   tu, alleluia*, Ps 88:27, and its psalm is Ps 88 (1888 Breviary, pp. 184-186;
   antiphoner of Compiègne, PL 78, col. 734). It is the older Office, not this
   Mass.
8. **Isaiah 62 is an old reading of this Vigil.** The lists of readings of
   Würzburg and Murbach and the *Liber comitis* give Is 62 *Propter Sion* to the
   Vigil Mass, and the two that print an end stop at v. 4. The Missals of 1862
   and of Pius V's line lack it (`research/scope.md` section 5.4).

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| Isaiah, Acts and the Gospel to the feast | seasonal or ritual | *Praenotanda* 95 |
| Psalm to first reading | responsorial | IGMR 61 |
| Acclamation to Gospel | acclamatory | IGMR 62 |
| Acclamation to Mt 1:21 | documented reception | Sicard, *Mitrale* V.5, and Durandus, *Rationale* VI.12, on the older Vigil Mass: he was born to save the people and blot out the iniquity of the earth |
| Ps 88 and its v. 27 to the feast | liturgical use | The third nocturn of Christmas in the older Roman Office (finding 7), explained by Sicard, *Mitrale* V.6 |
| Isaiah 62 to the Vigil and to Mt 1:18-21 | liturgical use | The old lists of readings (finding 8) |
| Ps 88:4-5 and 27 to Mt 1:1 | documented reception | Eusebius, *Quaestiones ad Stephanum* 5; Cornelius a Lapide on Mt 1:1 names the psalm without its verses |
| Acts 13:22 to Mt 1:20 | documented reception | Bernard, *Super Missus est* 2.16, on Joseph, David's son after God's heart |
| Acts 13:25 to the bridegroom | documented reception | Lapide on Acts 13:25: by this humility John became the bridegroom's groomsman and closest friend. Jerome on Mt 3:11 finds the bridegroom in the sandal |
| Acts 13:25 to Is 62:5 | source-grounded synthesis | Neither Lapide nor Jerome cites Isaiah 62 at those places |
| Is 62:2 to Mt 1:21 | documented reception | Thomas Aquinas, *Super Matthaeum* 1 lect. 5, cites it at the giving of the name |
| Is 62:5 to Mt 1:18-25 | documented reception, in the mystical sense only | Thomas Aquinas, *Super Isaiam* 62: *Mystice juvenis cum virgine, caste, sicut Maria cum Joseph*. He names the two and does not cite Matthew. Lapide on 62:5 reports the same from Lyra and the Gloss, and calls the sense accommodated. It is not the literal sense. Neither Lyra nor the Gloss was read on Isaiah |
| Ps 88:5 to Mt 1:1-17 | documented reception | Nicholas of Lyra on the verse: David's seed will not fail until Christ, *quod patet impletum per Christi genealogiam*, Mt 1 |
| Is 40:5 to Lk 3:6 | textual observation | Luke quotes it |
| *Hodie*, *mane* and *crastina die* | textual observation | the antiphon and the acclamation |
| Entrance antiphon to Communion antiphon | documented reception | Rupert of Deutz, *De divinis officiis* III.13; Honorius, *Gemma animae* IV.103; Sicard and Durandus. All comment on the older Vigil Mass, which has both |
| Entrance antiphon to Collect | documented reception | Honorius, *Gemma animae* IV.103, on the older Vigil Mass, which has this Collect. Bernard's third Vigil sermon (III.5) finds fear of the Judge and hope in the Saviour in the antiphon itself; he does not name the Collect, so to set him beside it is synthesis |
| The exodus (Ex 16; Acts 13:17) to Mt 1:1-17 | documented reception of the exodus and the genealogy; its use for this Mass is synthesis | Origen, *In Numeros* 27.3, who cites neither Ex 16 nor Acts 13 there |
| Every other join of a prayer or antiphon with a reading | source-grounded synthesis or editorial or AI proposal | labelled one by one in `research/interpretations.md` |

## Outstanding

The printed *Misal Romano* and the printed Mexican *Leccionarios* were not
inspected. Lectionary statements about the Spanish text describe one state of
one official page.
