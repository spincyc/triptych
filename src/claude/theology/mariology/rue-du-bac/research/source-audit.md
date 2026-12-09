# Rue du Bac 1830 — source audit

Provider: Anthropic Claude. Every check below was made on 2026-12-09
against the named witness (a downloaded scan or OCR text, a tracked
library text, or a fetched web page). "Read" means the passage was
retrieved and read at the stated locus; "image" means the page image
was viewed as well. No check is recorded here that did not occur.
Negative results are bounded by the searches described and can be
corrected by better evidence. Translations from French and Latin in
the publication are the edition's own; the English of *Lumen
gentium*, the CCC, the 2024 norms and *Mater Populi Fidelis* is the
Holy See's; the *Catholic Encyclopedia* is quoted in its own English;
the invocation's English is the received text of *The Raccolta*
(1910).

## Repository library first

The source library under `src/sources/` was searched before any
external search. Record searches for Aladel, miraculeuse, Ratisbonne,
Quélen and "rue du Bac" found no existing record; the official
volumes and doctrinal texts were then located by volume and title.
Found and reused: AAS 25, 39, 40 (Holy See OCR scans); ASS 11, 26,
27, 28, 37 (scans and tracked historical texts); *Decreta authentica*
vol. 3; *The Raccolta* (1910); *Catholic Encyclopedia* vol. 10 (New
Advent); *Lumen gentium*; the CCC pages for nn. 67, 970, 2111; *Mater
Populi Fidelis*; *Ineffabilis Deus* (Italian); *Indulgentiarum
doctrina* (work record); the 1877 Port-Louis rescript edition; the
2024 norms (2026-07-25 edition). Not found, and registered for this
study: Aladel's *Notice* (1835, 1842) and *La Médaille miraculeuse*
(1878); Bussierre's *Conversion* (1859); John Paul II's 1980 text; the
chapel's website (four pages); new 2026-12-09 deliveries of the 2024
norms, the *Enchiridion indulgentiarum* and CCC page P58. The
registered hashes of the reused AAS, ASS, *Decreta*, *Raccolta*, CE,
MPF, LG and CCC artifacts match the bytes read on 2026-12-09. The
*Ineffabilis Deus* page re-fetched on 2026-12-09 differs in bytes from
the registered 2026-10-26 artifact; it is no longer cited or bound.
The bull is cited from its Latin in the library's tracked OCR of *Pii
IX Pontificis Maximi Acta*, pars prima, vol. 1 (Rome, 1854), segment
`segment.pius-ix-acta.volume-01.line-00021682.1854-pius-ix-acta-volume-01-la.source-ocr`
(artifact sha256 898bc939...), found by a library search for
"Ineffabilis" and bound at the inspected state.

## The visions and the first witnesses — read

| Witness and locus | Claim served | Limit |
|---|---|---|
| Aladel, *Notice historique*, 4th ed., 20 March 1835 (Internet Archive `bub_gb_My9b_0jvs_MC`), title page, pp. 15-18 | title "généralement connue sous le nom de Médaille miraculeuse"; "Vers la fin de l'année 1830, la sœur *"; rays "symbole des grâces que Marie obtient aux hommes ... c'est la France"; promise formula; Aladel's dismissal; "six ou sept mois"; "Plusieurs semaines" then the archbishop's "aucun inconvénient ... rien d'opposé à la foi"; Vachette, end of June 1832; "en disaient assez"; cholera child | text layer; PDF page = printed + 2 |
| Montreal reprint of the 3rd ed. (Fabre, catalogued 1834; Internet Archive `cihm_32807`) | agrees on "Vers la fin de l'année 1830" | comparison only; not registered |
| Aladel, *Notice historique*, 8th ed. (Le Clere, 1842; `noticehistorique00unse_1`), avis; pp. 32-37 | 130,000 copies and seven translations; "c'est à l'Église seule ... de prononcer"; nine graces "Constaté", "sans qu'il y ait encore eu ... aucun jugement"; six first graces, "la Médaille qui guérit"; Quélen's 1836 mandement quoted; Naples; the Pope's crucifix ("On nous écrivit" applies to the gifts); Vachette 2 million / 18 million | OCR; the mandement date garbled in OCR, read from 1878 |
| *La Médaille miraculeuse* (Pillet et Dumoulin, 1878; `lamedaillemiracu00alad`), declaration and avertissement | Urban VIII declaration; "Un Prêtre de la Mission"; Aladel's reasons for brevity; the vision "prépara la définition" | OCR; offsets: biography printed = PDF - 16 |
| same, pp. 3-52 | birth, Châtillon, seminary 21 April 1830; St Vincent's heart; Eucharistic visions; Aladel's reserve (procès-verbal ms. p. 10); habit January 1831, Enghien; early 1832 visit with Étienne; 30 June, 2,000 medals; "Maintenant il faut la propager"; confraternity words (p. 24); Sister Dufès on the rosary, the dovecote, Sister Angélique, the Commune; the editors' note on error in private revelation (p. 40); 1876 confidences; Lourdes remark; death 31 December 1876; Reuilly vault; 3 January 1877 | OCR |
| same, pp. 61, 65-84 | "hâta, on peut le dire sans témérité"; three autographs "concordent parfaitement pour le fond"; corrections of style and spelling only; Aladel's notes destroyed; July narrative pp. 67-72; deposition of 16 Feb. 1836 p. 73; 27 November pp. 74-77; reconciliations pp. 77-79; December p. 80; caption and "L'M et les deux cœurs" p. 81; stars p. 76; serpent and statue p. 82; Letaille p. 83 | OCR; images for pp. 69, 76 |
| same, pp. 85-111 | "autorisation formelle"; design choice; "approbation verbale"; inquiry 16 Feb. 1836, Quentin, 19 sessions; the two customs; five proofs; "ne peut venir que d'une source divine"; "ne prononça point de jugement ... 1839 ... croyances privées"; promoter on the IC movement (p. 101); 1838 rescript, 1839 mandement, litany invocation, other bishops | OCR; image for p. 97 |
| English translation of 1878 (Philadelphia: Kilner, 1880; `themiraculousmed00aladuoft`; Project Gutenberg 44231); Crapez, *Venerable Sister Catherine Laboure* (1920; `venerablesisterc00crapuoft`); "The Manifestation of the Miraculous Medal" (Project Gutenberg 38966); English Bussierre (`theconversionofm00bussuoft`) | orientation only | not cited; not registered |
| Bussierre, *Conversion* (Bray, 1859; `conversiondemma00bussgoog`), pp. [v]-ix, 16-18, 25-29, 75-76 | decree of 3 June 1842 (Patrizi, Anivitti, nine witnesses, Trent sess. 25, operative sentence, Tobit 12:7, "Concordat cum originali"); medal and Memorare; 20 January; "JE L'AI VUE" at the Gesù; Ratisbonne's words; abjuration 31 January | title page PDF 9; printed = PDF - 6 in the narrative |

Not obtained: Catherine's autographs; the Laurentin-Roche critical
edition (1976); the manuscript procès-verbal of 1836 and the
promoter's report; independent printings of Quélen's 1836 and 1839
mandements.

## Acts of the Holy See — read

| Source and locus | Claim served | Limit |
|---|---|---|
| *Decreta authentica* vol. 3 (Rome, 1900), no. 3419, p. 79 | 1877 dubia and answers, quoted in Latin | image of p. 79; p. 78 ends inside no. 3418 |
| ASS 11 (1878), pp. 512-514 (tracked text) | Port-Louis version; "neque reprobatas vel damnatas"; attestation 11 Dec. 1878 | OCR text |
| *Decreta authentica* vol. 3, no. 3810, pp. 253-254 | 1893 catalogue: "Manifestationis B. M. V. Immaculatae, a sacro numismate" among secondary feasts "pro aliquibus locis" | OCR and image |
| ASS 28, pp. 442-443 | 1895 rite of blessing and imposition | OCR |
| ASS 37, pp. 11-12, 468 | 1904 brief; 1904 transfer rescript and note (double II class for the C.M.) | OCR |
| *The Raccolta* (1910), nos. 249 (p. 230), 255 (p. 234) | invocation English; Leo XIII 15 March 1884; Pius X 6 June 1904 | PDF text |
| AAS 25, pp. 161-163, 217-219, 367-371 | miracles decree; de tuto 1933 (unqualified narration; preparation of the definition "inter cetera"); brief of 28 May 1933 ("ut fertur"; burial; relics; Office and Mass grantees; Children of Mary badge) | OCR |
| AAS 39, pp. 37-38, 112-113, 377-380, 414-418 | de tuto 1946 ("ut ferunt"; "vel ante dogmaticam definitionem"); consistory of 1947 (pp. 112-113, not used); formula and homily ("ut traditur"; trembling hands); address of 28 July | OCR |
| AAS 40, pp. 124, 130 | 1948 elogium | OCR |
| John Paul II, 31 May 1980, French (Holy See website) | prayer text; rays passage | two fetches byte-identical |

## Doctrine and current law — read

LG 60, 62 (Holy See English); CCC 67, 969-970, 1667-1676, 2111 (Holy See
English pages); *Mater Populi Fidelis* nn. 53-55, 67-69 (no mention of
the medal, apparitions or Labouré in a literal search of the page
text); DDF norms of 17 May 2024, nn. 11-13, 17-23, art. 27 (two fetches
byte-identical); *Enchiridion indulgentiarum*, 4th ed., norms 15-16,
concessions 1 and 14, invocations appendix and note 3, and the
*Indulgentiarum doctrina* appendix (norms 4, 14, 17, final
dispositions) (two fetches byte-identical); *Ineffabilis Deus*,
Italian, Holy See website: literal search for "medaglia",
"apparizion", "Labouré", "1830" returned nothing; the passages on the
petitions to Gregory XVI and Pius IX and on the encyclical of 2
February 1849 were read. *Ineffabilis Deus*, Latin, *Pii IX Pontificis
Maximi Acta* vol. 1 (1854), pp. 597-618 in the uncorrected OCR: the
requests (p. 613), the encyclical of 1849 (p. 614) and the definition
(p. 616, "esse a Deo revelatam, atque idcirco ab omnibus fidelibus
firmiter constanterque eredendam" in the OCR, read as *credendam*)
were read; searches of the segment for "numism", "Catharin",
"apparit" and "Parisi" returned nothing.

## Searches with negative or partial results

- **The 1894 feast decrees (23 July, 7 September):** literal searches
  for "numismat", "Manifestationis" and "Medaglia" in the tracked
  historical texts of ASS 26 (1893-1894), 27 (1894-1895) and 28
  (1895-1896) found only the 1895 blessing; *Decreta authentica* vol.
  3 has only the 1893 catalogue entry. OCR and line-bound limits apply.
  Reported from the *Catholic Encyclopedia*.
- **The 1847 rescript:** not located as a document; known from AAS 39
  p. 415 and the *Catholic Encyclopedia*.
- **DDF:** the Dicastery's documents index (English, French and
  Italian lists at doctrinafidei.va) contains no entry for the rue du
  Bac, the medal or Catherine Labouré.
- **Archdiocese of Paris:** the diocesan site's search URL returned its
  home page; the site lists the chapel among places of worship. A web
  search for an archdiocesan judgment on the visions found none; it
  surfaced a diocesan article ("La médaille miraculeuse, « un concentré
  de l'Évangile »") that is not an act and was not used, and a
  secondary statement (Aleteia, 2020) that Leo XIII "recognized" the
  apparitions in 1894. That statement cites no act; after the cold
  review (CR-020) it is not used in the publication and stays here as
  an unverified lead.
- **The body:** no record of the 1933 recognition of the remains was
  located; the 1933 brief and the chapel's pages make no statement
  about incorruption.
- **Current calendar and Martyrology:** the current rank of the 27
  November feast in the Vincentian proper calendars, of St Catherine's
  memory, and her current Martyrology entry were not verified.

## Chapel website (Chapelle Notre-Dame de la Médaille Miraculeuse)

Pages read: "Les manifestations de la Vierge Marie", "La Médaille
Miraculeuse", "La Chapelle", "Sainte Catherine Labouré", home page, and
"Visite du pape Léon XIV en France" (26 September 2026: the chapel
team took part in the papal visit to France; no visit to the chapel
and no act are reported). A second fetch the same day differed only in
the opening-hours widget on two pages. Used at the level of the
community's own account.

## Cold-review remediation checks (2026-12-09)

Each repaired claim was read again at its witness on 2026-12-09.

| Finding | Witness and locus | Result |
|---|---|---|
| CR-001 | *La Médaille miraculeuse* (1878), p. 73; p. 16 | "M. Aladel rapporta ce fait au promoteur du diocèse : nous le trouvons inséré au procès-verbal d'enquête sous la date du 16 février 1836". No oath is recorded; "sworn" and "under oath" removed. |
| CR-002 | Bussierre (1859), p. 18 | "la pieuse invocation de saint Bernard : Memorare"; the label is now Bussierre's. Ratisbonne is asked to copy it out (p. 18). |
| CR-003 | CCC nn. 1667-1676 (page P58) | "medals" occurs once, in n. 1674; n. 1671 puts blessings of objects first among sacramentals. |
| CR-011 | Aladel, *Notice* (1842), pp. 34-35; 1878, pp. 88-89 | 1842 ends the quotation "O Marie, conçue sans péché, etc." and prints "Médaille"; 1878 gives the invocation in full. The box now prints the 1842 text. |
| CR-012 | LG 60-62 (Holy See English); CCC 968-970 (page P2C) | LG quotations verified; CCC 969 carries the intercession and titles, 970 the "in no way obscures" and "superabundance" sentences; the note now reads "compare CCC nn. 969-970". |
| CR-013 | *Enchiridion indulgentiarum* (1999), Latin | Concession 1 in the alphabetical list is *Actus consecrationis familiarum*; the grant for a pious invocation is general concession I; concession 14 is *Obiectorum pietatis usus*. |
| CR-014 | ASS 37, p. 468 | The rescript records the petition ("a Sacerdotibus ipsiusmet Congregationis ac Puellis a Caritate recolendum") and grants the transfer; the double of the second class is in the editors' note marked "(N. R.)". |
| CR-015 | 1878, pp. 80-81 | "Une voix se fit entendre au fond de mon cœur, qui me dit : « Ces rayons sont le symbole des grâces que la sainte Vierge obtient aux personnes qui les lui demandent. »" The caption request is the editors' report ("selon sa recommandation"). |
| CR-016 | AAS 25, pp. 218 and 369; AAS 39, p. 38 | 1933 decree de tuto and brief: "quadraginta sex"; 1946 decree: "septem supra quadraginta". |
| CR-017 | AAS 39, p. 415 and note 2 | Note 2 cites *Acta Apostolica in gratiam Congregationis Missionis*, Parisiis 1876, pp. 253-254. Searches: Internet Archive advanced search (title and full-text queries for "acta apostolica" with "missionis" or "lazaristes") returned nothing; web searches found a catalogue entry "Acta Apostolica CM" (1876) in DePaul University's Vincentian repository (via.library.depaul.edu, cm_construles/33), whose PDF link returned an automated browser challenge and then HTTP 403, so it was not obtained; no HathiTrust, Google Books or Gallica copy was found. Not registered. |
| CR-018 | *Catholic Encyclopedia* (1911), "Miraculous Medal" | "This fact has received ecclesiastical sanction, and is recorded in the office of the feast of the Miraculous Medal." The Office was not obtained. |
| CR-019 | 1878, pp. 75, 77-78 | Globe offered to Our Lord before the rings (p. 75); editors: "en qualité d'avocate et de mère", "Après ce premier acte sublime d'intercession ... ses mains se trouvent tout à coup chargées de grâces" (p. 77). |
| CR-021 | *Calendarium Romanum generale*, *Missale Romanum* 2002 (registered restricted artifact sha256 0b458944...; re-acquired from its recorded source URL on 2026-12-09, bytes identical), artifact pp. 80-81 | 27 November: no celebration; 31 December: "S. Silvestri I, papae"; no entry for St Catherine Labouré. Universal additions in the library (2011, 2014, 2018, 2019, 2020, 2021, 2025) name other celebrations. The Vincentian proper calendars and the current Martyrology were not obtained. |
| CR-005 | *Ineffabilis Deus*, Italian (re-fetch of 2026-12-09); *Codex Iuris Canonici*, can. 750 (Liber III page re-fetched 2026-12-09, bytes identical to the registered artifact sha256 9184880a...) | Definition: "è stata rivelata da Dio e perciò si deve credere fermamente e inviolabilmente da tutti i fedeli"; can. 750 § 1: "Fide divina et catholica ea omnia credenda sunt ... quae ... ut divinitus revelata proponuntur sive ab Ecclesiae magisterio sollemni". |
| CR-007 | AAS 25, p. 371; chapel pages | The incorruption report had no named witness; it is removed from the body and the status dossier. |

## Second cold-review remediation checks (2026-12-09)

Each repaired or added claim was read again at its witness on
2026-12-09.

| Finding | Witness and locus | Result |
|---|---|---|
| CR2-002 | *Pii IX Pontificis Maximi Acta*, pars prima, vol. 1 (Rome, 1854), library OCR, pp. 613-614, 616 | Definition: "declaramus, pronunciamus et definimus, doctrinam ... esse a Deo revelatam, atque idcirco ab omnibus fidelibus firmiter constanterque [OCR "eredendam"] credendam", translated "has been revealed by God and is therefore to be firmly and constantly believed by all the faithful". The requests "ab antiquis temporibus", renewed to Gregory XVI and Pius IX "tum ab Episcopis, tum a Clero saeculari, tum a Religiosis Familiis, ac summis Principibus et fidelibus populis" (p. 613), and the encyclical "die 2 Februarii anno 1849 Caietae datas" (p. 614) agree with section 80. The Claude *Immaculate Conception* monograph's rendering of this one sentence ("should firmly and constantly be believed by all the faithful") was compared and is not contradicted. |
| CR2-003 | *La Médaille miraculeuse* (1878), p. 76; Aladel, *Notice* (1835), p. 16 | "les personnes qui la porteront indulgenciée recevront de grandes grâces, surtout en la portant au cou ; les grâces seront abondantes pour les personnes qui auront confiance". 1835: "les personnes qui la porteront indulgenciée et qui feront avec piété cette courte prière, jouiront d'une protection toute spéciale de la Mère de Dieu"; the earlier "blessed" was not in the witness and is replaced by "indulgenced". |
| CR2-004 | 1878, p. 78 | "répondit qu'il ne restait plus que des rayons; et quand la sainte Vierge parle du globe elle désigne celui qui est sous ses pieds ... Ainsi l'on peut penser et dire que l'apparition décrite par sœur Catherine et celle rapportée par M. Aladel concordent parfaitement ensemble." Only the answer on the rays is given to Catherine. |
| CR2-005 | 1878, pp. 80-81 | The December vision is the editors' narrative ("En effet, dans le courant de décembre, elle eut une nouvelle apparition, exactement semblable à celle du 27 novembre, et au même moment pendant l'oraison du soir"; "précisément à la place que sa statue occupe aujourd'hui"; "au jugement de la sœur"). "Elle termine son récit par ces mots : « Vous dire ce que j'ai appris au moment où la sainte Vierge offrait le globe à Notre-Seigneur, cela est impossible à rendre... comme aussi ce que j'ai éprouvé pendant que j'étais occupée à la contempler! Une voix se fit entendre ..." "Puis, contre son habitude, il lui échappe une exclamation de joie". |
| CR2-009 | AAS 25, pp. 218, 368; AAS 39, pp. 37, 378 (homily) | 1933 decree: "mira eiusdem B. M. V. Immaculatae dignata est apparitione" (Catherine is the subject; rendered "was favoured with a wondrous apparition", correcting "the Virgin deigned to appear" in 60 and the 85 table); 1933 brief "ut fertur"; 1946 decree "apparitiones, ut ferunt"; 1947 homily "ut traditur". |
| CR2-012 | 1878, pp. 6-8 and 35; AAS 25, p. 368; Bussierre (1859), pp. 21-22, 27, 117-119 | Dream at Fain, "dont le récit resta toujours gravé dans la mémoire de sa chère sœur, qui l'a raconté"; "Ma fille, c'est bien de soigner les malades; vous me fuyez maintenant, mais un jour vous serez heureuse de venir à moi. Dieu a des desseins sur vous, ne l'oubliez pas"; the curé of Châtillon, "ce vieillard est saint Vincent"; the portrait in the parlour. The bouquet: "La supérieure d'Enghien raconte ... se cassa le poignet ... « Ah ! ma sœur, répondit-elle tranquillement, je tiens mon bouquet; tous les ans la sainte Vierge m'en envoie un de cette façon. »" Brief: "post genetricis mortem vix novennis Beatissimae Deiparae uti filiam sese commisit"; two years "apud amitam". Bussierre: dinner at the Palazzo Borghese on Sunday 16 January, "Ayez confiance ... s'il dit le Memorare, vous le tenez, lui et bien d'autres encore"; death "presque subitement le soir à onze heures" on 17 January; "Oh ! comme ce Monsieur a prié pour moi !" (p. 27); Ratisbonne: "Je savais d'une manière certaine que M. de Laferronnays avait prié pour moi, mais je ne saurais dire comment je l'ai su" (pp. 118-119). |

## Third cold-review remediation checks (2026-12-09)

Each repaired claim was read again at its witness on 2026-12-09, in the
OCR text layers.

| Finding | Witness and locus | Result |
|---|---|---|
| CR3-001 (audit) | *La Médaille miraculeuse* (1878), pp. 10-14, 66-82 | Every Catherine quotation was checked for person. Her own first person: pp. 11-12 (St Vincent's heart), 13 ("Excepté, dit-elle, lorsque j'eus un doute"), 14 (Trinity Sunday), 69-72 from "En ce moment, dit-elle, je sentis", 74-76 ("le récit écrit de la main de la sœur"), 81 (closing words). Editors' third person: pp. 13 (the Blessed Sacrament summary), 67-69 (the July night to the sister's kneeling, with "ce qui, dit-elle, lui rappelait la messe de minuit"), 70-71 ("une lumière intérieure lui indiqua distinctement quarante ans"), 75 note (three rings to a finger), 76-77 (stones in shadow, from other notes), 79 (the white "comme celui de l'aurore"), 80-81 (December), 81 (the third telling), 82 (the serpent and the statue). The study now quotes her first person only from the first group. |
| CR3-002 | AAS 25 (1933), p. 218; AAS 39 (1947), p. 414; ASS 28, pp. 442-443 | "Numisma hoc ... innumeras omne genus gratias et miracula largissime etiamnum effundit"; "un déluge de petites médailles, porteuses de toutes les miséricordes spirituelles et corporelles de l'Immaculée"; the 1895 rite "quae a Deo suppliciter postulaveris tibi misericorditer impetret" and its heading "Recens Benedictio a S. R. C. permissa". |
| CR3-004 | 1878, p. 73 | Deposition: "ayant comme des diamants en ses deux mains d'où tombaient des faisceaux de rayons lumineux sur la terre"; no globe in the hands, no posture given. |
| CR3-006 | Aladel, *Notice* (1835), pp. 18-19 | "très peu de momens après elle se trouva tout à fait guérie", in the chapter on the medal's origin; the *traits* follow. |
| CR3-007 | 1878, pp. 70, 43-44 | "Il y aura des victimes dans d'autres communautés"; "Il n'y aura pas besoin de corbillard pour mon enterrement. — Oh! par exemple ... — Mais comment fera-t-on? — On me mettra dans la chapelle de Reuilly." |
| CR3-008 | DDF norms (2024), n. 13 | "Even when a Nihil obstat is granted for canonization processes, this does not imply a declaration of authenticity regarding any supernatural phenomena present in a person's life", with the decree on St Gemma Galgani. |
| CR3-013 | 1878, p. 49 | Sister Dufès: "au son de la cloche de quatre heures du matin, je crus entendre résonner à mon oreille ces mots : « Le caveau est sous la chapelle de Reuilly. »" |

## Fourth cold-review remediation checks (2026-12-09)

Each repaired claim was read again at its witness on 2026-12-09, in the
text layers.

| Finding | Witness and locus | Result |
|---|---|---|
| CR4-001 | John Paul II, 31 May 1980, French (Holy See website, titled "Discours") | Opens "Je vous salue, Marie, pleine de grâce ... Amen.", then "O Marie, conçue sans péché, priez pour nous qui avons recours à vous.", then "Telle est la prière que tu as inspirée, ô Marie, à sainte Catherine Labouré, en ce lieu même". |
| CR4-002 | *Catholic Encyclopedia*, "Miraculous Medal" (1911) | "On 23 July, 1894, Pope Leo XIII, after a careful examination of all the facts by the Sacred Congregation of Rites, instituted a feast". The article's only "approval" is Quélen's of 1832; it says the conversion "has received ecclesiastical sanction". |
| CR4-003 | 1878, p. 77 | "figurent les grâces que l'on oublie de demander à Marie". |
| CR4-004 | 1878, p. 40, note 1 | Four ways of error: "se tromper en comprenant mal ... être dupes des illusions du démon ... mêler, sans le vouloir, leurs propres idées ... rendre d'une manière inexacte". |
| CR4-005 | 1878, declaration; p. 101; *Decreta* no. 3419 | "n'ont dans notre intention qu'une valeur purement historique"; "le mouvement qui portait les cœurs vers le culte de la Vierge Immaculée"; "iuxta traditionem quam ferunt" (rendered "the tradition they bear"). |
| CR4-008 | 1878, pp. 97-98 | "une statue de l'Immaculée-Conception, selon le modèle montré à la sœur. La statue fut coulée en bronze sous ses yeux, et lui-même voulut mettre la main à l'opération"; at the first solemn octave in the diocese, 1839, "exposée à Notre-Dame, sur un trône entouré de fleurs, à la vénération des fidèles". |
| CR4-009 | 1878, pp. 12, 68, 74; *Decreta* vol. 3, pp. 78-79 | "blanc, couleur de chair"; "l'intérieur de la chapelle tout illuminé"; "O Marie, conçue sans péché" (no circumflex); no. 3419 stands wholly on p. 79. |
| CR4-011 | 1878, pp. 103, 109 | the 1838 request "d'ajouter à la préface Et te in Immaculata Conceptione"; the litany invocation "Regina sine labe concepta, ora pro nobis". |

## Fifth cold-review remediation checks (2026-12-09)

| Finding | Witness and locus | Result |
|---|---|---|
| CR5-003, CR5-004 | *Mater Populi Fidelis*, nn. 45, 55, 68 (Holy See English) | n. 45: "She is also frequently portrayed or imagined as a fountain from which all grace flows", "we cannot think that this mystery depends on a “passage” through Mary’s hands"; n. 55: "one should avoid any description that would suggest a Neoplatonic-like outpouring of grace by stages"; n. 68: "all the aids — even material — that the Lord may grant us when he heeds his Mother’s intercession". |
| CR5-005 | *La Médaille miraculeuse* (1878), pp. 14-15, 70 | p. 70: "Un moment viendra où le danger sera grand; on croira tout perdu; là je serai avec vous, ayez confiance; vous reconnaîtrez ma visite, la protection de Dieu et celle de saint Vincent sur les deux communautés", between "les grands et les petits" and "des victimes dans d'autres communautés"; pp. 14-15: "les deux Compagnies n'avaient rien à redouter de cette tourmente, qu'elles ne périraient pas"; the bishop's refuge at Saint-Lazare; Salhorgne's news of Mgr Frayssinous, "évêque d'Hermopolis et ministre des cultes sous Charles X". |

## Sixth cold-review remediation checks (2026-12-09)

| Finding | Witness and locus | Result |
|---|---|---|
| CR6-002 | *Mater Populi Fidelis*, n. 45 | "If one considers the fact that the Trinitarian indwelling (uncreated grace) and our participation in the divine life (created grace) are inseparable, we cannot think that this mystery depends on a “passage” through Mary’s hands." |
| CR6-003, CR6-004 | ASS 37, pp. 11, 468 | p. 11: "Augustino Veneziani, altero a Procuratore Generali Congregationis Missionis"; p. 468: "Augustinus Veneziani, Procurator generalis", the petition for the feast of 27 November and the transfer to the 28th. The rescript does not mention 1894. |
| CR6-005 to CR6-008 | *La Médaille miraculeuse* (1878), pp. 12-13, 16, 19-20, 68-69, 80, 96 | "couleur vermeille ... par la médiation de Marie, que ses deux familles ne périraient pas"; "il affectait de faire peu d'attention"; "il est mon serviteur, il craindrait de me déplaire"; "une robe blanche un peu jaune avec un voile bleu, rappelaient la représentation de sainte Anne ... Cependant ce n'était pas le même visage"; "pendant l'oraison du soir"; "par la crainte de déplaire à la très-sainte Vierge, et sur le conseil de ses supérieurs". |
| CR6-010 | *Pii IX Pontificis Maximi Acta*, pars I, vol. 1, p. 616 (tracked OCR) | "in primo istanti [instanti] suae Conceptionis fuisse singulari omnipotentis Dei gratia et privilegio, intuitu meritorum Christi lesu [Iesu] Salvatoris humani generis, ab omni originalis culpae labe praeservatam immunem"; OCR slips normalized in the note. |

## Seventh cold-review remediation checks (2026-12-09)

| Finding | Witness and locus | Result |
|---|---|---|
| CR7-001 | AAS 39, pp. 378-379 | "almam Dei Matrem cernere se humili puellae, ut traditur, conspiciendam dare" (p. 378); "Quamvis tamen supernis visionibus non semel dignata esset" (p. 379). |
| CR7-002 | *La Médaille miraculeuse* (1878), p. 76 | The globe sentence is the voice "au fond du cœur"; the rays sentence follows "Et la sainte Vierge ajouta". |
| CR7-003, CR7-004 | Bussierre (1859), pp. v-vi, 31 note | "anno viginti octo"; "M. Ratisbonne est né en 1814, le premier du mois de mai"; Patrizi "in alma Urbe vicario generali, romanaeque curiae eiusque districtus judice ordinario". |
| CR7-005 | 1878, p. 40, note 1 | "les prédictions sont assez souvent conditionnelles, et que leur accomplissement dépend de la manière dont les conditions sont remplies. Aussi l'Église, lorsqu'elle approuve les révélations privées, ne fait autre chose que déclarer, qu'après un mûr examen, on peut les publier pour l'édification des fidèles et qu'elles s'appuient sur des preuves assez solides pour qu'on les croie pieusement." |
| CR7-006 | 1878, pp. 29-30; AAS 25, p. 161 | Her last superior's account: "Moi, favorisée, ma sœur, mais je n'ai été qu'un instrument; ce n'est pas pour moi que la sainte Vierge m'a apparu; je ne savais rien, pas même écrire; c'est dans la communauté que j'ai appris ce que je sais, et c'est pour cela que la sainte Vierge m'a choisie, afin qu'on ne puisse pas douter"; decree on miracles: "cui promovendae instrumentum Immaculata Virgo Catharinam adhibere dignata est". |
| CR7-007 | AAS 25, pp. 368-369 | "quae virgineo pede serpentis caput protereret, manibusque extensis subiectum terrae orbem radiis illustraret"; the invocation round; "sanctum Mariae nomen, eminente supra Crucis signo, duobus inferius adiectis cordibus, altero obsito spinis, altero ense transfosso". |

## Ninth cold-review remediation checks (2026-12-09)

| Finding | Witness and locus | Result |
|---|---|---|
| CR9-001 | Aladel, *Notice historique*, 4th ed. (1835), avant-propos, pp. vii-x (PDF pp. 9-12; roman pages located by the arabic offset, PDF = printed + 2) | "il établit Marie dispensatrice du prix de cette rédemption"; "cette surabondance de faveurs qu'elle y répand à pleines mains, sous le symbole de rayons lumineux et vivifians"; "il ne descend pas du Ciel sur la terre une seule grâce, qu'elle ne passe par les mains de Marie; conséquence, dit le B. Liguori, devenue le sentiment commun des théologiens et des docteurs"; "la première règle fondamentale de la dévotion à Marie, c'est qu'elle doit se rapporter à Dieu, de qui elle tient tout ce qu'elle est". The narrative "Origine de la Médaille" begins at p. 15. |
| CR9-002 | Same, avis on the fourth edition, p. v; 8th ed. (1842), avis | 1835: "imprimée, pour la première fois, au mois d'août 1834, à cinq mille exemplaires; pour la seconde fois, au mois d'octobre, à dix mille ...; et pour la troisième fois, au mois de novembre, à trente-cinq mille ..., est déjà épuisée". 1842: "depuis la fin de 1834, époque où nous publiâmes pour la première fois la Notice". |

## Final repair checks (2026-12-09)

| Finding | Witness and locus | Result |
|---|---|---|
| CR10-003 | *La Médaille miraculeuse* (1878), p. 12 | "Une voix intérieure lui dit : « Le cœur de saint Vincent est profondément affligé des grands malheurs qui vont fondre sur la France. »" |
| CR10-004 | Same, p. 43 | "(Nous appelons de ce nom la maison de Providence, séparée de l'hospice d'Enghien par un vaste jardin ...) « Comment, dit la compagne, à Reuilly? mais vous n'en aurez pas le courage, et vous aimez tant votre Enghien, que vous n'avez jamais quitté! »" |
| Noted points | Same, pp. 3, 11 note, 60-61; avertissement, p. v; AAS 25, p. 368 | "avant qu'elle eût accompli sa huitième année" (p. 3) beside the brief's "vix novennis"; the address "rue du Bac, 140" (avertissement and p. 11 note); "cette prière répétée à l'infini par toutes les bouches" begins on p. 60, "hâta ... sans témérité" on p. 61. |
