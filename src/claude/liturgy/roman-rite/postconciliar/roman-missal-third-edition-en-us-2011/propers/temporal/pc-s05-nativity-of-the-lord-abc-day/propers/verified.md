# `PC-S05-ABC-DAY` — Target Composition Audit (Claude edition)

**Formula:** `PC-S05-ABC-DAY`, The Nativity of the Lord, Mass during the Day, Years A, B and C
**Canonical Missal owner:** [Nativity of the
Lord](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 23 December 2026, context resolution of run `3bc815e717e2b6c9`
(`proper-study` v24), Claude Opus 5.6 (`claude-opus-5-6`)
**Completed:** 24 December 2026, research stage (iteration 0) of the same run:
findings 1, 2, 3, 7, 8 and 9, after the page images of the Latin formulary and of
*Ordo* no. 16, the *Graduale Romanum* and the chants' commentators were read
**Checked again:** 30 December 2026, context resolution of run `733b18d881ec677a`
(`proper-study` v26), the same model: the formulary's four witnesses and *Ordo*
no. 16 fetched, matched and read again; findings 4–6, 9 and 10 read again in the
tracked texts of the sacramentaries, the antiphoner and the 1862 Missal
**Corrected:** 30 December 2026, research stage (iteration 1) of the same run and
model: findings 1 and 2 and the row on the Communion antiphon, after the Fathers'
Latin of the two verses was read; and finding 2 again by its iteration 2, for
Durandus's reference at the Communion
**Provider:** Anthropic Claude

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions.
The Lectionary witnesses, with hashes and page locators, are in
[`research/context.md`](../research/context.md).

The Missal texts have two owners here. The shared record named above owns the
Prefaces, the *Communicantes*, the solemn blessing and the calendar norms. It
locates the formulary *Ad Missam in die* without collating it, and it was not
changed from this leaf. The collation of that formulary is therefore below.

## The Day formulary

### Witnesses

Each file was fetched whole on 23 December 2026, and again on 30 December, and
matched to its registered SHA-256 before any page was read.

| Layer | Witness | What was checked |
| --- | --- | --- |
| Latin typical text | *Missale Romanum*, editio typica tertia (2002), *In Nativitate Domini*, *Ad Missam in die*; `artifact.catholic-church.missale-romanum.vatican-typica-tertia-2002.secondary-digital-pdf-0b458944`, SHA-256 `0b458944824d2ee92854b9664f83e553af0342e0b15a9dc14b00e846405523d7`, 3,333,382 bytes | Physical PDF pp. 106–107 in the page images and the text layer, from the heading to the blessing rubric, immediately before the Holy Family. Read in full: every element, its order, locator, rubrics and conclusion. The page breaks between the Communion antiphon's locator and its text |
| 2008 emendation state | *Variationes et additiones in Missali Romano*, *Notitiae* 44 (2008), journal pp. 369–372; `artifact.holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174`, SHA-256 `74c8d1740284984d0f4d64b2223edf805dadfa55aec8a92f8cfba9ab901eca0f`, 1,280,566 bytes | The entries for Christmas Time (journal p. 370) and the Order of Mass (journal p. 372), text layer. See *The 2008 state* |
| Approved English formulary | *The Roman Missal*, for use in the Dioceses of the United States of America (2011), printed p. 175, *At the Mass during the Day*; `artifact.catholic-church.missale-romanum.2011-english-us-unidentified-digital-printing.third-party-pdf-1cf11339`, SHA-256 `1cf11339cb0c3a25d78dd8d1fd94c88a50e7175d7122cd562cfb02863df9cb7b`, 56,408,992 bytes | Physical p. 173, page image and text layer. Publisher and transmission are unauthenticated. No English wording is retained here |
| Approved English antiphons | *Antiphonary: Excerpted from the Roman Missal* (ICEL, 2010), printed p. 13, *At the Mass during the Day*; `artifact.catholic-church.missale-romanum.2010-english-icel-antiphonary.antiphonary-pdf`, SHA-256 `e6b82741acc77fb5e0d7c887813f6f2652b4ec088abc8526f5c77320e9762aca`, 1,120,199 bytes | Physical p. 21, text layer. Both antiphons and their locators. The psalm references printed beneath each are the compiler's, not Missal text. No English wording is retained here |

The 2002 artifact is a digitally typeset secondary reproduction whose pages carry
no folio. "Pp. 520-522" and "pp. 606-607" are the Missal's own cross-references.

### Elements

Only locators, short Latin incipits and original summaries are kept. The
summaries follow the Latin. They were compared with the approved English on
23 December 2026 and are not renderings of it.

| Order | Element | Printed locator | Latin incipit | Summary (this audit's own wording) |
| ---: | --- | --- | --- | --- |
| 1 | Entrance antiphon | 2002: *Is 9, 6*; 2008: *Cf. Is 9,5*, which controls | *Puer natus est nobis, et filius datus est nobis* | The birth is told by those who receive it: he is born and given *nobis*. Sovereignty (*imperium*) lies on his shoulder, and he has one name, *magni consilii Angelus*. See finding 1 |
| 2 | Collect | — | *Deus, qui humanae substantiae dignitatem* | Names two works of God on human nature: he founded its dignity (*mirabiliter condidisti*) and, a greater marvel, made it anew (*mirabilius reformasti*). It then asks for an exchange: that we be fellows (*consortes*) in the godhead of one who thought fit (*dignatus est*) to take his portion (*particeps*) of our manhood. Conclusion *Qui tecum*. See findings 3 and 4 |
| 3 | Prayer over the Offerings | — | *Oblatio tibi sit, Domine, hodiernae sollemnitatis accepta* | Asks that the offering made on this feast be welcome to God, and gives two grounds: the appeasement that completes our being reconciled (*perfecta placatio*) has come forth, and worship of God in its fullness (*divini cultus … plenitudo*) has been planted in us. Conclusion *Per Christum*. See findings 3, 5 and 7 |
| 4 | Preface | *pp. 520-522* | *Praefatio de Nativitate* | No number is given. The shared record owns the three Prefaces |
| 5 | *Communicantes* | — | Rubric only | Said when the Roman Canon is used. The shared record owns the text |
| 6 | Communion antiphon | *Cf. Ps 97, 3* | *Viderunt omnes fines terrae salutare Dei nostri* | One line of the psalm, in the past tense: what God does to save has come before the eyes of the farthest lands. See finding 2 |
| 7 | Prayer after Communion | — | *Praesta, misericors Deus, ut natus hodie Salvator mundi* | Speaks of the child of this day by two titles. He is the origin (*auctor*) of our being begotten of God; the prayer asks that he be, too, the one who bestows (*largitor*) a life that does not die. Printed conclusion *Qui vivit et regnat in saecula saeculorum*, not *Per Christum*. See findings 3 and 6 |
| 8 | Solemn blessing | *pp. 606-607* | Rubric only | Optional. The shared record owns the text |

The rubrics are *Dicitur Gloria in excelsis*; *Dicitur Credo. Ad verba Et
incarnatus est genuflectitur*; *Praefatio de Nativitate, pp. 520-522*; *Quando
adhibetur Canon romanus, dicitur Communicantes proprium*; and *Adhiberi potest
formula benedictionis sollemnis, pp. 606-607*. There is one Entrance antiphon and
one Communion antiphon. There is no Offertory antiphon, Sequence, proper *Hanc
igitur*, prayer over the people or colour rubric.

The altar book has the same elements in the same order, with the Gloria, the
Creed and its genuflection, the proper *Communicantes* and the optional blessing.
It names Prefaces I, II and III for this Mass. It cites the antiphons as *Cf.*
Isaiah 9:5 and *Cf.* Psalm 98 (97):3; the ICEL excerpt cites the psalm by its
Vulgate number alone. In two places its English chooses among senses or moves
away from the Latin: the antiphon's *imperium* becomes the emblem of rule rather
than rule itself, and the Prayer over the Offerings ties its two clauses to the
day and not to the offering (finding 7).

### The 2008 state

The published list has one entry that touches this formulary: *p. 160, 165: Ad
a.i. loco: « Is 9,6 », habetur « Cf. Is 9,5 »* (journal p. 370). It changes the
number to the *Nova Vulgata*'s and adds *Cf.*; it changes no word of the
antiphon. The 2002 artifact prints the older locator here and on 31 December, the
two places the entry names. The other entries for Christmas Time concern the
Dawn Mass's Entrance antiphon and later days. The entries for the Order of Mass
are at pp. 513, 530, 581, 605 and 616; none is at the pages of the Prefaces, the
*Communicantes* or the blessing. This shows no *listed* change beyond the
locator. No page image of the 2008 Missal was read, so it does not show that the
two printings are otherwise identical.

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Puer natus est nobis*. Cf. Isaiah 9:5 (Vulgate 9:6), adapted (finding 1) | required | Latin from the public-domain route the provenance inventory records (Pustet 1862), or incipit and original description. Douay–Rheims Isaiah 9:6 may stand beside it as the identified source, with the differences stated; no English is composed for the antiphon |
| 2 | `collect` | *Deus, qui humanae substantiae dignitatem*; conclusion *Qui tecum* | required | Latin incipit and original description; the provenance inventory records the body as removed. Finding 4 gives the prayer's older seats, which are public-domain witnesses |
| 3 | `first-reading` | Isaiah 52:7–10; one form | required | Douay–Rheims (Challoner), labelled as study text; "shall reign" (v. 7), "convert Sion" (v. 8), "deserts" (v. 9) and "prepared" (v. 10) noted at the verse |
| 4 | `responsorial-psalm` | Psalm 98 (97):1, 2–3ab, 3cd–4, 5–6; response v. 3c | required | Douay–Rheims; the title and vv. 7–9 marked as not sung; no English is composed for the response |
| 5 | `second-reading` | Hebrews 1:1–6; one form | required | Douay–Rheims; vv. 3 and 6 noted at the verse |
| 6 | `acclamation` | Alleluia verse *Dies sanctificatus illuxit nobis*; no scriptural citation (finding 8) | required | Latin from the public-domain route the provenance inventory records (Lasance 1945, historical Latin). No English is composed for the verse; it is described |
| 7a | `gospel-long` | John 1:1–18, longer form | appointed alternative | Douay–Rheims, shown as its own form; vv. 3–5, 9, 13, 16 and 18 noted at the verse |
| 7b | `gospel-short` | John 1:1–5, 9–14, shorter form | appointed alternative | Douay–Rheims, shown as its own form and never merged with 7a; vv. 6–8 and 15–18 marked as not read; the same notes at vv. 3–5, 9 and 13 |
| 8 | `prayer-over-offerings` | *Oblatio tibi sit, Domine, hodiernae sollemnitatis accepta*; short conclusion | required | Latin incipit and original description; the provenance inventory records the body as removed. Finding 5 gives the older seats |
| 9 | `preface` | Preface of the Nativity I, II or III | required; appointed alternatives | Latin incipit and original description |
| 10 | `communicantes` | Proper *Communicantes*, *In Nativitate Domini et per octavam*, day form | conditional | Latin incipit and original description |
| 11 | `communion-antiphon` | *Viderunt omnes fines terrae salutare Dei nostri*. Cf. Psalm 98 (97):3 (finding 2) | required | Latin from the public-domain route the provenance inventory records (Pustet 1862, p. 20), or incipit and original description. Douay–Rheims Psalm 97:3 may stand beside it as the identified source |
| 12 | `prayer-after-communion` | *Praesta, misericors Deus, ut natus hodie Salvator mundi*; conclusion *Qui vivit et regnat* | required | Latin from the public-domain route the provenance inventory records (Feltoe 1896, *Sacramentarium Leonianum*, p. 164), or incipit and original description |
| 13 | `solemn-blessing` | Solemn blessing *In Nativitate Domini*, *Deus infinitae bonitatis* | optional | Latin incipit and original description |

The inventory's routes are cited as it records them; its page images were not
read here. The approved United States English of the Missal is reproduced nowhere
in this leaf; that of the Lectionary was not read.

## Findings

1. **The Entrance antiphon is not Isaiah's verse as the Latin Bibles have it.**
   The Clementine has *Parvulus enim natus est nobis, et filius datus est nobis,
   et factus est principatus super humerum ejus: et vocabitur nomen ejus,
   Admirabilis, Consiliarius, Deus, Fortis, Pater futuri saeculi, Princeps
   pacis*. The antiphon has *Puer*, *cuius imperium super humerum eius*, and for
   the whole series of names *magni consilii Angelus*, which is in neither the
   Clementine nor the *Nova Vulgata*. Jerome gives nearly those words, with
   *nuntius* for *Angelus*, as the Septuagint's at this place
   (`passage.jerome.commentarii-in-isaiam.2026-sophia-scriptura-pl24-latin.3-9-6`).
   Augustine (*Sermo* 187.4) and Cassiodorus (on Psalm 85:16) quote the verse with
   *Puer natus est nobis*, so the antiphon's first word was already in use.
   The Child is therefore not named God, Father or Prince of Peace in the
   antiphon; those names are in the verse, not in what is sung.
   The antiphon's other differences belong to an older Latin of the same verse.
   Leo (*Sermo* 59.4) quotes Isaiah with *natus est puer* and *cujus imperium
   super humeros ejus* (PL 54, col. 340, uncorrected machine text). Ambrose
   quotes it with *puer* and *magni consilii angelus*, and with *principium* (*In
   Lucam* III.1) or *initium* (*De interpellatione Iob et David* 4.17) where the
   antiphon has *imperium*. So *imperium* stood in a Latin text of 9:6 itself.
   That the Clementine has the word in the next verse, *Multiplicabitur ejus
   imperium* (9:7), is a likeness and no more. Which Latin text the antiphon was
   made from is not shown.
2. **The Communion antiphon is the psalm's verse in an older Latin text.** The
   Clementine, the *Nova Vulgata* and the *Ordo*'s response have *termini terrae*
   in Psalm 97:3; the antiphon has *fines*. Two early commentators read the verse
   with *fines*, in the very words of the antiphon. Augustine, on the verse, has
   *Viderunt omnes fines terrae salutare Dei nostri*, and explains *omnes fines
   terrae* as the whole earth from end to end
   (`passage.augustine.enarrationes-in-psalmos.latin-migne-corpus-corporum-wikisource-web-2026-09-05.97.3`,
   PL 37, col. 1254). Cassiodorus has the same words and comments on them
   (`passage.cassiodorus.expositio-psalmorum.latin-corpus-corporum-monumenta-web-2026-09-05.ps97-9`).
   So *fines* is attested as a Latin text of the psalm. The Missal cites the
   psalm, with *Cf.*; the *Graduale Romanum* gives the psalm alone as the source
   of this chant and of the gradual, which has *fines* too (finding 9).
   Isaiah 52:10 is like it: *videbunt omnes fines terrae salutare Dei nostri*, in
   the future tense. One commentator on the older third Mass, Durandus in the
   thirteenth century (*Rationale* VI.13, in a Lyon printing of 1612, p. 177),
   gives its Communion as *Viderunt* with a double reference, to Isaiah and to the
   psalm. The chapter number is damaged in the machine text read; it stands there
   as it does at *Propter hoc sciet* just before, which is Isaiah 52. The Missal
   and the *Graduale* cite the psalm alone, and the antiphon has the psalm's tense.
3. **Texts and phrases used elsewhere in this Missal.** A literal search of the
   2002 artifact's text layer finds:
   - the Entrance antiphon again on 31 December (p. 109);
   - the Collect only here, but its last clause, with small changes, in the
     priest's quiet prayer as he mixes water with the wine: *eius efficiamur
     divinitatis consortes, qui humanitatis nostrae fieri dignatus est
     particeps* (Order of Mass no. 24, p. 309; again p. 386);
   - the Prayer over the Offerings only here, but *divini cultus nobis est indita
     plenitudo* and *perfecta placatio* together in the prayer over the offerings
     of 23 December (p. 102).
     In that prayer *qua* follows *Haec oblatio* and can go back to nothing else
     (finding 7);
   - the Communion antiphon and the Prayer after Communion only here.
4. **Early seats of the Collect.** It is the first prayer of the Christmas
   section (XL) of the Verona collection (Feltoe 1896,
   `artifact.catholic-church.sacramentarium-veronense.feltoe-1896.nativity-propers-checked-latin-b18f7ad3`,
   line 3), with *Iesu Christi Filii tui* added after *nobis*. The Gelasianum
   (Wilson 1894,
   `artifact.catholic-church.sacramentarium-gelasianum-vetus.wilson-1894.historical-book-ocr-e4500b54`,
   optical line 5819) has it among further Christmas prayers for Vespers or
   Matins, with a different ending. The Hadrianum (Wilson 1915,
   `artifact.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.pdf-text-layout-6ca97fd7`,
   optical lines 2843–2846, p. 13) has it among *Aliae orationes de Natale
   Domini*, in the present wording. In none of these is it the opening prayer of
   the Mass during the Day.
5. **Early seats of the Prayer over the Offerings.** Verona set VIII (line 36)
   has it with *festivitatis* for *sollemnitatis* and a further clause after
   *plenitudo*, on the way of truth and the life of the heavenly kingdom. The
   Gelasianum has it as the *Secreta* of *Item in Natale Domini. In Die* (optical
   line 5737), also with *festivitatis*, and ending *plenitudo Iesu Christi
   Domini nostri*. The Hadrianum's *Super oblata* for the day is another prayer,
   *Oblata domine munera*.
6. **Early seats of the Prayer after Communion.** Verona set VIIII (line 43) has
   it word for word, apart from the conclusion. The Gelasianum has it among the
   opening prayers of the same Mass *In Die* (optical line 5731). The Hadrianum
   has it as the *Ad complendum* of *In Natale Domini ad Sanctum Petrum* (optical
   line 2798, p. 12), beginning *Praesta quaesumus omnipotens deus*. So of the
   three, only the Hadrianum puts it after Communion by a heading. The same Mass
   there has the text of Preface I (optical line 2773).
7. ***Qua* in the Prayer over the Offerings can be taken two ways.** It may go
   back to *oblatio*, so that reconciliation and worship come by the offering, or
   to *hodiernae sollemnitatis*, so that they come on or by the day. The approved
   English takes the day. The grammar of this prayer does not decide it. Two
   other texts bear on it. This Missal's prayer of 23 December has the second
   clause word for word, and there *qua* belongs to the offering. In the
   Gelasianum the next text after this prayer, the Preface of the same Mass
   (from optical line 5743), says that Christ, true Lamb and eternal Priest,
   born today, fulfilled the sacrifices of Abel, Abraham and Melchizedek. Both
   favour the offering without proving it, and a claim that needs one sense must
   say which it takes.
8. **The Alleluia verse.** The *Ordo* gives no source for it. The Missal has the
   verse without *hodie* as the Entrance antiphon of the Monday of Christmas Time
   from 2 January (p. 114). The verse is much older than either book.
   Finding 9 gives its first words from a ninth-century margin. Berno of
   Reichenau's tonary has its first two members (PL 142,
   `artifact.berno-of-reichenau.libellus-de-quibusdam-rebus-ad-missae-officium-pertinentibus.latin-migne-pl-142.ia-djvu-ocr-991758f7`,
   optical line 89708), and Rupert of Deutz comments on its last (*De divinis
   officiis* III.22; `research/scope.md`, section 3.6). Schuster says that it was
   borrowed from the Byzantine liturgy; he names no source, and no Greek witness
   was read here.
9. **This Mass's chants are cued in a ninth-century margin.** At *In Natale
   Domini ad Sanctum Petrum* Wilson reports (optical lines 2777–2780) *Ant. Puer
   natus est. Resp. Viderunt omnes. All. Dies sanctificatus. Off. Tui sunt caeli.
   Com. Viderunt omnes.* The first, third and fifth are the opening words of
   this Mass's Entrance antiphon, Alleluia verse and Communion antiphon. The
   shared record's finding 6 describes these notes: they are another scribe's, in
   one ninth-century manuscript, and no part of the sacramentary's own text. They
   give first words only. The antiphoner that the Maurists printed among the works
   of Gregory the Great has the texts in full, *In die Natalis Domini* (PL 78,
   cols 646–647,
   `artifact.jacques-paul-migne.patrologia-latina-volume-78.latin-migne-pl-78.ia-djvu-ocr-301707e7`,
   optical lines 56965–57040, uncorrected machine text): the Introit with
   *imperium*, *magni consilii Angelus* and Psalm 97 for its verse; the gradual
   *Viderunt omnes fines terrae* with *Jubilate Deo* and the verse *Notum fecit*;
   the whole Alleluia verse *Dies sanctificatus*, as now; the offertory *Tui sunt
   caeli*; and the Communion *Viderunt omnes fines terrae*, also with Psalm 97.
   The *Graduale Romanum* (Solesmes 1979, pp. 47–50, page images) keeps the
   same chants for this Mass. It cites Isaiah 9:6 for the Introit, Psalm 97:3cd–4
   and 2 for the gradual and Psalm 97:3cd for the Communion, and no source for the
   Alleluia verse. Where the gradual is sung in place of the responsorial psalm,
   the line *Viderunt omnes* is heard in both places in the same words.
10. **The 1862 Missal has both antiphons in their present wording.** The tracked
    transcription (`artifact.catholic-church.missale-romanum.pustet-ratisbon-1862.gap-campaign-20261114-ordinary-christological-latin`,
    lines 8–9) agrees with the 2002 text word for word. The page image was not
    read here.
11. **The two forms of the Gospel.** Both begin at v. 1 and carry the Word made
    flesh (v. 14). The shorter leaves out every mention of John the Baptist (vv.
    6–8 and 15), and vv. 16–18. Every interpretation must stand with the shorter
    form heard, or say that it needs the longer.

Findings 4–6, 9 and 10 are about the history of the texts. None of them says why
the 1970 or 2002 Missal chose a text. The Gelasianum and Hadrianum were read in
uncorrected or lightly corrected machine text, at the places named only.

## Relationship classes

These are preliminary; research documents, corrects or extends them.

| Join | Class | Basis |
| --- | --- | --- |
| The three readings to the day | seasonal or ritual | *Praenotanda* no. 95: the readings of the Vigil and the three Masses of the Nativity are chosen from the Roman tradition (`research/context.md`) |
| Psalm to first reading | responsorial; textual observation | GIRM 61. Isaiah 52:10 says that the ends of the earth *will see* God's salvation, and the response that they *have seen* it |
| Alleluia verse to Gospel | acclamatory; textual observation | GIRM 62. A great light come down upon the earth, before the light that shines in the darkness (John 1:4–5, 9) |
| Communion antiphon to psalm | textual observation | Finding 2: the verse itself, in an older Latin text |
| Communion antiphon to first reading | textual observation | Finding 2: a likeness to Isaiah 52:10 in wording, and no more |
| Hebrews 1:1–3 and John 1:1–3, 14 | textual observation | God made the world through the Son, and all things through the Word; both speak of the Son's glory |
| Prayer after Communion to John 1:12–13 | source-grounded synthesis | *Divinae generationis* and those born of God |
| Collect to John 1:14 | source-grounded synthesis | The exchange of natures and the Word made flesh |
| Every other join among the Missal texts and the readings | source-grounded synthesis or editorial or AI proposal | To be labelled where it is made |

## Branches

The branch IDs and resolutions are those of `research/context.md`:

| Branch ID | Status | Places affected | Resolution |
| --- | --- | --- | --- |
| `gospel-longer-or-shorter` | appointed alternative | 7 | Unselected |
| `nativity-readings-faculty` | permitted | 3–7 | Unselected. The readings of no. 14 or no. 15 may be heard in place of no. 16's |
| `nativity-preface-choice` | appointed alternative | 9 | Unselected among I, II and III |
| `eucharistic-prayer-with-appointed-preface` | permitted | 9, 10 and the Eucharistic Prayer | Unselected |
| `eucharistic-prayer-iv-with-preface` | not applicable | 9 and the Eucharistic Prayer | GIRM 365 d's conditions are not met |
| `roman-canon-communicantes` | conditional | 10 | Said in the day form if and only if Eucharistic Prayer I is chosen |
| `entrance-or-communion-chant-substitution` | permitted | 1, 11 | Unselected. Where another chant is sung, no claim resting on the antiphon holds |
| `psalm-or-acclamation-chant-substitution` | permitted | 4, 6 | Unselected. The common psalm of Christmas Time is this Mass's own psalm and response |
| `offertory-chant` | permitted | preparation of the gifts | Unselected. The Missal prints none |
| `sprinkling-rite` | not applicable | Introductory Rites | 25 December 2026 is a Friday |
| `three-masses-faculty` | permitted | whole Mass | Changes no text of this Mass |
| `ritual-or-various-needs-mass` | not applicable | whole Mass | Excluded on solemnities |
| `concluding-blessing-form` | permitted | 13 | Unselected |
| `local-proper-calendar` | not applicable | whole Mass | Nothing displaces the Nativity |

## Outstanding

The printed United States Lectionary volume was not collated, and the bishops'
live readings page for this Mass refused the request and was not read. The psalm,
its response and the Alleluia verse are therefore given from the *Ordo* alone.
The altar book was read in a registered third-party file whose printing is not
identified and whose transmission is unauthenticated. No page image of the 2008
Missal was read. The antiphoner in PL 78 was read in machine text and not in its
page image, and no manuscript of the chants was read. The
differences among the Latin Bibles, the Greek or Hebrew and the Douay–Rheims at
the appointed verses are set out verse by verse in
[`research/scope.md`](../research/scope.md), section 2.2.
