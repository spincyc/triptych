# Research handoff: second revision of the Claude 1962 Fourth Sunday of Advent

Identity `liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent`,
provider `claude`, Sunday 20 December 2026, audience "adult parish assembly".

On 10 December 2026 the maintainer asked for the known issues left by the
Advent IV work to be fixed. For this leaf those are the advisories the first
revision run (`307e03ee211a6724`, `proper-study` v21) recorded after its last
author stage and published: the study and the concise study say that every
phrase of the Alleluia verse is found in Scripture, which the research does not
support, and the observations its reviews recorded beside them. This run
carries that request. The published leaf, its records and both earlier runs'
archives under `evaluations/proper-study-results/` are the starting point; the
first revision's account is
[`../claude-1962-04-revision-2026-12-09/CYCLES.md`](../claude-1962-04-revision-2026-12-09/CYCLES.md).
Everything below is a **lead**: verify it against the sources; nothing here is
inherited verification or an inherited verdict. The request is to repair what
stands, not to write a new study: keep what the earlier reviews accepted unless
a finding below, the sources or a reviewer requires a change.

This remains an independent Claude production. No GPT or Gemini leaf exists for
this identity; do not open other providers' leaves, release records or workflow
records for any identity.

## What changed in the shared tools and records before this run

- **The first revision's engine record is archived** under
  `evaluations/proper-study-results/307e03ee211a6724/`, with host paths replaced
  by placeholders (`redaction-receipt.json`). It is that run's record, not
  instructions to you.
- **`orientation-v4` was amended on 10 December 2026** (guidance
  `guidance/scripture-chronology.md` §14.1, dated amendment). A source title
  that a shared record writes with straight quotation marks now prints with
  opening and closing marks, so the generated evidence notes give the Catholic
  Encyclopedia article as ‘David, King,’. This answers WEB-006 below; the leaf's
  generated page was refreshed (`51230f75ec`) and nothing else in the leaf moved.
  The shared passage record itself was not changed. Keep the
  `chronology_presentation = "orientation-v4"` declaration.
- Other shared chronology corrections the same day (the Galatians composition
  label, the wording of the Lucan-account basis, the chronology review diff)
  touch none of this leaf's rows.

## Shared records this run does not change

The maintainer decided on 10 December 2026 that shared records and scripts are
changed only where no GPT or Gemini file has to change. Shared source records
that other providers' published leaves bind therefore stay as they are:
Ambrose's `luke-1-28-29` passage (locus 2.8 where the text runs 8-9),
Augustine's Wikisource Psalm 79 passage (79.2 for 79.3), the Clementine
Vulgate's "Galiææ" at Luke 3:1, the Chrysostom CCEL edition's missing
translator credit, and Anthony of Padua's `locus_pattern`. Do not edit them.
Where this leaf cites one of those places, cite it correctly in the leaf's own
prose and records.


## Findings this revision exists to repair

Verbatim from the leaf's `evaluations/blocking-findings-v1.toml` (run `307e03ee211a6724`). Line numbers are as of the published leaf. Verify each against the sources before acting; if the evidence shows a finding is wrong, say so in your result rather than repairing it.

- **STU-018** (advisory, study-review). Location: src/claude/liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent/sections/10-each-element.tex lines 75-76 (subsection 'Alleluia: a plea in the words of the prophets', first sentence)
  - Problem: 'Every phrase of the Alleluia's verse can be found in Scripture: “come,” “do not delay,” “thy people Israel.”' claims more than the research found. propers/verified.md (lines 232-237, the note on the Alleluia verse) records its clauses as 'echoes only' of Hab 2:3, Heb 10:37, Ps 39:18, Ps 69:6 and Dan 9:19, and calls plebis tuæ Israël 'common psalm language'. research/context.md (line 356) records that no verse of the Clementine carries noli tardare or relaxa facinora. In this review a search of the 73 tracked Clementine verse texts found no form of relaxa at all. The setting's next sentence then turns to that very clause, reláxa, 'loose', the crimes, so a reader takes 'every phrase' to include it. The Lasance English comes closer: the Douay has 'forgive the sin of thy people Israel' (3 Kgs 8:34) and 'delay not' (Dan 9:19). But the research records neither, and the sentence is about the verse the Missal sings. The note under the Alleluia in 'The Appointed Texts' (05:136-139) states the matter correctly: the clauses 'recall' those verses. This round reworded the sentence from 'The verse of the Alleluia is not a verse of Scripture, but every phrase of it can be found there', which made the same claim. The slip is isolated, and it misleads a reader only about how much of the chant is Scripture's own wording.
  - Required result: Say no more than the research records, in the setting's own words, and do not restate the note under the text. For example: 'The verse's “come” and “do not delay” echo the prophets and the psalms, and “thy people Israel” is the psalms' language.' Or cut the sentence and begin the paragraph with Schuster: 'Schuster says that the verse “makes us feel all the loving eagerness …”'. Keep the stronger claim only if research first records the loci that support it, for the Latin clauses as well as the English.
- **SYN-007** (advisory, synthesis-review). Location: sections/concise/04-themes.tex lines 63-64 (first sentence of the Alleluia paragraph)
  - Problem: "The verse of the Alleluia is not a verse of Scripture, though every phrase of it can be found there" claims more than the evidence holds. propers/verified.md (Alleluia, lines 232-237) records that the verse only echoes Scripture: Hab 2:3, Heb 10:37, Ps 39:18, Ps 69:6, Dan 9:19, with plebis tuae Israel as common psalm language. research/context.md records that no Clementine verse carries noli tardare or relaxa facinora. A search of the tracked Clementine Vulgate confirms this. The nearest verses are Heb 10:37 'veniet, et non tardabit', Hab 2:3, Ps 39:18 'ne tardaveris' and Ecclus 7:18, and nothing reads relaxa facinora or plebis tuae Israel. The next sentence turns to relaxa, so a reader takes 'every phrase' to cover that clause too. The expansive study's 05-appointed-texts.tex gets this right ('Its clauses recall Hebrews 10:37'). The same overclaim in sections/10-each-element.tex is standing advisory STU-018. This is an isolated instance, so it is advisory.
  - Required result: Make the sentence claim echoes, not presence. For example: "The verse of the Alleluia is not a verse of Scripture, though its clauses recall the prophets and the psalms. ``Come, O Lord, and do not delay'' recalls ``he that is to come will come and will not delay'' (Hebrews 10:37)." Alternatively, end the first sentence at 'not a verse of Scripture.' Change nothing else. If STU-018 is repaired in the same pass, the two studies should say the same thing.

## Findings answered before this run by a shared change

Verbatim from the same file. The change is named above; nothing in the leaf's own prose needs to move for it. The reviewers should confirm it in the generated output.

- **WEB-006** (advisory, web-review). Location: build/web/claude/liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent.md line 478 (twice); src/claude/liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent/generated/scriptural-date-location.tex line 21; src/sources/works/catholic-encyclopedia/volume-4/editions/new-york-1908/passages/corbett-david-usual-chronology.toml line 7 (locus); scripts/_proper_chronology_page.py source_label
  - Problem: Unchanged since iteration 0. In the generated evidence notes the Catholic Encyclopedia article is printed with two closing quotation marks, ’David, King,’, in web and print alike. The shared passage record gives the locus with straight apostrophes, "article 'David, King,' printed p. 642"; source_label passes it into TeX unchanged, and TeX sets a straight apostrophe as a closing quote. It is an isolated notation slip in generated text, and the leaf's authors cannot repair it: the generator is in scripts/ and the record is a shared source record whose edit moves other providers' pins.
  - Required result: The article title prints with an opening and a closing mark, ‘David, King,’ or “David, King,”, in both editions. Either the generator converts quotation marks in a locus to TeX quotes, or the shared record's locus is rewritten. The driver decides which, with the authority each needs.

## Observations the earlier reviews recorded, verbatim: repair only where the change is local

Repair one where the fix stays in the sentence, row or record named; do not restructure a section for it, and leave it standing, with a sentence in your result, where a repair would reopen accepted text.

- **Observation** (research-review). Location: src/claude/liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent/research/chronology-annotations.tex line 104 (Epistle, 1 Cor 4:1-5, composition row) and lines 89, 95 and 101 (Luke composition rows), with the matching rows of chronology-table.tex; src/sources/chronology/composition.yaml, composition.first-epistle-to-the-corinthians
  - Unchanged from earlier reviews. The Epistle composition row prints 'Proposals span A.D. 56-57' and no place, though 1 Cor 16:8 and the Catholic Encyclopedia article the corpus entry already cites place the writing at Ephesus; the Luke composition rows give no place and do not say that it is unknown. The gap is in the shared chronology corpus and its projection, whose repair moves other providers' pins and needs maintainer authority, so it is not research's to repair in this leaf.
- **Observation** (research-review). Location: src/claude/liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent/research/chronology-annotations.tex lines 56 and 65 ('Historical setting' rows of the Introit, Ps 18:2, and the Gradual, Ps 144:18, 21), with the matching rows of chronology-table.tex
  - The setting cells name a theme ('The heavens proclaim God's glory'; 'The Lord is near those who call on him in truth') with an honest 'Occasion date unresolved' rather than an occasion. This is the shared projection's generated wording, recorded already by synthesis review, and no repair owner of this run can change it.
- **Observation** (research-review). Location: src/claude/liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent/research/source-dispositions.toml, row anthony-advent-4-latin-2026-12-09 (binding 90)
  - The row's reason says section 8 joins 1 Cor 4:1 to Luke 3:2-4, and section 8 also quotes 1 Cor 4:2, but its scripture extents give only Luke 3:4-5 and 1 Cor 4:1. Row anthony-advent-4-latin (binding 62) already covers Luke 3:2-6 for the same sermon, so nothing is lost; the extents are narrower than the reason.
- **Observation** (study-review). Location: src/claude/liturgy/roman-rite/1962/propers/temporal/04-fourth-sunday-of-advent/sections/10-each-element.tex lines 13-15 and 123
  - The pointers' removal leaves the Introit setting's Jerome sentence as a one-sentence paragraph, and the Communion setting's second paragraph opens 'Jerome treats the words one by one.' before turning to the Communion's own verb. Both are the rewrites study review iteration 1 proposed, both are accurate to Jerome (PL 24 on 45:8, 'Duplex hujus loci interpretatio est'; on 7:14 his comment goes word by word), and neither is a finding.
- **Observation** (synthesis-review). Location: sections/concise/04-themes.tex lines 32, 34, 56; sections/concise/10-commentary.tex lines 23, 129, 193
  - The page-1 map gives psalms in Vulgate numbering with the Hebrew in parentheses (01-inventory.tex lines 10, 19, 42-43), but the body cites Psalm 18, Psalm 79, Psalm 144 and Ps 84:12 by Vulgate number alone. That is consistent with the Douay-Rheims the guide quotes, so it is not a defect here. Whether the page-1 convention should extend to citations in the prose is a house-form question no current criterion settles.

## What the reviews should check

The reviewers should confirm that the study's setting of the Alleluia and the
concise themes now say only what the research supports about the verse's
relation to Scripture (the research records echoes: Hab 2:3, Heb 10:37,
Ps 39:18, Ps 69:6, Dan 9:19; no Clementine verse reads *noli tardare* or
*relaxa facinora*), in agreement with the Appointed Texts note; that the
generated evidence notes print ‘David, King,’ with an opening and a closing
mark; and that no repair moved an attribution, a quotation or a verse number
elsewhere. A finding the authors left standing with a reason is the reviewer's
to accept or reopen.

