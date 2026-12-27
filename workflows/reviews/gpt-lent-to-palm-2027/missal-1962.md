# Sundays 22–26 in the 1962 Roman Missal

Source review for the 2027 English and U.S. Spanish readers, 27 December 2026. Marginal numbers identify texts. Psalm and verse numbers follow the Missal, with Hebrew psalm numbers in parentheses. References often cover partial verses. Latin cues omit stress accents.

## Witnesses and limits

* **M** controls appointments, wording, order and rubrics. I read the images of all five formularies and both prefaces in the registered [1962 Vatican typical edition](https://media.churchmusicassociation.org/pdf/missale62.pdf#page=160) (CMAA, SHA-256 prefix `648fdb8f`), including enlarged views of the prayers. Biblical Latin comparisons use the repository’s Clementine Vulgate.
* **P** is the earlier Latin control, [Pustet, Ratisbon, 1862](https://archive.org/details/bub_gb_E7sPAAAAIAAJ) (scan `363d6fc3`). Its Holy Week order predates the reform. Line numbers refer to the search aid `f34bc7cf`.
* **L** is Lasance and Walsh, [The New Roman Missal](https://archive.org/download/fr-lasance-missal-1937/fr-lasance-missal-1937.pdf#page=264), Benziger revised 1945, registered scan `6cf3c3d0`. I checked the numbered core on the images, excluding the lettered insert. The table identifies the historical Sunday Collect, Secret and Postcommunion in that order.
* In `src/sources/inventories/` see `missale-romanum-1962-facsimile-rights-v1.toml`, `roman-1962-proper-latin-provenance-v1.toml` and `roman-1962-proper-translations-v1.toml`. Earlier witnesses control reuse only for the text they attest. No facsimile republication follows from this check. For vernacular biblical quotations check the actual Douay–Rheims–Challoner or Torres Amat witness. No Spanish liturgical translation of these prayers was established here. Discuss the petitions in prose.

| 2027 Sunday and Roman station | M printed pages / PDF pages / numbers | P printed pages / text lines | L printed pages / prayer pages |
|---|---|---|---|
| 22 · Feb 21 · Lent II · S. Maria in Domnica | 79–80 / 160–161 / 531–540 | 74–75 / 21765–21921 | 264–268 / 265, 267, 267–268 |
| 23 · Feb 28 · Lent III · S. Lorenzo fuori le Mura | 91–92 / 172–173 / 604–613 | 87–88 / 23241–23426 | 294–298 / 294–295, 297, 298 |
| 24 · Mar 7 · Lent IV · S. Croce in Gerusalemme | 104–106 / 185–187 / 677–686 | 101–103 / 24849–25050 | 326–330 / 327, 330, 330 |
| 25 · Mar 14 · Passion I · St Peter's | 118–119 / 199–200 / 753–762 | 115–118 / 26492–26757 | 359–363 / 359–360, 362, 363 |
| 26 · Mar 21 · Passion II or Palm Sunday · St John Lateran | 130–141 / 211–222 / 826–856 | 130–144 / 28094–29648 | 389–415 / 400, 414, 415 |

P PDF pages here equal printed + 86. All fifteen Mass petitions agree with the page images in P, allowing for spelling, punctuation and conclusion length. P pp. 75 and 102 have *ut* in both 538 and 684. Exclude the older additional prayers.

### Registered English witnesses

L supplies fourteen Mass prayers. Three come from **other days** with different English renderings of matching petitions.

| M | Registered L citation | Day |
|---|---|---|
| 540 | p. 184, PDF 185 | Sunday after Epiphany |
| 611 | p. 704, PDF 702 | September Ember Wednesday |
| 684 | p. 225, PDF 225 | Thursday after Ash Wednesday |

L p. 819 (PDF 818) explains the shortened conclusions. Preserve quoted cues. Triptych supplies the English for 827, 838, 840, 841, 843 and 845.

I checked the English chant columns in the separate [1946 printing](https://archive.org/download/the-new-roman-missal/The%20New%20Roman%20Missal%20%281945%29_text.pdf#page=255) (`4573991d`, PDF page = printed + 10). Some Latin at the right edge is cropped. The register uses these printed pages, with the first two texts for 22 from Ember Wednesday.

| Sunday | Introit | Gradual | Tract | Offertory | Communion |
|---|---|---|---|---|---|
| 22 | 245 | 246 | 266 | 267 | 267 |
| 23 | 294 | 295 | 296 | 297 | 298 |
| 24 | 326–327 | 328 | 328 | 330 | 330 |
| 25 | 359 | 360–361 | 361 | 362 | 363 |
| 26 | 400 | 401 | No entry | 414 | 414 |

For Palm Sunday the register draws 828, 830 and 837 from L pp. 396, 398–399. [Cummiskey, Philadelphia, 1861](https://archive.org/download/romanmissaltran00churgoog/romanmissaltran00churgoog.pdf#page=248) (`85034c90`, pp. 237–239, PDF 248–250) witnesses the versicle, 833–835 and 842. Its first corresponding anthem ends “in the highest” like P p. 136. M 833 shortens the ending.

## Calendar and common order

For each date `tpt calendar-rubrics day --calendar roman-1962 --date YYYY-MM-DD` returned the Sunday alone. All are first-class Sundays. St Thomas Aquinas on March 7 and St Benedict on March 21, both third class, drop out without commemoration or transfer. See M calendar p. XLVI and general rubrics 11–15, 74–75, 91 (places 6 and 24), 95, 106–116. Passiontide opens at First Vespers on March 13 and ends immediately before the Easter Vigil Mass. Local calendars were outside this check.

Violet at all five Masses, rose permitted on Lent IV. No *Gloria in excelsis* even then. The Introit on 22–24 has the verse, *Gloria Patri* and repeat of the antiphon. Gradual and Tract follow the Epistle. No Alleluia or Sequence. All five have the Creed, one Collect, Secret and Postcommunion each, ordinary Canon and no weekday prayer over the people. General rubric 115a governs the Mass prayer endings, except 845 with *Per eundem* under 115b. The Secret's audible ending leads into the Preface. See M p. 50 after 346, general rubrics 126, 128, 131 and Missal rubrics 424–435, 466, 469–487, 500–510.

* 22–24 use the Preface of Lent, *Qui corporali ieiunio* (M 1075, p. 286, PDF 367). See P pp. 247–248 and L pp. 802–803 (PDF 801–802).
* 25–26 use the Preface of the Holy Cross, *Qui salutem humani generis* (M 1076, p. 287, PDF 368). See P p. 248 and L pp. 803–804 (PDF 802–803). It is proper in temporal Masses from Passion I through Holy Thursday and seasonal in other Masses lacking a proper preface through Wednesday.

## 22 · Reminiscere

* 531 adapts Ps 24 (25):6, 3, 22 in that order. Singular *misericordiae tuae*, plural *nobis inimici nostri*, *libera nos, Deus Israel* and *angustiis nostris*. Verses 1–2 through *non erubescam*. 532 *Deus, qui conspicis* asks protection for the body and cleansing from evil thoughts.
* 533 1 Thess 4:1–7 begins *Fratres, rogamus* without *De cetero ergo* and adds *in Christo Iesu Domino nostro*. 534 Ps 24:17–18 has *dilatatae*, *eripe me, Domine* and *omnia peccata* where the Clementine has *multiplicatae*, *erue* and *universa delicta*. 535 Ps 105 (106):1–4 omits the heading and ends with *salutari tuo*.
* 536 Mt 17:1–9 begins *In illo tempore, Assumpsit Iesus*, omitting the six days. Note *duxit*, *alba sicut nix* and the close *resurgat*. The preceding Ember Saturday has this Gospel too (525).
* 537 Ps 118 (119):47–48 uses *Meditabor* and *levabo*, adds *valde* after the first *dilexi* and stops at the second. 538 *Sacrificiis praesentibus* asks for devotion and salvation. 539 Ps 5:2b–4a runs from *Intellege clamorem* to *orabo, Domine*, including v. 3 despite the heading in L p. 267. 540 *Supplices te rogamus* asks that those refreshed by the sacraments serve God by conduct pleasing to him.

## 23 · Oculi

* 604 Ps 24 (25):15–16 reverses the Clementine's *quoniam* and *quia*, then takes the same verse as 531. 605 *Quaesumus* asks God to hear the humble and extend his right hand in defense.
* 606 Eph 5:1–9 opens *Fratres, Estote* without *ergo* and ends *et veritate*. 607 Ps 9:20 then 4 has *non praevaleat* for *non confortetur*. 608 Ps 122 (123):1–3a divides v. 2, twice uses *miserere nobis* for *nostri* and stops before the complaint of contempt.
* 609 Lk 11:14–28 runs from *Erat Iesus eiciens* through *custodiunt illud*. 610 selects Ps 18 (19):9–12, moving from upright ordinances gladdening hearts to judgments sweeter than honey and ending *custodit ea*.
* 611 *Haec hostia* asks cleansing and sanctification of bodies and minds for sacrifice. 612 Ps 83 (84):4–5 begins *Passer*, has *reponat* and *turtur* (the turtledove) and ends *in saeculum saeculi laudabunt te*. 613 *A cunctis* asks release from guilt and dangers.

## 24 · Laetare

* 677 adapts Is 66:10–11, addressing Jerusalem directly and ending *consolationis vestrae*. Verse Ps 121 (122):1. 678 *Concede* asks for relief through the consolation of grace.
* 679 Gal 4:22–31 omits introductory *enim* and retains *qua libertate Christus nos liberavit* within v. 31 in this numbering. 680 returns to Ps 121:1, then v. 7 for peace. 681 Ps 124 (125):1–2 breaks after *Ierusalem*.
* 682 Jn 6:1–15 opens *Abiit Iesus* without *post haec* and closes *ipse solus*. 683 Ps 134 (135):3, 6 pairs *benignus* and *suavis*, ending *in caelo et in terra*.
* 684 repeats 538 with a shorter printed conclusion cue. Both have *ut et devotioni*. L p. 330 drops *ut* in its Latin and renders the petition differently in English from p. 267. 685 Ps 121:3–4 omits *testimonium Israel* and ends *nomini tuo, Domine*. 686 *Da nobis* distinguishes sincere service of the holy gifts from their faithful reception.

## 25 · Iudica

After Saturday Mass veil crosses until the celebrant finishes the adoration on Good Friday and images until the intonation of the Vigil Mass *Gloria* (M p. 117 after 752). From Passion I through Holy Thursday in temporal Masses omit the preparatory psalm before the confession and the *Gloria Patri* at Introit and Lavabo (p. 118).

* 753 still sings *Iudica* as Introit, Ps 42 (43):1–2a through *fortitudo mea*, then v. 3 and repeat. 754 *Quaesumus* asks that the family be governed in body and guarded in mind.
* 755 Heb 9:11–15 begins *Fratres, Christus assistens* without *autem* and adds *in Christo Iesu Domino nostro*. 756 combines the rescue and instruction of Ps 142 (143):9–10 with Ps 17 (18):48b–49, *Liberator* through *a viro iniquo eripies me*, using *gentibus iracundis*. 757 Ps 128 (129):1–4 divides after *mea*, *mea* and *peccatores*, using the plural *iniquitates suas* before the close *cervices peccatorum*.
* 758 Jn 8:46–59 begins *Dicebat Iesus turbis Iudaeorum* and closes *exivit de templo*. 759 joins Ps 110 (111):1a, absent from L's heading on p. 362, to Ps 118 (119):17 with *vivam*, then 107b with *vivifica*.
* 760 *Haec munera* asks release from sin’s bonds and the gifts of mercy. 761 adapts 1 Cor 11:24–25 with *dicit Dominus* and *sumitis* for *bibetis*. 762 *Adesto* asks lasting aid for those renewed.

## 26 · Palm Sunday

### Branches and procession, pp. 130–135

Italics give the simple celebration by a priest without sacred ministers. Red vestments. In choir the rite follows Terce. Omit the usual Sunday sprinkling. Branches may already be in the people's hands or on the covered table.

* 826 *Hosanna filio David* adapts Mt 21:9 with *Rex Israel*. 827 *Benedic* asks that outward action be fulfilled spiritually in victory over the enemy and love of mercy. The petition in P p. 134 names only palms or olives and has a different conclusion. Rubric 7 varies the words for palm, olive, other trees or combinations. Sprinkle the branches on the table three times, then those in people’s hands. Incense in the same order.
* Distribute to clergy, servers and faithful. 828 *Pueri Hebraeorum, portantes* alternates with 829 Ps 23 (24):1–2, 7–8, 9–10. 830 *Pueri Hebraeorum vestimenta* alternates with 831 Ps 46 (47):2–3, 4–5, 6–7, 8–9, 10. Repeat the respective antiphon after each group and each *Gloria Patri*. Continue as needed or end early with doxology and repeat. 832 Mt 21:1–9 follows distribution, ending at *in nomine Domini* before the final Hosanna.
* Rubrics 16–18 give *Procedamus in pace* with the response *In nomine Christi. Amen.* Unveiled cross between candles, outdoors if possible, potentially starting in another church. All or some opening antiphons may be sung. 833 *Occurrunt* ends in *Hosanna* alone. Then 834 *Cum Angelis*, 835 *Turba multa* (cf. Jn 12:12 and Mt 21:9) and 836 *Coeperunt* (Lk 19:37–38 adapted with *descendentium* and *pax in terra*).
* 837 *Gloria, laus* has a refrain and five couplets, the people repeating the refrain if possible. 838 *Omnes collaudant* with 839 Ps 147 (Hebrew 147:12–20), doxology and repeat, then 840 *Fulgentibus*, 841 *Ave, Rex*. Rubric 20 permits the faithful to sing *Christus vincit* or another song honoring Christ the King.
* 842 *Ingrediente* starts as the celebrant crosses the doorway. 843 *Domine Iesu Christe, Rex ac Redemptor* asks that grace descend wherever the branches go. Change to violet. No branches held during the Passion. L pp. 396–399 witnesses several earlier chants but adds *in excelsis* to 833 and retains the older knocking ceremony. Its direction on p. 402 to hold palms is obsolete here.

### Mass, pp. 135–141

* After blessing and procession omit the prayers at the foot of the altar and, after the usual blessing, the Last Gospel. Without blessing omit the preparatory psalm alone and read 856 Mt 21:1–9 as Last Gospel, the same cut as 832 (Mass rubrics 2, 18 and Missal rubric 424c).
* 844 Ps 21 (22):20, 22 with *ne longe facias*, then v. 2 and repeat. 845 *Omnipotens sempiterne* joins the example of humility to patience and sharing the resurrection. 846 Phil 2:5–11 marks a genuflection at *ut in nomine Iesu*. 847 Ps 72 (73):24 then 1–3 has *assumpsisti* and *zelavi in peccatoribus*. 848 Ps 21:2–9, 18b (*Ipsi vero*), 19, 22, 24, 32 splits vv. 2 and 32, the last section starting *Populo*. It has *aspernabantur* in v. 8 and *Libera* in v. 22.
* Rubrics 8–10 provide bare lecterns and ministers at least in deacon's orders, *Munda cor*, blessing 849 and no lights or incense. A priest alone prays the customary preparatory prayers at the center and reads or sings at the Gospel side. Omit the ordinary greeting, signing, Gospel introduction and responses, book kiss and incensation of the celebrant for the Passion.
* 850 Mt 26:36–75 and 27:1–60 begins in Gethsemane and ends at Joseph's departure, *et abiit*. The narrator has C, Christ a cross and the other voices S. P pp. 138–144 and L pp. 402–414 begin earlier, before the plot, and include Mt 27:61 and a separate closing section, vv. 62–66. **Only a priest celebrating his second or third Low Mass that day** may substitute 851 Mt 27:45–52 for a repeated Passion, using ordinary Gospel ceremonies (rubric 11). This starts *Postquam crucifixerunt Iesum* and ends *surrexerunt*. Both forms mark a genuflection and pause after Mt 27:50.
* 852 Ps 68 (69):21b–22 runs from *Improperium* through *aceto*, with *consolantem me quaesivi*. 853 *Concede* asks devotion and blessed eternity. 854 Mt 26:42 starts *Pater*, omitting the Passion’s *mi*. 855 *Per huius* pairs purgation of vices with fulfillment of just desires.

### Differences from the index and limits of the controls

I compared the five entries in `src/sources/calendars/roman-1962/propers.yaml` with M. The Mass reading references, preface choices and fifteen prayer texts agree, allowing for spelling and pointing. Use M for verse cuts and ceremonial detail. The Palm entry associates 829, 831 and 839 with their antiphons. The psalm wording differs from a continuous Clementine extract. Treat 849 and 856 under their rubrics, outside the indexed sequence. M heads 842 *Antiphona 8* where the index retains the older responsory label (P p. 137). The corrected notes locate 835 on p. 133 (both columns) and 837 on pp. 133–134. The note at 842 distinguishes the 1962 heading from the stable index name used by the translation and provenance inventories.

For 827 and 838 the ledger qualifies exact adaptations only within the recorded permissions. The exceptional basis for 843 requires the recorded qualification and notice. For 840 and 841 the ledger points respectively to the 1900 Saint Gall facsimile and Henderson's 1875 York processional. Do not extend the historical controls to revised psalms, new translations or additional publication surfaces.
