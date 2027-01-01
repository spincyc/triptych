# IV Domingo de Adviento, Year B — leaf collation record (es-US)

**Identity:** `PC-S04-B`, `pc-s04-fourth-sunday-of-advent-year-b`, Lectionary
no. 11.
**Written:** 14 December 2026, by the research stage (iteration 0) of the
Claude `proper-study` v22 run `2d6de448b1aa07b4`.
**Provider:** Anthropic Claude.
**Revised:** 23 December 2026, by the research stage (iteration 0) of the
Claude `proper-study` v23 run `86728406da1ee331` (model: Claude Opus 5.5). The
*Nova Vulgata* witness row, findings 3 and 4 and the chronology-inputs
paragraph are corrected; the collation itself is unchanged. Revised again on 24
December 2026 by the research stage (iteration 3) of the same run (model:
Claude Opus 5.5), after the five *Nova Vulgata* pages were fetched again and
hash-matched and the Torres Amat leaves read again: finding 5 now gives each
text's verse for the reign over the house of Jacob, finding 7 adds the last
clause of Is 45, 8, and the Torres Amat row names the four places where the
print differs from the transcription. Tested again on 31 December 2026 by the
context resolution (iteration 0) of the Claude `proper-study` v26 run
`0543817b2a6c3b8f` (model: Claude Opus 5.6), against fresh hash-matched copies
of the *Ordo* and the five *Nova Vulgata* pages, the tracked Clementine and the
scan leaves of the Torres Amat. Findings 6 to 8 held. Finding 1 now names both
possible beginnings of v. 8b; finding 2 adds v. 1; finding 3 adds how the *Nova
Vulgata* page numbers the psalm; finding 4 adds the end of the doxology in the
*Nova Vulgata*; and finding 5 adds the readings at vv. 28 and 29 that it had
not listed. Kept unchanged on 1 January 2027 by the research stage of the
`proper-study` v27 run `a299a6db7a62c312` (model: Claude Opus 5.6), which read
the *Ordo*'s no. 11 and nos. 67 and 93 again and corrected only the references to
the other research records.

This record owns what is specific to Year B: the Lectionary appointments and
their Latin collation. The Missal formulary (antiphons, orations, Preface,
solemn blessing, rubrics and their witnesses) is owned by the canonical
[shared owner](../../shared/formularies/pc-s04-fourth-sunday-of-advent/propers/verified.md)
and is cited, not restated. Element keys, order, statuses, branch IDs and the
title «IV Domingo de Adviento» are those of
[`research/context.md`](../research/context.md); the instance record is
[`instance/manifest.md`](../instance/manifest.md). No Spanish of the *Misal
Romano* or of the Mexican *Leccionario* is reproduced here, and none was read:
the USCCB Spanish readings page for the date is unread
([`research/context.md`](../research/context.md), *Open*).

## Witnesses collated

| Witness | Identity and check |
| --- | --- |
| *Ordo lectionum Missae*, editio typica altera (1981), no. 11 | `artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.internet-archive-scan-pdf-ed4bc14e`; read at context resolution (artifact p. 62); *Praenotanda* nos. 67 and 123 read by research on 14 December 2026 in a fresh hash-matched copy (artifact pp. 33 and 49); no. 67, no. 119 and note 123 read again on 23 December 2026 (artifact pp. 33 and 48); no. 11 and nos. 67, 119 with note 123, 123 and 124 (artifact p. 49) read on 31 December 2026 in another hash-matched copy. For each reading the *Ordo* prints only the *indicatio textus*, the titulus and the incipit |
| *Nova Vulgata*, the Latin comparison text whose chapter and verse numbering the *Ordo* follows (*Praenotanda* 119: every indication of text is given after the *Nova Vulgata*, except the Psalms, which note 123 numbers after the 1969 *Liber Psalmorum*). No. 119 governs the citation, not which Latin the *Ordo* reads, and the *Ordo* prints no reading's text | The five registered vatican.va book pages for 2 Samuel, Psalms, Isaiah, Luke and Romans, fetched whole on 14, 24 and 31 December 2026; each matched its registered SHA-256 before reading |
| *Vulgata Clementina* | The five tracked verse files of `edition.catholic-church.vulgata-clementina.ebible-latvuc` |
| Torres Amat (Barcelona, 1883–1884), the Spanish study text | The five tracked verse files, collated on 14 December 2026 against the print on seven scan leaves and read again on the same leaves, fetched again and hash-matched, on 24 December 2026. The print differs from the transcription in four accents (Sal 88, 2 «A hijos»; Lc 1, 27 «Vírgen» twice; 1, 29 «Vírgen»; 1, 34 «conocere»), and quotations follow the print (`research/renderings.toml`). Read once more on the leaves on 31 December 2026, in agreement; the images had been encoded anew, and that copy of leaf AI158 0174 (Is 7, 14) was too soft to judge an accent |

## Lectionary appointments (no. 11)

| Order | Key | Locus | Status |
| ---: | --- | --- | --- |
| 3 | `first-reading` | 2 S 7, 1-5. 8b-12. 14a. 16 | required |
| 4 | `responsorial-psalm` | Sal 88 (89), 2-3. 4-5. 27 y 29; R. (cf. 2a) | required |
| 5 | `second-reading` | Rm 16, 25-27 | required |
| 6 | `acclamation` | Lc 1, 38 | required |
| 7 | `gospel` | Lc 1, 26-38 | required |

## Findings

1. **First reading: the half-verses.** In the *Nova Vulgata* v. 8 opens *Et
   nunc haec dices servo meo David* and continues *Haec dicit Dominus
   exercituum: Ego tuli te de pascuis*; v. 14 opens *Ego ero ei in patrem, et
   ipse erit mihi in filium* and continues with the conditional correction *qui
   si inique aliquid gesserit*. Verse 14a therefore ends naturally at *in
   filium*. Verse 8b can begin at either of two places: at the oracle formula
   *Haec dicit Dominus exercituum*, or at the Lord's own words, *Ego tuli te*.
   For the first, the formula opens the oracle; for the second, v. 5, which is
   read just before, already has *Haec dicit Dominus*. The *Ordo* prints no
   division, and although *Praenotanda* no. 124 says that it notes any change a
   text of non-continuous verses needs, it prints none at no. 11. No witness
   read here decides, and the Mexican *Leccionario*'s division is unread. Both
   descriptions are inferences from the sentence structure, not witnessed
   boundaries.
2. **First reading: text-base differences.** At v. 1 the *Nova Vulgata* and the
   Clementine both have *Factum est autem cum sedisset rex*; the *Ordo*'s
   incipit, *Factum est cum sedisset David rex*, leaves out *autem* and adds
   *David*, as Torres Amat does in italic («David»). The *Nova Vulgata* reads
   v. 11 *Praedicitque tibi Dominus quod domum faciat tibi Dominus*, as the
   Clementine; v. 12 *de visceribus tuis* where the Clementine has *de utero
   tuo*; v. 16 *et stabilis erit domus tua … ante faciem meam*, where the
   Clementine has *fidelis … ante faciem tuam*. The *Ordo*'s titulus *ante
   faciem Domini* recasts v. 16 in the third person. Torres Amat follows the
   Clementine and notes at v. 16 that the Septuagint reads "before me".
3. **Psalm: the *Nova Vulgata* differs from the Clementine at every strophe.**
   v. 3 *in caelis firmabitur veritas tua* (Clementine *in caelis;
   praeparabitur veritas tua in eis*); v. 4 *electo meo* (Clementine *electis
   meis*); v. 5 *confirmabo* (Clementine *praeparabo*); v. 27 *refugium salutis
   meae* (Clementine *susceptor*); v. 29 agrees. The *Nova Vulgata* page heads
   the psalm with the Hebrew number first, *Psalmus 89 (88)*; the *Ordo* cites
   it as Ps 88, and the verse numbers are the same. The response, R. (cf. 2a)
   *Misericordias tuas, Domine, in aeternum cantabo*, is in the second person,
   where both Latin texts read v. 2a in the third, *Misericordias Domini*. The
   second person is not the *Ordo*'s own composition: it is the reading of the
   Septuagint (Swete, Ps 88, 2, Τὰ ἐλέη σου, Κύριε, εἰς τὸν αἰῶνα ᾄσομαι) and
   of the Old Latin lemma Augustine expounds at *Enarrationes* 88 s. I.2. The
   *cf.* marks the departure from the *Nova Vulgata*; the *Ordo* does not say
   why it prints this reading. Augustine's other lemmas are the older Latin,
   with *Disposui testamentum electis meis* and *praeparabo*; a study must not
   give them as the *Nova Vulgata*'s wording or as the response's, except at v.
   2a, where his lemma and the response coincide.
4. **Second reading: v. 24 and the doxology's syntax.** The *Nova Vulgata*
   prints no v. 24 (the number stands bracketed), so the reading runs straight
   from v. 23 to v. 25 in the *Nova Vulgata*, whose versification the *Ordo*
   follows in citing Rm 16, 25-27; the Clementine and Torres Amat carry v. 24
   (the grace), which is not read. The *Nova Vulgata* has *manifestati autem
   nunc … ad oboeditionem fidei in cunctis gentibus patefacti*; the Clementine
   has the parenthesis *(quod nunc patefactum est … ad obeditionem fidei), in
   cunctis gentibus cogniti* and ends *cui honor et gloria in saecula
   saeculorum*, where the *Nova Vulgata* has *cui gloria in saecula*. Torres
   Amat follows the Clementine there («la honra, y la gloria»).
5. **Gospel: Clementine readings absent from the *Nova Vulgata*.** At v. 28 the
   Clementine and Torres Amat add *benedicta tu in mulieribus*, which the *Nova
   Vulgata* does not print; at v. 35 the Clementine reads *quod nascetur ex te
   sanctum*, the *Nova Vulgata* *quod nascetur sanctum*. Two smaller ones stand
   beside these: v. 28 *Et ingressus angelus ad eam* (*Nova Vulgata* *Et
   ingressus ad eam*), with Torres Amat «habiendo entrado el Ángel»; and v. 29
   *Quae cum audisset, turbata est* (*Nova Vulgata* *Ipsa autem turbata est*),
   with Torres Amat «Al oir tales palabras». At v. 36 the words for old age
   differ in form only (*senectute*, *Nova Vulgata* *senecta*). The *Nova
   Vulgata* reads *regnabit super domum Iacob* at the head of v. 33; the
   Clementine has *regnabit in domo Jacob* at the end of v. 32, and Torres Amat
   divides as the Clementine («y reinará en la casa de Jacob eternamente», v.
   32). A study that quotes these words from Torres Amat says that the Spanish
   follows the older Latin.
6. **Acclamation.** The *Ordo* prints Lc 1, 38 without *Cf.*: *Ecce ancilla
   Domini: fiat mihi secundum verbum tuum* (context). The *Nova Vulgata* reads
   the same words. It repeats words the Gospel's last verse also proclaims.
7. **The Missal antiphons keep the Clementine, not the *Nova Vulgata*.** The
   Entrance antiphon (owner, finding 3) has *nubes pluant iustum … germinet
   Salvatorem*; the *Nova Vulgata* reads *pluant iustitiam … germinet
   salvationem*, and its last clause, not sung, *creavi eam* (the Clementine
   *creavi eum*). The Communion antiphon has *vocabitur nomen eius*; the *Nova
   Vulgata* reads *vocabit nomen eius*. Both antiphons therefore carry the
   personal reading (the Just One, the Saviour; his name *shall be called*),
   and an interpretation that rests on the person in Is 45, 8 rests on the
   antiphon's Latin, not on the *Nova Vulgata*'s.
8. **Spanish proclaimed text unread.** The Mexican *Leccionario*'s wording, its
   psalm text and division, and the USCCB page's printed Spanish citations for
   the date are unverified; no record of this leaf describes proclaimed Spanish
   wording from the Latin or from Torres Amat.

## Chronology inputs

`research/chronology-inputs.toml` carries these loci as the *Ordo* cites
them: chapter and verse after the *Nova Vulgata*, and the Psalm in the
numbering of note 123 (the 1969 *Liber Psalmorum*, Psalm 88, Hebrew 89). The half-verse letters survive in the printed
references; the corpus query is a whole-verse envelope, and claims no
subverse date. The Entrance and Communion antiphons are Missal extracts
printed without *Cf.* and are entered as `appointed` under the owner; the
response (cf. 2a) is entered as `adaptation`.
