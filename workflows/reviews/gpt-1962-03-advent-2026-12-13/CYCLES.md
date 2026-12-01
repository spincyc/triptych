# Third Sunday of Advent, 13 December 2026

The GPT study, concise companion and homily follow the 1962 Roman Missal.
The dated version 20 proper-study run is `ee78737ed037f9e7`.

## Calendar and sources

The Third Sunday of Advent and St Lucy fall on the same date in 2026. The
Missal ranks the Sunday first class and the saint third class. The Sunday
has the Creed and the Preface of the Holy Trinity. The [context record](../../../src/gpt/liturgy/roman-rite/1962/propers/temporal/03-third-sunday-of-advent/research/context.md)
locates all eleven appointments and distinguishes the directions for Sunday
from the ferial use of the same formulary.

The Missal prints Psalm 84:2 above the Offertory, but the sung petition
continues into the first clause of verse 3. The calendar check caught an
initial encoding that assigned the second verse to the printed heading.
The calendar now separates the printed citation from the additional
biblical locus. The study records the exact endpoint of the chant. The
revised chronology and calendar checks passed.

The [source record](../../../src/gpt/liturgy/roman-rite/1962/propers/temporal/03-third-sunday-of-advent/research/source-dispositions.toml)
reconciled 61 bindings. Seventeen distinct passages were admitted for
reuse. Thirteen further candidates have recorded checks remaining.
The first research preflight accepted the strict source-reader projection
and returned the evidence dependency list because it included project
guidance outside the source tree.
The revision removed those two guidance paths and refreshed the publication
and source-family inventories. The second research preflight accepted the
evidence dependencies and reproduced the strict source-reader projection.

## Independent research review

The first reviewer checked all eleven appointments against the Vatican,
Pustet and Lasance images and returned four findings. The Communion
addresses the fainthearted directly in the 1962 Mass, while the older
Pustet reading instructs someone to speak to them. Justin and Irenaeus
also quote Isaiah in the first person. The reviewer requested that the
study name the biblical witnesses against which its pronoun comparison
holds. The other findings concerned the evidence for St Anthony of Padua's
standing, the page break and additional directions in Guéranger's treatment
of the Mass, and the translation credit on the Advent volume's title page.
The revision collated the 1962 vocative against Guéranger and Lasance
and qualified the comparison with the Clementine and Douay wording.
Pius XII’s apostolic letter of 16 January 1946 documents Anthony's
canonization and declaration as a Doctor of the Church. The review of
Guéranger now locates the chants on both sides of the page break.
The title page identifies Laurence Shepherd as translator. The proposed
English Catena excerpt remains deferred because the available source
record would present the English as the original language.

The second reviewer found the eleven appointments and both readings
supported, and identified one additional source issue. The bound edition
of Augustine’s *City of God* identifies Marcus Dods as translator of
Book X. The record for chapter 6 had treated his identity as unresolved.
The revised dossier compares the English witnesses with Hoffmann’s Latin
and identifies Augustine’s use of Romans 12:1–6a. Source registration
admitted the complete Book X passage and linked it to those verses.
At this point the dossier held 66 bindings and 18 admitted passages.
The third reviewer accepted the research and noted that Lasance's older
handmissal calls this a Sunday of the second class. The 1962 Missal assigns
the first class.

## The expansive study

The first manuscript set the eleven appointments in Latin and English and
developed two readings of the Mass. It compiled to 22 letter-size pages.
Its first reviewer returned the concluding comparison for confusing Christ,
who stands before the hearers, with the Father who gives his Son. The
review also asked for the actions behind Gregory's interpretation of the
sandal, Bellarmine’s particular reason for the psalmist’s past tense, the
difference between Anthony’s and Chrysostom’s treatment of moderation,
clearer commentary, and the scope and source pointers in the appendix.

The second reviewer accepted the revised study. The Father’s gift of
the Son, Gregory’s account of the kinsman and the shoe, and the authors’
respective arguments are now distinct. An advisory identifies Bellarmine’s
reading of the blessed land as the whole earth. The revised study compiled
to 23 pages.

## The concise study

The first concise manuscript ran to ten pages. The print proof placed the
inventory and four senses on page 1, the complete chronology on page 2,
the movement of the Mass on pages 3–4 and the commentary on page 5.

The first concise reviewer asked who gives account in Chrysostom’s reading
of Philippians 4:5–6. Chrysostom directs the injured Christian’s attention
to the account his opponents will give. Paul’s Epistle itself speaks of
the Lord's nearness and of prayer. The reviewer also returned the contrast
between the Communion and Isaiah, which needed to name the biblical
witnesses whose wording differed, and advised naming Paul as the man with
whom the women in Philippians 4:3 laboured.
The second reviewer accepted the corrected comparison and retained one
advisory about the transition from the Epistle to the Gradual.

## The homily

*Drawing Near to the Judge* follows John’s witness and the Communion
antiphon. The first reviewer corrected what the sermon said John knew
from the sign of the Spirit and what he was remembering when the envoys
came. The evangelist gives John's testimony about the sign on the next
day. The reviewer also identified a repetition in the account of the
Philippians hearing Paul's letter.
The revised homily has 995 spoken words, about ten minutes at 100 words
per minute. The second reader accepted it and noted that the evangelist
leaves the audience of the next day's testimony unnamed, and that Paul
records his request for help in Philippians without recording its outcome.

## Web and print editions

The web reviewer compared the full study’s 189 authored section lines with
the rendered article, followed all 103 internal links, and checked the 46
source notes, bilingual appointments, both tables and four senses in each
reading. Ten external links responded. Project Gutenberg returned a
maintenance page for the citation to the Douay-Rheims Bible. The reviewer
accepted the article at iteration 0. A fresh conversion reproduced its
Markdown digest, `9670501d217b4f64e419551d36cebc5d5efd430dffc607cb49155dfce01e3768`.

The installation linked the three editions from temporal entry 03 in the
Traditional Latin Mass library. Each has an individual source-release
record. The converter passed its fidelity checks for all three.
The pinned native print compiler completed two passes per edition. The
full study has 23 pages, the concise study ten and the homily three.

## Acceptance

The full browser-data build reproduced all 13 products in two independent
builds and verified 31,616 files. The final program gate checked the three
edition identities, source release bindings, catalog and reader links, and
current web conversions. The dated workflow reached `ACCEPTED`.

## Integration with the published Missal reader

The accepted sources were merged with main at `c75d203a36`. The merged
history assigned a later revision time to the full and concise studies.
An independent comparison reproduced every reader and found that single
line changed in each study. The homily was byte-identical. All 103 internal
links in the full study and all 56 in the concise edition resolved. The
homily has no internal links.

The [integration comparison](READERS-INTEGRATION.json) records the old
and new reader and PDF hashes. In a 72 dpi comparison of all 36 printed
pages, the only changed pixels fell within the time on the final page of
each study. The [print receipts](NATIVE-PRINT/summary.json) correspond
to the merged sources.

Four corpus-wide examples for `scripture-chronology coverage` print
different totals from those in the CLI help. All four commands returned
identical output and exit codes on the incoming main revision
`3b7a42cb11` and the merged revision. Both of this proper’s chronology
records passed their currentness checks.

The [independent research check](RESEARCH-INTEGRATION.json) compared the
accepted research against the merged revision, including 1,833 distinct
file hashes on each side. It verified all 66 bindings, 69 dispositions
and 12 chronology citation identifiers and consulted the Missal images
and the four principal commentary witnesses. The merged source projection
passed its strict comparison over 20,343 files. The earlier handmissal’s
rank remains a historical qualification in the study.
