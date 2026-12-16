# Source audit — Guadalupe (U.S. Spanish edition, Claude)

Checks performed by the author on 14 and 16 December 2026. Every source was
fetched whole with curl over HTTPS into its own scratch directory, hashed with
sha256sum and read locally: facsimiles on page images rendered with
pdftoppm, web pages as text extracted from the saved bytes, the tracked ASS and
AAS 2 texts in the repository. No model mediated source bytes; WebFetch was
not used for any quoted text. Public sources only; no paid access.

## Digests and states

For pre-existing records, the author's fetch matched the registered SHA-256
(AAS 68, 82 and 94; *Notitiae* 44). The records created by this lane carry
the digest of the bytes read.

| Source (id without the `artifact.` prefix) | SHA-256 (first 16) | Retrieved | Storage / rights |
| --- | --- | --- | --- |
| `anonymous.coleccion-de-obras-y-opusculos-guadalupe-1785.madrid-lorenzo-de-san-martin-1785.ia-pdf-9ac0e221` | 9ac0e22148945a0d… | 2026-12-14 | remote / unresolved |
| `acta-papal-archives.ass.025.historical-text-0cd99634` | 0cd996340eb006bb… | 2026-10-26 | tracked / public-domain |
| `acta-papal-archives.aas.002.historical-text-270bc227` | 270bc227b469bacb… | 2026-10-26 | tracked / public-domain |
| `holy-see.acta-apostolicae-sedis.volume-68-1976.vatican-ocr-pdf-b0101e98` | b0101e98779eb903… | 2026-07-25 | restricted / restricted |
| `holy-see.acta-apostolicae-sedis.volume-82-1990.vatican-ocr-pdf-629766ef` | 629766efc9cf2d52… | 2026-07-25 | restricted / restricted |
| `acta-papal-archives.aas.094.vatican-pdf-2605b08b` | 2605b08ba5f98d62… | 2026-10-26 | restricted / unresolved |
| `holy-see.notitiae.volume-35-numbers-394-395-1999.official-pdf-62901f00` | 62901f000433db45… | 2026-12-14 | restricted / restricted |
| `holy-see.notitiae.volume-44-numbers-503-504-2008.official-pdf-74c8d174` | 74c8d1740284984d… | 2026-07-23 | restricted / restricted |
| `pius-xii.radiomessage-guadalupe-1945.spanish-vatican-web-2026-12-14.official-spanish-3a8c0e8c` | 3a8c0e8ce6455104… | 2026-12-14 | restricted / restricted |
| `john-paul-ii.homily-1979-01-27-guadalupe.spanish-vatican-web-2026-12-14.official-spanish-1ba53b46` | 1ba53b46fa100335… | 2026-12-14 | restricted / restricted |
| `john-paul-ii.ecclesia-in-america.spanish-vatican-web-2026-12-14.official-spanish-5bd6765d` | 5bd6765dd60eac45… | 2026-12-14 | restricted / restricted |
| `benedict-xvi.homily-2011-12-12.spanish-vatican-web-2026-12-14.official-spanish-75fd3340` | 75fd3340406666af… | 2026-12-14 | restricted / restricted |
| `francis.homily-2016-02-13.spanish-vatican-web-2026-12-14.official-spanish-16fbfda2` | 16fbfda2c3730004… | 2026-12-14 | restricted / restricted |
| `leo-xiv.homily-2025-12-12.spanish-vatican-web-2026-12-14.official-spanish-d2d7acb3` | d2d7acb36a638ac1… | 2026-12-14 | restricted / restricted |
| `leo-xiv.homily-2026-12-12.spanish-vatican-web-2026-12-14.official-spanish-a8e4ed74` | a8e4ed74b11f8819… | 2026-12-14 | restricted / restricted |
| `leo-xiv.message-congress-guadalupe-2026.spanish-vatican-web-2026-12-14.official-spanish-1ac34d2a` | 1ac34d2a1924860b… | 2026-12-14 | restricted / restricted |
| `holy-see.norms-supernatural-phenomena-2024.2026-12-14-vatican-es.html-c38e40f5` (main's record) | c38e40f52c1e3619… | 2026-12-14 | restricted / restricted |
| `holy-see.mater-populi-fidelis.2026-12-14-vatican-es.html-80099130` (main's record) | 800991301dcac1bf… | 2026-12-14 | restricted / restricted |
| `catholic-church.catechism.2026-12-16-spanish-vatican-web.p1s1c2a1-sp-html-42948f1d` (lane artifact under main's edition) | 42948f1d3c5f1986… | 2026-12-16 | restricted / restricted |
| `catholic-church.catechism.2026-12-16-spanish-vatican-web.p3s2c1a1-sp-html-9b343ced` (main's record) | 9b343ced69f78e10… | 2026-12-16 | restricted / restricted |
| `second-vatican-council.lumen-gentium.2026-12-14-vatican-es.html-4a5d235a` (main's record) | 4a5d235a3d63c1a2… | 2026-12-14 | restricted / restricted |
| `felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-73-apocalipsis-8f520747` | 8f5207476c2619c7… | 2026-12-12 | tracked / public-domain |
| `felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-61-1-timoteo-89760517` | 89760517b1277534… | 2026-12-12 | tracked / public-domain |
| `felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon.verse-text-50-juan-0467ac80` | 0467ac8091443b02… | 2026-12-12 | tracked / public-domain |
| `miguel-sanchez.imagen-de-la-virgen-maria-1648.mexico-bernardo-calderon-1648.ia-pdf-e15bb6a1` | e15bb6a13d05057c… | 2026-12-14 | remote / unresolved |
| `luis-laso-de-la-vega.huei-tlamahuicoltica.mexico-juan-ruiz-1649.ia-pdf-1f5580f7` | 1f5580f78d0fffad… | 2026-12-14 | remote / unresolved |
| `joaquin-garcia-icazbalceta.carta-origen-imagen-guadalupe.mexico-1896.ia-pdf-4c6be84f` | 4c6be84f75a9082b… | 2026-12-14 | remote / unresolved |
| `edmundo-ogorman.destierro-de-sombras.unam-iih-digital-2019.parte-primera-capitulo-primero-e4100462` | e41004622c608139… | 2026-12-14 | restricted / restricted |
| `edmundo-ogorman.destierro-de-sombras.unam-iih-digital-2019.parte-primera-capitulo-tercero-477e8e90` | 477e8e906cc70a48… | 2026-12-14 | restricted / restricted |
| `edmundo-ogorman.destierro-de-sombras.unam-iih-digital-2019.epilogo-2c883b42` | 2c883b42a1cabc69… | 2026-12-14 | restricted / restricted |
| `edmundo-ogorman.destierro-de-sombras.unam-iih-digital-2019.apendice-quinto-d21046bc` | d21046bcfebb74e3… | 2026-12-14 | restricted / restricted |
| `edmundo-ogorman.destierro-de-sombras.unam-iih-digital-2019.bibliografia-5d6af2a4` | 5d6af2a479dc4d2b… | 2026-12-14 | restricted / restricted |
| `jaime-cuadriello.cifra-signo-y-artilugio-2017.anales-iie-39-110-2017.scielo-pdf-7450af96` | 7450af96f31379a9… | 2026-12-16 | restricted / restricted |
| `rodrigo-martinez-baracs.notas-elaboracion-nican-mopohua.unam-iih-homenaje-von-wobeser-2016.chapter-pdf-b9d25b22` | b9d25b2220c496e3… | 2026-12-16 | restricted / restricted |
| `rodrigo-martinez-baracs.resena-von-wobeser-origenes-2024.historia-mexicana-73-4-2024.redalyc-pdf-558b7b1e` | 558b7b1e7ee0f175… | 2026-12-16 | restricted / restricted |
| `andrew-laird.nahua-humanism-valeriano-2016.ecn-52-2016.ecn-pdf-3c0d2087` | 3c0d208796de021c… | 2026-12-16 | restricted / restricted |
| `miguel-leon-portilla.conceptos-prehispanicos-nican-mopohua.unam-iih-homenaje-muriel-2000.chapter-pdf-48b19c34` | 48b19c348c85e52a… | 2026-12-16 | restricted / restricted |
| `miguel-leon-portilla.antonio-valeriano-de-azcapotzalco.obras-tomo-iv-unam-iih-2009.chapter-pdf-dbfb063c` | dbfb063c44eb0445… | 2026-12-16 | restricted / restricted |
| `marta-eugenia-garcia-ugarte.fe-tradicion-y-memoria-2025.unam-iis-2025.repository-pdf-6b8ae88a` | 6b8ae88a62712799… | 2026-12-16 | restricted / restricted |
| `mario-salvador-arroyo-martinez-fabre.polemica-guadalupana-2024.mercurio-peruano-537-2024.journal-pdf-48bdeb5b` | 48bdeb5bc2212cbb… | 2026-12-16 | restricted / restricted |
| `leticia-gamboa-ojeda.resena-brading-virgen-de-guadalupe-2002.historia-mexicana-52-2-2002.redalyc-pdf-a6759239` | a6759239c9127a6c… | 2026-12-16 | restricted / restricted |
| `basilica-de-guadalupe.documentos-historicos.web-2026-12-16.web-html-d92348a4` | d92348a4ed20777c… | 2026-12-16 | restricted / restricted |
| `fidel-gonzalez-fernandez.comision-historica-juan-diego-zenit-1999.catholic-net-web-2026-12-16.web-html-fa650240` | fa650240eeabf5bf… | 2026-12-16 | restricted / restricted |
| `holy-see.juan-diego-cuauhtlatoatzin-biografia-2002.2026-12-16-vatican-es.html-c7ad72b5` | c7ad72b5fbd19fd6… | 2026-12-16 | restricted / restricted |
| `francisco-de-florencia.estrella-del-norte-de-mexico-1688.mexico-1688-jcb-ia.ia-ocr-58e57d2b` | 58e57d2bb6b88bd5… | 2026-12-16 | restricted / restricted |
| `leo-xiii.perlibenti-quidem.2026-12-16-vatican-it.html-d60167df` | d60167dfdf8e81a1… | 2026-12-16 | restricted / restricted |
| `anonymous.historia-de-la-aparicion-guadalupe-1897.mexico-la-europa-1897-ia.ia-pdf-c17a5bb6` | c17a5bb6622c8188… | 2026-12-16 | remote / unresolved |
| `fifth-mexican-provincial-council.acta-et-decreta-1896.mexico-el-catecismo-1900-ia.ia-pdf-fa1155d2` | fa1155d23397a685… | 2026-12-16 | remote / unresolved |
| `fifth-mexican-provincial-council.acta-et-decreta-1896.mexico-herrero-1899-ia.ia-pdf-d3d6a57d` | d3d6a57daf7ba810… | 2026-12-16 | remote / unresolved |
| `franz-xaver-wernz.ius-decretalium.prati-giachetti-1915-tomus-ii-pars-2-ia.ia-pdf-da7eb67e` | da7eb67e6bfbed4d… | 2026-12-16 | remote / unresolved |
| `edmundo-ogorman.destierro-de-sombras.unam-iih-digital-2019.parte-segunda-capitulo-cuarto-3758ea00` | 3758ea008f759d83… | 2026-12-14 | restricted / restricted |

## Passage checks

- **1754, *Non est equidem*** (Colección 1785): read on the page images at
  pp. 3–4 (petition: *Brevem facti notitiam constanti traditione, & Auctorum
  testimonio suffultam*), p. 12 (*doletque non reperiri authentica documenta a
  testibus de visu*), p. 41 (Rites decree, 24 April 1754; *Nos itaque*),
  p. 42 (approval of the election, Office and Mass; *statuimus*), p. 60
  (*Datum Romae apud Sanctam Mariam Majorem … die xxv. Maii MDCCLIV*). The
  petition's account of the 1737 election and the feast of precept read in
  the djvu text.
- **Sánchez 1648**: «Fundamento de la historia», PDF pp. 30–32 on the
  images; imprint verified.
- **Laso de la Vega 1649**: fol. 1r (PDF p. 13) and fol. 5r (PDF p. 21) on
  the images.
- **Becerra Tanco**: Colección pp. 550–552 (PDF pp. 572–574) on the images;
  p. 553 (the songs «antes de la inundación de esta Ciudad»), pp. 561–562
  (Gaspar de Prabez, so spelled in the 1785 print; Laird writes «Praves»;
  and «Don Juan Valeriano») and the Advertencia
  pp. 496–497 (first edition «por su Autor», no year; second, posthumous,
  1675, by Antonio de Gama) in the djvu text.
- **Lesson VI of the 1754 Office**: Colección pp. 25–26 (PDF pp. 47–48) on
  the images: *In ea fere specie anno 1531 … apparuisse fertur, quae inibi
  loci prope Urbem, ubi pio Neophyto aedem sibi sacram prodigio dicitur
  designasse …* (the reviewer's «sedem» reads *aedem* on the page).
- **Cabrera**: Colección pp. 668–670 (PDF pp. 690–692) on the images; title
  page of the *Maravilla americana* in the djvu text. The 1756 first edition
  was not consulted and no date is asserted for it.
- **García Icazbalceta, *Carta***: Advertencia (PDF p. 14), §§ 17–20
  (pp. 7–9), § 28 (p. 13), §§ 30–31 (pp. 14–15), §§ 56–58 (pp. 31–32, PDF
  pp. 48–49), § 68 (pp. 39–40, PDF pp. 56–57) on the images; §§ 54–55, 57
  and 59 in the djvu text (§ 57, «durmió en Roma unos ochenta años», falls on
  p. 31 by the djvu page break).
- **O'Gorman**: part I ch. I pp. 7–14 and note 5 (Enríquez, 23 September
  1575); part I ch. III pp. 44–47 with notes 1 and 4; epilogue pp. 145–146 and
  note 1; appendix V p. 246; bibliography pp. 296–297. Text extracted with
  pdftotext; the UNAM server omits its intermediate certificate, which was
  fetched, checked against the system trust store and passed to curl (no
  verification bypass).
- **ASS 25, 116–117**; **AAS 2, 98–99, 569–570, 651**: tracked texts.
- **AAS 68, 278, 550–551, 598, 602–604, 653–655**; **AAS 82, 853–855,
  1403–1405**; **AAS 94, 313–314, 488–489, 743–745**: OCR text extracted
  from the AAS PDFs. The consistory of 26 March 2002 (p. 313) assigns Juan
  Diego to *die trigesima Iulii*; the homily (p. 743) is footnoted *Die 31
  Iulii 2002*.
- ***Notitiae* 35, 272–274** (PDF pp. 51–53) on images; ***Notitiae* 44,
  369**.
- Holy See Spanish web texts: Pius XII 1945; John Paul II 1979 (n. 2a);
  *Ecclesia in America* n. 11; Benedict XVI 2011; Francis 2016; Leo XIV
  2025, 2026 and the message of 5 February 2026; *Normas* (Presentación,
  nn. 12, 13, art. 22, art. 27, notes 16 and 24); *Mater Populi fidelis*
  nn. 21–22, 43–44, notes 94 and 96; Catecismo nn. 67, 2111, 2131–2132;
  *Lumen gentium* nn. 60, 62, 66, 67.
- Torres Amat: Apoc 12:1, 1Tim 2:5, John 2:5 in the tracked verse texts,
  quoted exactly.

- **Studies added after cold review 1** (16 December; each PDF fetched
  whole, hashed and read in pdftotext output; page numbers taken from the
  printed folios in the extracted text):
  - Cuadriello 2017: abstract (Cabrera 1756), p. 160 (1751), p. 166
    (Cabrera), p. 168 n. 13, p. 169 n. 15 (*Informaciones* after Chávez
    2002, pp. 412–413), p. 170 (Florencia), pp. 174–175 and n. 18
    (Bartolache; «no es cosa especial»), pp. 187–189 and n. 38 (1982),
    n. 47, p. 201.
  - Martínez Baracs 2015 (book imprint 2015; digital publication 16 August
    2016, which the library edition record names): p. 317 and nn. 5–13
    (state of the question), p. 321 (apparitionists date the text before
    1548; the documented argument for 1555–1556 «no ha sido suficiente»),
    p. 325 and nn. 34–35 (council constitutions; Hojacastro), pp. 326–327
    (1555 works, annals, Cantares).
  - Martínez Baracs 2024: p. 1871 (Becerra Tanco 1666), p. 1873 (Montúfar's
    «refundación»), pp. 1877–1878 (Valeriano «no está probada»).
  - Laird 2016: Spanish abstract; pp. 55–59 (attribution chain; the 1561
    letter's *templum (quod vulgo Guadalope dicitur)*).
  - León-Portilla 2000: pp. 111–116; León-Portilla 2009: pp. 166, 169.
  - Gamboa Ojeda 2002: p. 548 (Brading's two traditions; the indigenist
    one formed in the 1660s–1680s), pp. 549–550.
  - Arroyo Martínez Fabre 2024: pp. 154–155 (Schulenburg), p. 157 (wills),
    p. 159 and n. 2 (lost documentation, floods, paper), pp. 164–165
    (Callahan–Smith). Page ends located by the printed folio lines.
  - García Ugarte 2025: introduction (1896 council, after *Testimonios
    históricos guadalupanos* p. 1279); ch. II (1886–1887 petition, cable,
    brief and dispositive; Boturini 1740; 1910 patronage dated 24 August);
    ch. III (12 October 1895; 6 March 1894 decree; Alarcón's pastoral of
    12 April 1894; Leo XIII's letter of 2 August 1894; 23 June 1908 after
    Pompa y Pompa 1938, p. 159).
- **Web texts added**: Basílica «Documentos Históricos» (annals of Juan
  Bautista, Chimalpahin, Tlatelolco, Puebla–Tlaxcala; the 1537 will; the
  1559 Cuautitlán will; the Códice 1548 or Escalada); González Fernández,
  ZENIT 19 December 1999 as republished by Catholic.net (conclusions,
  notes 7–8, 18, 39, 47); Holy See biography of Juan Diego (2002). Saved
  bytes, text extracted locally.
- **Florencia 1688**: cap. 24, nn. 267–272 (fols. 139–141r; the reverse at
  n. 270, «Esto que aquí digo» at n. 271, the reconciliation «puede ser, que
  se dexe ver con diferencia en el enves» at n. 272, which the OCR prints as
  «171») read in the Internet Archive djvu text of the John Carter Brown
  Library copy only; the page images could not be fetched (IIIF 404). The
  first round's «nn. 170–171» was the OCR's misprint and is corrected in the
  leaf, the binding and the edition record.
- **Searched without result**: ASS 19, 20, 26 and 27 (tracked texts) for
  the 1887 brief and the 1894 decree; AAS 2 for a 1910 patronage decree
  (only the agenda item at p. 651). No independent published examination
  of the Códice Escalada's reports was found by web search; Wikipedia talk
  pages and devotional pages that surfaced were not used.
- **Not read**: Bartolache's *Manifiesto satisfactorio* (the available
  facsimile has no text layer); it is reported after Cuadriello and García
  Icazbalceta.

- **Added after cold review 2** (16 December):
  - Leo XIII, *Perlibenti quidem*, 2 August 1894: the vatican.va Italian page
    fetched whole and hashed (d60167df…); text extracted locally. The `es`
    path of the same document was also fetched (47ba36f4…): same Italian
    text under a Spanish page frame; not registered. The `la` path returned
    404. Sentence read: «un'ammirabile serie di vicende — come i vostri
    annali riferiscono — ha indotto alla venerazione, fin dall'origine, di
    codesta sua Immagine»; no «soprannaturale».
  - *Historia de la aparición* (1897), vol. II, Internet Archive item
    `historiadelaapar02unsa` (Princeton Theological Seminary Library copy):
    the djvu text was fetched to find the pages (sha256 ce0ca9a3…); the PDF
    was fetched whole (c17a5bb6…, 45,725,769 bytes, SHA-1 equal to the
    item's listing) and PDF pp. 422–424 (printed pp. 404–406) were rendered
    with pdftoppm and read on the images: the Latin of *Perlibenti quidem*
    («cuius Imaginem istam admirabilis rerum ordo, ut annales referunt
    vestri, ab origine ipsa commendat») and the author's commentary «Habla,
    á no dudarlo, el Sumo Pontífice de la Aparición de la Virgen, y del
    origen sobrenatural de su Santa Imagen; … y se remite en todo á lo que
    en nuestros Anales tenemos registrado acerca de las Apariciones» (p. 404);
    the report that the Promoter of the Faith composed the lessons with the
    Cardinal Relator (p. 405); the Latin of lessons IV–VI in the footnote,
    opening «uti antiqua et constanti traditione mandatur, sese videndam
    praebuit» (pp. 405–406). Volume I's djvu text returned HTTP 500 and was
    not needed.
  - García Ugarte 2025, ch. I (after Zubiría 1894): the Spanish of the letter,
    «cuya imagen, una admirable Providencia, como refieren vuestras
    historias, hizo célebre en su mismo origen». Her ch. III words on the
    letter («y del origen sobrenatural de su Santa Imagen … y se remite en
    todo a lo que en nuestros Anales…») match the 1897 commentary word for
    word (1897 djvu text and page image p. 404); the leaf attributes them to
    the 1897 author. Her ch. III passage itself cites the 1897 volume for the
    triduo that precedes it. The 1897 volume agrees with her ch. III on the
    Promoter of the Faith's «Anotaciones» (*Adnotationes*), the triduo and
    the bishops' collective letter of thanks in October.
  - Internet Archive *Album de la coronación* (1895), item
    `gri_33125000821617`: djvu text fetched (sha256 d34f465a…) and searched
    only; it gives a Spanish of the letter close to Zubiría's. Not
    registered or cited.
  - Florencia 1688, nn. 267–272 re-read in the djvu text (see above).
  - Cuadriello 2017, n. 15 («tupidas e incorporadas con los hilos toscos del
    otro lienzo»), p. 170 (Florencia's «tan rala la manta»), p. 188 (the 1982
    reverse: «manchones que, en efecto, se habían corrido traspasando la
    delgada capa de preparación»), p. 189 («hasta que no se tome una
    muestra»).
  - Arroyo Martínez Fabre 2024: p. 163 (Marcué 1929, Salinas Chávez 1951,
    Torroella 1956, Aste Tönsmann from 1979), p. 165 (Callahan's «tela sin
    apresto», after Callahan, Smith and Cervantes 1981, p. 75), p. 166 (the
    acid of 1785 and the bomb of 1921). Page ends by the «indd» footer lines.
  - García Icazbalceta, *Carta*, § 29 (p. 14) and § 43 (p. 23), in the djvu
    text, for his replies to the lost-documents explanations.
  - O'Gorman, part II ch. IV, p. 102: the *auto cabeza* of the 1556
    *Información* («si el dicho padre provincial había dicho alguna cosa de
    que debiese ser reprendido»), in the UNAM chapter PDF fetched on 14
    December with the other chapters
    (https://historicas.unam.mx/publicaciones/publicadigital/libros/222c/222c_04_02_04_CapituloCuarto.pdf,
    sha256 3758ea00…, 1,315,563 bytes). Registered after cold review 3 as an
    artifact of the lane's O'Gorman edition and bound.
  - González Fernández (Catholic.net): the method passage, the paragraph
    ending «La cuestión está abierta (39)» (before the conclusions), and
    conclusion 8. The words «sigue siendo discutido con vehemencia» stand
    twice: in the page's opening part, signed «Redacción», and in
    González's own section on the sources, after his note 25; the leaf
    attributes them to González in that section. The words «un éxito
    positivo en la resolución de las dudas» about the 1998 congress stand in
    the opening part and in note 15, both in the third person; the leaf
    attributes them to ZENIT's presentation.
  - Leo XIV, message of 5 February 2026 (already registered): «la
    inculturación no equivale a una sacralización de las culturas» and
    «asumidas, purificadas y transfiguradas», now cited in §20 as well.
  - ACI Prensa (EWTN News, Spanish): Diego López Colín, «El Papa León XIV
    concede un Año Jubilar Guadalupano con indulgencia plenaria», 10
    September 2026, fetched whole (d0a72f20…) and read in extracted text: the
    cardinal's communiqué, the Apostolic Penitentiary, 12 October 2026 – 12
    October 2027. A second report of 14 October 2026 (ac801bc7…) was read and
    not cited. Not registered: the leaf cites the report for one fact and
    does not quote it. After cold review 3 the address
    https://aciprensa.com/noticias/128357/papa-leon-xiv-jubileo-basilica-guadalupe
    was fetched whole (aceb9c9b…, 266,744 bytes): it redirects to the
    canonical EWTN News address
    https://www.ewtnnews.com/es/mundo/america/papa-leon-xiv-jubileo-basilica-guadalupe,
    the article saved on 16 December, with the same headline, author and
    facts, published 10 September 2026 at 21:19 UTC and «Actualizado 17 de
    noviembre de 2026» (dateModified 2026-11-17). The live page changes with
    its surrounding markup, so its digest will differ from fetch to fetch;
    §99 gives the ACI Prensa address with the update and access dates.

- **Added after cold review 3** (16 December):
  - *Historia de la aparición* (1897), vol. II, pp. 406–407 (PDF pp. 424–425),
    rendered again at 200 and 400 dpi and read on the images: the author's
    Spanish translation of the 1894 lessons («las Lecciones que damos
    traducidas al castellano»), lesson IV from «En el año mil quinientos
    treinta y uno de nuestra redención» (p. 406, body ll. 3–8), with
    «según que por una antigua y constante tradición viene trasmitiéndose»,
    and lesson V's sign from «Obedece Diego este mandato» to «en el collado
    cerca de la ciudad» (p. 407, body ll. 7–11); lesson VI's end, «célebre por
    sus milagros y por el culto que se la tributa» (p. 407, body ll. 33–34).
    Lines counted on the 400 dpi images by horizontal projection and checked
    by eye. The print reads
    «habia» without accent; the quotation keeps it. A footnote on p. 407
    records that a decree of the Congregation of Rites of 17 July 1896 added
    words on the coronation to the end of lesson VI; not used.
  - *Quinto Concilio Provincial Mexicano celebrado en 1896*, México, Imprenta
    de «El Catecismo», 1900 («edición auténtica en latín y castellano»),
    Internet Archive item `quintoconciliop00provgoog` (Google scan of the
    University of Michigan copy), found by a metadata search of Internet
    Archive for «concilio provincial mexicano». The djvu text was fetched
    (sha256 1d41697b…, SHA-1 equal to the listing) to find the pages; the PDF
    was fetched whole (fa1155d2…, 20,422,258 bytes, SHA-1 equal to the
    listing; no text layer) and pages were rendered with pdftoppm and read on
    the images: title page (PDF p. 9); the Congregation of the Council's
    letter, «Ex Sacra Congregatione Concilii, die 19 Augusti 1898», Card. A.
    Di Pietro, prefect, returning the acts with corrections «in adiuncto
    folio» and saying that the council of 1771 «no llegó á tener fuerza de
    ley, por no haberse sometido á la revisión prescrita por Sixto V en su
    Constitución Immensa» (pp. V–VII); Alarcón's promulgation of 12 October
    1898, «Decreta … a Patribus … lata et ab Apostolica Sede recognita» /
    «formulados por los Padres del V Concilio Provincial Mexicano y revisados
    por la Sede Apostólica», binding from 12 December 1898, with the footnote
    that a later edict deferred the obligation indefinitely (pp. VIII–IX);
    the edict of 19 January 1899 making the council binding from 19 March
    1899 in «todas y cada una de las Diócesis de esta Provincia Eclesiástica
    de México, á saber: Puebla, Veracruz, Chilapa, Tulancingo y Cuernavaca»,
    and speaking of the decrees' «honrosísima aprobación» and confirmation
    by the Holy See (pp. XI–XIII); decrees nn. 437–440 (pp. 123–126), with
    n. 438 «aunque aquella portentosa aparición no sea un misterio ó dogma
    de fe, debe sin embargo, admitirse y respetarse», «muy digna de toda fe»,
    «de tal manera se manifiesta la verdad histórica de este hecho», and
    n. 440 «Ne quis unquam in hac Provincia vel imprudentiae, vel
    temeritatis …» / «prohibimos completamente que ninguno se atreva á
    hablar, escribir ó enseñar alguna cosa en contrario». The Latin column
    of p. 126 is illegible in the scan; the Spanish column is read. The
    wording of the declaration García Ugarte quotes after *Testimonios
    históricos guadalupanos* («Juzgando un deber … sin mayor o menor
    temeridad») was searched in the djvu text («tranquiliz»,
    «contradecirla», «temeridad») and not found in this volume; its relation
    to the decrees is left open in §90.
  - Leo XIII, *Perlibenti quidem*, vatican.va Italian (already registered):
    the first body paragraph grants the request («Abbiamo ritenuto giusto
    assecondare la vostra unanime preghiera») and the second voices the
    pope's joy at the concord («quanta gioia Ci derivi dalla grandissima
    armonia»).

- **Added after cold review 4** (16 December):
  - *Acta et decreta Concilii Provincialis Mexicani Quinti celebrati an.
    Dom. MDCCCXCVI*, «Editio secunda melius digesta et notabiliter aucta»,
    Mexici, apud Herrero Fratres, 1899, Internet Archive item
    `actaetdecretacon00cath_0` (Princeton Theological Seminary Library
    copy). The djvu text was
    fetched (sha256 55acdf7a…, SHA-1 equal to the listing) to find the
    pages; the PDF was fetched whole (d3d6a57d…, 28,992,766 bytes, SHA-1
    b8f8b8c4… equal to the listing) and pages were rendered with pdftoppm at
    200 dpi and read on the images: title page (PDF p. 7); the *Litterae
    recognitionis ex S. C. Concilii*, dated «die 19 Augusti 1898» (pp.
    11–13, PDF pp. 15–17); the promulgation decree of 12 October 1898 (pp.
    15–16, PDF pp. 19–20): «emendationibus ac modificationibus adiectis,
    supremam perfecerunt illius recognitionem», «Decreta omnia et singula a
    Patribus Concilii Provincialis Mexicani Quinti lata et ab Apostolica Sede
    recognita, prout in exemplari Romae typis vaticanis edito continentur»,
    binding «a proxima die 12 Decembris»; chapter II, *De cultu Beatissimae
    Virginis Mariae de Guadalupe*, nn. 434–440 (pp. 134–136, PDF pp.
    138–140): n. 434 «miraculosam … apparitionem, quam constanti et antiqua
    traditione a maioribus accepimus»; n. 437 «Quoad ipsam vero
    apparitionem atque miram … Effigiem, vestigia Concilii Antequerensis
    prementes, sequentia ad memoriam revocare, declarare et statuere
    duximus»; n. 438 «Mirabilem illam apparitionem quamvis mysterium vel
    fidei dogma non sit, tamen ut antiquitus probatam, omnique fide
    dignissimam (quippe quae traditione nunquam interrupta validisque
    monumentis fulcitur) esse recipiendam ac venerandam. Adeoque patere
    huius facti veritatem historicam …»; n. 439 on Leo XIII's coronation and
    *Perlibenti quidem*; n. 440 «Ne quis unquam in hac provincia vel
    imprudentiae, vel temeritatis, vel audaciae, vel scandali atque
    impietatis causa ab Apostolica Sede redarguatur, vel summopere
    reprehendatur eius agendi loquendique modus contra miraculum seu
    apparitiones Beatissimae Virginis Mariae de Guadalupe, omnino
    prohibemus, ne quid in contrarium loqui, scribere vel docere ullus
    praesumat». The 1899 print has «provincia» lowercase at n. 440; the 1900
    print, «Provincia». The Roman edition of 1898 named in the promulgation
    was not found and not seen.
  - The 1900 edition again (already registered): p. 123 (PDF p. 141),
    n. 434 in both columns, read on the image at 110 dpi; p. 124 (PDF
    p. 142) at 150 dpi, where the Latin of nn. 437–438 agrees with 1899 and
    the Spanish of n. 437 reads «siguiendo las huellas del Concilio
    Antequerense, hemos tenido á bien recordar, declarar y establecer lo
    siguiente»; the Spanish of n. 440 has no equivalent of «in hac
    provincia». In the OCR text (not the images): the promulgation decree's
    footnote, «Por no haber llegado oportunamente los ejemplares del
    Concilio, un nuevo Edicto difirió indefinidamente la obligación», and
    the edict's «legítimamente confirmados por la Suprema Autoridad de la
    Iglesia» and «confirmado por la Santa Sede Apostólica el 19 de Agosto de
    1898».
  - Franz Xaver Wernz, *Ius Decretalium*, t. II, *Ius constitutionis
    Eccles. catholicae*, pars secunda, «Editio tertia emendata et aucta»,
    Prati, Giachetti, 1915, Internet Archive item `iusdecretaliumad0002wern`
    (Trent University Library copy). The djvu text
    was fetched (sha256 5ff70fa0…, SHA-1 equal to the listing) to find the
    passage; the PDF was fetched whole (da7eb67e…, 44,584,859 bytes, SHA-1
    e9a80396… equal to the listing) and pages were rendered at 200 dpi and
    read on the images: title page (PDF p. 7); n. 855, V, pp. 745–746 (PDF
    pp. 761–762): «Confirmatio Conciliorum provincialium per Rom. Pontificem
    licet Litteris Apostolicis in forma communi vel etiam specifica dari
    possit, tamen de iure non necessaria et ex disciplina vigenti ordinarie
    saltem in forma specifica non conceditur»; the acts «ad Sedem
    Apostolicam transmittere debet, ut ibidem de more expendantur et
    recognoscantur» before lawful and valid promulgation; «Quae recognitio
    est correctio atque censura …»; «sane non efficit, ut decreta Concilii
    transformentur in decreta pontificia et ad universalem Ecclesiam
    extendantur, vel ut omnia et singula in actis relata et in decretis
    statuta, si forte aliqua sint falsa vel invalida, suprema auctoritate
    approbentur aut valida reddantur; attamen non ita est deprimenda, quasi
    nihil auctoritatis addat …. Etenim est testimonium authenticum
    Superioris competentis Concilium rite fuisse convocatum et celebratum
    neque in decretis correctione facta aliquid reperiri censura dignum.
    Inde fit, ut decreta illa etsi maneant decreta Concilii, tamen facilius
    executioni mandentur et ab impugnationibus magis sint immunia». N. 855,
    VI (promulgation by the metropolitan, pp. 746–747) was read in the OCR
    text only and is not quoted. This is the witness for GUA4-003.
  - Pontifical Council for Legislative Texts, nota esplicativa «La natura
    giuridica e l'estensione della "recognitio" della Santa Sede», 28 April
    2006, Italian page on vatican.va (sha256 45db6f19…, 26,451 bytes), read
    locally as text: the recognitio of particular councils since Sixtus V
    is a careful review of legitimacy and congruity with universal norms,
    and the norms remain those of the authority that issues them. It agrees
    with Wernz but postdates the 1898 review and the 1917 Code; it is not
    cited in the leaf and not registered.
  - *Historia de la aparición* (1897), vol. II (already registered), read on
    the page images: pp. 309–311 (PDF pp. 327–329, book II, chapter 16), the
    bishops' protest of 1887, Leo XIII's order to the Inquisition to examine
    it, and the circular of Eduardo Sánchez Camacho, bishop of Tamaulipas,
    published in *La Verdad*, Ciudad Victoria, no. 108, 17 August 1888, with
    Cardinal Monaco's note of 9 July 1888, «Eminentissimi Domini Cardinales
    una mecum Inquisitores Generales …… summopere reprehenderunt tuum agendi
    loquendique modum contra miraculum seu apparitiones B. Mariæ V. de
    Guadalupe», the bishop's Spanish «han reprendido gravísimamente tu modo
    de obrar y de hablar contra el milagro ó apariciones de la Santísima
    Virgen María de Guadalupe», and his retraction dated «C. Victoria, Agosto
    10 de 1888»; pp. 365–366 (PDF pp. 383–384, chapter 18, at 250 dpi), the
    first provincial synod of Oaxaca (1893), its acts approved by the
    Congregation of the Council in 1894 and printed at the Vatican press,
    and the author's summary of its chapter on the cult of Our Lady of
    Guadalupe (acts pp. 458–461): the apparition, «en cuya tilma se apareció
    milagrosamente pintada la Santa Imagen», «dignísima de toda fe», with
    monuments that demonstrate «la verdad histórica de este hecho
    prodigioso», and the prohibition «no sea que por causa ó de imprudencia,
    ó de temeridad ó de audacia, ó de escándalo ó de impiedad, sea reprendido
    por la suprema Autoridad de la Santa Madre Iglesia», which the author
    refers to the 1888 decree. The chapter headings were checked in the OCR
    table of contents.
  - García Ugarte 2025 (already registered), read in its PDF (PDF page =
    printed page): cap. II, pp. 138–141 (Sánchez Camacho's printed letter of
    9 May 1887 and pastoral of 31 December 1887; the bishop of Querétaro's
    proposal of 19 June 1887; «La Santa Sede no la aprobó [la renuncia],
    pero sí le envió una notificación, el 9 de julio de 1888, firmada por el
    cardenal Mónaco (Raffaele), reprendiendo su modo de obrar y de hablar en
    contra de las apariciones … (Poole, 2006: 65)»; the publication in *La
    Verdad* of 17 August 1888 and the retraction); introducción, p. 37,
    n. 9 (the provincial councils of Oaxaca 1892–1893, Mexico 1896, Durango
    1896–1897, Guadalajara 1896 and Michoacán 1897, after Martínez Ferrer).
  - Diccionario de Historia de la Iglesia en América Latina (DHIAL), article
    «Concilios provinciales en el siglo XIX»
    (https://www.dhial.org/diccionario/index.php?title=CONCILIOS_PROVINCIALES_EN_EL_SIGLO_XIX;
    sha256 7a01fee2…, 74,124 bytes), read locally as text as a lead for the
    Antequera acts (*Acta et decreta concilii Antequerensis I*, Rome, Vatican
    press, 1894) and the later councils. Not cited and not registered.
  - Searches for the Antequera acts and the 1899 Latin American Plenary
    Council's acts in Internet Archive metadata found no copy (one candidate
    item proved to be the Maynooth statutes of 1956). The Durango,
    Guadalajara and Michoacán councils were not examined.
- **Added after cold review 5** (16 December):
  - *Historia de la aparición* (1897), vol. II, the PDF already registered
    (sha256 c17a5bb6…, rechecked before use): pp. 365–367 (PDF pp.
    383–385) rendered with pdftoppm at 200 dpi and read on the images.
    p. 365 announces «las Actas del Concilio Provincial de Oaxaca
    (Antequera) y de los dos Sínodos diocesanos de Chilapa». p. 366, ll.
    8–38, and p. 367, ll. 1–2: the first diocesan synod of Chilapa, «A
    fines de Abril de 1893», under «el Ilmo. Sr. Dr. D. Ramón Ibarra y
    González»; on 24 April the clergy's procurator, Francisco Cáceres,
    reported that the fifty-five synodal priests asked «que en los actos más
    solemnes del Venerable Clero se haga con toda solemnidad la protesta de
    Fe»; «Se aprobó en el Sínodo la Protesta, y el Señor Obispo expidió el
    siguiente Decreto»; the decree, quoted with an omission marked by dots
    after «Santísima Madre», «aprobamos y sancionamos la siguiente profesión
    de Fe en la Maravillosa Aparición de la Santísima Virgen de Guadalupe,
    presentada á Nos por el Venerable Clero: y mandamos que después de
    hacerla en este Sínodo todos los Párrocos y Eclesiásticos que á él
    asisten, se haga en lo sucesivo, 1° por los niños en el día de su
    Primera Comunión; 2° por los alumnos internos de nuestro Seminario en el
    día de su ingreso y en presencia del Rector y demás alumnos; 3° por los
    ordenandos antes de recibir cualquier Orden, y 4° finalmente, por todos
    los Párrocos al tomar posesión de sus Parroquias», with its purpose
    («desagraviar al Señor … arraigaremos … esa creencia bendita,
    perfectamente comprobada, en que ciframos nuestras delicias y más firmes
    esperanzas»), cited «(Primer Sínodo Diocesano de Chilapa. Págs. 7 y
    23.)». The text of the profession is not printed. p. 367, ll. 3–11: the
    second synod, «á principios de Mayo de este año de 1895», proclaimed the
    Virgin «Soberana de la Diócesis», founded an «Apostolado de la Soberanía
    de Nuestra Señora de Guadalupe», ordered an altar to her in every parish
    lacking one, and resolved that the bishop would ask for «Regina
    Guadalupensis, ora pro nobis» in the Litany for Mexico. The synodal
    acts themselves were not sought and not read.
  - Same PDF, p. 310 (PDF p. 328), re-read at 250 dpi for the 1888 note:
    the Latin reads «Inquisitores Generales . . . . . . summopere
    reprehenderunt» and the bishop's Spanish «esta Sagrada Congregación . . . .
    han reprendido»; both omissions are the circular's. The leaf now prints
    the Latin omission as the witness's dots, not as an editorial «[…]».

## Source-library reconciliation (16 December)

The lane's first round had registered its own Spanish Holy See editions,
which duplicated records already on main. The bindings now use main's
records:

- *Mater Populi fidelis*, the *Normas* and *Lumen gentium* use main's
  `2026-12-14-vatican-es` editions. The lane's
  `spanish-vatican-web-2026-12-14` editions of those three works were
  removed.
- The Catecismo uses main's `2026-12-16-spanish-vatican-web` edition. That
  edition already held the part 3 article (nn. 2111, 2131–2132). The lane
  added the part 1 article (nn. 50–73, for n. 67) to it as a new artifact,
  refetched on 16 December with the same digest as its first-round fetch.
  The edition record itself was left unchanged: widening its title would
  change the source fingerprints that other leaves' bindings to the same
  edition depend on. The lane's `2026-12-14-spanish-vatican-web`
  Catechism edition was removed.
- *Ecclesia in America* is kept as the lane's record. Main's Spanish
  edition sits under a different work tree and is catalog-only, with no
  bytes or digest.
- The lane's other 14 December records (Pius XII 1945, John Paul II 1979,
  Benedict XVI 2011, Francis 2016, Leo XIV ×3, the 1785 *Colección*,
  Sánchez, Laso de la Vega, García Icazbalceta, O'Gorman, *Notitiae* 35)
  have no duplicate on main.

## Currentness

- 14 December 2026: Dicastery for the Doctrine of the Faith documents index
  (Spanish and English), newest entry 1 December 2026, no Guadalupe, Tepeyac,
  Juan Diego or Mexico entry; Leo XIV homily and message pages; *Mater Populi
  fidelis*.
- 16 December 2026: the same two DDF index pages refetched, bytes identical to
  the 14 December copies (SHA-256 5bd4a823… Spanish, b0c8bd0e… English).
  Leo XIV 2026 indexes of homilies, messages, letters, Angelus and speeches:
  only new item naming Guadalupe is the Angelus of 13 December 2026 (a
  request for her protection of Latin American populations hit by severe
  weather). The 12 December 2026 homily refetched: different markup,
  identical extracted text. Archdiocese of Mexico home page: HTTP 403 on both
  days. Basilica home page: «Hacia el Año Jubilar…», no decree text.
- Guadalupan jubilee year (12 October 2026 – 12 October 2027) granted
  through the Apostolic Penitentiary: known from Cardinal Aguiar Retes's
  communiqué as reported by ACI Prensa (10 September 2026); decree text not
  located. Stated in the leaf as reported, with the press citation.

## Quotation and rights

Modern Holy See texts are registered `restricted` (the Vatican portal's legal
notes establish no permission for redistribution). They are quoted only
briefly and inline in the prose, never set as block quotations: on
16 December the twelve block quotations first drafted from them (Normas
presentation, n. 12 and n. 13; Catecismo 67 and 2111; Lumen gentium 67; Pius
XII 1945; Ecclesia in America 11; Mater Populi fidelis 43 and 44; Leo XIV's
2026 homily and message) were cut to short inline quotations after the
content preflight's restricted-not-reproduced check refused them. Block
quotations are set only from the public-domain colonial and nineteenth-century
prints, the tracked Torres Amat text, and the author's own renderings from
Latin. O'Gorman's UNAM edition is quoted briefly inline under its non-profit
reproduction terms.

## Corrections made during the work

- An early working note said *Mater Populi fidelis* did not mention
  Guadalupe. It does, at nn. 43–44 (with notes 94 and 96); the leaf cites
  them.
- An early working note gave a wrong digest for the *Ecclesia in America*
  page; the record carries the digest of the bytes read (5bd6765d…).
- The Notitiae decree of 1999 is in nos. 394–395, not in the registered
  nos. 392–393 issue; a new edition record was made.
- Leo XIV's 2026 homily was preached in the Roman parish of Nuestra Señora de
  Guadalupe y San Felipe, not in Saint Peter's (the 2025 homily was).

- Second round: Arroyo's note on lost documentation is on p. 159 (not
  p. 162); Cuadriello's Cabrera passage is p. 166 and Bartolache p. 174;
  Martínez Baracs's Cantares discussion is p. 327; Laird's attribution chain
  runs through Sigüenza's claim that Fernando de Alva owned a Valeriano
  manuscript (not that Sigüenza owned it). All corrected in the leaf.

- Third round (cold review 2): the words «y del origen sobrenatural de su
  Santa Imagen», given in the second round as Leo XIII's after García
  Ugarte ch. III, are the 1897 *Historia*'s commentary; the letter says «ut
  annales referunt vestri». Florencia's paragraphs are nn. 270–272, not
  170–171. Brading's 1660–1680 dating is on Gamboa p. 548. Martínez Baracs's
  chapter is dated 2015 throughout. All corrected in the leaf and the
  records.

- Fourth round (cold review 3): the 1894 lessons are quoted in the 1897
  author's published Spanish instead of the author's own rendering of the
  Latin; *Perlibenti quidem* grants the bishops' request rather than
  thanking them; the 1998 congress phrase is ZENIT's, not González's; the
  1896 council's decrees were reviewed in Rome and put in force in 1899,
  which the leaf now reports with their text; the §90 list no longer
  suggests that Martínez Baracs examined the Escalada codex.

- Fifth round (cold review 4): the leaf's answer to its central question is
  now the same in every section. Sentences that said «la Iglesia» had not
  judged the facts, or that the event stayed «en el lugar de la tradición»,
  are limited to the Holy See and universal law, with the provincial
  exception named (§00, card, §40, §50, §70, §80). The decrees' force is
  stated as from 19 March 1899 in six named dioceses, with present force
  open (§00, card, §30, §70, §80, §90). «No obligaron fuera de ella», «en
  ninguna otra», «no los hizo ley de la Iglesia universal» and «ningún acto
  de la Santa Sede le reprocha» were removed: the last overlooked the Holy
  Office's note of 1888, now reported in §00, §30 and §70. «El más fuerte»
  became «entre los más fuertes», since Antequera's decree preceded the
  Mexican one and other councils were not examined. The decrees are quoted
  in the promulgated Latin, with the 1900 Spanish as the province's
  translation; the leaf's own voice says «recibir y venerar».

- Sixth round (cold review 5): the Chilapa synodal decree of 1893, reported
  on the same *Historia* pages as Antequera, had been left out, so «las
  excepciones conocidas son leyes particulares de dos provincias», «como ley
  de sus provincias» and «ninguno de esos actos impone … un deber de creer»
  misstated the known particular law. The decree is now reported in §70
  (table and text), §00, the card and §80, as diocesan law of a see later
  bound by the 1899 edict, known only through the 1897 report, without the
  profession's text, present force not established. §80's closing now says
  that none of these acts could make the apparition a truth of faith (CCC
  67), that the 1896 decrees say so expressly, and that the Chilapa decree
  calls the belief «perfectamente comprobada». «Fuera de las provincias de
  aquellos concilios … puede decirlo» became «Fuera de México, donde no se
  conoce ley particular sobre la aparición», and the provinces and dioceses
  whose councils or synods were not examined are sent to the bishop with
  the rest. The 1899 sees are named as in 1899, with a clause that the
  names need not designate today's dioceses (no witness on today's
  boundaries was used). The 1888 note is printed with the circular's own
  dots and weighed as an excerpt. Search narratives in the body («no se han
  podido leer», «no se ha hallado», «no se ha examinado») became statements
  of what is known; §90 keeps the limits. n. 440's «omnino prohibemus» is
  rendered «prohibimos del todo», «loqui» «hablar»; «supremam … recognitionem»
  «revisión suprema»; the 1896 declaration's temerity is said to be named in
  the decree only among the grounds of a possible reproof.

## Refused or failed fetches

AAS 82 download cut by an HTTP/2 stream reset (retried, full file matching the registered digest); one Leo XIV messages index URL
404 (found through the category index); Archdiocese of Mexico 403 (14 and 16
December); one Catechism page URL 404 (the page was reached through the index); archive.org
IIIF 404 (whole PDF downloaded instead); first download of the García
Icazbalceta PDF returned a 500 page (retried with HTTP/1.1, full file);
some archive.org requests returned 502 (retried). Second round:
jornada.com.mx, historiamexicana.colmex.mx and religionnews.com refused
automated requests (403) and were not used; Florencia's IIIF images 404.
Third round: vatican.va's Latin path for *Perlibenti quidem* 404; Internet
Archive's djvu text of *Historia de la aparición* vol. I returned 500.
Fourth round: none. Fifth round: the Google Books volumes API returned 429
(quota exceeded); the HathiTrust catalog search returned 403; the Spanish
and other-language versions of the 2006 PCLT note on vatican.va returned
404. None was used.

## Incidental exposure

None. The English counterpart's `sections/` were only word-counted; its
`publication.toml`, `format.tex` and `research/` were read as leads. No GPT
or Gemini leaf on the subject was opened. Web search was used for leads
only; search-result snippets, Wikipedia talk pages, newspaper and
devotional pages that surfaced were not quoted or relied on.
