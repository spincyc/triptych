# `PC-S05-ABC-DAY` — Target Composition Audit (Claude edition, es-US)

**Formula:** `PC-S05-ABC-DAY`, Natividad del Señor, Misa del día
**Canonical Missal owner:** [Nativity of the Lord (es-US)](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-31, research stage of the `proper-study` v26 production, run `cff531388314c3e3`. Reviewed against its sources and corrected where marked on 2027-01-01 by the research stage (iteration 0) of v27 run `b354b6f6c72a0887`, which did not collate the texts again
**Provider:** Anthropic Claude (Claude Opus 5.6)

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions. The
Missal formulary's witnesses, locators, incipits and variation check belong to
the owner and are not restated. The official witnesses are in
[`research/context.md`](../research/context.md). This record states what the
research stage of 31 December 2026 checked and found; "this stage" below is that one.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Day, occurrence, Lectionary no. 16, reading boundaries, the Spanish page of readings | `research/context.md`. The page's words are those of the registered state `7cfdbc53` |
| Missal elements | The owner. The 2002 Latin was fetched again (`0b458944…`, matched), and physical pp. 106–107, 312–315, 349 and 370–371 were read in the text layer for the word count below |
| Lectionary Latin | The *Nova Vulgata* pages of Isaiah, Psalms, Hebrews and John, fetched on 31 December 2026, each byte-identical to its registered state |
| Older Latin | The tracked Clementine at every appointed verse and at Is 9:6 and Ps 2:7–8 |
| Hebrew | The tracked Westminster Leningrad text of Is 52:7–10, Ps 98:1–6 and Ps 2:7 |
| Greek | Swete's Septuagint of Is 52:7–10 and Ps 97:1–6 (tracked); the SBL text and the Byzantine text of John 1:1–18 and Hebrews 1:1–6 (tracked) |
| Spanish study text | Torres Amat's verse files, read against six leaves of the 1883–1884 printing (registered as `scan-collation-31bc07df`; Is 9:6 in `scan-collation-a4eb54a7`) |

## Ordered textual units

Thirteen places carry fourteen keys, because the Gospel has two forms.

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Puer natus est nobis, et filius datus est nobis*; cf. Is 9, 5 (Vulgate 9:6) | required | Latin incipit, short phrases and Spanish description. Torres Amat at his Is 9, 6 may stand as its source, labelled, never as the antiphon |
| 2 | `collect` | *Deus, qui humanae substantiae dignitatem* | required | Latin incipit and Spanish description only |
| 3 | `first-reading` | Is 52, 7-10; vv. 1-6 and 11-12 are not read | required | Torres Amat, labelled as study text |
| 4 | `responsorial-psalm` | Sal 97 (98), 1. 2-3ab. 3cd-4. 5-6; response from v. 3 | required | Torres Amat, without the psalm title of v. 1; the response is described, not printed |
| 5 | `second-reading` | Hb 1, 1-6; vv. 7-14 are not read | required | Torres Amat |
| 6 | `acclamation` | *Dies sanctificatus illuxit nobis*, a composed verse with no citation | required | Latin incipit and Spanish description only. It is never called Scripture |
| 7 | `gospel-long` | Jn 1, 1-18 | appointed alternative | Torres Amat |
| 7 | `gospel-short` | Jn 1, 1-5. 9-14 | appointed alternative | Torres Amat, the same verses |
| 8 | `prayer-over-offerings` | *Oblatio tibi sit, Domine, hodiernae sollemnitatis accepta* | required | Latin incipit and Spanish description only |
| 9 | `preface` | Preface I, II or III of the Nativity | three appointed alternatives | Latin incipits and Spanish description only |
| 10 | `communicantes` | Proper *Communicantes*, day form | conditional on Eucharistic Prayer I | Latin incipit and Spanish description only |
| 11 | `communion-antiphon` | *Viderunt omnes fines terrae salutare Dei nostri*; cf. Ps 97, 3 | required | As the Entrance antiphon; Torres Amat at Sal 97, 3 as its source |
| 12 | `prayer-after-communion` | *Praesta, misericors Deus, ut natus hodie Salvator mundi* | required | Latin incipit and Spanish description only |
| 13 | `solemn-blessing` | *In Nativitate Domini*: three invocations and the blessing | optional | Latin incipit and Spanish description only |

No Spanish of the *Misal* or the *Leccionario* is reproduced anywhere in this leaf
(`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).

## Findings of this stage

1. **Words counted through the whole Mass.** The count covers the Latin of every
   Missal element, the three Prefaces, the day-form *Communicantes* and the
   blessing included, and the readings as the page has them. It does not cover the
   Gloria, the Creed or the rest of the Eucharistic Prayers.
   - *Today.* *Hodie* stands in the Prayer after Communion and in Preface III, and
     *hodiernae* in the Prayer over the Offerings. The *Communicantes* and the
     blessing speak of this most holy day in other words. In the readings *hoy*
     stands at Hb 1, 5 and in the acclamation. It is not in either antiphon, the
     Collect, Isaiah, the psalm or the Gospel.
   - *Light.* The acclamation; Jn 1, 4-5 and 9, with 7-8 in the longer form; Hb 1,
     3; Preface I (*lux tuae claritatis infulsit*); Preface III (*effulsit*); the
     blessing. Not in the Collect, the other two prayers, the antiphons, Preface
     II, Isaiah or the psalm.
   - *Seeing.* Is 52, 8 and 10; the response and Sal 97, 3; the Communion antiphon;
     Jn 1, 14, with 18 in the longer form; Preface I (*visibiliter*) and Preface II
     (*visibilis in nostris*). On the page the verb is present at Is 52, 8 (the
     watchmen *ven*), future at 52, 10 (*Verá*), and past in the response, the
     psalm and John; it is past in the Latin antiphon. In the Greek, the Latin and
     Torres Amat both verbs of Isaiah are future.
   - *Saviour.* The response on the page; the Prayer after Communion (*Salvator
     mundi*); the *Communicantes* (*edidit Salvatorem*). The blessing calls the
     birth *salutifera*.
   - *Rule.* The Entrance antiphon (*imperium*); God is king in Is 52, 7 and Sal 97,
     6; the heir in Hb 1, 2. Preface II ends in the heavenly kingdom.
   - *The two births.* The day's texts have them side by side: Hb 1, 5; Jn 1, 1-3 with
     14; Preface II, *ante tempora genitus esse coepit in tempore*; and, of us, Jn 1, 13
     and *divinae nobis generationis* in the Prayer after Communion. The *child* is
     in the Entrance antiphon only. If another chant is sung there, no text of this
     Mass says *child*.
   - *Sharing.* *Consortes* and *particeps* in the Collect; *mirando consortio* in
     Preface III; *consortes* of the heavenly Church in the blessing.
2. **First reading.** At v. 7 the Hebrew has *malakh*, which can be "is king" or "has
   become king"; the page has a present, the *Nova Vulgata* a perfect, and the
   Septuagint, the Clementine and Torres Amat a future. At v. 8 the Hebrew
   (*beshuv YHWH Tsiyyon*) is read by the page and the *Nova Vulgata* of the Lord,
   who returns to Zion; the Clementine and Torres Amat have him bring Zion back;
   the Septuagint has him show Zion mercy. The seeing of the watchmen in the same verse
   is present on the page; the Septuagint (*opsontai*), both Latin texts (*videbunt*)
   and Torres Amat have a future, and the Hebrew imperfect (*yir'u*) is open to
   either. At v. 10 the seeing is still to come in
   the Hebrew, the Greek, the Latin and the page.
3. **Psalm.** The words for *the salvation of our God* are the same in the Hebrew of
   Is 52:10 and of Ps 98:3 (*et yeshu'at Eloheinu*), and so are those for *all the
   ends of the earth*. The verb of seeing is future in Isaiah and perfect in the
   psalm. In Greek Isaiah has *tēn sōtērian* and the psalm *to sōtērion*. The page
   makes the response a person, *Salvador*; the Hebrew, the Greek and the Latin
   have a noun for the thing. Whoever argues from the person must say that it is
   the page's, and that the Fathers read the noun of Christ.
4. **Second reading.** The Greek of v. 2 speaks of the last of these days; the page has
   the present time. At v. 3 *charaktēr* is the stamp or imprint; the page has a
   faithful *imagen*. The Greek participle (*poiēsamenos*) and the *Nova Vulgata*
   put the cleansing before the sitting, and so do the page and Torres Amat; the
   Clementine (*faciens, sedet*) does not mark the order. At v. 6 *palin* stands inside the clause of
   the bringing-in; the page takes it with the quotation, and Torres Amat with the
   bringing-in.
5. **Gospel.** *Ho gegonen* is joined to v. 4 in the SBL text and to v. 3 in the
   Byzantine text and on the page. At v. 5 *katelaben* can be received, grasped or
   overcame; the page and Torres Amat have the light not received. At v. 9
   *erchomenon* can go with the light or with every man; the page and Torres Amat
   take the man, and Torres Amat's note gives the other. At v. 13 the Greek has
   *bloods*, *the will of the flesh* and *the will of a man*, that is, of a husband
   (*andros*; Latin *viri*); the page has *voluntad del hombre* for the last. At v. 14 it has *sarx*, flesh; the page has
   *hombre*, and Torres Amat «carne». So the page has *hombre* in both verses, in two
   senses, where the Greek and the Latin have two words. At v. 16 *charin anti charitos* is grace *in
   place of* or *upon* grace. At v. 18 the SBL text has *only-begotten God* and the
   Byzantine text *the only-begotten Son*, with the page.
6. **The antiphons and their Bibles.** The owner left open which Latin text has *puer*
   and *cuius imperium*, and which psalm has *fines terrae*. Part of the answer was
   found. Leo quotes the verse as *Ecce natus est puer, et datus est nobis filius,
   cujus imperium super humeros ejus* (*Sermo* 59, 4; PL 54). Augustine (*Enarratio*
   97, 3) and Cassiodorus on the same verse quote the psalm with *fines terrae*. The
   title *magni consilii Angelus* is the Septuagint's; Augustine and Jerome have it
   in Latin. No Latin Bible that was read has the whole antiphon. See the owner,
   finding Y10.
7. **Older forms of the prayers.** All three stand in the Veronense, in nearly
   today's words. The Collect and the Prayer over the Offerings were not those of
   the third Mass of Christmas in the Roman Missal of 1922; the last prayer had
   *quaesumus, omnipotens Deus* there, where today's has *misericors Deus*. So
   Guéranger and Schuster explain another Collect and another Secret, and
   Honorius another Collect (`research/scope.md`, section 3, which also sets out
   how the older readings differ; corrected 2027-01-01).
8. **Study-text additions.** The words that Torres Amat prints in italic are listed
   by verse in `research/renderings.toml`. A quotation omits or marks them.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| The two readings and the Gospel to the solemnity | seasonal or ritual | *Praenotanda* no. 95: chosen from the Roman tradition |
| Psalm to first reading | responsorial; textual observation | GI 61; finding 3 |
| Acclamation to Gospel | acclamatory | GI 62. Both have the light; Rupert, *De divinis officiis* III.22, joins the acclamation to Jn 1:9 |
| Isaiah, the psalm and the Communion antiphon | textual observation; documented reception | Finding 3. Jerome (*In Isaiam* XIV) and Cyril (*In Isaiam* V.1) quote Ps 97:1 at Is 52:10, for the arm; Rupert III.22 sets Is 52:10 beside the gradual. That Is 52:10 promises what Ps 97:3 sings as done is editorial. Cassiodorus on Ps 97:3 names a promise of Isaiah, but quotes Is 40:5 (Lk 3:6) |
| Entrance antiphon and the first reading | documented reception | Jerome quotes Is 9:6-7 at Is 52:7 and Is 52:10 at Is 9:6 (*In Isaiam* XIV and III) |
| Isaiah and Hebrews with the Prologue | documented reception | Jerome on Is 52:9 (*In Isaiam* XIV); Cyril (*In Isaiam* V.1), who quotes Heb 1:1–2 at Is 52:6 and names the Word made flesh at 52:8 (corrected 2027-01-01); Rupert III.22 |
| Hebrews with the Prologue | documented reception | Chrysostom, *In Hebraeos* 2 (Heb 1:2–3 with Jn 1:1 and 3) and 3 (Heb 1:6 with Jn 1:10); Bernard, *In Nativitate* 2, 4; Augustine, *In Ioannem* 2, 13 (Jn 1:12 with Ps 2:7–8) |
| Entrance antiphon to the birth in time, Gospel to the eternal birth | documented reception | Aquinas, *Summa* III.83.2 ad 2; Beleth 69 |
| Ps 2:7 (in Hb 1, 5) and Ps 97 with our adoption | documented reception | Leo, *Sermo* 29, 3; Cyril, *In Ioannem* V, on 7:39; Jerome, *In Galatas* II, on 4:7 |
| Jn 1, 13 to 14 | documented reception | Augustine, *In Ioannem* 2, 15; Bede, *Homiliae* I, 7; Chrysostom, *In Ioannem* 11 |
| Jn 1, 14 to 18 | documented reception | Cyril, *In Ioannem* I, on 1:18. Longer form only |
| The Collect to the exchange | textual observation; seen by an official aid | Directorio homilético 117 |
| Other joins between the elements | documented reception, source-grounded synthesis, or editorial or AI proposal | `research/interpretations.md`, last section, says which are the authors' and which the study's |

## Branches

The branch identifiers of `research/context.md` stand unchanged and unselected. An
interpretation must stand with either form of the Gospel; `research/interpretations.md`
says of each what it loses with the shorter.

## Chronology

`research/chronology-inputs.toml` gives the fourteen keys in order with the es-US
owner as `shared_owner`. The generated rows were read again on 1 January 2027; see
`research/scope.md`, section 8.

## Outstanding

The Spanish *Misal Romano* and the printed Mexican *Leccionario* are not held.
