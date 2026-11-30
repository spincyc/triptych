# Source Audit: The First Novena: From Ascension to Pentecost

Every consequential scriptural, liturgical, devotional, patristic, scholastic, papal, calendar, and disciplinary claim in *The First Novena: From Ascension to Pentecost* is audited below against tracked primary witnesses in `src/sources/`.

## 1. Sacred Scripture

- **English witness:** Challoner revision of the Douay-Rheims Bible (`edition.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581`, bound at `artifact.english-college-of-douay.douay-rheims-bible.challoner-gutenberg-1581.gutenberg-text-7d10da78`).
- **Latin verification witness:** Clementine Vulgate (`edition.catholic-church.vulgata-clementina.ebible-latvuc`, bound via book-level verse-text artifacts for Acts, John, and Galatians).
- **Verified loci quoted verbatim:**
  - Day 1: Acts 1:4–5, 8–9 (context Acts 1:1–11; Luke 24:49–53).
  - Day 2: Acts 1:12–14 (Upper Room, the Eleven, women, Mary the Mother of Jesus, Greek *homothymadon* / Vulgate `unanimiter`).
  - Day 3: John 15:26–27; 1 Peter 4:7–9; John 16:7 (`It is expedient to you that I go`).
  - Day 4: Acts 1:24–25; Psalm 50:12–13 (Vulgate numbering; context Acts 1:15–26).
  - Day 5: John 14:15–17; 16:13; 16:12 (Vulgate `alium Paraclitum`).
  - Day 6: Isaias 11:1–3; 1 Corinthians 2:12 (context Wisdom 1:7; 1 Corinthians 2:10–12).
  - Day 7: 1 Corinthians 3:16–17; Galatians 5:22–23, 25; Ephesians 4:30 (Vulgate twelve fruits).
  - Day 8: Ephesians 4:1–5; Acts 4:32; John 17:21 (context John 17:20–23; Acts 4:31–33).
  - Day 9: Acts 2:1–4; Romans 8:15 (context Acts 2:1–13; Joel 2:28–32; Romans 8:14–17).
  - Common prayers / Exposition: Psalm 103:30 (`Emitte Spiritum tuum`).

## 2. Liturgical and Devotional Vocal Texts

- **Nine Daily Proper Prayers & Pentecost Sunday Collect:**
  - Latin: 1962 *Missale Romanum* (`artifact.catholic-church.missale-romanum.vatican-typica-1962.cmaa-facsimile-pdf`), corroborated against Regensburg Pustet 1862 (`edition.catholic-church.missale-romanum.pustet-ratisbon-1862`) and Tours Mame 1922 (`edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam`).
  - English: Francis Xavier Lasance & Francis Augustine Walsh, *The New Roman Missal* (Benziger Brothers, 1945), collated strictly from 400-DPI-verified passage records (listed individually in `research/prayer-inventory.md` and bound in `research/source-bindings.toml`).
  - Conclusion expansion: Latin conclusions expanded strictly per 1962 *Missale Romanum*, *Rubricae generales* XVII, nn. 115–116, printed p. XIX (`passage.catholic-church.missale-romanum.vatican-typica-1962.rubricae-generales-conclusions-115-116-20261112`); English conclusions expanded strictly per Lasance's printed conclusion table on p. 819 (`passage.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.resume-orations-conclusion-table-2026-10-23-transcription`). Every one of the ten Missal orations ends with one of the three exact verified rows (`through-the-same`, `through-our-lord`, `unity-of-the-same`).
- **Common Prayers (`prayers/daily-invocation.tex`):**
  - Sign of the Cross & *Gloria Patri*: Latin from the Roman Missal Ordinary (`artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.coldrev-1962-ordinary-exact-latin`, p. 278, and 1962 typical edition); English verbatim from Lasance 1945, pp. 756–757 (`artifact.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.ordo-praeparatio-checked-english-v1`).
  - Invocation (`Veni, Sancte Spiritus, reple tuorum corda fidelium...`): Latin from 1962 *Missale Romanum*, p. 357, no. 1313 (corroborated in Pustet 1862, p. 300, and `passage.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.acclamation-veni-sancte-spiritus-historical-latin-20261112`); English verbatim from Lasance 1945, p. 599 (`passage.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945.english-completion-20261029-postconciliar-phase2-acclamations-pentecost-day-gospel-acclamation-all-1-publication`).
  - Versicle & Response (`Emitte Spiritum tuum...`): Latin from 1962 *Missale Romanum*, p. 357, no. 1313 (Psalm 103:30); English verbatim from the 1910 English *Raccolta* (`artifact.holy-see.raccolta.english-st-john-1910.ia-djvu-text-5d6f8c59`), no. 42, p. 32 (`Send forth thy Spirit, and they shall be created. / And Thou shalt renew the face of the earth.`).
- **Daily Hymn (`Veni, Creator Spiritus`):**
  - Latin & English: 1910 English *Raccolta* (`artifact.holy-see.raccolta.english-st-john-1910.ia-djvu-text-5d6f8c59`), no. 35, pp. 27–28 (received Roman Breviary Latin + Edward Caswall's 1849 verse translation), printing both the Paschal Time doxology (`Deo Patri sit gloria, / Et Filio, qui a mortuis / Surrexit, ac Paraclito, / In saeculorum saecula. Amen.`) and the ordinary-season doxology (`Deo Patri sit gloria / Ejusque soli Filio, / Cum Spiritu Paraclito / Nunc et per omne saeculum. Amen.`).
- **Pentecost Sequence (`Veni, Sancte Spiritus`):**
  - Latin: 1962 *Missale Romanum*, p. 357, no. 1314 (corroborated in Pustet 1862, p. 300).
  - English: Edward Caswall, *Lyra Catholica* (1849), pp. 234–236, collated verbatim from `passage.edward-caswall.lyra-catholica.london-1849.publish-postconciliar-pentecost-sequence` (`postconciliar-antecedent-sequences-en.tsv`).

## 3. Ancient Roman Sacramentaries and Liturgical Commentary

- **Old Gelasian Sacramentary** (`artifact.catholic-church.sacramentarium-gelasianum-vetus.wilson-1894.historical-book-ocr-e4500b54`): Attests Day 3 (`Omnipotens sempiterne Deus: fac nos tibi`), Day 4 (`Adsit nobis, quaesumus`), Day 5 (`Deus, a quo bona cuncta procedunt`), and Day 7 (`Sancti Spiritus, Domine, corda nostra mundet infusio`, reading `sui roris ubertate`).
- **Gregorian Sacramentary (*Hadrianum* and Alcuinian Supplement)** (`artifact.catholic-church.sacramentarium-gregorianum-hadrianum.wilson-1915.pdf-text-layout-6ca97fd7`):
  - *Hadrianum* proper (before *Hucusque*): Attests Day 1 (`Concede, quaesumus`), Day 2 (`Deus, qui Apostolis tuis`), Day 4 (`Adsit nobis, quaesumus`), Day 6 (`Mentibus nostris`), Day 7 (`Sancti Spiritus... infusio`, reading `sui roris intima aspersione`, for both the Vigil of Pentecost and Pentecost Sunday), Day 8 (`Da, quaesumus, Ecclesiae tuae`), Day 9 (`Praesta, quaesumus, omnipotens Deus: ut claritatis tuae`, headed `POST ASCENSUM FONTIS`), and Pentecost Sunday (`Deus, qui hodierna die`).
  - Alcuinian Supplement (after *Hucusque*): Attests Day 3 (`Omnipotens sempiterne Deus: fac nos tibi`, Sunday after the Ascension) and Day 5 (`Deus, a quo bona cuncta procedunt`, appointed for the Fifth Sunday after Easter, later also reused on the Vigil of the Ascension).
- **Blessed Ildefonso Schuster, *The Sacramentary*, Vol. 2** (`artifact.ildefonso-schuster.the-sacramentary.1925-benziger-volume-2-english.isidore-machine-text-4f45cab9`, p. 382): Witness that from Tertullian's time the ancient Roman liturgy set apart the night vigils of Easter and Pentecost for the solemn administration of Baptism and Confirmation; in antiquity the Pentecost vigil took place at the Lateran, while in the twelfth century (after the vigil rite was anticipated to Saturday afternoon) the Pope went to St. Peter's at sunset for Vespers and Matins.

## 4. Church Fathers (Public-Domain NPNF Witnesses)

- **St. John Chrysostom, *Homilies on the Acts of the Apostles*** (`artifact.nicene-and-post-nicene-fathers.series-1-volume-11.ccel-web-2026-09-17.ccel-text-8bdb50c6`): Homily 1 (soldiers arming before battle, horses held behind barriers until the charioteer arrives, waiting in Jerusalem); Homily 3 (the Eleven preserved apart from Judas, unanimous prayer as a powerful weapon in temptations, Mary and the holy women); Homily 4 (cloven tongues of fire sitting on all 120 without diminution, unlike Moses and the seventy elders).
- **St. Leo the Great, *Sermons*** (`artifact.nicene-and-post-nicene-fathers.series-2-volume-12.ccel-web-2026-09-28.ccel-text-7bb1db6e`): Sermon 74.1–2 (human nature raised above all angelic ranks; what was visible of our Redeemer changed into a sacramental presence); Sermon 75.1 (fifty days from Passover to Sinai mirrored by fifty days from Resurrection to Pentecost).
- **St. Cyril of Jerusalem, *Catechetical Lectures*** (`artifact.nicene-and-post-nicene-fathers.series-2-volume-7.ccel-web-2026-10-06.ccel-text-56d84cfa`): Lecture 16.2 (speaking concerning the Holy Spirit "nothing but what is written"); Lecture 16.4 (witness in Jerusalem to "the Upper Church of the Apostles"); Lecture 16.12 (one undivided rain becoming white in the lily, red in the rose, purple in violets).
- **St. Gregory of Nazianzus, *Oration 41: On Pentecost*** (`artifact.nicene-and-post-nicene-fathers.series-2-volume-7.ccel-web-2026-10-06.ccel-text-56d84cfa`): Sec. 12 ("another Paraclete" marks co-equality and consubstantiality; tongues, fire, cloven, sitting, Upper Chamber); Sec. 16 (Pentecost reversing the confusion of tongues at Babel: "For being poured from One Spirit upon many men, it brings them again into harmony").
- **St. Basil the Great, *On the Holy Spirit*** (`artifact.nicene-and-post-nicene-fathers.series-2-volume-8.1895-edinburgh-ccel.ccel-complete-4f21a589`): Chapter 9, secs. 22–23 (titles and divine nature of the Spirit; sunbeam falling on bright and transparent bodies).
- **St. Augustine of Hippo, *Tractates on the Gospel of John*** (`artifact.nicene-and-post-nicene-fathers.series-1-volume-7.ccel-web-2026-09-17.ccel-text-266502c9`): Tractate 94.4 ("expedient that I go" removes carnal attachment to make room for the inward consolation of the Spirit); Tractate 97.1 (the Spirit possessed as an "earnest" now while the inner Master enkindles growing desire as love increases).

## 5. St. Thomas Aquinas

- ***Summa Theologiae*** (English Dominican translation, Gutenberg editions):
  - Prima Pars (`artifact.thomas-aquinas.summa-theologiae.2006-english-dominicans-gutenberg-prima.pg17611-body-9c99a67a`): I, q. 38, a. 1 (why a divine Person is rightly named "Gift").
  - Prima Secundae (`artifact.thomas-aquinas.summa-theologiae.2006-english-dominicans-gutenberg-prima-secundae.pg17897-body-6d5b93fb`): I–II, q. 68, aa. 1–2 (the seven gifts dispose man to be amenable to the promptings of God); I–II, q. 70, a. 1 (the twelve fruits of Galatians 5:22–23 as mature, joyful acts).
  - Tertia Pars (`artifact.thomas-aquinas.summa-theologiae.english-dominicans-gutenberg-tertia-2006.pg19950-body-4597132e`): III, q. 8, a. 1, ad 3 (Christ as visible Head, Holy Spirit as hidden heart who invisibly quickens and unifies the Church); III, q. 57, a. 6 (threefold saving effect of the Ascension).

## 6. Papal Legislation, Calendar Norms, and Current Discipline

- **Pope Leo XIII, *Provida Matris* (5 May 1895):** Latin text verified in `artifact.papal.leo-xiii.hf-l-xiii-brief-18950505-provida-matris.2026-10-26-vatican-la.latin-text-fa08a43df2a1` (*Acta Sanctae Sedis* 27: 645–647). Establishes the commendation of nine continuous days of prayer before Pentecost for Christian unity, cites Aquinas III, q. 8, a. 1, ad 3, invokes `Emitte Spiritum tuum`, and records the historical pre-1967 grant of 7 years and 7 quarantines per day plus plenary indulgence once.
- **Pope Leo XIII, *Divinum illud munus* (9 May 1897):** Latin text verified in `segment.acta-papal-archives.ass.029.ass-029-l25864.divinum-spacing-c8bdfba93d02` (*Acta Sanctae Sedis* 29: 644–658; confirms exact date 9 May 1897, correcting the 1903 Benziger typographical "May 4"); English quotes verified verbatim in `segment.papal.leo-xiii.hf-l-xiii-enc-09051897-divinum-illud-munus.1903-benziger-english.benziger-english-transcription` (including `"as Christ is the Head of the Church, so is the Holy Ghost her soul."`). Decrees the permanent annual parish novena before Pentecost, teaches indwelling as a temple, seven gifts, fruits, and Mary as immaculate Spouse (`Sponsa eius immaculata`) of the Holy Spirit.
- **Calendar Rules & 2027 Dates:** *Universal Norms on the Liturgical Year and the Calendar*, nos. 7 and 22–26 (`passage.catholic-church.normae-universales-de-anno-liturgico-et-de-calendario.latin-missale-romanum-typica-tertia-2002.complete-text`, cited without reproducing restricted text); USCCB 2027 *Liturgical Calendar* (`passage.united-states-conference-of-catholic-bishops.liturgical-calendar-dioceses-united-states.2027.principal-celebrations-and-cycles`, verifying Easter 28 March, Ascension Thursday 6 May, Seventh Sunday 9 May, Pentecost 16 May 2027).
- **Current Indulgence & Popular-Piety Discipline (as of `2026-11-28`):** Pope Paul VI, *Indulgentiarum doctrina* (1 January 1967, `work.papal.paul-vi.hf-p-vi-apc-01011967-indulgentiarum-doctrina`); Apostolic Penitentiary, *Enchiridion Indulgentiarum*, 4th ed. (16 July 1999, `work.apostolic-penitentiary.enchiridion-indulgentiarum`); Congregation for Divine Worship, *Directory on Popular Piety and the Liturgy* (17 December 2001, `work.congregation-for-divine-worship-and-the-discipline-of-the-sacraments.directory-on-popular-piety-2001`); *Catechism of the Catholic Church* (`edition.catholic-church.catechism.latin-typical-1997`). All cited and summarized in original prose with zero restricted-text reproduction.
