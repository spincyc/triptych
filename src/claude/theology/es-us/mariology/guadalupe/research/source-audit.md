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
| `holy-see.norms-supernatural-phenomena-2024.spanish-vatican-web-2026-12-14.official-spanish-c38e40f5` | c38e40f52c1e3619… | 2026-12-14 | restricted / restricted |
| `holy-see.mater-populi-fidelis.spanish-vatican-web-2026-12-14.official-spanish-80099130` | 800991301dcac1bf… | 2026-12-14 | restricted / restricted |
| `catholic-church.catechism.2026-12-14-spanish-vatican-web.p1s1c2a1-42948f1d` | 42948f1d3c5f1986… | 2026-12-14 | restricted / restricted |
| `catholic-church.catechism.2026-12-14-spanish-vatican-web.p3s2c1a1-9b343ced` | 9b343ced69f78e10… | 2026-12-14 | restricted / restricted |
| `second-vatican-council.lumen-gentium.spanish-vatican-web-2026-12-14.official-spanish-4a5d235a` | 4a5d235a3d63c1a2… | 2026-12-14 | restricted / restricted |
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
- **Becerra Tanco**: Colección pp. 550–552 (PDF pp. 572–574) on the images.
- **Cabrera**: Colección pp. 668–670 (PDF pp. 690–692) on the images; title
  page of the *Maravilla americana* in the djvu text. The 1756 first edition
  was not consulted and no date is asserted for it.
- **García Icazbalceta, *Carta***: Advertencia (PDF p. 14), §§ 17–20
  (pp. 7–9), § 28 (p. 13), §§ 30–31 (pp. 14–15), § 68 (pp. 39–40, PDF
  pp. 56–57) on the images; §§ 54–55 and 59 in the djvu text only.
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
  through the Apostolic Penitentiary: known from press reports found by web
  search on 14 and 16 December only; decree text not located. Stated in the
  leaf as news.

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

## Refused or failed fetches

AAS 82 download cut by an HTTP/2 stream reset (retried, full file matching the registered digest); one Leo XIV messages index URL
404 (found through the category index); Archdiocese of Mexico 403 (14 and 16
December); one Catechism page URL 404 (the page was reached through the index); archive.org
IIIF 404 (whole PDF downloaded instead); first download of the García
Icazbalceta PDF returned a 500 page (retried with HTTP/1.1, full file);
some archive.org requests returned 502 (retried).

## Incidental exposure

None. The English counterpart's `sections/` were only word-counted; its
`publication.toml`, `format.tex` and `research/` were read as leads. No GPT
or Gemini leaf on the subject was opened.
