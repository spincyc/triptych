# `PC-S02-B` — Target Composition Audit (Claude edition)

**Formula:** `PC-S02-B`, Second Sunday of Advent, Year B
**Canonical Missal owner:** [Second Sunday of Advent](../../shared/formularies/pc-s02-second-sunday-of-advent/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-11-30, research stage (iteration 0) of the `proper-study` v20 production, run `dcd652c81ff32c02`; findings 1 (vv. 1, 2 and 5) and 2 (v. 14) and the relationship classes for the psalm corrected at the research stage's iteration 1, the same day, against the sources named there
**Provider:** Anthropic Claude

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions.
The Missal formulary's witnesses, locators, incipits and variation check belong
to the owner and are not restated. The Lectionary witnesses, with their hashes
and page locators, were collated at context resolution and are recorded in
[`research/context.md`](../research/context.md); this record states what the
research stage itself re-checked and settled.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Sunday, cycle, occurrence, Lectionary no. 5 and every reading boundary | `research/context.md`, whose downloads the research stage re-hashed before relying on them: the 2026 and 2027 national calendars (`4bd9add0…`, `d7997b57…`), the 2002 Missal (`0b458944…`), the 1981 *Ordo* (`ed4bc14e…`), the *Notitiae* issue (`74c8d174…`), the ICEL excerpt (`e6b82741…`), the readings page for 6 December 2026 in its state of 30 November (`7c08338f…`, 56,368 bytes; unregistered, handed to source registration) and the *Book of Blessings* transcription (`86d3bcd2…`, 58,055 bytes; unregistered), all matching. The readings page's psalm and second reading were read again at this stage for findings 2 and 3; its wording is described, not transcribed |
| Missal elements, order, rubrics, conclusions | The owner. The research stage re-read the Latin of the formulary in the text layer of the 2002 artifact (pp. 87–88) for the orations' wording; nothing differs from the owner's table. The research stage's additions to the owner (findings 5–8) record the antiphons against the *Nova Vulgata*, the early witnesses of the three orations and the historical Roman chant set of this Sunday |
| Chant and branch rubrics | `research/context.md` and the General Instruction states listed there; not re-read at this stage |
| Study-text boundaries | The tracked Douay–Rheims (Challoner) and Clementine Vulgate, read at context resolution at Isaiah 40:1–12, Psalm 84 (85), 2 Peter 3:7–15, Mark 1:1–9 and Luke 3:3–6; re-read at this stage at the same places |
| Lectionary Latin | The *Nova Vulgata* as published on the Holy See's site, fetched on 30 November 2026 over HTTPS and hashed before reading: the book of Isaiah (204,149 bytes, byte-identical to the registered state `…liber-isaiae-9c9c78c4`) at 30:15–33 and 40:1–31; the Psalter (269,126 bytes, byte-identical to the registered state `…liber-psalmorum-e508ed1c`) at Psalm 85 (84) whole; and, in states then not yet registered (registered at source registration; `research/scope.md` section 5), the Gospel of Mark (82,944 bytes, SHA-256 `46e2598d…`) at 1:1–15, the Gospel of Luke (140,188 bytes, `e87c89af…`) at 3:1–9, the Second Letter of Peter (13,359 bytes, `be026c11…`) whole, and Baruch (31,177 bytes, `b09e9ca6…`) at 4:30–5:9. *Praenotanda* no. 119 makes this the Lectionary's Latin for chapters and verses; the psalms follow the 1969 *Nova Vulgata* psalter (no. 123) |

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Populus Sion, ecce Dominus veniet*. Isaiah 30:19, 30, printed with `Cf.`; its closing gladness of heart answers to 30:29 (owner findings 1 and 5) | required | Latin incipit and original description only. Douay–Rheims Isaiah 30:19, 29–30 may stand beside it as its identified scriptural source, labelled as such, with the departures stated; no English is composed for the antiphon |
| 2 | `collect` | *Omnipotens et misericors Deus, in tui occursum Filii festinantes*; long conclusion | required | Latin incipit and original description only (owner finding 6 for the early witness) |
| 3 | `first-reading` | Isaiah 40:1–5, 9–11; one form, two segments; vv. 6–8 omitted (finding 1) | required | Douay–Rheims (Challoner), public domain, labelled as study text; vv. 6–8 shown as the omitted segment |
| 4 | `responsorial-psalm` | Psalm 85 (84):9ab–10, 11–12, 13–14; response v. 8 (finding 2) | required | Douay–Rheims at Psalm 84. The title (v. 1), vv. 2–7, v. 8 except as the response and the last member of v. 9 marked as not sung; no English is composed for the response |
| 5 | `second-reading` | 2 Peter 3:8–14 (finding 3) | required | Douay–Rheims |
| 6 | `acclamation` | Alleluia verse, Luke 3:4, 6, without `Cf.` (finding 5) | required | Douay–Rheims Luke 3:4 and 3:6; no English is composed for the verse |
| 7 | `gospel` | Mark 1:1–8 (finding 4) | required | Douay–Rheims |
| 8 | `prayer-over-offerings` | *Placare, Domine, quaesumus, nostrae precibus humilitatis et hostiis*; short conclusion | required | Latin incipit and original description only (owner finding 6) |
| 9 | `preface` | Preface I of Advent, *De duobus adventibus Christi* | required | Latin incipit and original description only |
| 10 | `communion-antiphon` | *Ierusalem, surge et sta in excelso*. Baruch 5:5 and 4:36, printed without `Cf.`, adapted (owner findings 2 and 5) | required | Douay–Rheims Baruch 5:5 and 4:36 as its identified source, with the departures stated; no English is composed for the antiphon |
| 11 | `prayer-after-communion` | *Repleti cibo spiritalis alimoniae*; short conclusion | required | Latin incipit and original description only (owner finding 7) |
| 12 | `solemn-blessing` | Solemn blessing *In Adventu*: three invocations and the Trinitarian blessing | optional | Latin incipit and original description only |

No Offertory antiphon, Sequence, proper Eucharistic Prayer insert, prayer over
the people, second Communion antiphon or reading alternative is appointed. The
approved United States English of the Missal and of the Lectionary is
reproduced nowhere in this leaf.

## Findings of this stage

1. **Isaiah 40:1–11 in the Lectionary's Latin.**
   - *V. 1.* The *Nova Vulgata* reads *Consolamini, consolamini populum meum*,
     the *Ordo*'s incipit; the Clementine's vocative *popule meus* is the older
     Latin. The context's question is settled: the *Ordo* follows its own Bible.
     Jerome (PL 24 cols. 413–414, page images) gives both constructions: his
     Hebrew-based lemma has the vocative *populus meus*, so that *juxta
     Hebraicum ipsi praecipitur populo, ut consoletur*; by the other
     translators, as in his Septuagint lemma *populum meum*, others are bidden
     to console the people. The *Nova Vulgata*'s accusative is the second.
   - *V. 2, the ground of the comfort.* The *Nova Vulgata* reads *quoniam
     completa est militia eius, expiata est iniquitas illius; suscepit de manu
     Domini duplicia pro omnibus peccatis suis*: her service is completed, her
     iniquity expiated. The tracked Clementine reads *completa est malitia
     ejus, dimissa est iniquitas illius*, with the same last clause. Jerome
     has two lemmas (PL 24 cols. 413–414): the Hebrew-based *quoniam completa
     est malitia ejus, dimissa est iniquitas illius. Suscepit de manu Domini
     duplicia pro omnibus peccatis suis*, and the Septuagint's *quia repleta
     est humilitas ejus. Solutum est peccatum illius, quia recepit de manu
     Domini duplicia peccata sua*. His distinction of sins remitted from sins
     loosed (col. 415) is drawn between these two lemmas, *dimissa* and
     *solutum*. The Lectionary's *expiata* is neither of his forms. The United
     States reading (page state `7c08338f…`) follows the *Nova Vulgata*: her
     service at an end, her guilt "expiated". What Jerome says of *dimissa*
     and *solutum* is therefore his reasoning on his own texts and is not to be
     presented as a reading of the sung word (`research/interpretations.md`,
     Reading 2).
   - *V. 3, where the desert stands.* The *Nova Vulgata* punctuates *Vox
     clamantis: "In deserto parate viam Domini, rectas facite in solitudine
     semitas Dei nostri"*: the desert belongs to the preparing, in parallel
     with *in solitudine*, as in the Hebrew. The United States reading (page
     state `7c08338f…`) construes it the same way. The Clementine Isaiah, and
     Mark 1:3 and Luke 3:4 in both the Clementine and the *Nova Vulgata*,
     read *vox clamantis in deserto*, the desert belonging to the voice, as in
     the Septuagint. Jerome's lemma (PL 24 col. 415) has the Gospel
     construal. The first reading and the Gospel therefore place the desert
     differently in the same sentence, and the acclamation sides with the
     Gospel. The *Ordo*'s first titulus, *Parate viam Domini*, stands clear of
     the difference.
   - *V. 5.* The *Nova Vulgata* reads *et videbit omnis caro pariter quod os
     Domini locutum est*; Luke 3:6, the acclamation, has *et videbit omnis caro
     salutare Dei*, the Septuagint's reading. Jerome's two lemmas (PL 24 col.
     415, page image) divide the same way: his Hebrew-based lemma reads *et
     videbit omnis caro pariter quod os Domini locutum est*, agreeing with the
     *Nova Vulgata*, and his Septuagint lemma *et videbit omnis caro salutare
     Dei, quia Dominus locutus est*. His comment (cols. 415–416), *et vidit
     omnis caro salutare Dei, cuncta repente mutata sunt*, expounds the
     Septuagint and Gospel wording, which is the wording the acclamation sings.
   - *Vv. 6–8, omitted.* The voice told to cry that all flesh is grass, with the
     *Nova Vulgata*'s added gloss *Vere fenum est populus* (v. 7), and the word
     of God that stands for ever (v. 8). The weekday Lectionary reads the whole
     of vv. 1–11 on the Tuesday of the Second Week (`research/context.md`).
   - *V. 9, who is the herald.* The *Nova Vulgata* addresses a feminine herald:
     *tu, quae evangelizas Sion … quae evangelizas Ierusalem*. The Clementine
     has the masculine *qui*, a herald who brings tidings *to* Zion. The United
     States reading makes Zion itself the herald. Jerome (PL 24 col. 417, page
     image) records the question: the Hebrew and the other translators give
     the feminine, and the Greek is ambiguous, *ut possimus accipere, vel eam
     quae nuntiat, vel eam cui nuntiatur*. His own lemma has *quae*; he reads
     the herald as the choir of the apostles sent up the mountain.
2. **Psalm 85 (84) in the Lectionary's Latin.**
   - *V. 9.* The *Nova Vulgata* prints v. 9 in three lines: *Audiam, quid
     loquatur Dominus Deus*, *quoniam loquetur pacem ad plebem suam et sanctos
     suos* and *et ad eos, qui convertuntur corde*. The Clementine has four
     members and *loquatur in me*. The *Ordo*'s 9ab are therefore the first two
     *Nova Vulgata* lines, through *sanctos suos*; the readings page's first
     strophe sings those two lines and its locator says 9-10. Augustine's text
     (*En. in Ps.* 84.10) has *in me*, on which his reading of inward hearing
     turns; the Lectionary's Latin does not.
   - *Vv. 11–12, tense.* The *Nova Vulgata* has perfects: *obviaverunt*,
     *osculatae sunt*, *orta est*, *prospexit*. The United States psalm renders
     the meeting and the kiss as future. Augustine (84.3) explains the
     prophet's past tenses as future things spoken as done, *quia apud Deum et
     quod futurum est, jam factum est*; the English future makes the prophecy
     explicit where the Latin keeps the prophetic perfect.
   - *V. 14.* The *Nova Vulgata* reads *Iustitia ante eum ambulabit et ponet in
     via gressus suos*; the tracked Clementine reads the same words, *Justitia
     ante eum ambulabit, et ponet in via gressus suos*. Augustine's lemma
     (*En. in Ps.* 84.16, tracked Latin, verified passage `84-16`) is his own
     Latin, *Justitia ante eum praeibit, et ponet in via gressus suos*: it
     differs from both only in *praeibit* for *ambulabit*, and both say that
     justice goes before him. His join of the verse to John's cry does not rest
     on that difference. It rests on *via* and on *ponet in via gressus suos*:
     confession of sins is the first justice, *ipsa fit via Deo … ibi illi fac
     viam*; John cried *Parate viam Domino* (Matthew 3:3); *veniet ille et
     visitabit te, quia "ponet in via gressus suos"*; *Confitere vitam, et
     aperis viam; et veniet Christus, "et ponet in via gressus suos"*. Those
     words stand identically in the Lectionary's Latin, and *via* is the word
     of Isaiah 40:3's *parate viam*. The United States rendering of the second
     member uses the Isaian cry's own words ("prepare the way"), and so
     sharpens in English a verbal link that the Latin already carries and that
     Augustine himself draws.
   - *Response, v. 8*, agrees in the *Ordo*, the *Nova Vulgata* and the
     Clementine.
3. **2 Peter 3:8–14 in the Lectionary's Latin.**
   - *V. 8.* The *Nova Vulgata* reads *Unum vero hoc non lateat vos*; the
     *Ordo*'s incipit drops *vero*, as an incipit drops a connective. The
     context's question is settled: the *Nova Vulgata* and the Clementine agree.
   - *V. 10, the earth and its works.* The *Nova Vulgata* reads *et terra et
     opera, quae in ea invenientur*, the works will be found, with the oldest
     Greek manuscripts; the Clementine reads *exurentur*, will be burned up,
     and so does Augustine's text (*De civitate Dei* XX.18). The United States
     reading follows the *Nova Vulgata*'s sense. The two readings differ in what
     the day does: disclosure before the judge, or destruction by fire.
   - *V. 12, hastening.* The *Nova Vulgata* reads *exspectantes et properantes
     adventum diei Dei*, a transitive hastening of the day itself; the
     Clementine reads *properantes in adventum diei Domini*, hurrying toward
     it, and Augustine *properantes ad praesentiam diei Domini*. The United
     States reading has the transitive sense.
   - *V. 13.* *secundum promissum ipsius* (*Nova Vulgata*); the *Ordo*'s second
     titulus recasts the verse.
4. **Mark 1:1–8 in the Lectionary's Latin.**
   - *V. 2.* The *Nova Vulgata* reads *Sicut scriptum est in Isaia propheta*,
     then cites words answering to Malachi 3:1 (compare Exodus 23:20) before
     those of Isaiah 40:3. The King James Version reads "in the prophets". The
     Fathers read here disagree about the attribution (`research/scope.md`
     section 7): Jerome, on Matthew 3:3, reports Porphyry's objection and
     answers that the name of Isaiah was perhaps added by copyists' error, or
     that Mark made one body of several testimonies (PL 26 col. 29, page
     image), and the Migne editors note that most Greek copies read "in the
     prophets"; Bede, on Mark 1:2, finds Malachi's sense in Isaiah and applies
     Augustine's account of a Spirit-ruled memory (*De consensu evangelistarum*
     III.7.30) to the case.
   - *V. 3.* *vox clamantis in deserto: "Parate viam Domini, rectas facite
     semitas eius"*; the *Ordo*'s third titulus reads *Domini* for *eius*.
   - *V. 4.* *fuit Ioannes Baptista in deserto praedicans baptismum
     paenitentiae in remissionem peccatorum*; the Clementine has *Fuit Joannes
     in deserto baptizans, et praedicans*. The Douay–Rheims follows the
     Clementine.
5. **Luke 3:4, 6, the acclamation.** The *Nova Vulgata* has Luke's
   introduction *sicut scriptum est in libro sermonum Isaiae prophetae*, then
   the voice in the desert (v. 4), the valleys and mountains (v. 5) and *et
   videbit omnis caro salutare Dei* (v. 6). The *Ordo*'s verse joins v. 4's
   cry to v. 6 without the *et* and without v. 5. It is the evangelist's
   citation, so it carries the Septuagint's "salvation of God" where the first
   reading's Latin has "that the mouth of the Lord has spoken".
6. **The tituli** (`research/context.md`) were compared with the *Nova
   Vulgata*: *Parate viam Domini* is Isaiah 40:3's first imperative without its
   opening *In deserto*; *Novos caelos et terram novam exspectamus* recasts
   2 Peter 3:13; *Rectas facite semitas Domini* recasts Mark 1:3.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| First reading, second reading and Gospel to the season and to this Sunday | seasonal or ritual | *Praenotanda* nos. 67 and 93 (`research/context.md`): in Advent the readings are composed for the season's character; the Gospels of the Second and Third Sundays concern John the Baptist; the Old Testament readings are prophecies of the Messiah and the messianic time; the apostolic readings give exhortations and proclamations. None is semi-continuous |
| Gospel to first reading | textual observation; documented reception | Mark 1:3 cites Isaiah 40:3, the first reading's v. 3, in the Septuagint's construal (finding 1). *Praenotanda* no. 67 names as best the harmony Scripture itself suggests; the *Ordo* does not use for Advent the term it uses for Old Testament readings correlated with the Gospel *per annum*, so the join is not recorded as `officially correlated`. The first and third tituli are the two halves of the one prophetic sentence. Jerome on Isaiah 40:3 (PL 24 cols. 415–416) and Gregory (*Hom. in Ev.* 7.2; 20.3) read the voice as John's |
| Psalm to first reading | responsorial | GIRM 61. **The texts:** Psalm 85 (84) begins with God's favour to his land and the captivity turned back (vv. 2–4, not sung) and promises peace to his people (v. 9); Isaiah 40:1–2 opens with comfort spoken to Jerusalem's heart and her iniquity expiated. The resemblance is a textual observation. In v. 14 the Latin *via* (*ponet in via gressus suos*) is the word of Isaiah 40:3's *parate viam*; the United States rendering sharpens the link with the Isaian cry's own words (finding 2). A textual observation |
| Psalm to Gospel | documented reception | Augustine, *En. in Ps.* 84.16, joins v. 14 to John's *Parate viam Domino* and to his baptism of repentance (finding 2). His lemma is his own Latin (*praeibit*, where the *Nova Vulgata* and the Clementine have *ambulabit*); the join rests on *via* and *ponet in via gressus suos*, which the Lectionary's Latin shares word for word. The join is Augustine's reception, not a Lectionary design |
| Acclamation to Gospel | acclamatory | GIRM 62. Luke 3:4, 6 cites the same Isaian sentence Mark 1:3 cites, with the Septuagint's v. 5 (finding 5); a textual observation |
| Acclamation (Luke 3:6) to the second reading's day | documented reception | Gregory (*Hom. in Ev.* 20.7) asks where all flesh will see God's salvation and answers at the last judgment; the join of Luke 3:6 to the coming day is his. Jerome on Isaiah 40:5, expounding the same Septuagint and Gospel wording (finding 1), answers otherwise (the Jordan, the Church, the Spirit poured out); `research/scope.md` section 7 |
| Second reading to Gospel | seasonal or ritual | No witness read joins 2 Peter 3 to John's preaching. The day of God (2 Peter 3:12) and the one mightier who comes after John (Mark 1:7) both look forward; a link is source-grounded synthesis at most |
| Collect to 2 Peter 3:12 | textual observation | The Collect's people are *festinantes* to meet the Son; the *Nova Vulgata* has the faithful *properantes* the day of God. Different verbs of haste toward the coming; no witness joins them. The Collect's wording is older than the *Nova Vulgata* (owner finding 6) |
| Prayer after Communion to 2 Peter 3:10–11 | editorial or AI proposal | The prayer asks to weigh earthly things wisely; 2 Peter asks what manner of people they should be since all these things are to be dissolved. No witness joins them; the prayer's history (owner finding 7) concerns earthly things, not this letter |
| Entrance antiphon to first reading | textual observation | Both are Isaiah's words to Zion; Isaiah 30:19–30 and 40:1–11 promise the Lord's coming to his people. The antiphon's v. 30 stands in an oracle of judgment on Assyria (owner finding 5). Jerome reads 30:27–30 of the coming in majesty of one first despised in lowliness (PL 24 col. 364) and 40:10 in the same terms (col. 418) |
| Communion antiphon to first reading | textual observation | Baruch 5:5–7 in the *Nova Vulgata* has Jerusalem stand on the height, mountains brought low and valleys filled, for Israel's return; Isaiah 40:4 and 9 have the same images. Baruch 5:1–9 is the Year C first reading of this Sunday, not Year B's |
| Preface to the readings | textual observation | The two comings of the Preface and Universal Norms 39 are the Missal's own words; Jerome on Isaiah 40:10 and 30:30 states the same two comings of Isaiah's text. Shared by all three cycles |
| Every other join among the Missal texts (shared by Years A, B and C) and the Year B readings | source-grounded synthesis or editorial or AI proposal | The three-document profile's rule for every formulary. `research/interpretations.md` labels each such join |

## Branches

The branch IDs and resolutions of `research/context.md` stand unchanged:

| Branch ID | Status | Places affected | Resolution |
| --- | --- | --- | --- |
| `entrance-or-communion-chant-substitution` | permitted | 1, 10 | Unselected. A sung substitute replaces the antiphon's text at that celebration; no claim resting on an antiphon's wording holds where it is not used |
| `psalm-or-acclamation-chant-substitution` | permitted | 4, 6 | Unselected. The *Ordo*'s second common Advent psalm (no. 174) is Psalm 85 (84):9ab–10, 11–12, 13–14 with the shorter response v. 8a; the common response or the first common psalm replaces this Sunday's psalm or refrain where sung |
| `offertory-chant` | permitted | preparation of the gifts | Unselected; the Missal prints no Offertory antiphon. The Offertory incipit Wilson prints for this Sunday beside the *Hadrianum* is *Deus tu conuertens* (Psalm 84:7 in Vulgate numbering; owner finding 8), a historical fact that appoints nothing |
| `sprinkling-rite` | ritual substitution | Introductory Rites | Unselected; it adds no proper of this formulary |
| `eucharistic-prayer-with-appointed-preface` | permitted | 9 and the Eucharistic Prayer | Unselected. Prayer I, II or III with Preface I of Advent; Prayer II with its own Preface would omit element 9 |
| `eucharistic-prayer-iv-with-preface` | not applicable | 9 | GIRM 365 d's conditions are not met |
| `ritual-or-various-needs-mass` | not applicable | whole Mass | GIRM 372 and 374 exclude the Sundays of Advent |
| `concluding-blessing-form` | permitted | 12 | Unselected. Without the solemn blessing, element 12 is not said |
| `local-proper-calendar` | not applicable | whole Mass | No local celebration displaces this Sunday |
| `advent-wreath` | not applicable | Introductory Rites | *Book of Blessings* no. 1513 (transcription `86d3bcd2…`): on the later Sundays the candles are lit without added rites or prayers; no text is added to this Mass |

## Outstanding

The printed United States Lectionary volume and a named altar-book printing
were not collated. The Lectionary's 1970 Old Testament translation of Isaiah
40:3 and 40:9 was read only in the readings-page state above. The printed
*Book of Blessings* was not read. The *Nova Vulgata* Mark, Luke, 2 Peter and
Baruch states, the readings-page state and the *Book of Blessings*
transcription state are recorded for source registration (`research/scope.md`
section 5).
