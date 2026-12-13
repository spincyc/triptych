# Research scope — `PC-S02-B`, II Domingo de Adviento, ciclo B (es-US)

Written on 12 December 2026 by the research stage (iteration 0) of the
`proper-study` v22 run `d021b7e0f3afa090`, provider `claude`, for the Spanish
(es-US) leaf. It is a research record and is written in English. It reads
with `research/context.md` (the resolved inventory, branches and rights
state), `research/interpretations.md` (the readings this sweep supports),
`research/source-bindings.toml` (every source used, with its state),
`research/renderings.toml` (every quotation the documents may print) and the
chronology records named in section 9.

**Repair, 13 December 2026.** The research stage (iteration 1) of the same
run repaired this record after the research review: Rupert's and Honorius's
statements are now sorted by whether they rest on an element their Mass
shares with this formulary (section 3.13); Augustine, *De consensu* III.7.30,
was read and is credited as the source of Bede's answer at Mark 1:2 (sections
1, 3.7, 4); the rights record's reading of the USCCB Spanish page is reported
as that record states it, with the coordinator's decision about the page
(sections 6, 8); and Aquinas's two quoted phrases were confirmed on the
registered Parma page image (sections 1, 3.3, 6). Nothing else was re-read.

**Independence.** The research handoff
`workflows/handoffs/spanish-advent-2026-12-12/pc-s02.md` and the English
counterpart's research records that it pins by digest were read as leads only.
All nine pinned files were hashed at this stage and each matches the handoff (`context.md` `e9ef4e05…`, `scope.md` `1a96c83d…`,
`interpretations.md` `38ad90dd…`, `source-bindings.toml` `38b2486a…`,
`source-dispositions.toml` `43b8ab1b…`, `chronology-inputs.toml` `75053f26…`,
`review-dependencies.toml` `1afb57de…`, `propers/verified.md` `1472f841…`,
`instance/manifest.md` `51233e4e…`). Every claim this record makes rests on a
locus this stage read itself on 12 December 2026; where a counterpart lead
was not re-read, section 1 says so and nothing here relies on it. The
counterpart's `sections/`, study, concise study, homily, generation
metadata, evaluations, production review and production record were not
opened. No other provider's leaf or record for this identity, no 1962 record
for the First or Second Sunday of Advent, and nothing of the other Spanish
run (`pc-s01`) was opened. No closed material was seen, by design or by
accident.

## 1. How far the sweep goes, and what was re-verified

**Finding aids.** `tools/commentary-work-index formulary --calendar
postconciliar --mass advent-2` lists forty compared loci and four weak
label-drift matches (Honorius, *Gemma animae* IV.67, IV.68, IV.86; Berno,
*Libellus* V), none of which concerns this Mass: they are other Sundays whose
headings drift against the calendar. The query found no commentator locus on
this Mass; the liturgical commentators of section 3.13 were found by direct
search of the held texts. `discover` was run uncapped (`--max-results 0`) on
Isaiah 30 and 40, Psalm 84, 2 Peter 3, Mark 1, Luke 3 and Baruch 4–5; every
witness this record uses was located through those lists or through the
registered records they name. AI-translated editions (`*-claude`, `chatgpt`,
`sermonindex-ai`) and English translations appear in the lists and were not
used for any reading or quotation.

**Counterpart leads re-verified, changed, dropped or added.**

| Lead (counterpart) | This stage | Disposition |
| --- | --- | --- |
| Gregory, Hom. 7.1–3 and 20.2–7 | Read whole in Latin (Wikisource Migne passages 7.1-4 and 20.1-15) | re-verified; Hom. 7.1 (the two forerunners of the two comings), 20.10 (the axe and God's patience) and 20.15 (hope) added |
| Ambrose, *In Lucam* II.67–82 | Read whole in Schenkl's CSEL 32.4 Latin, not PL 15 | re-verified on the critical text; II.76 (*ut detur spatium, patientia deferatur*) added; confirmed that Ambrose does not expound Luke 3:5–6 |
| Jerome, *In Isaiam* on 30:18–19, 30:27–30, 40:1–11 | Read whole in the PL 24 Latin passages and confirmed on the page images of the 1865 printing (PDF pp. 183, 186, 211–213) | re-verified; the 30:17–18 comment and the 40:3 comment's closing sentence on the teachers of the Church added |
| Jerome, *In Matthaeum* on 3:3–4 | Read on the page images of PL 26 (PDF pp. 19–20) | re-verified; the Migne editors' note on the Greek reading "in the prophets" at Mark 1:2 is the editors', not Jerome's |
| Jerome on Matthew 11:10 (col. 71) | not re-read | dropped as a support; Bede's dependence on it is stated as the counterpart's finding only where needed and is not used |
| Bede, *In Marcum* 1:1–8 | Read whole in Latin | re-verified; Bede's dependence on Gregory at 1:3–4 checked here against Gregory's own words |
| Augustine, *De consensu* III.7.28–31 (English) | Read in the CSEL 43 Latin (the registered verified passage 3.28–31) at iteration 1, not in English; II.25–29 also read | changed only in its witness: the Latin replaces the English. Augustine's argument there concerns Matthew's "Jeremiah" (Matthew 27:9), not Mark 1:2, but Bede at Mark 1:2 copies its principle nearly word for word (section 3.7), so Bede's second answer is credited to Augustine. II.25–29 harmonizes the Isaian testimony and does not discuss Malachi |
| Bede, *In II Petri* 3:8–15 | Read on the page images of PL 93 (PDF pp. 45–46) and in the registered passages for 3:14 and 3:15 | re-verified for 3:8, 3:9, 3:13, 3:14, 3:15; the 3:10 comment was not re-read and is not used |
| Augustine, *De civitate Dei* XX.18, XX.24 | Read in the CSEL 40.2 TEI | re-verified, with a limit made explicit: Augustine's interest is the world's ending, not the patience of v. 9, which he quotes without comment |
| Augustine, *En. in Ps.* 84 | Read whole (§§1–16) in Latin | re-verified |
| Thomas Aquinas, *Super Isaiam* 40 | Read in the Parma OCR (physical lines 84105–84258); the two quoted phrases on 40:3–4 confirmed on the registered Parma PDF, page image p. 547 (printed p. 527), at iteration 1 | re-verified; Parma is not the critical Leonine text |
| Honorius, *Gemma animae* IV.100 | Read in the PL 172 OCR | re-verified; *Sacramentarium* XCI read only at its opening and not used |
| Rupert, *De divinis officiis* III.1, III.3 | Read in the PL 170 OCR | re-verified for the Introit, the old Collect and the office's *summa*, which names the Communion. Only his statements on the two shared antiphons may be used (section 3.13); his remarks on the old Collect and his summary of the office's patience rest on elements this Mass does not have and support nothing |
| Durandus, *Rationale* VI; Sicard, *Mitrale* | not re-read (the 1612 OCR did not yield the chapter on a first search) | kept as leads only (section 10) |
| Cyril of Alexandria, *In Isaiam* 40 (Greek, PG 70) | Read (3.4.18–20, 3.4.22) | **added**: a Father who carries Readings 1 and 2 |
| Cyril of Alexandria on Luke 3:4–6 (Greek, PG 72) | Read | **added** as support (catena-transmitted text) |
| Cassiodorus on Psalm 84:11 | Read (the one held sectio) | **added** as support (ecclesiastical writer) |
| Theodoret on Baruch 4:36; 5:3–9 (Greek, PG 81) | Read | **added** as support for the Communion antiphon's source |
| The Torres Amat's own notes at Is 40, Ps 84, 2 Pet 3 | Read on the scan leaves | **added** as Spanish reception and as a check on the study text's glosses |

## 2. Textual controls and collation

Witnesses compared at every appointed verse and at both antiphons' sources:
the *Nova Vulgata* (the *Ordo*'s Latin, *Praenotanda* 119; vatican.va pages
fetched on 12 December 2026, each byte-identical to its registered state), the
tracked Clementine Vulgate, the tracked Septuagint of Swete for the psalm, and
the Torres Amat transcription with its printed page (scan leaves fetched by
IIIF, each matching the SHA-256 the edition's scan-collation table records).
No Hebrew witness of Isaiah or the Psalms is registered (the Hebrew edition
held covers Genesis only); every statement below about the Hebrew is Jerome's
or the Torres Amat's, reported as theirs. The *Leccionario*'s Spanish was not
read (section 7).

| Locus | *Nova Vulgata* | Clementine and others | Torres Amat (printed page) | Bearing |
| --- | --- | --- | --- | --- |
| Is 40:1 | *Consolamini, consolamini populum meum* | Clementine *popule meus* (vocative); Jerome's lemma *populus meus*, LXX *populum meum* | «Consuélate, oh pueblo mio, consuélate: *porque hé aquí lo que me* ha dicho vuestro Dios» (italics = translator's additions) | The study text makes the people the one consoled and addressed; the *Ordo*'s Latin makes it the object of others' consoling. Jerome reports both: by the Hebrew the people itself is bidden to console, by the other translators others console it |
| Is 40:2 | *completa est militia eius, expiata est iniquitas illius* | Clementine *malitia … dimissa*; LXX (in Jerome) *repleta est humilitas … Solutum est peccatum* | «se acabó su afliccion»; note 12: *Malitia* has the sense of Matthew 6:34; «En el hebreo se dice su *milicia*, ó sus *combates*. Los Setenta tradujeron su *humildad*»; note 13 on «al doble»: «Esto es, abundante gracia: ó bien, suficiente castigo» | New collation point: the *Nova Vulgata* reads *militia* (term of service), the Clementine *malitia*. The Torres Amat's note names the same Hebrew sense |
| Is 40:3 | *Vox clamantis: “In deserto parate viam Domini”* | Clementine and Jerome's lemma *Vox clamantis in deserto: Parate* (the Gospels' placement) | «*Ya oigo la* voz del que clama en el desierto: Aparejad el camino» | The *Nova Vulgata* places the desert in the command, the Clementine and the Gospels in the voice. The Fathers read the Gospels' form |
| Is 40:4 | *exaltetur … humilietur … fiant* (jussive) | Clementine *exaltabitur … humiliabitur … erunt* (future) | «ha de ser alzado … abatido … se harán» | Command or promise: the *Ordo*'s Latin frames the levelling as a command, the Clementine as a promise. Cyril's reading (Christ levels the road) and Gregory's (the hearers' hearts are levelled) both fit the future; the jussive sharpens the second |
| Is 40:5 | *videbit omnis caro pariter quod os Domini locutum est* | Clementine the same; LXX and Luke 3:6 *videbit omnis caro salutare Dei* | «la boca del Señor *Dios* es la que ha hablado *por los profetas*» | The first reading's Latin has no "salvation of God"; only the acclamation (Luke's form) has it. Jerome expounds both forms. The Torres Amat's «Dios» and «por los profetas» are italic additions and must not be quoted as Isaiah's |
| Is 40:9 | *tu, quae evangelizas Sion* (feminine) | Clementine *tu qui evangelizas Sion*; Jerome: the Hebrew and the other translators have the feminine; the Greek is ambiguous (the one who announces, or the one to whom it is announced) | «tú que anuncias buenas nuevas á Sion … oh tú que evangelizas á Jerusalem» | The study text cannot show the gender; the study must say so if it builds on the herald |
| Is 40:10 | *in virtute venit … dominatur … praemium illius coram illo* | Clementine *in fortitudine veniet … dominabitur … opus illius coram illo* | «viene el Señor *vuestro* Dios con *infinito* poder, y dominará con *la fuerza de* su brazo: … consigo su recompensa *para los que le sigan*, y tiene á la vista su obra *de la Redencion del mundo*» | Present tense in the *Nova Vulgata*, future in the Clementine. Five italic additions in the Torres Amat (leaf AI158 0196), one of them a christological gloss |
| Is 40:11 | *pascit … congregat … levat … portat* (present) | Clementine future | «apacentará … recogerá … tomará … llevará»; note 17 on the shepherd image in the Gospel | As at v. 10 |
| Is 30:19 | *Nam, popule Sion, qui habitas in Ierusalem* (vocative) | Clementine *Populus enim Sion habitabit in Jerusalem*; the 2002 Entrance antiphon *Populus Sion* | «El pueblo de Sion morará en Jerusalem: enjugarás tus lágrimas, *oh pueblo fiel*» | The antiphon's nominative *Populus Sion* is the older Latin's form, not the *Nova Vulgata*'s (owner finding 4 compared the Clementine only) |
| Is 30:29–30 | *laetitia cordis … Et auditam faciet Dominus gloriam vocis suae* | Clementine the same | «Vosotros *empero* entonareis un cántico como en la noche de la santa solemnidad *de la Pascua;* y la alegría de vuestro corazon … sobre el monte del Señor, *al templo del Dios* fuerte de Israél» (v. 29); «Y hará el Señor que se oiga su majestuosa voz» (v. 30, no italic: «majestuosa voz» renders *gloriam vocis*) | The antiphon's *in laetitia cordis vestri* adds *vestri*; its *ad salvandas gentes* is in neither verse (owner finding 4). V. 29 has three italic additions (leaf AI158 0191). «de la Pascua» is an interpretive gloss: it makes the festival night Passover, where the Clementine has only *sicut nox sanctificatae solemnitatis*. «al templo del Dios» adds a temple to *ad Fortem Israel*. V. 30 has none |
| Ps 84:8 (R.) | *Ostende nobis, Domine, misericordiam tuam et salutare tuum da nobis* | Clementine identical | «danos tu salud» | «salud» = salvation; needs a gloss |
| Ps 84:9 | three lines: *Audiam, quid loquatur Dominus Deus, / quoniam loquetur pacem ad plebem suam et sanctos suos / et ad eos, qui convertuntur corde* | Clementine *loquatur in me … in eos qui convertuntur ad cor*; LXX ἐν ἐμοί … τοὺς ἐπιστρέφοντας πρὸς αὐτὸν καρδίαν | «*Haz que* escuche yo … anunciará la paz á su pueblo;—y á sus santos, y á los que se convierten de corazon» | The *Nova Vulgata* has no *in me*. Its 9ab (two lines) includes "and his holy ones"; the Torres Amat's printed dash falls before «y á sus santos». How the Mexican psalter divides v. 9 is unread |
| Ps 84:10–14 | *Vere prope …*; *iustitia ante eum ambulabit* | Clementine *Verumtamen prope …*; *ambulabit*; LXX προπορεύσεται (Augustine's *praeibit*) | v. 10 «*y adoran*», v. 12 «*nos* ha mirado» italic | Augustine's v. 14 lemma *praeibit* is the Septuagint's verb; his reading rests also on *ponet in via gressus suos*, which every witness shares |
| 2 Pet 3:9 | *Non tardat Dominus promissionem … patienter agit in vos* | Clementine *promissionem suam … patienter agit propter vos*; Augustine *patienter fert propter vos* | «*pues* … espera con *mucha* paciencia por amor de vosotros *el venir como Juez*» | «el venir como Juez» is an italic addition |
| 2 Pet 3:10 | *opera, quae in ea invenientur* | Clementine and Augustine *exurentur* | «serán abrasadas» | Augustine's (and the study text's) burning is not the *Ordo*'s Latin, which has the works "found" |
| 2 Pet 3:12–13 | *properantes adventum diei Dei … secundum promissum* | Clementine *properantes in adventum diei Domini … promissa*; Augustine *ad praesentiam diei Domini* | «Aguardando *con ansia*, y corriendo á esperar la venida del dia del Señor … donde habitará *eternamente* la justicia»; note on v. 15: the Lord delays his second coming only to give the world more time for penance | The *Ordo*'s Latin makes the faithful hasten the day itself |
| Mk 1:2–4 | *in Isaia propheta: Ecce mitto … viam tuam*; *fuit Ioannes Baptista in deserto praedicans baptismum paenitentiae* | Clementine *Ecce ego mitto … viam tuam ante te*; *baptizans, et praedicans*; Migne's editors at Jerome on Matthew 3:3: most Greek copies read "in the prophets" | «en el Profeta Isaías … mi Ángel *ó enviado*»; «Estaba Juan en el desierto *de la Judéa* bautizando, y predicando» | Both Latin witnesses read *in Isaia*; the variant is reported by the PL 26 editors, not by Jerome. «de la Judéa» (v. 4, italic on leaf AI159 0050) is an interpretive gloss: neither Latin edition of Mark names Judaea, and the phrase supplies Matthew 3:1's *in deserto Judaeae* |
| Lk 3:4–6 | *Omnis vallis implebitur … videbit omnis caro salutare Dei* | Clementine the same | «*Se oirá la* voz … Y verán todos los hombres al Salvador *enviado* de Dios» | Only «enviado» is italic: «al Salvador» is the translator's rendering of *salutare*, and «enviado» his addition |
| Bar 5:5; 4:36 | *Surge, Ierusalem, et sta in excelso*; *et vide iucunditatem, quae a Deo tibi superventura est* | Clementine *Exsurge* … *a Deo tibi venientem*; 2002 antiphon *Ierusalem, surge et sta in excelso, et vide iucunditatem, quae veniet tibi a Deo tuo* | «Levántate, oh Jerusalem, y ponte en la altura» (5:5); «repara la alegría que Dios te envía» (4:36) | New against owner finding 4: the antiphon's verb *surge* is the *Nova Vulgata*'s, its order is not; its relative clause has the *Nova Vulgata*'s shape (*quae …*) with a verb (*veniet*) and *a Deo tuo* found in neither edition |

The table quotes the Torres Amat's italics only where they bear on a
collation point. The tracked verse files flatten them, so the complete
verse-by-verse inventory of the translator's italic additions in every
extent the documents may quote is kept in the `notes` of each `ta-*` key in
`research/renderings.toml`. It was read on 13 December 2026 (research
iteration 2) on all nine scan leaves listed in section 6 and supersedes any
partial list in earlier versions of these records: Is 30:30 has no italic
(«majestuosa» is roman), while Is 30:29, Is 40:2, Is 40:10, 2 Pet 3:8,
2 Pet 3:10, Mark 1:2–7 and Bar 5:5 carry additions earlier lists missed.

The 2002 Missal's Latin for both antiphons, the three orations, Preface I of
Advent and the Advent solemn blessing was read on 12 December 2026 in the
registered PDF (fresh copy matched to `0b458944…`; physical pp. 87–88, 311,
370–371). Only incipits and short identifying phrases of it are reproduced in
any record.

## 3. Reception matrix

Roles: **carries** (a Father or canonized saint whose reasoning at the locus
can carry a reading), **supports** (a Doctor, an ecclesiastical writer or a
transmitted or compiled witness), **context**, **negative** (read, nothing
on the point), **not opened** (with reason). Standing follows
`src/sources/inventories/author-standing-v1.toml`: Augustine, Ambrose,
Jerome, Gregory the Great, Bede and Cyril of Alexandria are Fathers; Thomas
Aquinas is a Doctor; Cassiodorus, Theodoret, Honorius, Rupert, Durandus and
Sicard are ecclesiastical writers; Origen is an ecclesiastical writer under
censure and is used for nothing. Félix Torres Amat is the study text's
translator; his notes are reported as his, as reception, and carry nothing.

### 3.1 Entrance antiphon — *Populus Sion*; Cf. Is 30, 19. 30 (with 29)

| Witness | Locus and form read | At the locus | Role |
| --- | --- | --- | --- |
| Jerome, *In Isaiam* IX–X | 9.30.17 (30:17–18), 9.30.19 (30:19–20), 10.30.27 (30:27–29), 10.30.30 (30:30–33); PL 24 cols. 357, 363–365, confirmed on page images PDF pp. 183, 186 | 30:18: *Grandis clementia Dei, ut exspectet nostram poenitentiam, et donec nos a vitiis convertamur, ille potentem contrahat manum, ne ferire cogatur*; he is exalted on the cross to spare all (John 12:32); *beati … qui exspectant Dominum exspectantem conversionem suam*. 30:19: the Jews refer it to the return under Zerubbabel; *omnes repromissiones quae excedunt mediocritatem illius temporis, ad Christi referamus adventum*: the people freed by the Passion dwells in Zion, the Church; weeping turned to joy (Luke 6:21); the Lord answers at once, as to Moses. 30:27–29: the name of the Lord comes after a long time (Ps 117:26; John 5:43), *loquente humana impatientia: Usquequo, Domine*; *ut quem in humilitate contempsimus, in majestate timeamus*; the song is that of the Passover night. 30:30–33: the voice and arm of the Lord at the judgment; Assur is the devil | carries Readings 2 and 3 (for the antiphon's sources; Jerome does not know the antiphon) |
| Honorius, *Gemma animae* IV.100 | PL 172 OCR, physical lines 57446–57476 | The Second Sunday is the office of the prophets; the first Sunday signified the calling of the Jews, this one the calling of the Gentiles, because the Introit sings *ad salvandas gentes*; the Collect prays that their hearts be prepared as ways for Christ; the Communion is the prophetic order applauding the Church of the Gentiles. His Collect, Epistle, Gradual, Alleluia, Gospel (Luke 21) and Offertory are not this Mass's | supports Reading 2 through the Introit and Communion statements only (ecclesiastical writer; section 3.13) |
| Rupert, *De divinis officiis* III.1, III.3 | PL 170 OCR, physical lines 3720–3740, 3895–3990 | III.1: the second Sunday sounds the prophetic office, *Populus Sion*. III.3: the office *laetitiam praenuntiat, spem inculcat, patientiam praedicat*; the people of Zion is a little orphan born in exile, crying for a father it never saw, and the mother (the Church) sings it the office; the glory of his voice to be heard is *Venite, benedicti* (Matthew 25:34); the old Collect *Excita* asks that hearts go to meet him *non per timorem fugiendo, sed cum amore adventum ejus excipiendo*; the Epistle (Romans 15:4) teaches patience with the Lord's delay. His Collect, Epistle, Gradual, Alleluia, Gospel (Luke 21) and Offertory are not this Mass's | supports Reading 3 through the Introit statements only (ecclesiastical writer; section 3.13) |
| Thomas Aquinas on Isaiah 30 | listed by discover | — | not opened |

### 3.2 Collect — *Omnipotens et misericors Deus, in tui occursum Filii festinantes*

No Father or Doctor comments on the oration. Read in the Latin witness
(p. 88): it asks that no work of earthly business hinder those who hasten to
meet the Son, and that the teaching of heavenly wisdom make them sharers of
him. Its early history (counterpart: a revision of an Old Gelasian Advent
prayer) was not re-verified here and is not used. Rupert's and Honorius's
Collect is the old *Excita*, not this one. Joins between this Collect and
the readings (hastening, 2 Pet 3:12; going out to meet) are editorial
synthesis.

### 3.3 First reading — Is 40, 1-5. 9-11

| Witness | Locus and form read | At the locus | Role |
| --- | --- | --- | --- |
| Jerome, *In Isaiam* XI | 11.40.1, 11.40.3, 11.40.6, 11.40.9 (PL 24 cols. 413–419), confirmed on page images PDF pp. 211–213 | 40:1–2: two lemmas, the Hebrew-based and the Septuagint's; by the Hebrew the people itself is bidden to console; to speak to the heart is to console one who grieves (Genesis 34); *Causaque consolationis, remissio peccatorum est*; everyone in whom the Holy Spirit dwells is a consoler bidden to console God's people (John 14–16; 2 Cor 1:3–7); the people consoled through apostles and churchmen is the nations made God's people (Zechariah 2:10–11); *Nec idem est solvi peccata, atque dimitti*; *juxta historiam* the double is Babylon and Rome. 40:3–5: the voice is John's (John 1:23); the way, the valleys, the glory and the salvation are preached *in solitudine Ecclesiae, et in deserta gentium multitudine*; all flesh saw God's salvation at the Jordan; *usque hodie in deserto gentilium, Ecclesiarum clamant magistri, ut rectas faciamus vias et semitas in cordibus nostris Deo, impleamurque virtutibus, et inclinemur humilitate*. 40:6–8 (omitted verses, context): flesh is grass, but the one who bears the heavenly image changes glory, not nature. 40:9–11: the choir of the apostles goes up the heights; the feminine herald; *Ecce Deus vester, quem semper exspectabatis; ecce Dominus Deus in fortitudine veniet, quem contempsistis in humilitate venientem*; the one who will come in majesty first took the form of a shepherd; the lambs are the newly baptized | carries Readings 1, 2 and 3 |
| Cyril of Alexandria, *In Isaiam* III.4 (Greek, PG 70) | 3.4.18 (40:1–2), 3.4.19 (40:2–3), 3.4.20 (40:4–5), 3.4.22 (40:10–11) | The prophecy turns to Christ after the last captivity: the comfort is the one that came through Christ, first to Israel; the ministers of the Gospel speak "to the heart" because the Spirit writes the new covenant on hearts, not tablets (Jer 31:31–33; 2 Cor 3:3). "Double": not punishment beyond desert, but the speech of a loving father who thinks even a moderate punishment too much. The voice is the Baptist, the lamp before the true light. The levelling of the road was done "noetically by the power of our Saviour": made man, he abolished sin in the flesh and overthrew the powers, and made the road to godliness smooth; all flesh sees the Father's salvation, the Son, which is offered to all even if some refuse it. 40:10–11: his reward is the fruit of his death (John 12:24, 32); the lambs are the Gentiles newly born, the ewes with young the believers from Israel | carries Readings 1 and 2 |
| Thomas Aquinas, *Super Isaiam* 40 | Parma vol. 14, OCR physical lines 84105–84258; the 40:3–4 comment confirmed on the registered PDF, page image p. 547 (printed p. 527, both columns) | The second principal part of the book: consolation through promised benefits. *Consolamini* spiritually and in temporal goods; *duplicia* as punishment of body and soul. The voice is John the Baptist's: *Parate, per conversionem a malo, in solitudine, vitiorum*; the levelling signifies *pusillanimitas … in securitatem, superbia in humilitatem, nequitia in rectitudinem, crudelitas in mansuetudinem*; the glory revealed is the Son, visible to all, or the day of judgment; some expound it literally of the return from Babylon. 40:9–11: the herald on the height; the Lord comes strong to fight, just to reward, kind to console (feed, gather, carry) | supports Readings 1–3 (Doctor) |
| Félix Torres Amat, notes to Is 40 | scan leaf AI158 0196 (printed pp. 313–314) | Note 9: Isaiah consoles the captives with their liberty, but his principal object was the redemption by Jesus Christ, so v. 3 gives the Baptist's words; note 10: priests are bidden to encourage Jerusalem; notes 12–13 as in section 2; note 17 on the shepherd | supports (Spanish reception; translator, not a carrier) |
| Eusebius of Caesarea, *In Isaiam* 40 (Greek); Cornelius a Lapide on 40 (Latin) | listed by discover | — | not opened (leads, section 10) |

### 3.4 Responsorial psalm — Sal 84 (85), 9ab-10. 11-12. 13-14; R. 8

| Witness | Locus and form read | At the locus | Role |
| --- | --- | --- | --- |
| Augustine, *Enarrationes in Psalmos* 84 | §§1–16, Latin (Migne via Corpus Corporum/Wikisource, part 9 text, lines 74–90) | 84.1: the sermon opens on the verse just sung, *Ostende nobis … et salutare tuum da nobis* (the response): God is physician and light, healing the eyes that would see. 84.3: the prophet speaks of things to come in the past tense, *quia apud Deum et quod futurum est, jam factum est*. 84.8: conversion itself is God's gift. 84.9: *salutare tuum, Christum tuum … Da nobis Christum tuum*; he has given him, and yet we say "give", awaiting him *per patientiam*. 84.10: *Audiam quid loquatur in me*: inward hearing; the peace is not yet full. 84.11: glory dwells in the land because Christ was born there of Mary. 84.12: mercy and truth, justice and peace are two friends; *Fac justitiam, et habebis pacem*. 84.13: *Veritas de terra orta est: Christus de femina natus est*; truth was born of the Virgin so that he might offer *sacrificium passionis, sacrificium crucis* for those to be justified. 84.14: a second sense: truth from earth is confession; the publican; *Parcamus huic homini, quia ipse sibi non pepercit*. 84.15: God gives sweetness, as rain on the seed. 84.16 (his lemma *Justitia ante eum praeibit, et ponet in via gressus suos*): confession of sins is man's first justice; *ipsa fit via Deo … ibi illi fac viam, in confessione peccatorum*; John baptized *in aqua poenitentiae*, saying *Parate viam Domino*; *Confitere vitam, et aperis viam; et veniet Christus* | carries Readings 1, 2 and 3 |
| Cassiodorus, *Expositio psalmorum* 84 | the held sectio on v. 11 (his v. 10), Latin | Mercy and truth meeting are the two Testaments joined by the Incarnation, mercy in the New, truth in the Old (law and prophecy); justice and peace embrace like friends after a long absence | supports Reading 2 (ecclesiastical writer) |
| Félix Torres Amat, heading of Ps 84 | scan leaf AI158 0050 (printed p. 62) | The psalmist prays for those freed from slavery and speaks of the Messiah's promise as if he saw it fulfilled; note 9 on *verdad*: the divine promises, especially the Messiah's | supports (Spanish reception) |
| Septuagint (Swete) | Ps 84:8–14 | ἐν ἐμοί at v. 9; προπορεύσεται at v. 14 | textual control (section 2) |
| Augustine, *Sermo* 185 (Christmas, on v. 12); Theodoret, Athanasius, Eusebius on Ps 84 (Greek); Bellarmine (English only) | listed by discover | — | not opened (leads; Bellarmine excluded as English-only) |

### 3.5 Second reading — 2 Pe 3, 8-14

| Witness | Locus and form read | At the locus | Role |
| --- | --- | --- | --- |
| Bede, *Super epistolas catholicas* (*In II Petri*) | PL 93 cols. 81–83, page images PDF pp. 45–46 (3:14 and 3:15 at col. 83, p. 46); the registered passages for 3:14 and 3:15 were also read, but they are bound through the page images because their tracked scan payload is absent from this checkout (section 11) | 3:8: against those who think the day of judgment will last a thousand years; *in cognitione divinae virtutis, et praeterita, et futura, et praesentia aequaliter constant* (Ps 89:4). 3:9: *Qui ergo omnia novit tempora … non tardat promissionem suam*; *Ideoque adhuc differt, ut electorum prius summa, quam cum Patre ante saecula decrevit, adimpleatur* (Apocalypse 6:11). 3:13: justice dwells in the world to come, where each of the faithful receives the crown according to his contest. 3:14: *Illae sunt vigiliae sanctae* (Luke 12:37): *Vigilat namque qui se a sordibus vitiorum immunem custodit, qui … cum omnibus hominibus pacem habet*; *ille solum perfecte mundus est, qui divino judicio mundus est*. 3:15: *Nolite putare quod tardet promissionem Dominus, sed intelligite quod ideo longanimiter exspectat, ut plures salventur* | carries Reading 3 |
| Augustine, *De civitate Dei* XX.18, XX.24 | CSEL 40.2 TEI | XX.18 quotes 2 Pet 3:3–13 in his text (*exurentur*; *properantes ad praesentiam diei Domini*) and comments only on the world's passing: the lower heavens perished in the flood and will perish in the fire; *Nihil hic dixit de resurrectione mortuorum*; where the saints will be during the fire. XX.24 joins 2 Pet 3:10–11 with Ps 101:26–28 against Porphyry | carries Reading 3 for the day only; negative for the patience of v. 9 |
| Jerome on Is 30:18 | as 3.1 | the Lord's waiting for repentance | carries Reading 3 (on the Lord's waiting, not on 2 Peter) |
| Félix Torres Amat, notes to 2 Pet 3 | scan leaves AI159 0339, 0342 | Note on v. 8: for God nothing is past or future, all is present; note on v. 15: he delays his second coming only to give the world more time for penance | supports (Spanish reception) |
| Didymus (Latin, PG 39), Cassiodorus *Complexiones*, Hesychius | listed by discover | — | not opened (leads) |

### 3.6 Gospel acclamation — Lc 3, 4. 6

| Witness | Locus and form read | At the locus | Role |
| --- | --- | --- | --- |
| Gregory, Hom. 20.3, 20.7, 20.10 | Latin passage 20.1-15 | 20.3: *ideo vox a propheta vocatus est, quia verbum praeibat*; *Omnis qui fidem rectam et bona opera praedicat, quid aliud quam venienti Domino ad corda audientium viam parat?* 20.7: *Quia omnis caro accipitur omnis homo, salutare Dei, videlicet Christum, in hac vita omnis homo videre non potuit*: the prophet looks to the last judgment; *Ventura … ira … quam tunc fugere peccator non valet, qui nunc ad lamenta poenitentiae non recurrit*. 20.10: the axe laid to the root, *quia etsi per patientiam exspectat, videtur tamen quid factura est* | carries Readings 1 and 3 |
| Jerome on Is 40:5 | as 3.3 | all flesh saw God's salvation when the Lord was baptized | carries Reading 1 (a different time from Gregory's; section 4) |
| Cyril of Alexandria on Luke 3:4–6 (Greek, PG 72) | Sophia Scriptura 3.4–3.6 | John is "voice, not word, running before Jesus, as voice of the Word"; "prepare" means make ready to receive what Christ legislates; straight paths are the straightness of the mind; the levelling came "noetically by the strength of our Saviour"; "all flesh" is the whole race, not Israel only | supports Readings 1 and 2 (the Luke commentary's Greek survives as catena fragments; the Isaiah commentary carries the same points) |
| Ambrose, *In Lucam* II | II.67–82 | Does not expound Luke 3:5–6 | negative at 3:5–6 |
| Origen, *Hom. in Lucam* 21–22 (Jerome's Latin) | listed by discover | — | not opened (censured author; structural interest only) |

### 3.7 Gospel — Mc 1, 1-8

| Witness | Locus and form read | At the locus | Role |
| --- | --- | --- | --- |
| Gregory, Hom. 7.1–3 and 20.2–4 | Latin passages 7.1-4 and 20.1-15 | 7.1: John is Elijah in spirit, not in person; *sicut Elias secundum Domini adventum praeveniet, ita Joannes praevenit primum. Sicut ille praecursor venturus est judicis, ita iste praecursor est factus Redemptoris*. 7.2: *prius vox sonat, ut verbum postmodum possit audiri*; John is the voice *quia per ejus ministerium Patris Verbum ab hominibus auditur*; he cries in the desert because he announces the Redeemer's comfort to a forsaken Judea; *Via Domini ad cor dirigitur cum veritatis sermo humiliter auditur. Via Domini ad cor dirigitur cum ad praeceptum vita praeparatur* (John 14:23); pride, avarice and lust bar the door. 7.3 and 20.2: John baptized in water, *peccata solvere non valens*; his baptism a shadow; he preached the remission he could not give. 20.4: John a valley in himself; the sandal strap is the mystery of the Incarnation | carries Readings 1 and 3 |
| Ambrose, *In Lucam* II.67–82 (the parallel) | CSEL 32.4 | II.67: the Church begins from the word; *factum uerbum est, uox secuta est; uerbum enim prius intus operatur, sequitur uocis officium* (Ps 115:10). II.68: *plerique sancto Iohanni typum legis inponunt, eo quod lex peccatum denuntiare potuit, donare non potuit*. II.73: *bene uox dicitur Iohannes, uerbi praenuntius … uox praecedit inferior, uerbum sequitur, quod praecellit*. II.76: the axe; *bonus ille cultor agri interueniet pro nobis infecundis … ut detur spatium, patientia deferatur*. II.79: *opus enim hominis est gerere paenitentiam delictorum, dei munus est gratiam inplere mysterii* | carries Readings 1 and 3 |
| Jerome, *In Matthaeum* I on 3:3–4 | PL 26 cols. 29–30, page images PDF pp. 19–20 | 3:3: John *animas credentium praeparabat, in quibus ambulaturus erat Dominus, ut purus in viis purissimis ambularet* (Lev 26:12). On Mark 1:2, Porphyry's objection; *Nos autem nomen Isaiae putamus additum scriptorum vitio … aut certe de diversis testimoniis Scripturarum unum corpus effectum*. 3:4: dress and food as austerity | carries Reading 1; Mark 1:2 difficulty (section 4) |
| Bede, *In Marcum* I on 1:1–8 | Latin passages mark-1-1-3, mark-1-4-8 | On 1:1: Mark set the prophets' testimonies first so that Jews and Gentiles would receive the Gospel as foretold. On 1:2: angel by office, not nature (*juxta haeresim Origenis*). On Isaiah's name, two answers: the sense of Malachi's words is found in Isaiah (*etsi non eisdem verbis, eodem tamen sensu*); and Isaiah may have come to Mark's mind for Malachi, which he let stand because his memory was ruled by the Spirit and all the prophets spoke by one Spirit (*singula esse omnium, et omnia singulorum*). The second answer is Augustine's *De consensu* III.7.30 nearly word for word, with Mark, Isaiah and Malachi for Matthew, Jeremiah and Zechariah; a source for the first was not sought. On 1:3: Gregory's Hom. 7.2 and 20.3 nearly word for word. On 1:4: Gregory's Hom. 20.2 (John preached the baptism he could not give). On 1:8: *Baptizamur autem a Domino in Spiritu sancto, non solum cum in die baptismatis … verum etiam quotidie cum per gratiam ejusdem Spiritus ad agenda quae Deo placent accendimur* | carries Reading 1 for what is his own; transmitter of Augustine at 1:2 and of Gregory at 1:3–4 |
| Augustine, *De consensu* II.25–29 | CSEL 43 Latin | All four evangelists agree that the Isaian testimony is John's; whether Matthew 3:3 is John's own word or the evangelist's is open; the evangelists' verbal differences keep one sense | supports (harmonization; nothing on Malachi here) |
| Augustine, *De consensu* III.7.28–31 | CSEL 43 Latin, registered verified passage 3.28–31 (read at iteration 1) | On Matthew 27:9, which names Jeremiah for words of Zechariah: the name came to the evangelist's mind *non frustra*, *recordationi suae, quae sancto spiritu regebatur*; *omnes sanctos prophetas uno spiritu locutos* … *singula esse omnium et omnia singulorum*. He does not treat Mark 1:2 | context: the source Bede transmits at Mark 1:2 |
| Theophylact; Lapide; Hugh of Saint-Cher; the *Catena aurea* | listed by discover | — | not opened (the *Catena* is held in English only) |

### 3.8 Prayer over the Offerings — *Placare, Domine, quaesumus, nostrae precibus humilitatis et hostiis*

No commentator. Read in the Latin witness (p. 88): God is asked to be
appeased by the prayers and offerings of our lowliness and, where no merits
avail, to help with his indulgence. It is repeated on Advent weekdays (owner
finding 3). Its early witnesses were not re-verified here.

### 3.9 Preface — *Praefatio I de Adventu*, *De duobus adventibus Christi*

Read in the Latin witness (p. 311). The first coming *in humilitate carnis
assumptae*; the second *in suae gloria maiestatis*; what was promised we now
dare to await *vigilantes*. Textual observation: the humility/majesty pair is
also Jerome's at Is 30:27 (*quem in humilitate contempsimus, in majestate
timeamus*) and 40:9 (*in fortitudine veniet, quem contempsistis in
humilitate venientem*), and Gregory's two forerunners of the two comings
(Hom. 7.1) are the same scheme. No dependence of the Preface on either Father
is claimed; its antecedents were not traced.

### 3.10 Communion antiphon — *Ierusalem, surge et sta in excelso*; Bar 5, 5; 4, 36

| Witness | Locus and form read | At the locus | Role |
| --- | --- | --- | --- |
| Theodoret, *In Baruch* (Greek, PG 81) | 104.36 (4:36), 105.3 (5:3–9) | 4:36 foretells the captives' return. 5:3–4: Jerusalem is now called "peace of justice and glory of godliness" because "the saving Passion" made her bright; all run to her. 5:7: the levelled mountains are the nations that bore no fruit of godliness; he closes praying that God be our guide on the royal road | supports Reading 2 (ecclesiastical writer) |
| Honorius, *Gemma animae* IV.100 | as 3.1 | the prophetic order applauds the Church of the Gentiles, *Jerusalem, surge et sta* | supports |
| Lapide, Hugh of Saint-Cher on Baruch | listed by discover | — | not opened |

No Father held in the library comments on Baruch 4–5. Baruch 5:7 (God
levels the mountains and fills the valleys so that Israel may walk safely) is
a textual observation beside Is 40:4; it is not part of the antiphon.

### 3.11 Prayer after Communion — *Repleti cibo spiritalis alimoniae*

No commentator. Read in the Latin witness (p. 88): filled with spiritual
food, we ask that by sharing in this mystery God teach us to weigh earthly
things wisely and to hold fast to heavenly ones. Its earlier form
(counterpart: the *Hadrianum*'s *terrena despicere et amare caelestia*) was
not re-verified here.

### 3.12 Solemn blessing — *In Adventu*

Read in the Latin witness (pp. 370–371): those who believe the Only-begotten's
coming past and await it to come are asked to be sanctified by its light; in
this life's course to be firm in faith, joyful in hope, effective in charity;
and, rejoicing in the Redeemer's first coming in the flesh, to be enriched
with eternal life at the second. No commentator.

### 3.13 Liturgical commentators

Honorius (IV.100) and Rupert (III.1, III.3), read as in 3.1, comment on the
historical Roman Mass of this Sunday. Its Introit *Populus Sion* and
Communion *Ierusalem, surge* are the two antiphons the 2002 Missal keeps; its
Collect *Excita*, Epistle (Romans 15, from v. 4), Gradual, Alleluia, Gospel
(Luke 21) and Offertory (Psalm 84:7) are not this Mass's. The commentators
carry nothing. A statement of theirs supports a reading of this Mass only
when it rests on one of the two shared antiphons; a statement resting on
another element describes a different formulary and supports nothing here.
`research/interpretations.md`, *Liturgical commentators*, tabulates each
statement.

- **On shared elements.** Honorius: the Introit's *ad salvandas gentes*
  makes this Sunday the calling of the nations; the Communion is the
  prophetic order applauding the Church of the nations (both support Reading
  2). Rupert: *Populus Sion* is the prophetic office (III.1); the people of
  Zion is an orphan born in exile, and the glory of the voice to be heard is
  the judge's *Venite, benedicti* (III.3; supports Reading 3's "day"). In
  his *summa* of the office Rupert also names the Communion: the pilgrim
  Church rises, stands on the height and sees the joy that comes to her; he
  reads it with his Gospel and it is not used. His Communion wording in the
  OCR, *quae veniet sibi a Deo suo*, has the relative clause of the 2002
  antiphon (*quae veniet tibi a Deo tuo*), which matches neither Latin Bible
  (section 2): an observation from uncorrected OCR, not used.
- **On elements not shared.** Honorius: the Collect's prayer that hearts be
  prepared as ways for Christ; his Epistle, Gradual, Alleluia, Gospel and
  Offertory. Rupert: the old Collect's going to meet him in love, not
  fleeing in fear; the Epistle's patience with the Lord's delay (Romans
  15:4); and his summary of the office (*laetitiam praenuntiat, spem
  inculcat, patientiam praedicat*), which he says rests first on his Gospel
  (*Primum Evangelii sententiam contemplemur*). None of these supports a
  reading of this Mass. Rupert's *summa* also cites his postcommunion as
  asking that the Church spurn earthly things and love heavenly ones; whether
  that prayer is the source of this Mass's *Repleti cibo spiritalis
  alimoniae* was not verified (section 3.11), so it is not used.
- **The day's character.** Honorius's "office of the prophets" is his
  judgment of the whole office and supports no reading.

## 4. Material disagreements and complementary differences

1. **Who levels the road (Is 40:3–4; Lk 3:4–5).** Gregory (Hom. 20.3) and
   Jerome (40:3) make the levelling the hearers' work under preaching: the
   humble are filled, the proud brought low; teachers still cry that we make
   straight ways in our hearts. Cyril (In Is 3.4.20; In Lc 3:4–6) makes it the
   Saviour's work: by abolishing sin in the flesh he made the road smooth.
   Aquinas lists the moral changes the levelling signifies. *Complementary*:
   Ambrose's *opus hominis … dei munus* (II.79) holds both; the study should
   not present one as the Fathers' only view.
2. **When all flesh sees God's salvation (Is 40:5 LXX; Lk 3:6).** Jerome: at
   the Lord's baptism in the Jordan, in the Church gathered from the nations.
   Gregory: not in this life, since not every man saw Christ; at the last
   judgment. Aquinas gives both. Cyril: salvation is offered to all, though
   some refuse it. *Material*: the time differs. Reading 1 uses Jerome's,
   Reading 3 Gregory's; the study must name whose each is.
3. **What "double" means (Is 40:2).** Jerome: historically, Babylon and Rome,
   and the double as the cause of remission (sins loosed through punishment
   are not the same as sins forgiven). Cyril: a loving father's speech, who
   calls a moderate punishment too much. Aquinas: punishment of body and
   soul. The Torres Amat: abundant grace, or sufficient punishment. *Material*,
   and not verse-text neutral: the first reading's Latin has *expiata*, which
   none of these lemmas has.
4. **Did John's baptism remit sins (Mk 1:4)?** Gregory (20.2), Bede (1:4) and
   Ambrose (II.79) agree: John preached the remission he could not give.
   No disagreement among the witnesses read.
5. **Isaiah's name at Mark 1:2.** Jerome: perhaps a scribal addition, or a
   body made of several testimonies. Bede: the same sense is in Isaiah; and
   the Spirit let the name stand because the prophets' words belong to all.
   Bede's second answer is Augustine's principle (*De consensu* III.7.30, on
   Matthew's "Jeremiah"), which he applies to Mark, Isaiah and Malachi; a
   document that gives it credits Augustine through Bede. Both Latin editions
   read *in Isaia*. *Material*: two Fathers give incompatible explanations; neither
   bears on the readings' sense, and the study may report both.
6. **A thousand years as one day (2 Pet 3:8).** Bede rejects a day of judgment
   a thousand years long and reads the verse of God's equal knowledge of all
   times; the Torres Amat's note says the same (for God all is present).
   No disagreement on the verse as appointed.
7. **Augustine's *in me* and *praeibit* (Ps 84:9, 14).** His inward hearing
   rests on *in me*, which the *Ordo*'s Latin lacks; his confession-as-way
   rests on *ponet in via gressus suos*, which every witness has. A reading
   may use the second without qualification and the first only as Augustine's
   text.
8. **Burning or finding (2 Pet 3:10).** Augustine's and the Torres Amat's
   works "burned" against the *Ordo*'s "found". Reading 3 must not attribute
   the conflagration to the appointed Latin.

## 5. Negative searches and their limits

- No Father in the library comments on Baruch 4–5, on the three orations, on
  the Preface or on the blessing.
- Ambrose does not expound Luke 3:5–6; Augustine's *De civitate Dei* does not
  comment on 2 Pet 3:9.
- Aquinas's *Super Isaiam* is held in the Parma OCR only for chapter 40; the
  Leonine edition was not consulted. His commentary on the Psalms ends before
  Psalm 84 (counterpart negative, not re-run).
- The `formulary` query found no commentator locus on this Mass.
- Spanish translations of the Fathers were sought by source registration on
  12 December 2026, bounded to two catalogues: the Internet Archive's
  advanced search (Gregory's Gospel homilies; Jerome on Isaiah; Bede in
  Spanish; Cyril on Isaiah; Aquinas on Isaiah; Ambrose on Luke; Augustine's
  *Enarrationes* and *Ciudad de Dios*) and Spanish Wikisource's full-text
  search (the same authors and titles). Gregory, Jerome, Bede, Cyril and
  Aquinas: no Spanish translation found. The Internet Archive holds uploads
  of modern editions (the BAC *Obras de San Agustín* volumes of the
  *Enarraciones*, dated 1964–1967; a *Ciudad de Dios* dated 1958) and an
  undated Ambrose *Tratado sobre el Evangelio de San Lucas*, none carrying a
  rights statement or a public-domain basis; they were not opened or used.
  Spanish Wikisource holds Díaz de Beyral's public-domain translation of *La
  ciudad de Dios*; its Book XX was registered (section 6). No Spanish
  translation of the Catechism or of a council was sought, since none is
  quoted (section 7).
- These are bounded negatives over the registered library and the loci named;
  they say nothing about works not held.

## 6. Sources outside the library, and retrievals

All bytes fetched by this stage are kept in the run's scratch area outside the
repository until source registration finishes; that stage receives their
exact locations through the result notes. Each was fetched whole over HTTPS on
12 December 2026 and hashed before reading; none is retained in the
repository.

| Retrieval | Bytes and SHA-256 | Match |
| --- | --- | --- |
| PL 24 PDF, Internet Archive `sanctieusebiihie04jero` | 67,109,688; `e55e8bd2…` | registered artifact |
| PL 26 PDF, Internet Archive `patrologiaecurs240unkngoog` | 63,426,233; `0d889bd6…` | registered artifact |
| PL 93 PDF, Internet Archive `patrologiaecur93mign` | 88,817,013; `40ec766e…` | registered artifact |
| *Nova Vulgata* Isaiah, Psalms, 2 Peter, Mark, Luke, Baruch (vatican.va) | 204,149 / 269,126 / 13,359 / 82,944 / 140,188 / 31,177 | each byte-identical to its registered state |
| 2002 *Missale Romanum* PDF (musicasacra.com) | 3,333,382; `0b458944…` | registered artifact |
| Torres Amat scan leaves AI158 0050, 0190, 0196; AI159 0076, 0339, 0342 (IIIF) | SHA-256 `da4143b0…`, `abf86aa2…`, `47d36ada…`, `4013e369…`, `fed06926…`, `673cd562…` | each matches the scan-collation table |
| Torres Amat scan leaves, all nine that carry a keyed extent: AI158 0050, 0190, 0191, 0196, 0281; AI159 0050, 0076, 0339, 0342 (IIIF, 13 December 2026, research iteration 2) | 3,697,580 / 3,336,473 / 3,657,926 / 3,183,327 / 3,735,268 / 2,840,083 / 3,571,318 / 3,648,503 / 2,068,474 bytes; SHA-256 `da4143b0…`, `abf86aa2…`, `d2727787…`, `47d36ada…`, `e8f8b765…`, `58fd3dd6…`, `4013e369…`, `fed06926…`, `673cd562…` | each matches the scan-collation table |

Page images were rendered from the three PL PDFs (PL 24 PDF pp. 183, 186,
211–213; PL 26 pp. 19–20; PL 93 pp. 45–46) and read for every Latin sentence
of Jerome and Bede that the records quote.

**Registered by source registration (12 December 2026).** Sources this
leaf's stages read but had not registered or bound are now registered and
bound (`research/source-bindings.toml` bindings 74–81):

- The *Book of Blessings* transcription state that context resolution read
  at nos. 1509 and 1513 (SHA-256 `697ad9d4…`, 58,239 bytes), as a restricted
  artifact of a new dated edition under `work.catholic-church.de-benedictionibus`.
  Its hash and size are context resolution's measurement; the bytes were not
  kept, so source registration recorded the state and did not re-read it.
  `research/context.md` said it needed registration; the earlier statement in
  the bindings header that no unregistered source was read was wrong.
- The four Torres Amat scan leaves whose notes this stage read (AI158 0050,
  0196; AI159 0339, 0342), as exact remote page-image artifacts. Their bytes
  were re-hashed from this stage's retained copies and match the table above;
  the volume scans have no hash, so only the leaves can carry the inspected
  state. Leaves 0190 and 0076 were then read only for italic additions and
  left to the scan collation; research iteration 2 hands them, with three
  more leaves, to source registration (below).
- Bede on 2 Peter 3:14 and 3:15, as the two registered verified passages
  read beside the PL 93 page images.
- Díaz de Beyral's Spanish *La ciudad de Dios*, Book XX: the raw wikitext of
  the Spanish Wikisource page (revision 1378398, 171,919 bytes, SHA-256
  `6eb32a91…`) is recorded as remote, and the translation alone, with the
  CC BY-SA markup removed by a stated deterministic transformation, is
  tracked (SHA-256 `a30cf0a2…`). A whole-work export from
  `ws-export.wmcloud.org` answered HTTP 503, so only Book XX was retrieved.
  Chapters XVIII and XXIV were read whole and agree with the Latin read in
  the CSEL TEI. The copy text is unidentified.

The 2027 USCCB calendar was fetched again (662,348 bytes, matching
`d7997b57…`) to confirm the *Títulos litúrgicos* passage at printed p. 54
(PDF p. 56), whose record is new and untracked. Its loci and those of the
2002 Missal and the 2026 calendar were widened in the bindings to the pages
context resolution reports reading.

**Not fetched.** The USCCB Spanish readings page for 6 December 2026 answered
HTTP 403 at context resolution and was not requested again or approached
another way. The rights record
(`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`,
`[[the_leccionario.unregistered_sources]]`) lists the page's own URL
(retrieved 12 December 2026, 55,772 bytes, SHA-256 `ea549b74…`, evidence
`verified`) with no capture URL; the captures it records are of other USCCB
pages, and its header names the two permissions pages as the ones read
through Internet Archive captures. This leaf holds no state of the readings page. By the
coordinator's decision of 13 December 2026, no further route to the page is
to be tried (section 8).

**Retrieved at iteration 1 (13 December 2026).** The registered remote
facsimile of Parma vol. 14
(`artifact.thomas-aquinas.opera-omnia-volume-14.1863-parma.ia-complete-pdf-aab1181a`,
Internet Archive `sanctithomaeaqui14thom`) was fetched whole over HTTPS:
118,531,843 bytes, SHA-256 `aab1181a…`, matching the registered artifact.
PDF page 547 (printed p. 527, *Caput XL*) was rendered and read for
Aquinas on Isaiah 40:3–4. The bytes stay in the run's scratch area for
source registration; none is retained in the repository.

**Reconciled by source registration (13 December 2026).** Both sources the
research bound at iteration 1 were already registered, so no record was
created. Source registration re-hashed the retained Parma PDF (SHA-256
`aab1181a…`, 118,531,843 bytes, matching the artifact record), rendered
page 547 itself and read both columns: printed p. 527 has *vertetur* and
*rectitudinem* (hyphenated *rectitu-* / *dinem* across the columns),
followed by *crudelitas in mansuetudinem*. No page excerpt was retained:
the artifact record keeps the volume remote for its measured size, and a
tracked binary excerpt would rest on an offline-only delivery pack with no
public route, the gap that already leaves the Bede PL 93 scan unreadable in
this checkout (section 11). The whole PDF was fetched from its registered
route on 13 December 2026. Source registration also read *De consensu*
III.7.30 (passage 3.28–31, line 242) beside Bede's passage on Mark 1:1–3:
Bede's sentences from *Potuit autem fieri* to *repperimus* follow
Augustine's, with Mark, Isaiah and Malachi put for Matthew, Jeremiah and
Zechariah. `research/source-dispositions.toml` admits the Augustine passage
(anchored at Matthew 27:3–10, the Scripture he expounds) and defers the
Parma page (Isaiah 40:3–4: no tracked text controller, no passage record,
no collated transcription beyond the two phrases). The pins of bindings 50,
55 and 67 follow their changed contexts.

**Retrieved at iteration 2 (13 December 2026).** Every scan leaf that
carries a Torres Amat extent keyed in `research/renderings.toml` was fetched
whole again over HTTPS as its IIIF JPEG rendition (the route the
scan-collation record gives) and hashed on receipt; all nine match the
table's `leaf_sha256` (row above). Each keyed verse was read on the page for
italic type, which marks the translator's additions:

| Leaf | Printed page | Verses read for italics |
| --- | --- | --- |
| AI158 0050 | p. 62 | Ps 84 (85):8–14 |
| AI158 0190 | p. 302 | Is 30:18–19 |
| AI158 0191 | p. 303 | Is 30:29–30 |
| AI158 0196 | p. 314 | Is 40:1–11 |
| AI158 0281 | p. 452 | Bar 4:36; 5:5 |
| AI159 0050 | opening page of Mark | Mk 1:1–8 |
| AI159 0076 | p. 85 | Lc 3:4–6 |
| AI159 0339 | p. 376 | 2 Pe 3:8–10 (opening of v. 10) |
| AI159 0342 | p. 377 | 2 Pe 3:10 (continuation)–14 |

The resulting inventory is in the `notes` of the `ta-*` keys (section 2).
Leaves AI158 0191, AI158 0281 and AI159 0050 had not been read by this
stage before. Four of the nine leaves are registered and bound (bindings
75–78). The other five (AI158 0190, 0191, 0281; AI159 0050, 0076) are read witnesses on the same footing and are
handed to source registration, to be registered as exact remote page-image
artifacts and bound as the other four are; until then the scan-collation
binding names every leaf read. To state that «de la Judéa» at Mark 1:4
supplies Matthew's place, the tracked Clementine Matthew 3:1 was read and is
bound (binding 84).

**Registered by source registration (iteration 2, 13 December 2026).** The
five leaves handed on above are now exact remote page-image artifacts of the
Torres Amat edition, recorded as the other four leaves are, and bound as
textual controls of the verse text (bindings 85–89):

| Leaf | Artifact | Bytes | Binding |
| --- | --- | --- | --- |
| AI158 0190 | `ia-ai158-leaf-0190-abf86aa2` | 3,336,473 | 85 |
| AI158 0191 | `ia-ai158-leaf-0191-d2727787` | 3,657,926 | 86 |
| AI158 0281 | `ia-ai158-leaf-0281-e8f8b765` | 3,735,268 | 87 |
| AI159 0050 | `ia-ai159-leaf-0050-58fd3dd6` | 2,840,083 | 88 |
| AI159 0076 | `ia-ai159-leaf-0076-4013e369` | 3,571,318 | 89 |

Source registration re-hashed research's retained bytes: each matches its
fetch log and the scan-collation table's `leaf_sha256`, and the copies of
leaves 0190 and 0076 fetched on 12 December are identical to those of
13 December. It rendered each of the five leaves itself and checked the
running heads, the verses and the italic additions the `ta-*` notes record
for them. All nine leaves stay remote: each is one page of one work, and a
tracked binary payload would need an archive in the delivery sidecar. The
leaves were read only for italic type, and their translator's notes were not
used. `research/source-dispositions.toml` classes all five, and the
Clementine Matthew 3:1, as not commentary. The pins of bindings 24 and 31
follow their changed contexts. The context of binding 24 now says that leaf
0191 was first read on 13 December and that leaf 0190 was read again then;
before, it said the reverse.

## 7. Spanish witnesses and quotations

- **Scripture.** Every Scripture quotation the documents may print is the
  Torres Amat (`scripture-study-text`), with the glosses of section 2 marked or
  avoided and both numberings for the psalm. The *Leccionario*'s Spanish is
  not quoted or paraphrased; the psalm text the USCCB page prints is unread.
- **No published Spanish witness** exists in the library for any patristic,
  medieval or magisterial quotation recorded here. The one published Spanish
  translation registered (Díaz de Beyral's *Ciudad de Dios* XX) covers
  chapters from which nothing is quoted. Every quotation recorded in
  `research/renderings.toml` is therefore an own rendering from the Latin or
  the Greek, to be labelled «traducción propia del latín» or «traducción
  propia del griego»: Gregory (Hom. 7.1, 7.2, 20.3, 20.7, 20.10), Augustine
  (*En. in Ps.* 84.3, 84.9, 84.13, 84.16), Ambrose (*In Lc.* II.67, II.73,
  II.76, II.79), Jerome (*In Is.* on 30:18, 30:27, 40:1, 40:3, 40:9; *In Mt.*
  3:3), Bede (*In II Pet.* 3:8, 3:9, 3:14, 3:15; *In Mc.* 1:8), Cyril of
  Alexandria (*In Is.* on 40:4), Thomas Aquinas (*Super Is.* 40:3–4).
- **The Torres Amat's notes** are Spanish of 1884, in the public domain, read
  on the scan; they are reported in paraphrase with their locus, and none is
  recorded as a quotation.
- **The Missal's Latin** is used for incipits and short identifying phrases
  only; no Spanish of the *Misal* is reproduced.

## 8. Rights

- **Spanish liturgical texts** are settled by
  `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`; this stage
  reproduces none.
- **The USCCB Spanish readings page: access gap, decided.** Its readings are
  rights-restricted (settled). The rights record lists the page's own URL
  with a hash and evidence state `verified`, and names no capture (section
  6); this leaf, however, could not read any state of it: the live page
  refused the automated request (HTTP 403), and the refusal was accepted.
  The question was taken to the coordinator, who decided on 13 December 2026
  that no further route to the page is to be tried. The page's citations,
  the psalm's Spanish verse division and response, and the acclamation's
  Spanish verse and text therefore stay unverified against the Spanish page.
  The documents cite the psalm and the acclamation by *Leccionario* no. 5
  and by the *Ordo*'s Latin boundaries verified on the 1981 scan (Sal 84
  (85), 9ab-10. 11-12. 13-14, R. 8; Lc 3, 4. 6), say that the Spanish
  division is unverified, and link the page without describing its
  contents.
- **Spanish translations of the Fathers.** The modern uploads found on the
  Internet Archive (section 5), the BAC volumes among them, carry no rights
  basis and were not opened or used; no rights question about them was
  reached. Díaz de Beyral's *Ciudad de Dios* (published by 1893) is public
  domain in the United States; the Wikisource markup around it (CC BY-SA
  4.0) is not retained.
- **Latin texts.** The *Nova Vulgata* and the 2002 Missal are restricted:
  short comparisons and incipits only (`postconciliar-latin-rights-v1.toml`).

## 9. Chronology

`research/chronology-inputs.toml` carries the twelve keys of
`research/context.md` in order, with the es-US owner as `shared_owner`.
`tools/tpt proper-chronology annotations --presentation orientation-v4 --write`
wrote the sealed annotations and `research/chronology-table.tex`, after
`record --write` wrote `research/chronology.toml`; their rows are checked in
`propers/verified.md`, *Chronology*. One finding: the acclamation (Luke 3:4,
6) carries a narrated-event row, because the shared corpus binds John's
preaching to Luke 3:1-6 as well as Mark 1:1-8. That row dates the event Luke
narrates, not the acclamation, and this stage did not change the corpus.

## 10. Unresolved leads

- The USCCB Spanish readings page (sections 6 and 8; closed by the
  coordinator's decision, the gap recorded); the Mexican *Leccionario*'s
  division of Ps 84:9 and its psalm text.
- Durandus, *Rationale* VI, and Sicard, *Mitrale*, on this Sunday's Introit
  (counterpart leads, not re-read).
- Augustine, *Sermo* 185 on Ps 84:12; Eusebius and Lapide on Isaiah 40;
  Theophylact on Mark 1; Origen's *Homilies on Luke* 21–22 (structural only);
  Bede on Luke 3:4–6 (not located in the held Latin).
- The early sacramentary history of the Collect, the Prayer over the
  Offerings and the Prayer after Communion, and the Preface's antecedents
  (owner, *Open for research*; not re-verified here).
- The Leonine text of Aquinas on Isaiah 40.

## 11. Evidence bounds

The readings and claims of `research/interpretations.md` rest only on the
loci in section 3. Gregory's and Augustine's Latin is Migne's text in its
registered web transcriptions, not a critical edition; Ambrose's is Schenkl's
CSEL; Jerome's and Bede's quoted sentences were confirmed on Migne's page
images; Cyril's Greek is Migne's PG text in its registered transcription.
Nothing here was collated against a modern critical edition of any Father.

**Payloads in this checkout.** Two registered sources this research read
depend on tracked payloads that are gitignored and absent here. The Bede
`latin-migne-pl93` scan PDF (`bede-epistles-47c3037a/scan.pdf`) belongs to an
offline-only archive, so Bede on 2 Peter 3:14–15 is bound through the PL 93
page images instead; the sentences are the same, read at col. 83. Gregory's
Wikisource EPUB (`wsexport-complete-epub-50cc6f72/gregory-whole.epub`) is the
parent of the bound Homily 7 and 20 passages. It is declared in public
archive 0007, which `tools/artifact-store hydrate --fetch` downloaded and
verified into this checkout's artifact cache. Hydration resolves the file
into the cache, not into its tracked path. In consequence
`scripts/_proper_study.py check --phase research` passes in the pipeline's
`--mode source` but, in the default print mode, still reports the EPUB as a
missing tracked payload. No other Latin edition of Homily 7 held in the
library has a payload available.

Source registration confirmed both gaps and left them as tool gaps; it did
not copy payloads into tracked paths. The exact errors in this run were:
`proper-study: missing tracked source payload:
src/sources/works/bede/super-epistolas-catholicas-expositio/editions/latin-migne-pl93/artifacts/bede-epistles-47c3037a/scan.pdf`;
from hydration, `archive is offline-only:
triptych-binaries-0019-8ada1916222e849c.tar; supply --archive-dir; no public
delivery route is declared`; and, for the EPUB in print mode, `[Errno 2] No
such file or directory` on the tracked path
`src/sources/works/gregory-the-great/homiliae-in-evangelia/editions/2026-09-17-wikisource/artifacts/wsexport-complete-epub-50cc6f72/gregory-whole.epub`,
after the check reported it `[cache-resolved]`. The source-dispositions check
in `--mode source` reads metadata only and passes over both.
