# `PC-S05-ABC-DAWN` — Target Composition Audit (Claude edition, es-US)

**Formula:** `PC-S05-ABC-DAWN`, Natividad del Señor, Misa de la aurora
**Canonical Missal owner:** [Nativity of the Lord (es-US)](../../shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md)
**Identity record:** [`instance/manifest.md`](../instance/manifest.md)
**Collated:** 2026-12-30, research stage (iteration 0) of the `proper-study` v26 production, run `5bcaca9b4e250a0f`
**Repaired:** 2026-12-31, research stage, iteration 1 of the same run (findings 4, 5 and 6; relationship classes)
**Provider:** Anthropic Claude (Claude Opus 5.6)

This record verifies the composition of the target: which units make up this
Mass, in what order, with what boundaries, branches and rights dispositions. The
Missal formulary's witnesses, locators, incipits and variation check belong to
the owner and are not restated. The official witnesses, with their hashes, are in
[`research/context.md`](../research/context.md). This record states what the
research stage checked and found.

## What this stage checked, and what it relied on

| Matter | Basis |
| --- | --- |
| Day, occurrence, Lectionary no. 15, reading boundaries, the Spanish page of readings | `research/context.md`; not fetched again. The page's words are taken from that record |
| Missal elements | The owner. The 2002 Latin was fetched again (`0b458944…`, matched), and physical pp. 105–106, 312–315, 349 and 370–371 were read whole in the text layer for the word count below |
| Lectionary Latin | The *Nova Vulgata* pages of Isaiah, Psalms, Titus, Luke and Zechariah, fetched on 30 December 2026, each byte-identical to its registered state |
| Older Latin | The tracked Clementine at every appointed verse and at Is 9:2, 6, Lk 1:33 and Zec 9:9 |
| Hebrew | The tracked Westminster Leningrad text of Isaiah, Psalms and Zechariah |
| Greek | Swete's Septuagint of Isaiah, Psalms and the Twelve (tracked); Nestle 1904 for Titus (fetched, matched `3beee6ab…`) and Luke; the SBL text and the Byzantine text of Luke (tracked) |
| Spanish study text | Torres Amat's verse files, read against seven leaves of the 1883–1884 printing (`research/scope.md`, section 3) |

## Ordered textual units

| Order | Key | Unit and boundary | Status | Rights disposition |
| --- | --- | --- | --- | --- |
| 1 | `entrance-antiphon` | *Lux fulgebit hodie super nos*; cf. Is 9, 1. 5; Lc 1, 33 (Vulgate Is 9:2, 6) | required | Latin incipit, short phrases and Spanish description. Torres Amat at Is 9, 2. 6 and Lc 1, 33 may stand as its sources, labelled, never as the antiphon |
| 2 | `collect` | *Da, quaesumus, omnipotens Deus, ut dum nova incarnati Verbi tui luce perfundimur* | required | Latin incipit and Spanish description only |
| 3 | `first-reading` | Is 62, 11-12; vv. 6-10 are not read | required | Torres Amat, labelled as study text |
| 4 | `responsorial-psalm` | Sal 96 (97), 1 y 6. 11-12; on the Spanish page the response is v. 1 | required | Torres Amat, without the psalm title of v. 1; the response is described, not printed |
| 5 | `second-reading` | Tit 3, 4-7; vv. 3 and 8 are not read | required | Torres Amat |
| 6 | `acclamation` | Lc 2, 14 | required | Torres Amat |
| 7 | `gospel` | Lc 2, 15-20; v. 21 is not read | required | Torres Amat |
| 8 | `prayer-over-offerings` | *Munera nostra, quaesumus, Domine, nativitatis hodiernae mysteriis apta proveniant* | required | Latin incipit and Spanish description only |
| 9 | `preface` | Preface I, II or III of the Nativity | three appointed alternatives | Latin incipits and Spanish description only |
| 10 | `communicantes` | Proper *Communicantes*, day form | conditional on Eucharistic Prayer I | Latin incipit and Spanish description only |
| 11 | `communion-antiphon` | *Exsulta, filia Sion, lauda, filia Ierusalem*; cf. Zac 9, 9 | required | As the Entrance antiphon; Torres Amat at Zac 9, 9 as its source |
| 12 | `prayer-after-communion` | *Da nobis, Domine, Filii tui nativitatem laeta devotione colentibus* | required | Latin incipit and Spanish description only |
| 13 | `solemn-blessing` | *In Nativitate Domini*: three invocations and the blessing | optional | Latin incipit and Spanish description only |

No Spanish of the *Misal* or the *Leccionario* is reproduced anywhere in this leaf
(`src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).

## Findings of this stage

1. **Words counted through the whole formulary.** The count covers the Latin of
   every element, the three Prefaces, the day-form *Communicantes* and the
   blessing included. It does not cover the Gloria, the Creed or the Eucharistic
   Prayers.
   - *Today.* *Hodie* stands in the Entrance antiphon and in Preface III (*Per quem
     hodie commercium*), and *hodiernae* in the Prayer over the Offerings. The
     *Communicantes* and the blessing say *this most holy day* in other words. No
     reading, psalm verse, response or acclamation on the Spanish page has *hoy*.
     A document may not say that the prayers alone, or the antiphon alone, name
     today without naming these places.
   - *Light.* The Entrance antiphon (*Lux fulgebit*); the Collect (*luce*,
     *resplendeat*, *fulget*); the Prayer over the Offerings (*praefulsit*);
     Preface I (*lux tuae claritatis infulsit*); Preface III (*effulsit*); the
     blessing (darkness driven out twice, *irradiavit*, *irradiet*, *luce
     virtutum*). Preface II, the *Communicantes*, the Communion antiphon and the
     Prayer after Communion have no word of light. In the readings the light is
     in Sal 96, 11 only.
   - *Word.* *Verbum* names the Son in the Collect and in Prefaces I and III.
   - *Saviour.* The Communion antiphon (*salvator mundi*) and the *Communicantes*
     (*edidit Salvatorem*); the blessing calls the birth *salutifera*.
   - *Peace and good will.* The antiphon has *Princeps pacis*. The blessing asks
     that God fill the people with the gift of his peace and of good will, which
     are the two words of the acclamation, Lk 2:14.
2. **First reading.** The Hebrew of Is 62:11 has *yish'ekh*, "your salvation",
   with masculine suffixes after it (*his* reward, *his* work). The *Nova Vulgata*
   follows it (*salus tua*), and so does the Spanish page. The Septuagint (*ho
   sōtēr soi paragegonen*) and the Clementine (*Salvator tuus venit*) have a
   person, and Torres Amat follows the Clementine.
3. **Psalm.** At v. 11 the Hebrew has light *sown* (*zarua'*) for the just. The
   Septuagint has *aneteilen*, *rose* or *dawned*, and both Latin editions *orta
   est*. The daybreak of the Spanish page belongs to the Greek and Latin line.
4. **Second reading.** At v. 5 the Greek is *ex ergōn tōn en dikaiosynē*; the Latin
   is *ex operibus iustitiae*. Torres Amat has the phrase too, «no á causa de las obras
   de justicia que hubiésemos hecho»; the Spanish page denies the merit without
   naming justice. *Loutron*, *lavacrum*, is a bath; the Spanish page
   and Torres Amat name baptism. At vv. 4 and 6 *Sōtēr* is said of God and then of
   Christ.
5. **Gospel.** *Rhēma* stands in vv. 15, 17 and 19 and can be a word or a thing
   spoken of. *Egnōrisen* in v. 15 is what the Lord made known. In v. 17 the same
   verb, *egnōrisan*, is what the shepherds did, in Nestle and the SBL text; the
   Byzantine text has *diegnōrisan*. The *Nova Vulgata* (*notum fecerunt*) has that
   sense, the Clementine (*cognoverunt*) another. Lapide on the verse allows
   *diegnōrisan* both: they knew with certainty, or they made known. At v. 18 there
   is no such difference: the Clementine, the *Nova Vulgata*, the SBL and Byzantine
   Greek and Torres Amat all say that the hearers marvelled at what the shepherds
   had told them.
6. **The Entrance antiphon's future.** *Fulgebit super nos* matches neither Latin
   Vulgate at Is 9:2 (*lux orta est eis*). The Septuagint has a future and an
   address, *phōs lampsei eph' hymas*, and Ambrose quotes the verse in Latin as
   *lux fulgebit super uos* (*Explanatio psalmi* I, 33). The likeness is close, and
   no witness read says that the antiphon was drawn from it. Three commentators
   explain the future or the dawn, as support only. Sicard (*Mitrale* V.6) and
   Durandus (*Rationale* VI.13) say that the sky only reddens at dawn, or that the
   words are said in the person of the Law, which promised the birth to the fathers.
   Honorius (*Gemma animae* IV.105) takes the Mass as the time of the Law.
7. **Study-text additions.** The words that Torres Amat prints in italic are listed
   by verse in `research/renderings.toml`. A quotation omits or marks them.

## Relationship classes

| Join | Class | Basis |
| --- | --- | --- |
| The three readings to the solemnity | seasonal or ritual | *Praenotanda* no. 95: chosen from the Roman tradition |
| Psalm to first reading | responsorial | GI 61 |
| Acclamation to Gospel | acclamatory; textual observation | Lk 2:14 stands directly before 2:15 |
| Daughter of Sion in Is 62, 11 and the Communion antiphon | textual observation; documented reception | Mt 21:5 opens with words like those of Is 62:11 and goes on with Zec 9:9. Lapide on Is 62:11 says that the opening is Isaiah's; on Mt 21:5 he prefers Zechariah alone. Rupert, *De divinis officiis* V.13, has Is 62:11 at the Wednesday of Holy Week and reads it of the Passion |
| Light in the antiphon, the Collect and Sal 96, 11 | textual observation | Finding 1 |
| Light and works in the Collect, and the Introit | documented reception | Honorius, *Gemma animae* IV.105 |
| Titus to the birth | documented reception | Bernard, *In Nativitate* 1, 2 and *In Epiphania* 1, 1-4 |
| Entrance antiphon and the hour | documented reception | Aquinas, *Summa* III.83.2 ad 2; Sicard, *Mitrale* V.6; Durandus, *Rationale* VI.13; Honorius, *Gemma animae* IV.105 |
| Every other join between the elements | source-grounded synthesis, or editorial or AI proposal | `research/interpretations.md` labels each |

## Branches

The branch identifiers of `research/context.md` stand unchanged and unselected.

## Chronology

`research/chronology-inputs.toml` gives the thirteen keys in order with the es-US
owner as `shared_owner`. The generated rows were read at this stage; see
`research/scope.md`, section 9.

## Outstanding

The Spanish *Misal Romano* and the printed Mexican *Leccionario* are not held.
Whether that *Leccionario* prints the response that the bishops' page shows is not
settled.
