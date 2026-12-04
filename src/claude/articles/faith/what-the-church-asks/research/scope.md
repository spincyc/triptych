# Scope: What the Church Asks

## Publication

- Leaf: `articles/faith/what-the-church-asks` (provider `claude`).
- Profiles: `guidance/articles.md` for the argument;
  `guidance/liturgy/roman-1962-propers.md` for claims about the Missal's text.
- Catalog: a Claude row is needed in `library/faith.md`.
- Written 2026-12-03 without reading any other provider's files.

## Question

What does the Church ask God for in the Collects, Secrets and Postcommunions of
the 1962 Missal across the whole year, how does she ask, and what does that
teach about prayer?

## Claims, in the article's order

1. Augustine told Proba (Letter 130) that holy prayers ask for nothing outside
   the Lord's Prayer. The Missal's prayers, read together, bear this out.
2. The prayers never say "I". They go to the Father through the Son, and they
   thank God before they ask (Aquinas, II-II q. 83 a. 17).
3. They can be set beside the petitions of the Our Father, and pardon comes
   before protection.
4. The prayers for bodily health or the needs of the present life (B) all ask
   also for the soul or the life to come. Protection and deliverance (D) and
   peace (P) are often asked for by themselves.
5. The Church asks for the desire as well as the thing: "make them to ask",
   the six "without thee" Collects, the prayers that give a reason with *quia*.
6. Secret and Postcommunion: acceptance, our own offering, and the passage from
   the mouth to the mind.
7. *Excita* at the beginning and end of the year; what the seasons ask.
8. The saints' prayers ask the same things in words taken from the saint's life.
9. How to pray a Collect through the week.

## Corpus and counting

Included: Proper of Seasons, Proper of Saints, Commons, Saturday Masses of Our
Lady, All Souls. Excluded: votive Masses, occasional prayers, daily and funeral
Masses for the dead, the blessings of candles, ashes and palms, the Easter Vigil
prayers between the lessons, the Good Friday prayers.

| Count | Number |
| --- | --- |
| Printed texts, with the twenty prayers the Missal prints again in full | 1,295 |
| Distinct wordings | 1,099 |
| Distinct prayers (name, title and up to two other words may differ) | 893 |
| Collects / Secrets / Postcommunions / over the people | 382 / 243 / 234 / 34 |
| Distinct with one other word allowed / with none | 911 / 954 |

Copies are linked step by step: two texts of one group may differ from each other
by more than two words if a third text stands between them. Our Lady's name and
titles are masked like those of the other saints.

The rough figures of 443, 380 and 384 that began this work were counts of Latin
texts, repeated prayers included.

## Files that reproduce the numbers

From the repository root:

    python3 -B src/claude/articles/faith/what-the-church-asks/research/prayers.py

- `prayers.py` finds, groups and counts the prayers.
- `petitions.tsv` is the hand reading: what each prayer asks for.
- `prayers.tsv` lists all 893 with every Mass that uses each.
- `counts.txt` has every number in the article, and the prayers behind each
  statement that rests on one word.

## What each heading means

Every request is coded, in a main or a subordinate clause. What is only said
about God, a saint or ourselves is not.

| Code | Coded when the prayer asks for |
| --- | --- |
| A | the gifts, sacrifice, fast or prayer to be accepted, looked on, blessed or hallowed. An opening "hear us" before a longer request is not coded. Our own hearts pleasing God is W. |
| B | health of body, food, life or other temporal help. Bodily enemies or dangers are D. |
| C | the Church, her pastors, peoples or unbelievers, named as such. |
| D | protection or freedom from enemies, danger, adversity, evils or punishment. An angel's guard is D. A saint's protection is S, with D only if an enemy or danger is named. |
| E | the fruit, remedy or effect of a sacrament, sacrifice, fast or feast, named only in general, or its worthy keeping or reception. If the effect itself is named, only that is coded. |
| F | pardon, remission, cleansing or release from sin or guilt. |
| G | help, grace, mercy or blessing, when the prayer does not say for what. |
| H | eternal life, glory, resurrection, or an everlasting reward or remedy. |
| J | joy. |
| K | giving thanks or praise, or the grace to give it. |
| L | love of God, of heaven or of neighbour, or contempt of the world. |
| M | to follow a saint's example, or the mystery kept. |
| O | that we, or our hearts, be offered. |
| P | peace, unity or concord. |
| Q | the dead. |
| S | a saint's prayers, merits, intercession or protection, "intercedente" included. Gifts only offered in a saint's honour are not a request. |
| T | faith, truth, light, wisdom, hope or trust. |
| W | to leave or overcome sin, to do good, to serve or please God, to live anew. Cleansing of sin is F, the conquest of vice and renewal of life are W. |

The overlaps a second reader named were settled this way and the definitions
applied to all 893 prayers, each read again. 101 prayers changed codes.

## Agreement between two readers

On 2026-12-03 a second reader classified 149 of the prayers, drawn at random
in proportion to each kind, without seeing these codes. Pooled over the 19 headings, agreement was kappa 0.89
(95 per cent interval 0.86 to 0.92). The two gave the same set of codes to 104
prayers and at least one code in common to 145. Agreement was weakest on general
help (G, 0.65), bodily need (B, 0.66) and acceptance (A, 0.77).

Both readers were Claude models, so this is not evidence that a human reader
would agree. The comparison was made before the definitions above were written,
and the codes have changed since. `second-readers.tsv` keeps both readers' codes
as they were compared.

Later the same day another reader coded 100 fresh prayers (seed 20261204, in
proportion to each kind) from the Latin, with only the definitions above to go
by. Pooled over 18 headings, agreement was kappa 0.91 (95 per cent interval 0.87
to 0.94). The two gave the same set of codes to 78 prayers and at least one code
in common to 97. Agreement was weakest on faith and light (T, 0.58), thanks and
praise (K, 0.66), a right will (W, 0.73) and the Church and others (C, 0.74).

This reader too was a Claude model. A heading with fewer than ten prayers in the
sample, as T, K and C have, cannot support a kappa of its own. Six of the 100 had
been in the first sample; without them kappa is 0.90. Of the 22 prayers coded
differently, 6 showed the study departing from its own definitions. Those and
four more like them have since been corrected. The figures are for the codes as
they stood before. `second-readers.tsv` keeps this reader's codes, which are the
same as the corrected ones for 84 of the 100.

## Outside the scope

Any comparison with the Missal of 1970 or later. The age and authorship of
particular prayers, except the sixteen Sunday Masses of the Old Gelasian book,
compared in Wilson's edition.
