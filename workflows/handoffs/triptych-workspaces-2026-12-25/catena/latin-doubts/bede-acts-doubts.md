# Doubts: Bede, Exposition of Acts

All 354 units were read in Latin and English. 102 are translated from the Latin (english-project.json); the other 252 keep the HCF English word for word. The first 89 of the 102 were read a second time against the Latin, sentence by sentence (four faults, three of sense and one of Scripture, mended; see `review/translation-bede.tsv`). The 258 units that still had the HCF English were then all read by a second reader against the Latin: six had a wrong phrase (2%) and are translated afresh (`2-4`, `3-8`, `8-27`, `13-11`, `13-19`, `23-6`; `review/translation-7.tsv`).

## The held work record

- `src/sources/works/bede/expositio-actuum-apostolorum` has no passages, so nothing here repeats or replaces one. Its complete English edition (`2026-sermonindex-ai`) is practically the HCF text (99.86% of its six-word runs stand in HCF), so it has the same errors as the 102 units.
- The Retractatio is a second work and needs its own record (see that lane).

## Places in doubt

- `1-1` is the part of the letter to Acca that explains the book (Luke, his reasons, the twenty-eight years). The rest of the letter is left out as dedication. The first comment proper is `1-1-2`.
- `4-22`: "inex superabilibus calumniantibus" may be "inexsuperabilis calumniantibus". The English translates what stands. The last clause ("transcendit") is hard: he seems to mean that the lame man lies short of, or passes by, the perfection of forty.
- `1-5`: "Neque enim ministerium baptizandi fuerat" lacks a word such as "de-". Read "defuerat" from his own next clause.
- `12-1`: he seems to say that Caius gave Philip and Lysanias tetrarchies; Josephus says that Agrippa received theirs. Translated as it stands.
- `17-24`: "[F. illius]" in the Latin is Migne's own note.
- `20-9-2`: "Eductus somno" stands in both of Bede's books, so it is his text and no misprint; the Clementine has "ductus somno".
- `14-6`: "Paulus autem et Barnabas morabantur in Lystris" is not in the Clementine. It belongs after 14:6 and is placed there.
- `9-29`: "ne forte" is taken as "it may be that", not as "lest".
- `7-15`: "in Arbes" (for Arbee) and `7-16` "filii Sichem": the argument turns on "son of Sichem", where the HCF had "father".
- `24-19`: he joins 24:19 to 24:18; both are given.
- `13-11`: "de tenebris oculorum mentis posse resurgere ad lucem" can be joined in two ways. "Mentis" is taken with "lucem", because Paul's own example, which he remembers, was blindness of the eyes.
- Verse numbers are Clementine: 7:55 for the opened heavens, 14:7–18 one below modern Bibles.

## Plain slips of the print, not in misprints.json

`2-22` "esum" (Jesum); `1-26` "Qui dcirco"; `2-13` "velustate"; `10-26` "selus"; `9-40` "A illa"; `9-8` "perturbatur"; `14-10` "similos"; `18-2` "tum ultuantes"; `11-25` "quaererent" (quaereret); `28-31` "ostitit", "passuris"; `4-27` "Psal. XXIV" for XLIV (kept as printed in the English); `9-29` "adjuvandos". Four units end without a stop: 7-49, 10-19, 13-52, 28-25. The Greek of this file looks sound.

## HCF English that is loose, and was kept

Nothing here says what Bede does not say. The seven units with a wrong phrase that stood in this list (`3-10`, `4-27`, `5-5`, `8-29`, `10-12`, `17-24`, `18-3`) are translated afresh.

- `4-1` ends with a clumsy sentence. `2-13` joins "of God" to "Spirit", where it belongs to "great deeds". `7-3` "the belief of the Chroniclers" is the authority of the Chronicles (of Eusebius). `8-26` "consecrated by God" is "to God".
- `4-36-2` leaves out the closing link word "Sequitur". The comment itself is complete.
- `11-18`, `13-34`, `13-47`: the English adds the number of the verse to the reference (Job 37:22, Isaiah 55:3, Acts 9:4). The places are right.
- `7-43-2`, `25-13`: "(as I said)" stands for "(ut dixi)". Correct.
- Ratios above 1.75 were all read: they are short comments with a full Douay verse, or long English words for terse Latin. Nothing is added.
