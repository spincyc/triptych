# Verified text of the Holy Family, 10 January 2027

The words said in every Mass of Sunday 10 January 2027 under the 1962 books:
the formulary *Sanctae Familiae Iesu, Mariae, Ioseph*, II classis, white, which
takes the place of the First Sunday after the Epiphany "cum omnibus iuribus et
privilegiis dominicae", with Gloria, Credo and the Preface of the Epiphany, and
no commemoration (research/context.md). Read and recorded on 16 December 2026 in
the research stage (iteration 0) of proper-study run `cc7705b5ed2c972f`. The
study is in the ordinary appointed-text mode, not reference-only.

On 30 December 2026 the resolve-context stage of run `3ce678a2dc28bca0` read all
the Missal pages named below again, from newly fetched copies whose hashes matched:
the 1962 in 400-dpi crops, the Mame in 480-dpi quarter pages, Lasance at 220 dpi. No
word of the appointed Latin changed. Corrected were four accents in the rubric that
appoints the formulary, two differences of pointing in the Mame that were not listed,
and one capital in Lasance's Gospel.

## Provenance

- **Controlling witness.** *Missale Romanum*, editio typica, Typis Polyglottis
  Vaticanis 1962, read on the page images of
  `artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`
  (retrieval URL <https://media.churchmusicassociation.org/pdf/missale62.pdf>;
  whole file SHA-256
  `648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a`,
  82,815,941 bytes; fetched whole on 2026-12-16 and matched before any page was
  rendered). Printed heading and rank: *Dominica I post Epiphaniam* /
  *SANCTAE FAMILIAE / IESU, MARIAE, IOSEPH* / *II classis*, printed p. 39 =
  artifact PDF p. 120, under the running head *Sanctae Familiae Iesu, Mariae,
  Ioseph*. The formulary runs from marginal no. 261 (p. 39, left column) to
  no. 272 (printed p. 40 = PDF p. 121, right column). Each column of both pages
  was read in 400-dpi crops (rendered from the 500-ppi bitonal page images);
  200-dpi renders were used only to find the sections. Every Latin form below,
  accents, ligatures, capitals, pointing and conclusion cues included, is the
  page's. Verification status: **verified** on 2026-12-16.
- **Public-domain antecedent, every element.** *Missale Romanum*, editio
  quarta iuxta typicam Vaticanam (Tours: Mame, 1922), registered whole PDF
  `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a`
  (retrieval URL
  <https://archive.org/download/missaleromanum0000unse/missaleromanum0000unse.pdf>;
  fetched whole on 2026-12-16, 51,720,493 bytes, SHA-256
  `9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005`, matched;
  `rights_status = "public-domain"` in its registration). Proper of Saints,
  *Festa Januarii*, *Dom. infra Oct. Epiphaniae*, *Sanctae Familiae Jesu,
  Mariae, Joseph*, printed pp. 500-502 = PDF pp. 614-616, read at the scan's
  native 360 dpi in quarter-page crops. The 1862 Pustet does not carry this
  formulary (research/context.md, and the Latin provenance ledger's locator).
- **English.** Lasance and Walsh, *The New Roman Missal* (New York: Benziger,
  revised 1945), registered whole PDF
  `artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.internet-archive-facsimile-pdf-6cf3c3d0`
  (retrieval URL
  <https://archive.org/download/fr-lasance-missal-1937/fr-lasance-missal-1937.pdf>;
  SHA-256 `6cf3c3d01b853bc4a35c1cc9b0a4e54a0489a5ccf5d9a742bb681ac10608ce70`,
  75,268,976 bytes; fetched whole on 2026-12-16 after one failed attempt and
  matched). The scan is of a printing of about 1955-56 of that revision, with a
  later appendix (its artifact record, and
  `src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`); the pages used
  here are ordinary numbered pages. *Sunday Within the Octave of the Epiphany
  / The Holy Family, Jesus, Mary, Joseph (White) / Double Major*, printed pp.
  178-182 = PDF pp. 179-183, and the Epistle to which it refers, printed pp.
  196-197 = PDF pp. 196-197 (the scan lacks printed p. 191, so the offset
  changes), read on 240-dpi page images. The Douay-Rheims (Challoner) verse
  texts are named under *English*.
- **Machine pulls.** propers/retrieved.txt holds the text layers of these
  pages, unedited.

## The publication basis of the Latin

The repository's holding
(`src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml`) is
that the 1962 printing is a collation witness and that an element's Latin may be
published where a public-domain printing carries the same words. Orthography,
pointing, capitalisation, accents and the length of a conclusion cue do not
change a verdict.

**Mame 1922** prints every element, the two conditional chants included, in
the 1962 words. Collated word for word on the page images, it differs only:

- in spelling: *Jesu*, *Joseph*, *Justi*, *Jerosólymam*, *Jerúsalem*, *ejus*,
  *Allelúja*, *júgiter*, and *quotídie* in the paschal verse where the 1962 has
  *cotídie*;
- in pointing: *pater Justi: gáudeat* (Introit); *psalmis, hymnis et cánticis*,
  *Omne quodcúmque* and *in verbo aut in ópere* (Epistle); *omnes qui eum
  audiébant super prudéntia et respónsis*, *pater tuus et ego*, *in his quæ Patris*
  and *verbum quod locútus* (Gospel);
- in cues and headings: *Introitus* for *Antiphona ad Introitum*, the Gradual's
  citation run into its line, *Per eúmdem Dóminum* in the Secret's cue, and
  *Qui vivis.* closing the Collect and the Postcommunion;
- in matter that belongs to the rubrics before 1955: a commemoration of the
  Sunday within the Octave (*Vota, quǽsumus*; *Oblátum tibi*; *Súpplices te
  rogámus*) and of the Octave (*Deus, qui hodiérna die*; *Ecclésiæ tuæ*;
  *Præsta*) at each oration, and the Epiphany *Communicántes* within the
  octave. None of these governs 1962.

It prints the same capitals as the 1962 in the Introit (*pater Justi*,
*Pater tuus et Mater tua*), so that typography predates the 1962 edition.

The three orations and the five chants have collated rows in
`src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml`
(`mass = "holy-family"`), checked on 30 December 2026. The orations publish
through
`passage.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.holy-family-orations`.
The chants' rows, dated 23 December 2026, name the Mame pages above as
antecedent and
`passage.catholic-church.missale-romanum.vatican-typica-1962.sung-propers-sundays-and-feasts-of-the-lord`
as the 1962 control. The Epistle, the Gospel, the Tract and the paschal
Alleluia have no row there; the word-for-word agreement recorded here is their
evidence.

## Appointed text, as printed in 1962

### 1. Introit (`introit`) — no. 261, p. 39, left column

*Antiphona ad Introitum*, *Prov. 23, 24 et 25*; verse *Ps. 83, 2-3*

> Exsúltat gáudio pater Iusti, gáudeat Pater tuus et Mater tua, et exsúltet
> quæ génuit te. *Ps. 83, 2-3* Quam dilécta tabernácula tua, Dómine virtútum!
> concupíscit, et déficit ánima mea in átria Dómini. ℣. Glória Patri.

### 2. Collect (`collect`) — no. 262, p. 39, left column

*Oratio*

> Dómine Iesu Christe, qui, Maríæ et Ioseph súbditus, domésticam vitam
> ineffabílibus virtútibus consecrásti: fac nos, utriúsque auxílio, Famíliæ
> sanctæ tuæ exémplis ínstrui; et consórtium cónsequi sempitérnum: Qui vivis et
> regnas cum Deo Patre in unitáte.

Followed by the rubric *Et non fit commemoratio dominicæ.*

### 3. Epistle (`epistle`) — no. 263, p. 39, left into right column

*Léctio Epístolæ beáti Pauli Apóstoli ad Colossénses.* *Col. 3, 12-17*

> Fratres: Indúite vos sicut elécti Dei, sancti et dilécti, víscera
> misericórdiæ, benignitátem, humilitátem, modéstiam, patiéntiam: supportántes
> ínvicem, et donántes vobismetípsis si quis advérsus áliquem habet querélam:
> sicut et Dóminus donávit vobis, ita et vos. Super ómnia autem hæc, caritátem
> habéte, quod est vínculum perfectiónis: et pax Christi exsúltet in córdibus
> vestris, in qua et vocáti estis in uno córpore: et grati estóte. Verbum
> Christi hábitet in vobis abundánter, in omni sapiéntia, docéntes, et
> commonéntes vosmetípsos, psalmis, hymnis, et cánticis spirituálibus, in
> grátia cantántes in córdibus vestris Deo. Omne, quodcúmque fácitis in verbo,
> aut in ópere, ómnia in nómine Dómini Iesu Christi, grátias agéntes Deo et
> Patri per ipsum.

### 4. Gradual (`gradual`) — no. 264, p. 39, right column

*Graduale*, *Ps. 26, 4*; verse *Ps. 83, 5*

> Unam pétii a Dómino, hanc requíram, ut inhábitem in domo Dómini ómnibus
> diébus vitæ meæ. ℣. Beáti, qui hábitant in domo tua, Dómine: in sǽcula
> sæculórum laudábunt te.

### 5. Alleluia (`alleluia`) — no. 265, p. 39, right column

*Isai. 45, 15*

> Allelúia, allelúia. ℣. Vere tu es Rex abscónditus, Deus Israël Salvátor.
> Allelúia.

### Conditional chants, not said on 10 January 2027 — nos. 266-267, p. 39, right column

Each is introduced by a rubric. They are recorded for completeness; neither is
part of this Mass on this date.

*¶ In Missis votivis post Septuagesimam, omissis Allelúia et versu sequenti,
dicitur* — no. 266, *Tractus*, *Hebr. 10, 5*; verses *Ps. 39, 7-8* and
*Hebr. 10, 7*:

> Hóstiam et oblatiónem noluísti, corpus autem aptásti mihi. ℣. Holocáustum
> et pro peccáto non postulásti: tunc dixi: Ecce vénio. ℣. In cápite libri
> scriptum est de me: Ut fáciam, Deus, voluntátem tuam.

*¶ Tempore autem paschali omittitur graduale, et eius loco dicitur:* — no. 267;
verses *Prov. 8, 34* and *Col. 3, 3*:

> Allelúia, allelúia. ℣. Beátus homo qui audit me, et qui vígilat ad fores meas
> cotídie, et obsérvat ad postes óstii mei. Allelúia. ℣. Vita nostra est
> abscóndita cum Christo in Deo. Allelúia.

### 6. Gospel (`gospel`) — no. 268, p. 40, left column

*✠ Sequéntia sancti Evangélii secúndum Lucam.* *Luc. 2, 42-52*

> Cum factus esset Iesus annórum duódecim, ascendéntibus illis Ierosólymam
> secúndum consuetúdinem diéi festi, consummatísque diébus, cum redírent,
> remánsit puer Iesus in Ierúsalem, et non cognovérunt paréntes eius.
> Existimántes autem illum esse in comitátu, venérunt iter diéi, et requirébant
> eum inter cognátos et notos. Et non inveniéntes, regréssi sunt in Ierúsalem,
> requiréntes eum. Et factum est, post tríduum invenérunt illum in templo
> sedéntem in médio doctórum, audiéntem illos, et interrogántem eos. Stupébant
> autem omnes, qui eum audiébant, super prudéntia, et respónsis eius. Et
> vidéntes admiráti sunt. Et dixit mater eius ad illum: Fili, quid fecísti
> nobis sic? ecce pater tuus, et ego doléntes quærebámus te. Et ait ad illos:
> Quid est quod me quærebátis? nesciebátis quia in his, quæ Patris mei sunt,
> opórtet me esse? Et ipsi non intellexérunt verbum, quod locútus est ad eos.
> Et descéndit cum eis, et venit Názareth: et erat súbditus illis. Et mater eius
> conservábat ómnia verba hæc in corde suo. Et Iesus proficiébat sapiéntia, et
> ætáte, et grátia apud Deum et hómines.

Followed by *Credo.*

### 7. Offertory (`offertory`) — no. 269, p. 40, left column

*Ant. ad Offertorium*, *Luc. 2, 22*

> Tulérunt Iesum paréntes eius in Ierúsalem, ut sísterent eum Dómino.

### 8. Secret (`secret`) — no. 270, p. 40, left into right column

*Secreta*

> Placatiónis hóstiam offérimus tibi, Dómine, supplíciter deprecántes: ut, per
> intercessiónem Deíparæ Vírginis cum beáto Ioseph, famílias nostras in pace et
> grátia tua fírmiter constítuas. Per eúndem Dóminum nostrum Iesum Christum,
> Fílium tuum: Qui tecum vivit et regnat in unitáte.

Followed by *Et non fit commemoratio dominicæ. Præfatio de Epiphania, ratione
temporis.*

### 9. Communion (`communion`) — no. 271, p. 40, right column

*Ant. ad Communionem*, *Luc. 2, 51*

> Descéndit Iesus cum eis, et venit Názareth, et erat súbditus illis.

### 10. Postcommunion (`postcommunion`) — no. 272, p. 40, right column

*Postcommunio*

> Quos cæléstibus réficis sacraméntis, fac, Dómine Iesu, sanctæ Famíliæ tuæ
> exémpla iúgiter imitári: ut, in hora mortis nostræ, occurrénte gloriósa
> Vírgine Matre tua cum beáto Ioseph; per te in ætérna tabernácula récipi
> mereámur: Qui vivis et regnas cum Deo Patre in unitáte.

Followed by *Et non fit commemoratio dominicæ.* and the rubric *Si festum S.
Familiæ occurrerit die 13 ianuarii, Missa dicitur de festo S. Familiæ, sine
commemoratione Baptismatis D. N. I. C., et sine commemoratione dominicæ.* The
*Missa dominicæ primæ post Epiphaniam* (*In excélso throno*), said on the
ferias of the week, follows in the same column and is not this formulary.

### The rubric that appoints the formulary — p. 39, left column, above no. 261

> ¶ De dominica I post Epiphaniam suo die nihil fit, sed eius locum tenet
> festum Sanctæ Familiæ Iesu, Mariæ, Ioseph, cum omnibus iuribus et privilegiis
> dominicæ.
>
> Diebus ferialibus a 7 ad 12 ianuarii ante dominicam I post
> Epiphaniam occurrentibus, dicitur Missa de festo Epiphaniæ; post eandem
> dominicam vero Missa de eadem dominica In excélso throno, ut infra 40 cum
> Glória et præfatione de Epiphania, sine Credo et Communicántes proprio.

## The chants and lessons against the Clementine Vulgate

Compared with the repository's Clementine text at the Vulgate loci
(`src/sources/bibles/clementine-vulgate`), ignoring accents, *j*/*i*, pointing
and capitals. These are observations of wording and boundary; no origin is
asserted for any.

- **Introit.** Joins Prov 23:24a (*Exsultat gaudio pater justi*) to 23:25
  whole, leaving out 23:24b (*qui sapientem genuit, laetabitur in eo*). The
  verse is Ps 83:2 and 83:3a, stopping before *cor meum et caro mea
  exsultaverunt in Deum vivum*.
- **Epistle.** *Fratres:* is prefixed and *ergo* omitted (*Induite vos ergo,
  sicut*). The close *per ipsum* is the Vulgate's.
- **Gradual.** Ps 26:4a, stopping before *ut videam voluptatem Domini, et
  visitem templum ejus*; the verse is Ps 83:5 whole.
- **Alleluia.** *Rex absconditus* where Isa 45:15 has *Deus absconditus*.
- **Gospel.** *Cum factus esset Iesus* for *Et cum factus esset*; otherwise the
  words agree.
- **Offertory.** Lk 2:22b with *Tulerunt Iesum parentes eius* for *tulerunt
  illum*, the temporal clause (*Et postquam impleti sunt dies purgationis ejus
  secundum legem Moysi*) left out.
- **Communion.** Lk 2:51a with *Iesus* supplied for *Et descendit cum eis*.
- **Conditional chants.** As research/context.md records: Heb 10:5b; Ps
  39:7b-8a; Heb 10:7 from *In capite libri*; Prov 8:34; Col 3:3 without its
  first clause (*Mortui enim estis, et*), and with *nostra* for *vestra*.

## English

### Lasance 1945, printed pp. 178-182 and 196-197

Read on the page images:

- **Introit** (pp. 178-179): "Let the father of the Just rejoice greatly; let thy
  father and thy mother be joyful, and let her rejoice that bore thee." The
  verse is printed **"Ps. 82, 2, 3"**, a misprint for Ps 83: "How lovely are Thy
  tabernacles O Lord of hosts; my soul longeth and fainteth for the courts of
  the Lord. ℣. Glory."
- **Collect** (p. 179): "O Lord Jesus Christ, Who, in the days of Thy subjection
  to Mary and Joseph, didst consecrate home life by ineffable acts of virtue; by
  the intercession of Thy holy Mother and of Thy foster-Father, make us so to
  profit by the example they with Thee have set us, that we may be counted
  members of Thy household for evermore. Who livest."
- **Epistle.** Not printed with the formulary: "Epistle, Put ye on, page 196",
  the Epistle of the Fifth Sunday after the Epiphany. There (pp. 196-197) the
  English reads "Brethren, put ye on, as the elect of God, holy and beloved, the
  bowels of mercy, benignity, humility, modesty, patience; bearing with one
  another, and forgiving one another, if any have a complaint against another,
  even as the Lord hath forgiven you, so you also. ... singing in grace in your
  hearts to God. All whatsoever you do in word or in work, all things do ye in
  the name of the Lord Jesus Christ, giving thanks to God and the Father through
  Jesus Christ our Lord." Its Latin column closes *grátias agéntes Deo et Patri
  per Jesum Christum.* The 1962 Holy Family closes *per ipsum*. Lasance's
  Epistle English is therefore not the English of this Mass at its close, and
  is not used.
- **Gradual** (p. 179): "One thing I have asked of the Lord: this will I seek
  after: that I may dwell in the house of the Lord all the days of my life.
  ℣. *Ps. 83, 5.* Blessed are they who dwell in Thy house, O Lord; they shall
  praise Thee for ever and ever."
- **Alleluia** ("Lesser Alleluia", p. 179): "Alleluia, alleluia. ℣. *Isaias 45,
  15.* Truly Thou art a hidden King, the God of Israel, the Saviour. Alleluia."
  Lasance also prints the Tract and the "Greater Alleluia" with their rubrics.
- **Gospel** (pp. 180-181): opens "And when Jesus was twelve years old, they
  going up into Jerusalem according to the custom of the feast"; it renders
  2:48 "Thy father and I have sought Thee sorrowing", 2:49 "I must be about My
  Father's business", 2:51 "was subject to them", and 2:52 "And Jesus advanced
  in wisdom, and age, and grace with God and man." Its Latin column prints
  *Mater ejus* with a capital and *cognatos, et notos*; the Latin of this book
  is not used.
- **Offertory** (p. 181): "The parents of Jesus carried Him to the temple, to
  present Him to the Lord." The 1962 Latin has *in Ierúsalem*; Lasance's
  English says "to the temple". Quoted as it stands; not adjusted.
- **Secret** (p. 181): "To appease Thee, O Lord, we offer the Victim of
  Salvation, humbly beseeching Thee that, through the prayers of the Virgin
  Mother of God and of St. Joseph, Thou wouldst establish our households in Thy
  peace and favor. Through the same."
- **Communion** (p. 181): "Jesus went down with them, and came to Nazareth and
  was subject to them."
- **Postcommunion** (pp. 181-182): "Do Thou, O Lord, bring us whom Thou hast
  refreshed with heavenly mysteries to imitate the example of Thy holy Family,
  that at the hour of our death, with the Virgin Mother and blessed Joseph at
  hand, we may be received by Thee into our everlasting home. Who livest."

Lasance heads the day "Double Major", the rank before 1960, and refers to
second and third prayers, Preface No. 2 and a special *Communicantes*. None
belongs to the 1962 Mass.

### Douay-Rheims (Challoner)

From the repository's Challoner text (`src/sources/bibles/douay-rheims`,
`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`;
tracked verse texts `…challoner-gutenberg-1581.verse-text-58-colossians-d17592ce`,
`…verse-text-49-luke-d8269c33`, `…verse-text-22-proverbs-e8c05f66`,
`…verse-text-21-psalms-578f023d`, `…verse-text-27-isaias-7c9a1228`), at the
Missal's Vulgate loci (Ps 26 and 83 are Ps 27 and 84 in Hebrew numbering,
`…psalm-numbering-ee3c7757`):

- Prov 23:24-25: "The father of the just rejoiceth greatly: he that hath
  begotten a wise son, shall have joy in him. Let thy father and thy mother be
  joyful, and let her rejoice that bore thee."
- Ps 83:2-3: "How lovely are thy tabernacles, O Lord of hosts! my soul longeth
  and fainteth for the courts of the Lord. My heart and my flesh have rejoiced
  in the living God."
- Col 3:12-17: "Put ye on therefore, as the elect of God, holy and beloved, the
  bowels of mercy, benignity, humility, modesty, patience: Bearing with one
  another and forgiving one another, if any have a complaint against another.
  Even as the Lord hath forgiven you, so do you also. But above all these
  things have charity, which is the bond of perfection. And let the peace of
  Christ rejoice in your hearts, wherein also you are called in one body: and
  be ye thankful. Let the word of Christ dwell in you abundantly: in all
  wisdom, teaching and admonishing one another in psalms, hymns and spiritual
  canticles, singing in grace in your hearts to God. All whatsoever you do in
  word or in work, do all in the name of the Lord Jesus Christ, giving thanks to
  God and the Father by him."
- Ps 26:4: "One thing I have asked of the Lord, this will I seek after; that I
  may dwell in the house of the Lord all the days of my life. That I may see the
  delight of the Lord, and may visit his temple."
- Ps 83:5: "Blessed are they that dwell in thy house, O Lord: they shall praise
  thee for ever and ever."
- Isa 45:15: "Verily thou art a hidden God, the God of Israel the saviour."
- Lk 2:42-52: "And when he was twelve years old, they going up into Jerusalem,
  according to the custom of the feast, And having fulfilled the days, when
  they returned, the child Jesus remained in Jerusalem. And his parents knew it
  not. And thinking that he was in the company, they came a day's journey and
  sought him among their kinsfolks and acquaintance. And not finding him, they
  returned into Jerusalem, seeking him. And it came to pass, that, after three
  days, they found him in the temple, sitting in the midst of the doctors,
  hearing them and asking them questions. And all that heard him were
  astonished at his wisdom and his answers. And seeing him, they wondered. And
  his mother said to him: Son, why hast thou done so to us? Behold thy father
  and I have sought thee sorrowing. And he said to them: How is it that you
  sought me? Did you not know that I must be about my father's business? And
  they understood not the word that he spoke unto them. And he went down with
  them and came to Nazareth and was subject to them. And his mother kept all
  these words in her heart. And Jesus advanced in wisdom and age and grace with
  God and men."
- Lk 2:22: "And after the days of her purification, according to the law of
  Moses, were accomplished, they carried him to Jerusalem, to present him to
  the Lord:"

### Recommended display

- **Chants and orations:** Lasance as printed, every element but the Epistle,
  with the Introit verse cited as Ps 83 (the Missal's reference) and the misprint
  disclosed. The orations' English has overlay rows in
  `src/sources/inventories/roman-1962-proper-translations-v1.toml`, and since 23
  December 2026 the five chants have rows there too, collated from the 1946
  printing of the same edition (printed pp. 178, 179 and 181). All lie on the
  freed numbered pages of the 1945 edition
  (`src/sources/inventories/lasance-new-roman-missal-rights-v1.toml`), outside
  the excluded lettered ranges.
- **Epistle:** Douay-Rheims Col 3:12-17, which closes "by him" with the Missal's
  *per ipsum*. Its opening "Put ye on therefore" carries the Vulgate's *ergo*,
  which the Missal omits, and it has no "Brethren"; the study quotes it as it
  stands and says so, and never composes English to fill the difference.
- **Gospel:** Lasance or Douay; both are historical texts of the same verses.
  The study names which it quotes.

## Unresolved discrepancies

- Lasance's Introit verse reference "Ps. 82, 2, 3" is a misprint in that book;
  its English is Ps 83:2-3a.
- Lasance's Epistle (from the Fifth Sunday after the Epiphany) closes "through
  Jesus Christ our Lord" / *per Jesum Christum*, not *per ipsum*; it is not this
  Mass's text at the close.
- Lasance's Offertory says "to the temple" for *in Ierúsalem*.
- None of these touches the Latin, which agrees word for word between 1962 and
  1922.
