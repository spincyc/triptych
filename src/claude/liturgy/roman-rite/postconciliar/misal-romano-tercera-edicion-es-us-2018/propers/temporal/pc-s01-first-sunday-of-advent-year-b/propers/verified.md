# `PC-S01-B` — Target Composition Audit, Spanish (United States) edition (Claude edition)

**Formula:** `PC-S01-B`, First Sunday of Advent, Year B («I Domingo de Adviento»)
**Edition-locale:** `misal-romano-tercera-edicion-es-us-2018`, language `es-US`
**Canonical Missal owner:** [First Sunday of Advent](../../shared/formularies/pc-s01-first-sunday-of-advent/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-12, research stage (iteration 0) of the `proper-study` v22 production, run `a376c3d1b764965d`; the Psalm-to-first-reading relationship row corrected at iteration 1 of the same stage
**Provider:** Anthropic Claude

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions.
The Missal formulary's witnesses, locators, incipits and variation check belong
to the owner and are not restated. The Leccionario witnesses, with their hashes
and page locators, were collated at context resolution and are recorded in
[`research/context.md`](../research/context.md); this record states what the
research stage itself re-checked and settled. No Spanish text of the *Misal* or
of the *Leccionario* is reproduced here: the Leccionario's wording is described.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Sunday, cycle, occurrence, Leccionario no. 2 and every reading boundary | `research/context.md`. This stage copied the context stage's download of the USCCB Spanish readings page for 29 November 2026 (54,929 bytes, SHA-256 `0d1391ba4583a6aed53619360bed06f0743cb978099d885459c63025bd5f133f`, re-hashed before use; registered since by the source-registration stage, `research/scope.md` section 6) and re-read its three readings, psalm and acclamation for the findings below |
| Missal elements, order, rubrics, conclusions | The owner. This stage re-read nothing of the formulary itself. It copied the context stage's download of the 2002 Missal, matched it to the registered SHA-256 `0b458944…` (3,333,382 bytes), and read in its text layer only the rubrics of the Reconciliation and Various Needs Eucharistic Prayers (Branches) |
| Chant and branch rubrics | `research/context.md` and the General Instruction states listed there; not re-read here |
| Study-text boundaries | Re-read at this stage in the tracked Torres Amat verse texts at Isaiah 63:15–64:9, Psalms 24:1–3, 79:1–4 and 15–20, 84:8 and 13, 1 Corinthians 1:3–9 and Mark 13:32–37, and in the tracked Clementine Vulgate at Isaiah 63:16–64:8 |
| Leccionario Latin | The *Nova Vulgata* on the Holy See's site, fetched again on 12 December 2026 and byte-identical to the registered states: Isaiah (204,149 bytes, `9c9c78c4…`, `…liber-isaiae-9c9c78c4`) at 63:15–64:11, and the Psalter (269,126 bytes, `e508ed1c…`, `…liber-psalmorum-e508ed1c`) at Psalms 25 (24):1–5, 80 (79) whole and 85 (84):7–14 |
| Hebrew | The Westminster Leningrad Codex in the Open Scriptures Hebrew Bible (`morphhb`), `wlc/Isa.xml` (1,548,674 bytes, SHA-256 `0807678de609bdef284bed5400b94ddab570d101b593c7f59ae1939015572fa2`) and `wlc/Ps.xml` (1,925,090 bytes, SHA-256 `f8ca52eb40aff5bbcc69f5d9a4e6a668d93a5756d616e233986fa6602abec334`), fetched on 12 December 2026 from the project's repository head, at Isaiah 63:17, 63:19 and 64:2, 64:4, and Psalm 80:4, 15, 16 and 18. Both files have since been registered by the source-registration stage (`research/scope.md`, section 6) |

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Ad te levavi animam meam*. Sal 24 (25), 1-3, printed with `Cf.` (owner finding 1) | required | Latin incipit and original Spanish description only. Torres Amat Sal 24, 1-3 may stand beside it as its identified scriptural source, labelled as such, the title excluded and the departures stated (its v. 3 renders *sustinent*, not the antiphon's *exspectant*); no Spanish is composed for the antiphon |
| 2 | `collect` | *Da, quaesumus, omnipotens Deus, hanc tuis fidelibus voluntatem*; long conclusion | required | Latin incipit and original Spanish description only |
| 3 | `first-reading` | Is 63, 16b-17. 19b; 64, 2b-7, one form, three segments. Torres Amat and Clementine numbering 63:16b–17; 64:1; 64:3b–8 | required | Torres Amat (1884), public domain, labelled as study text with the standing notice. Shown as Torres Amat 63:16b–17; 64:1; 64:3b–8, with 63:16a and 64:3a marked as context, 63:18–19 and 64:2 as omitted segments; both numberings on every citation. Where a partial verse ends on an italic addition of the print (*del cielo* in 64:3) the scan is checked first (`research/context.md`) |
| 4 | `responsorial-psalm` | Sal 79 (80), 2ac y 3b. 15-16. 18-19; response v. 4 | required | Torres Amat at Psalm 79, the title (v. 1), v. 2b, v. 3a, vv. 4–14 (v. 4 except as the response) and v. 17 marked as not sung; 79:15 only with the scan correction stated (*y atiendo* printed, *y atiende* transcribed). No Spanish is composed for the response, and Torres Amat's v. 4 is never presented as the response every parish sings (finding 2) |
| 5 | `second-reading` | 1 Cor 1, 3-9 | required | Torres Amat |
| 6 | `acclamation` | Aleluya with Sal 84 (85), 8, without `Cf.` | required | Torres Amat Psalm 84:8 as the verse's source; no Spanish is composed for the verse |
| 7 | `gospel` | Mc 13, 33-37 | required | Torres Amat |
| 8 | `prayer-over-offerings` | *Suscipe, quaesumus, Domine, munera*; short conclusion | required | Latin incipit and original Spanish description only |
| 9 | `preface` | *Praefatio I de Adventu*, *De duobus adventibus Christi* | required | Latin incipit and original Spanish description only |
| 10 | `communion-antiphon` | *Dominus dabit benignitatem*. Sal 84 (85), 13 without its opening *Etenim*, printed without `Cf.` (owner finding 2) | required | Torres Amat Psalm 84:13 as its identified source, with the departure stated (its *Por lo que* answers to *Etenim*); no Spanish is composed for the antiphon |
| 11 | `prayer-after-communion` | *Prosint nobis, quaesumus, Domine, frequentata mysteria*; short conclusion | required | Latin incipit and original Spanish description only |
| 12 | `solemn-blessing` | *Bendición solemne* *In Adventu*: three invocations and the Trinitarian blessing | optional | Latin incipit and original Spanish description only |

No Offertory antiphon, Sequence, proper Eucharistic Prayer insert, prayer over
the people, second Communion antiphon or reading alternative is appointed.

## Findings of this stage

1. **Isaiah 64, 2b: the descent is heard in this edition.** The *Ordo*'s
   segment begins at 64, 2b. The *Nova Vulgata* prints 64:2 in two members,
   *cum feceris mirabilia, quae non sperabamus* and *Descendisti, et a facie
   tua montes defluxerunt*; the Hebrew (WLC 64:2) has the same two members,
   the second opening with the perfect *yāradtā*, "you came down". The Spanish
   readings page gives, after the cry that the Lord rend the heavens and come
   down (63, 19b), a line saying in the past tense that he came down and the
   mountains quaked; it has nothing for 64, 2a. The Spanish witness therefore
   reads the *Ordo*'s extent, and the *descendisti* on which Jerome and Aquinas
   comment (`research/scope.md`, section 3.1) is heard at Mass in this edition.
   Torres Amat, translating the Vulgate, carries both members in its 64:3.
2. **Psalm 79 (80): what the Spanish psalm does and does not say.** Read
   against the Hebrew, the *Nova Vulgata* and Torres Amat:
   - *The response.* The *Ordo* prints *Deus, converte nos, illustra faciem
     tuam, et salvi erimus*, the *Nova Vulgata*'s v. 4 word for word; the
     Hebrew opens with *hăšîbēnû*, "restore us" (literally "turn us back").
     The Spanish response asks the Lord to show his favour and save; it has
     no verb answering to *converte nos*. Torres Amat's v. 4 (*conviértenos á
     tí*) keeps the petition. The petition for conversion is therefore the
     Latin's and the Hebrew's, not the response's wording in this edition.
   - *V. 15.* The Hebrew has *šûb nāʾ*, "return", the *Nova Vulgata* and the
     Clementine *convertere*, Torres Amat *vuélvete hácia nosotros*. The
     Spanish psalm asks God to turn his eyes, keeping a verb of turning.
   - *V. 16b.* The Hebrew reads *wəʿal-bēn ʾimmaṣtâ lāk*, "and upon the son
     you made strong for yourself", with *bēn* (son) and no *ʾādām*; the
     *Nova Vulgata*, the Clementine and Torres Amat give the son of man, the
     words that end v. 18. The Spanish psalm renders the line as a shoot that
     God himself tended, an image for the Hebrew *bēn* that keeps the
     vine figure.
   - *V. 18.* The Hebrew reads *ʿal-ʾîš yəmînekā, ʿal-ben-ʾādām*, "upon the
     man of your right hand, upon the son of man"; the *Nova Vulgata* and
     Torres Amat agree. The Spanish psalm names the one God chose and the man
     he strengthened. **No line of the Spanish psalm says "son of man".**
     Augustine's reading of the son of man as Christ (`research/scope.md`,
     section 3.2) rests on the Latin, which Torres Amat and the Hebrew v. 18
     share; the documents present it as such and not as the words sung.
3. **Isaiah 63, 17 and 64, 4: two Spanish renderings that meet the
   tradition.** The Spanish witness renders 63, 17 permissively: God has
   let the people stray and lets their heart harden. That is the sense Jerome
   and Aquinas give the Hebrew-based Latin causatives (*Non quo Deus erroris
   causa sit*; *fecisti, permittendo*), and Torres Amat's *nos dejaste
   desviar… permitiste que se endureciese* agrees. At 64, 4 (Hebrew; Torres
   Amat 64:5) the Spanish witness says God was angry *because* the people
   sinned, which is the order Jerome and Aquinas say the Latin's *iratus es,
   et peccavimus* must be read in (*ordo praeposterus*); Torres Amat
   (*estás enojado contra nosotros, porque hemos pecado*) agrees, and keeps
   the Vulgate's last clause, *y con todo, por tu misericordia seremos
   salvos*, which the Spanish witness does not have. The Hebrew and the
   Septuagint keep the order *you were angry, and we sinned*, which Cyril of
   Alexandria defends against the inversion (`research/interpretations.md`,
   Reading 3); the Spanish witness does not follow him. These are textual
   observations; neither text is quoted here.
4. **Isaiah 64, 3 (Hebrew).** The Spanish witness gives the Hebrew sense: no
   one has heard or seen a God besides the Lord who acts for those who wait
   for him. The Vulgate (64:4), which Torres Amat follows, has the eye that
   has not seen what God prepared for those who wait for him, the wording
   Saint Paul's 1 Corinthians 2:9 recalls; Jerome's link to Paul rests on that
   wording, which this edition's reading does not have.
5. **The Gospel.** The Spanish witness has the command to watch and be
   prepared at v. 33, with no verb answering to the Vulgate's *orate*, and at
   v. 34 the man who entrusts to each what he must do, with no noun answering
   to the Vulgate's *potestatem*; Torres Amat also lacks the noun (*señaló á
   cada uno… lo que debia hacer*). Bede's reading of the servants' power
   (`research/scope.md`, section 3.3) is therefore presented on the Vulgate's
   word. The closing word to all is a command to stay alert.
6. **The second reading.** The Spanish witness names the Lord's
   manifestation at v. 7, the day of his coming at v. 8 and God's
   faithfulness at v. 9, where he calls them to union with his Son. Torres
   Amat agrees in sense (*manifestacion*, *advenimiento*, *es fiel*) and
   adds *en sus promesas* to v. 9, an expansion the Clementine does not have.
7. **The antiphons' psalter.** Against the *Nova Vulgata* (Psalm 25 (24):3,
   *qui sustinent te*) and the Clementine (*qui sustinent te*), the Entrance
   antiphon's *qui te exspectant* agrees with the psalter Augustine expounds
   (*Etenim universi qui te exspectant non confundentur*, *En. in Ps.* 24, 3).
   That is a textual observation about the wording's lineage, not a claim
   about the antiphon's compilers. The owner records the antiphon against the
   Clementine (finding 1); this stage adds the *Nova Vulgata* and Augustine.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| First reading, second reading and Gospel to the season and to this Sunday | seasonal or ritual | *Praenotanda* nos. 67 and 93 (`research/context.md`). None is semi-continuous |
| First reading to Gospel | no official correlation stated | The *Ordo* prints no titulus or rubric that pairs them. A link between them is source-grounded synthesis at most |
| Psalm to first reading | responsorial | *Instrucción General* no. 61 (state cited by `research/context.md`). **The texts:** in Hebrew, Isaiah 63:17b asks the Lord to return (*šûb*) and Psalm 80:15 uses the same imperative; in the Spanish witness both are a verb of turning (*volver*), at 63, 17 a plea that God turn back and at v. 15 that he turn his eyes. The *Ordo*'s response, *converte nos*, asks God to turn *us*; the Spanish response does not say this (finding 2). These are textual observations. **The witnesses:** Jerome on Isaiah 63:17 reads the petition two ways, *Convertere, ait, Domine, sive converte nos propter servos tuos*, and cites no psalm there (Vallarsi p. 757). On Isaiah 64:7 (Vulgate; Leccionario 64, 6), where God has hidden his face, he answers with the face clause of the refrain verse, Psalm 79:4, *Ostende faciem tuam, et salvi erimus* (p. 764): a witness's join of the refrain to the first reading, at that verse and through that clause, which the Spanish response renders by sense (God asked to show his favour and save) while the Spanish 64, 6 keeps the hidden face. Aquinas on the Vulgate's *convertere* (*de ira ad misericordiam*) adduces Psalm 89:13 and Lamentations 5:21, *converte nos, domine et convertemur* ([85023]), not Psalm 79. Cyril of Alexandria reads the Septuagint's *Ἐπίστρεψον* at 63:17 as God's turning toward the people and cites no psalm (5.5.22). No witness read joins the refrain's *converte nos* to Isaiah 63:17: that join is the leaf's synthesis (`research/interpretations.md`, Reading 3) |
| Acclamation to Gospel | acclamatory | *Instrucción General* no. 62 |
| Preface to the Gospel and the second reading | textual observation | The Preface's closing clause speaks of those who now watch (*vigilantes*) for the second coming; Mark 13:33–37 commands watching and 1 Corinthians 1:7 speaks of waiting for Christ's manifestation. Shared vocabulary only; no witness joins them |
| Collect to Isaiah 64, 4 (Hebrew; Torres Amat 64:5) | textual observation | The Collect asks that the faithful run out to meet (*occurrentes*) Christ with just deeds; the *Nova Vulgata* says God meets (*Occurris*) the one who rejoices and does justice, and the Spanish witness keeps the image (God comes out to meet the one who does justice). The same encounter and the same works, in opposite directions. No witness read joins them |
| Universal Norms 39 to the Preface | textual observation | Advent's double character and the Preface's two comings, in the Missal's own words |
| Every join among the Missal texts (shared by Years A, B and C) and the Year B readings | source-grounded synthesis or editorial or AI proposal | The three-document profile's rule for every formulary. `research/interpretations.md` labels each such join |

## Branches

The branch IDs and resolutions of `research/context.md` stand, with one
completion from this stage's reading:

| Branch ID | Authority and trigger | Status | Places affected | Resolution |
| --- | --- | --- | --- | --- |
| `reconciliation-or-various-needs-eucharistic-prayer` | *Missale Romanum* 2002, *Appendix ad Ordinem Missae*, read in the text layer of the registered copy (physical PDF pp. 390, 399, 403, 406 and 410): the Reconciliation Prayers *adhiberi possunt in Missis, quibus mysterium reconciliationis peculiari modo fidelibus insinuatur*, the examples given (*v. gr.*) being the Masses for fostering concord, for reconciliation, for peace and justice, in time of war or disorder, for the remission of sins and for charity, the Masses of the Holy Cross, of the Eucharist and of the Precious Blood, and the Masses of Lent; though each has its own Preface, they may be used with other Prefaces *quae ad paenitentiam et conversionem referuntur*, such as those of Lent. Each of the four forms of the Prayer for Various Needs *convenienter adhibetur cum formulariis Missarum* for various needs, which the rubric lists by name | not applicable | 9 and the Eucharistic Prayer | Neither rubric names a Sunday of Advent or a Preface of Advent. The Prayer for Various Needs is tied to formularies that *Instrucción General* no. 374 excludes on this date. Nothing appoints either prayer to this Mass; the documents say no more than that. The Spanish *Misal*'s rubrics are not held |
| `advent-wreath-blessing` | Lead only | unverified lead | — | Not admitted. No Spanish *Bendicional*, or lawful witness to one, was read at this stage; the English *Book of Blessings* is the English edition-locale's witness and is not imported. The documents do not mention the rite |

## Outstanding

The printed Mexican *Leccionario I* and a named printing of the *Misal Romano*
were not collated. The Spanish *Bendicional* was not read. The readings-page
state of 12 December 2026, the two Hebrew files, the *Instrucción General*
captures and the Spanish witnesses read for quotation were registered by the
source-registration stage (`research/scope.md`, section 6).
