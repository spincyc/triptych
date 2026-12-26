# Catena Omnia: desktop visual elegance and information design

Paths below are relative to this directory unless they start with `catena.css`, `catena.js` or `catena-model.js`
(all in `src/web/browser/catena/`). Counts marked **[measured]** come from the running page or from all 73 book packs
(scripts: `stats.py`, `home.py`, `ai.py`). **[judgement]** marks design opinion.

## Verdict

The palette, typefaces, restraint and honesty are good. The page is a well-made *index of holdings*, not yet a
*reader of commentary*: at rest it shows no word of any commentary, and it counts and labels storage rows, not the
things a reader looks for. Fix the unit of display first, then the type.

A working prototype of the target, injected into the live page with real Romans 8:28 text, is in
**`proto-closed.png`** and **`proto-open.png`** (source `proto.js`, run with `proto.sh`). Compare `rom8-v28.png`.

## Findings

### Major

**V1. No commentary is visible until two clicks deep.** `gen1-1440.png`, `rom8-v28.png`.
Every row is author, work, year, "N fragments". Opening an author gives a second list of metadata (`rom8-author.png`);
only opening a row there gives prose. A reader cannot tell which of 38 Genesis 1 rows is worth opening.
*Fix (M, needs a generator field):* carry the opening ~200 characters of each passage in the book pack and show two
clamped lines under each work. Do not fetch texts for this: opening the 27 rows of Romans 8:28 cost 55 requests and
11.4 MB **[measured]**. Pack growth must be sized first (Genesis is already 776 KB on the wire); English-only incipits,
or a per-chapter incipit file, are the fallbacks.

**V2. A translation and its original are listed as two separate fragments.** `rom8-author.png`, `rom8-byverse.png`.
Ambrosiaster's "70 fragments" are 35 passages, each printed twice with the same reference and locator, each carrying a
pill pointing at the other. Romans 8:28 is 27 rows for 14 passages. Across all chapters 53,159 of 126,373 rows (42%)
are the whole-passage English partner of another row in the same chapter **[measured]**. Every count on the page
(header, heading, verse badge, author) is inflated in the same way.
*Fix (M):* one row per passage, with languages held shown as `EN LA`; an `English | Latin | Both` switch inside the
passage. `pairedVersions()` already has the link. Count passages, and say "passages".

**V3. The rows do not say that most of the English is machine translation.** Rows read "ENGLISH TRANSLATION"
(`languageChip`, catena-model.js:119). 39,852 of 45,644 distinct English fragments (87%) name Claude as translator
**[measured]**. It is disclosed only after opening, in a small licence paragraph and the source line. This sits badly
with the owner's rule that translation status is never overstated.
*Fix (S):* derive the label from `translators`: "English, machine translation (Claude)" beside the passage reference,
and "English, tr. Blomfield Jackson, 1895" for human ones. Mark it in the closed row too (for example `EN*` with a key),
and offer human-only as a language choice.

**V4. Commentaries on the book are ranked equally with passing treatments.** `rom8-full.png`, `john1-1920.png`.
Romans 8 opens with Clement's *Eclogae*, Origen on *Luke*, then four Ambrose rows on Paradise, Noah and Job. Of its 35
works, about 9 are on Romans (203 rows) and 26 are not (120 rows). John 1: 16 and 44 **[measured, by the rough rule
"25% or more of the work's fragments have their primary reference in this book"]**.
*Fix (M):* two groups: "Works on Romans", then "Treated in works on other subjects", chronological inside each. The rule
misfires: it puts *Moralia in Iob* under Romans and leaves Cyril on the Twelve Prophets out of Obadiah. Record scope on
the work and use the ratio only to draft it.

**V5. Reading at length loses the speaker, and starts below a stack of apparatus.** `rom8-fB.png`, `rom8-fL2.png`.
Once scrolled, nothing on screen names the author, work or passage; Lapide's opened passage is 12,164 px tall
**[measured]**. Before the first word come: metadata line, tinted action bar, bordered source box, four to six lines of
licence with raw URLs. In `john1-aug.png` the text starts at y=478 of 900.
*Fix (M):* a sticky running head (author, work, reference, language switch, close). Move the licence, edition and links
into one closed "Source, edition and licence" line after the text. Keep the one-line translator credit above the text.

**V6. Reference lists swamp passages with many citations.** `john1-aug.png`: 19 references printed in the heading,
again as 14 "Also in" links, and again in the Latin box. 11,034 chapter rows have three or more additional extents,
1,477 have ten or more, the largest 41 **[measured]**.
*Fix (S):* print only this chapter's extent in the heading, then "+ 17 other places" opening a compact list after the text.

**V7. Too much furniture before content.** At 1440x900 the first commentary row is at y=408; with a verse chosen, 510.
At 1024x768 with a verse chosen it is y=620, and two works are visible **[measured]**. In that column the reader passes a
heading, a 58 px tinted focus box, two caveat sentences, a toolbar and a row of chips. The verse is stated four times
(title, input, box, note) and the total twice.
*Fix (M):* see the target. The prototype's first row is at y=257 with a verse chosen.

**V8. Opening a wide passage erases the chosen verse.** `rom8-fL.png`: a passage on Romans 1-16 shades all of chapter 8,
so verse 28 is no longer distinguishable except by its number. `ps22-frag-1024.png`: the whole psalm is tinted.
*Fix (S):* fill means "the verse you chose", always. Show a passage's extent as a 2px `--section-accent` rule in the
Scripture margin, and show nothing when it covers the whole chapter.

**V9. Basil is out of reading order.** Genesis 1:1 lists 1.10, 1.11, then 1.2 (`gen1-basil-1920.png`): locators are
ordered as text. 179 of 4,526 comparable neighbouring pairs run backwards **[measured]**; some may have other causes.
*Fix (S):* numeric-aware locator comparison in the generator, with a test.

### Minor

- **V10. Verse badges are noise at body-text level.** Filled, underlined pills with a 10.2 px count at 75% opacity
  interrupt every sentence of Scripture; Obadiah reads 15, 15, 15, 16. Remove fill, underline and count at rest; keep a
  plain superior figure in `--section-ink`; show the count on hover and focus and keep it in the accessible name. (S)
- **V11. Seven of 38 Genesis 1 rows name no work** ("Ambrose of Milan 386, 26 fragments"), because rows group by author
  and date. Group by author and work. The same man then appears once per work, always with its title. (S)
- **V12. Years look like page numbers.** A bare "190" follows an italic title. Put the year in its own left column;
  first row of each list carries "A.D.". Do not add "c." unless the record supports it. (S)
- **V13. Two right edges in one column.** Undated and lead sections stop at 1192 px while the chain runs to 1409
  (`.aside { max-width: var(--measure) }`, catena.css). Let the lists fill the column; keep the limit on prose only. (S)
- **V14. Long lines in commentary.** 17.28 px over 547 px gives about 80 characters a line, with an empty strip beside
  it. Use 19 px over 33rem, about 70. (S)
- **V15. Source headings are set as body text.** "Canons of Matters", "I.", "II." in Lapide; "(Verse 3.)" is buried
  mid-paragraph in Ambrosiaster. Headings need a block kind from the source; do not guess them by length. (M)
- **V16. "Psalms 22"** should be "Psalm 22", with "Hebrew 23" beside it. Nothing at rest tells the reader which
  numbering is in use (`ps22-1440.png`). (S)
- **V17. Desktop controls that do nothing useful.** "Read commentary ↓" when commentary is already beside the text;
  "Whole chapter" when the whole chapter is showing; "Print" given equal weight to layout. (S)
- **V18. Unlabelled selects.** "Everything held" does not say it filters commentary language. Label it
  "Commentary: all languages". "Español translation" should be "Spanish translation". (S)
- **V19. At 1024 px the control bar wraps to a second row** holding two right-aligned items (92 px, sticky). (S)
- **V20. Filter authors** is a ragged two-across flow with "190 · 2" unexplained (`rom8-filter.png`). Use a real
  two-column grid: name left, passages right, no year. (S)
- **V21. Nested scrolling.** The Scripture card scrolls inside the page, is clipped at the bottom and shows no cue.
  Remove the card border and fade the lower edge. (S)
- **V22. Error page** is clear and honest but empty: the full layout switcher and Print stand over nothing, and
  "nearest valid page" does not name its target. Say "Open Genesis 1" and hide the dead controls. (S)
- **V23. Leads** are correctly distinct, but the note ("unreconciled lead entry ... nothing renderable") is internal
  language. Suggest: "Works believed to comment here. We do not hold them, and this list has not been checked against
  the commentary above." (S)
- **V24. Layout shift.** CLS 0.14 at 1440 and 0.69 at 1024 with a verse chosen **[measured once or twice each]**. (S)

**Dark mode:** there is none. `browser-core.css` declares `color-scheme: only light`, and `gen1-dark.png` matches the
light page. That is a recorded site-wide decision, so it is not counted as a defect here. If it changes, change the site.

**Consistency with the site** (`site-.png`, `site-scripture_.png`, `site-law_.png`): the Library and Story of Salvation
use display-face section headings, serif names and generous space. Catena sets author names and section headings in the
small UI sans, so its content looks like its controls. The target moves names to the serif.

## Target design: "the chain with its first words"

One rule governs it: **serif is content, sans is apparatus, violet is what you can act on or have chosen.**

**1. One bar (sticky, one row, at most 56 px).** Left: `Romans 8` at `600 1.7rem/1 var(--font-display)`,
`--section-ink`. Then Book, Chapter, arrows, Verse, Bible, Commentary language. Right: Find commentary, and a "View" menu
holding Split / Scripture / Commentary and Print. Bottom rule `--section-pale`; no top rule. "Library / Catena Omnia"
stays as a small breadcrumb above and scrolls away. Below 1200 px, Bible and language move into "View".

**2. Scripture, 5 parts of 12.** No card, border or "39 verses / 3 paragraphs" header. `400 1.1875rem/1.6
var(--font-text)`. Verse figures `600 .68em var(--font-ui)`, `--section-ink`, no fill. Chosen verse: `--section-row`.
Open passage's extent: 2px `--section-accent` margin rule. The projected-paragraph distinction must survive; keep the
explanatory note, and move the mark to a small pilcrow so it does not compete with the extent rule.

**3. Commentary, 7 parts of 12, 3rem gutter.**
- Heading: `On verse 28` or `Romans 8`, `600 1.5rem/1.1 var(--font-display)`, `--ink`. Same line, sans .8125rem:
  "7 works · 14 passages", "Whole chapter", and at right By author, By verse, Authors. The caveat that counts are not
  complete coverage goes to the page footer; the one about leads goes to the leads section.
- Group headings: `600 .8125rem var(--font-ui)`, `--section-ink`, 1px `--section-accent` rule. No capitals.
  Order: Works on Romans; Treated in works on other subjects; Composition date not established; leads.
- Work row, grid `3.25rem 1fr`, padding .7rem, rule `--hairline`:
  - year: sans .8125rem, lining tabular figures, `--muted`
  - author `600 1.125rem/1.4 var(--font-text)` `--ink`; work italic 1.0625rem `--ink-soft`
  - right: "2 passages", then `EN LA` in 600 `--section-ink`
  - below: reference in 600 sans, then opening words `400 1.0625rem/1.5 var(--font-text)` `--ink-soft`, two lines, 36rem

**4. An open passage.** Sticky head with author, work and close. Then one sans line: reference, translator credit,
length, `English | Latin | Both`. Then prose: `400 1.1875rem/1.6 var(--font-text)`, 33rem, .8rem between paragraphs.
Lemmas: italic, no box or tint. Then "Other places cited", "Notes", "Source, edition and licence", all closed.
"Both" sets two columns at 1440 and above in Commentary layout, stacked otherwise. Several passages by one work run on
under one head, separated by their reference, so a commentary reads continuously.

**5. Removed:** focus box, jump chips (the groups replace them), language pills, tinted action bar, bordered source box,
chain's left rule, testament label, header tally.

**Prototype limits.** It covers one verse at 1440 px only. It mixes undated works into the first group as "n.d.", which
the design rules forbid; build them as their own group as above. Its home-book test is a title pattern. View menu,
By verse, "Both", keyboard behaviour and print are not prototyped.

## Keep

The violet section identity and paper ground; EB Garamond for text; Scripture and commentary side by side with the
chosen verse carried between them; solid rules for held text and dashed for leads; undated works kept apart; explicit
refusal to guess an address; full source record under every passage; clicking a verse number to focus.

## Checked and not checked

Checked: Genesis 1, Romans 8, John 1, Psalm 22, Philemon, Obadiah at 1440x900; John 1 and Genesis 1 at 1920x1080;
John 1, Romans 8:28 and Psalm 22 at 1024x768; every state in the brief; Library, Story of Salvation and Law pages.
Not checked: print, forced colours, real browsers other than headless Chromium, hover states by eye, mobile, keyboard,
the accuracy of dates or texts. The Sources and History pages were captured but not reviewed.

For the fidelity lane: Ambrosiaster 8.4 Latin shows scanning errors and u/v substitution ("peecatvm", "covcessa",
"anlmi"; `rom8-pair.png`), and Lapide has stray spaces before punctuation ("ix, 16 .").
