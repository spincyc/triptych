# Study journeys and competitive gap

Measured on this checkout (fa82dc30d) at http://127.0.0.1:8700/catena/, desktop 1440 px unless said.
Corpus counts come from all 73 book packs. Index sizes come from a 1/64 sample of the text packs
(8 of 512), scaled up. "Inference" marks what I did not measure. Screenshots are in this directory.

**Verdict.** The holdings are deep and the reading surface is good once a text is open. Arriving,
finding and choosing are the weak parts. No commentary text shows until a fragment is
opened, nothing searches the commentary, no address names a fragment on this page, and one
fact a priest or scholar needs first (90% of the English is machine translation) is not on the row.

## 1. Journeys

"Actions" = selects, typed fields, clicks. "First words" = first commentary text on screen.

| # | Task | Actions to first words | Outcome |
|---|---|---|---|
| 1 | Luke 15:11-32, best five in English | 7 (book, chapter, verses, Apply, English, author, fragment) | Partly. 31 English rows, none with any text; no way to tell the homily on the parable from a passing mention. First two groups are Origen on Leviticus and an Origen fragment citing five loci. Opening one Ambrose fragment cost 2 requests, 415 KB (j01-a, b, c) |
| 2 | Augustine on Romans 7:15-25 | 7 | Dead end, not explained. The two hits are De Genesi ad litteram 10.12 and its Latin. Nothing says his works on Romans are not held here (j02-a) |
| 3 | One readable comment per verse, Ps 22 (Heb. 23) | 8 (book, chapter, English, filter, Hide all, Augustine, By verse, Expand all) | Works if you already know to pick Augustine; the result is excellent. Cost: 12 requests, 2.36 MB for a few hundred words. Unfiltered By verse puts 20 prefaces or book-wide passages between verse 1 and verse 2, headed "From previous chapter (v. 1)" (j03-a, b) |
| 4 | Chrysostom v. Lapide on John 1:1, cite, permalink | 8 to isolate the two | Fails on all three. No side-by-side, no citation, and the hash holds neither filter nor open fragment. Only route: "Open this passage in the Source Library", another page (118 requests, 2.1 MB), also without a cite action (j04-a, j04-source) |
| 5 | "born again", "image and likeness" | - | Impossible. No commentary search. Source Library "Find" covers title, author, alias, id |
| 6 | Everything by Jerome | - | Impossible here. The Source Library author menu has 2,649 options, mostly OCR debris of papal incipits; "Jerome (29)" lists works, not Bible books (j06-jerome) |
| 7 | Modern Psalm 51; Joel 3 | 2 | Silently wrong. Ps 51 gives the Doeg psalm with no hint that the Miserere is 50. With KJV chosen it says "Shown as Psalm 52", correct but still not what was asked. NABRE Joel 3 is Vulgate 2:28-32; no hint (j07-*) |
| 8 | Newcomer at /catena/ | 0 | Genesis 1: 2,393 fragments, 63,450 DOM nodes, 1.35 MB. No statement of what this is, no start point. The explanation is in the footer (j08-landing) |
| 9 | "Jn 3:16" | - | Rejected in the only text box ("Enter one verse or an ascending range"). `#Jn 3:16` and `#John3:16` silently open Genesis 1. `#book=Jn&chapter=3&verses=16` errors and its recovery link goes to **Genesis 3:16**. `verse=16` is silently dropped (j09-typed) |
| 10 | Chrysostom through John | 3 to isolate, then again each chapter | Breaks. The filter stores exclusions, so John 2 adds Rufinus, John 3 adds Rufinus, Justin and Aquinas. The Source Library's Next does read straight through (268 KB a step) but nothing here says so (j10, j10-source) |

## 2. Findings

### Blocker

**B1. Machine translation is not disclosed on the row.** 39,966 of 45,644 English passages (90% of
passages and of English words) name Claude, ChatGPT or another AI translation in their own edition
record. The row chip says only "English translation" (`languageChip`, catena-model.js:119). At John 1:1
two English versions of one Chrysostom homily, one of them AI, are identical but for word count
(j04-a.png). The fact appears only after opening, in the licence or source line. 1,066 of 1,334
chapters hold some human English; 663 without Challoner's notes. *Consequence:* a homilist quotes a
machine rendering as "Ambrose". This breaks the owner's rule on translation status. *Fix (M):* emit a
typed `translation_kind: human | machine | machine-assisted | unknown` per source from the edition
record, never by matching names in the browser; chip "Machine translation (Claude)" or "tr. Prevost,
1851"; add a "Human translations" choice; prefer human in any default order.

### Major

**M1. "English translation" hides English originals.** The voice filter drops Challoner's 1,896 notes,
present in 837 chapters, including his 104 words on Romans 7:15. It also makes the page contradict
itself: "69 fragments held here" above "70 fragments have English text" (47/48 in Ps 22). *Fix (S):*
make the choice "In English", covering original and translation; keep `voice=translation:en` working.

**M2. Prefaces swamp the verse.** At John 3:16, 38 of 50 rows are introductions to the whole Gospel
(`John 1:1-21:25`), and By verse places the comments on the verse last. Every verse badge in John is
raised by 38. Corpus-wide, of 126,373 chapter rows I class 70% direct, 18% passing, 12% book-wide
(3+ chapters); in 220 of 1,334 chapters direct comment is the minority. The class is my heuristic
(work's main book + extent). *Fix (M):* see F2. Rename "From previous chapter (v. 1)".

**M3. No row shows any text.** "Expand all" in By author opens groups, not texts. Rows repeat
author, work and date (visually hidden in author view with a 1px box, so still exposed to screen readers). A Hebrews homily row leads with 22
citations. Rivals show the words at once. *Fix (M):* F2.

**M4. No reference entry; bad addresses land on Genesis.** Contradicts corpus-browser-vision.md, "URL and citation
behavior" ("never silently select object zero ... a nearest verse"). *Fix (S-M):* F1.

**M5. Modern-numbered readers lose the verse links.** With KJV on Ps 22 there are 0 verse links to
commentary (Douay: one per verse), because links are drawn only when numbering matches. *Fix (M):* where the projection
maps the verse, link it and label it "23:1 · Vulg. 22:1-2"; refuse only where it refuses.

**M6. Leads repeat held works.** Luke 15 lists Ambrose's Expositio, Cyril on Luke and Lapide as leads
beneath those same works. 2,640 of 7,360 lead rows name an author already held in that chapter (by
author, so an upper bound on true duplicates). The disclaimer admits the list is unchecked. *Fix (M):*
reconcile by work id; until then collapse the section to one line.

**M7. Text packs are bucketed by hash, so locality is nil.** Each opened passage fetches ~290 KB for a
mean 1.5 KB of deflated text. Every feature below that shows text depends on this. *Fix (M):* F0.

### Minor

- Originals and translations are separate rows under "Everything held": 126,373 rows would be 71,335 with pairs merged.
- `Psalms 22` should read `Psalm 22`, with "(Hebrew 23)".
- Next and Previous stop at the end of a book.
- "Back to the corpus" in the Source Library does not return to the chapter you came from.

## 3. Rivals

Seen = I loaded it. Reported = store page or search summary. Not reached = no claim made.

| Rival | Better than this | This is better |
|---|---|---|
| Catena app / catenabible.com (seen in part; its data API refused the headless browser, and I did not work around that) | Reported: search across Scripture, commentary and Fathers; a page per Father; 1,500+ whole works; lectionaries; offline; notes. Seen: `/jn/3/16` addresses, "Sort: Most Relevant" | Originals paired with English, stated edition, translator and rights, whole passages, Vulgate canon |
| historicalchristian.faith (seen) | `/luke/15/11` shows short excerpts in full with **zero** clicks, date, source link into the whole work; prev/next verse; public-domain downloads | Longer comments, originals, provenance, ranges, a chapter beside the text |
| Bible Hub (seen) | One page per verse, all text inline, jump bar, prev/next verse | Patristic and medieval depth; no clutter |
| StudyLight (guide page only) | Whole works by book and chapter, plain URL per chapter; 155 commentaries reported | Verse overlap across authors |
| Sefaria (seen) | Click a verse: panel of categories with counts (Commentary 1003); search inside a text; compare; share | Dates, rights, no account or overlay |
| Aquinas.cc (seen) | Latin and English in aligned columns, numbered paragraphs, contents tree, search | Many authors; there the pair is one author |
| e-Catena (seen) | Excerpt on the row, canonical order | Reviewed extents. Its John 3:16 list includes 1 John 3:16 matches |
| Biblindex (403 to me; reported) | Exhaustive citation index, 270,000+ verified entries, account needed | Shows the text |
| New Advent (seen) | Greek, English, Latin together | Fathers tied to verses |
| STEP Bible (seen) | Reference in the URL, original-language tools, offline | Commentary |
| BibleGateway (seen); Logos (reported) | Reference in URL; Logos sorts commentaries by category or denomination | Free, open sources |

No rival I could inspect joins original text, translation, edition, date and rights at verse level.
That is the position to hold. The gap is speed to the words, and finding.

## 4. Ranked features (reader value x feasibility on a static site)

New files must fit: the site publishes ~8,990 files (warn 12,000, fail 20,000).

**F0. Addressable passage text (enabler, M).** Store passages as separate gzip members inside pack
files, ordered by work then locus, with an offset table; fetch one with an HTTP Range request. The
live host answered a Range GET with 206. Size: 94k members at ~1.5 KB = ~138 MB, about what the packs
cost now. A passage falls from ~290 KB to a few KB. Fallback: if a server returns 200, slice the whole
file. Simpler alternative: keep packs, order them by work and locus instead of hash.

**F1. One reference box (S-M).** *Input:* first control, "Reference: Jn 3:16, Luke 15:11-32, Ps 51".
Accept usual English, Latin and Douay names, `:` `.` `,` separators, en dashes. *Output:* sets book,
chapter, verses. *URL:* `#ref=Jn+3:16` and bare `#Jn 3:16` are accepted, then replaced by the
canonical `#book=John&chapter=3&verses=16`. *States:* exact; ambiguous ("Psalm 51 in most modern
Bibles is Psalm 50 here: [50 Have mercy] [51 Why dost thou glory]"), always offered, never guessed;
unknown (keeps the text, names the bad part, no Genesis fallback); out of range (says the last
verse). *Data:* alias table ~3 KB. Psalm mapping already exists in `structure/catena/scripture/`
(`loci.hebrew`). Joel and Malachi rows there are identity for "hebrew", so NABRE chaptering needs a
small checked table.

**F2. Read-first rows in three tiers (M).** *Output:* one row per passage, original and translation
merged; author, work, date, translation kind, then the first ~180 characters. Tiers: **On these
verses**; **In passing** (collapsed, counted); **Introductions to the book** (collapsed, counted).
Verse badges count tier 1 only. *URL:* `scope=all` opens the lower tiers. *States:* preview missing
shows the row without it; no tier-1 row says so and opens tier 2. *Data:* generator field
`relation: direct | passing | bookwide` from work subject and extent, stated as derived; previews ~87
bytes each gzipped = ~6.2 MB in 73 per-book files (Luke 15: 3.7 KB; Genesis: ~725 KB, so split it by
chapter or use F0).

**F3. Permalink, cite, copy (S-M).** *Input:* on an open passage, "Link", "Cite", "Copy text".
*URL:* `&at=<passage id>`; opening a passage writes it with replaceState; arrival opens and scrolls
to it. *Output:* author, work, locus, edition, translator or "machine translation (Claude)", link,
date read; plain text and BibTeX. *States:* unknown id shows the bad id and the chapter; id valid but
outside the chapter offers the right one; clipboard refused shows selectable text. *Data:* none new;
a copy helper exists in `liturgy/reader-share-print.js`.

**F4. Author pages and "Only this author" (M).** *Input:* author name on any group is a link.
*Output:* works, then Bible books, then chapters with counts, English and human-English flagged.
"Only this author" makes the filter an inclusion; Next goes to that author's next held chapter,
across books. *URL:* `#author=Jerome`; `&only=John+Chrysostom`. *States:* author absent from a
chapter says so and links the nearest held ones; a held author with no direct comment says "No work
on Romans by Augustine is held here" (Journey 2). *Data:* author/work/book/chapter counts, 37 KB
gzipped, one file, loaded on demand. 53 author labels today, some overlapping ("Bede" and "Bede
the Venerable"; "Origen" and "Origen of Alexandria"): needs an authority id, while keeping the
"under whose name" labels distinct.

**F5. Commentary search (L; after F0).** *Input:* box with "in: all | this book | this author",
language, translation kind; quotes mean a phrase. *Output:* passages grouped by Bible book: author,
work, locus, matched words in context; "why matched". *URL:* `#find="born again"&in=John`. *States:*
loading, no match, too common ("add a word"), partial (a shard failed; results marked incomplete).
*Data, English first:* positional inverted index scaled from the sample: ~12 MB documents + ~40 MB
positions; dropping positions and postings for the 120 commonest words gives ~10 + 19 MB. In 256
shards. By posting counts "born" (~5,400 passages) and "again" (~11,700) should need on the order of
100 KB (inference). Ten snippets need F0, otherwise ~3 MB. Vision requires a J1 benchmark first; these
figures are a start, not that benchmark. Latin later.

**F6. A start page for a bare /catena/ (S-M).** One sentence, the reference box, today's and
Sunday's Gospel from the liturgy data already published, author list, five well-covered passages
picked by a stated rule. *URL:* no hash; every hash works as now. Avoids the 1.35 MB Genesis 1 load.

**F7. "A short selection" (S, after B1 and F2).** Up to five passages, one per author, by a printed
rule: English, direct, extent at least half inside the selected verses, nearest 400 words, date
order. Simulated: Luke 15:11-32 gives Ambrose, Cyril, Lapide; Ps 22 gives eight authors to choose
from; **John 3:16 gives only Lapide**, because Augustine's and Chrysostom's homilies cover wider
ranges. So the rule needs a fallback to overlapping homilies. Never call it "best".

**F8. Compare two passages (M).** `&at=<id1>,<id2>`: two columns, or stacked when narrow, each with
its own citation. The same view shows original beside translation; align by paragraph only where the
counts match, and say so otherwise.

## 5. Distractions: do not build

AI question-answering or summaries (vision forbids them; trust is the asset). Accounts, synced notes,
highlights, group plans. Video and podcasts. AI-made topic tags. Semantic or embedding search before
exact search works. More Bible translations. Interlinear and lexicon tools: link to STEP. Quote
cards, daily-quote widgets, author timelines and word clouds. Editorial "best of" lists.

## 6. Keep

- Scripture beside commentary, with two-way highlighting and verse badges that open a verse.
- Natural extents: passages are not cut at chapter seams; cross-chapter links work.
- Paired originals, and the source line with edition, translator and rights under each text.
- Held texts and leads kept apart; absences given reasons.
- The calm By author view, and book, chapter, verse, Bible and voice in the URL with working Back.
- Explicit "Shown as Psalm 52 in this edition's Hebrew numbering".

## 7. Not checked

Mobile, screen readers and print. Text fidelity and whether extents are right. Spanish. Catena's
mobile apps in use. Sefaria help, StudyLight commentary pages and Biblindex (all refused automated
fetches). Search relevance and in-browser search speed. The real published site size in bytes. Timings are from a loaded
host; I rely on counts and bytes.
