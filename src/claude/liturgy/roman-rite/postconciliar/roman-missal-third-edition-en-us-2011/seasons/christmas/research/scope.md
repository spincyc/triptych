# Scope and plan: Christmas Time, a primer for the season (Claude, postconciliar, US)

Status: first draft, 9 December 2026. This file keeps the work identity,
reader, boundary, law and the section plan as written.

## Work identity

| Field | Value |
| --- | --- |
| Series | Seasonal primers; postconciliar companion to the Claude 1962 Advent primer |
| Leaf | `src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/christmas` |
| Provider | Claude |
| Rite and books | Roman Rite: *Missale Romanum*, editio typica tertia (2002) and its US English (2011); *Lectionary for Mass* (US); *Liturgia Horarum*; General Roman Calendar with the Proper Calendar for the Dioceses of the United States |
| Span | Evening Prayer I of the Nativity (24 December) to the Baptism of the Lord, inclusive, with the first weekday of Ordinary Time as a pointer |
| Years | Every year: all seven cases of the weekday of 25 December; worked year 2026–27 (Year B, Christmas on a Friday) |
| Length | Body about 21,200 words (target 16,000–22,000); appendices about 9,400 words |
| As-of | Christmas 2026; law as of December 2026 |

## Reader and purpose

A Catholic in the United States who wants to keep the whole season, not only
the first day, at Mass, in the Hours and at home, perhaps new to the
liturgical books. The primer says what the Church celebrates and how she came
to it; gives practice (feast, prayer, a rule, the crib, sorrow, law); and goes
through the season day by day with Scripture and the Fathers. Appendix A gives
for every day of every year the Mass citations, a Douay–Rheims home passage,
the Office of Readings author with a public-domain reading, and a prayer.

## Boundary

- Rights: no ICEL Missal, US Lectionary or Liturgy of the Hours English.
  Readings are cited with Lectionary numbers. Prayers of the Mass are given by
  their Latin opening words and a description of what they ask; no full
  project rendering. Benedict XVI, Francis, the *Directory on Popular Piety*,
  the *Book of Blessings*, *Marialis cultus*, *Sacrosanctum Concilium* and the
  English Code are described and cited only.
- The 1969 *Calendarium Romanum* (the *Universal Norms* and the Consilium's
  commentary) is described and cited only. Its first publication, Typis
  Polyglottis Vaticanis 1969, falls within the Holy See twenty-year holding
  (`src/sources/inventories/holy-see-twenty-year-term-rights-v1.toml`). On
  2026-12-09 the registered scan (`ia-pdf-745b2e78`, sha256 verified) was read on
  the page images: neither the title page nor its verso (scan pages 3–4) carries a
  copyright notice. The scan's text layer has none anywhere, and its last pages are
  the index and a blank cover. A text published on that holding must carry the
  holding's notice beside the words (`guidance/liturgical-text-publication-policy.md`
  §1, priority 6). The book therefore paraphrases the Norms and the commentary
  rather than quoting them; an earlier draft had quoted them unmarked. The
  artifact's `rights_status` stays `unresolved`: nothing is published on it, and
  editing the record would move the fingerprints of every record that names it.
- Scripture in English: Douay–Rheims (Challoner), Gutenberg 1581
  transcription, Vulgate psalm numbers and book names; standing notice in 05
  and in Appendix C that it is a study text and that the US *Lectionary for
  Mass* is the English proclaimed at Mass.
- Differences from 1962 appear only inside the history (14) and the "then and
  now" note of 29, never as method.
- The Advent primer is not edited; this leaf ends at the Baptism.

## Law and custom

Each rule names body, territory and date (Chapter 29):

- *Codex Iuris Canonici* 1983 (universal, Latin Church): cann. 905 §1, 917,
  919 §1, 1246–1248, 1251, quoted in Latin.
- USCCB complementary norm to can. 1246 §2: decree of 13 December 1991,
  confirmed 4 July 1992, effective 1 January 1993 (United States).
- Decree of the Bishop of Honolulu, 23 March 1992 (Hawaii).
- NCCB *Pastoral Statement on Penance and Abstinence*, 18 November 1966, and
  the complementary norm on cann. 1252–1253 (United States).
- Epiphany on the Sunday between 2 and 8 January (United States); the date of
  that decision is not held and is not stated.

## Section plan (as written; words counted with detex after the review fix pass)

| File | Title | Words |
| --- | --- | ---: |
| 05 | To the Reader | 322 |
| 10 | The Word Made Flesh: The Birthday of the Head | 894 |
| 12 | He Was Made Known | 807 |
| 14 | How the Church Came to Keep Christmas Time | 1,766 |
| 20 | Keeping Christmas Time: Keeping the Feast | 953 |
| 22 | The Day's Prayer | 1,221 |
| 24 | A Rule for the Season | 709 |
| 26 | The Crib and the Household | 1,031 |
| 28 | Christmas in Sorrow, Sickness and Solitude | 1,113 |
| 29 | Mass, Holy Days and Fridays | 1,185 |
| 30 | Through the Season: Christmas Eve and the Holy Night | 952 |
| 31 | Christmas Day: at Dawn and in the Day | 1,030 |
| 32 | St Stephen | 761 |
| 33 | St John | 789 |
| 34 | The Holy Innocents | 959 |
| 35 | The Holy Family | 1,065 |
| 36 | The Last Days of the Year | 776 |
| 37 | Mary, the Holy Mother of God | 897 |
| 38 | The Days before the Epiphany | 1,160 |
| 40 | The Epiphany of the Lord | 934 |
| 42 | The Days after the Epiphany | 773 |
| 44 | The Baptism of the Lord | 1,112 |
| 05–44 | **Body** | **about 21,200** |

### Appendices

| File | Title | Words |
| --- | --- | ---: |
| 90 | A. Daily Readings for Christmas Time | 2,579 |
| 92 | B. Prayers and Hymns of the Season | 2,992 |
| 95 | C. About This Book (books, law, seven cases, 2026–27) | 1,915 |
| 99 | D. References | 1,872 |

## Open points for the coordinator

- Office of Readings authors are those of the *Liturgia Horarum*, editio
  typica altera, as the CEI and AELF editions print them; the book says the
  American edition may differ on the days of the American saints.
- Review fix pass: the Lasance (1945) St Stephen Collect (p. 147) and the
  OLM 1981 responsorial psalms (nos. 202–217) are newly relied on and need
  passage records or bindings from the collator.
- Collect openings for the Night, Day, Epiphany and Baptism come from the
  inventory `postconciliar-proper-translations-v1.toml`, not an R-PC pack item.
