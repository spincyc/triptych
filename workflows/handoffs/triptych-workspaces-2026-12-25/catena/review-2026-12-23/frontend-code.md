# Front-end code correctness: Catena Omnia

Paths: `C` = src/web/browser/catena/catena.js, `M` = catena-model.js, `B` = shared/browser-core.js, `TP` = tools/tests/test_catena_production.py.
"Reproduced" = seen in the running page or computed by running catena-model.js over the published data (all 73 book packs, 1,334 chapters, 126,373 chapter rows, 94,280 distinct fragments). Scripts and shots are in this directory.

## Findings

### 1. BLOCKER. The site's "Skip to content" link throws the reader to Genesis 1 (reproduced, also on live mystago.gy)
- Evidence: open `#book=Matt&chapter=16&verses=18`, activate the skip link (`href="#main-content"`): reference becomes "Genesis 1", hash becomes `#book=Gen&chapter=1&bible=douay-rheims`. Same result on https://mystago.gy/catena/. Shot: skip.png.
- Cause: C:1768-1774 treats every hashchange as a route. A hash with none of the five keys has no "problems" (M:3852) and `seedControls` (C:1580) defaults to Gen 1. Any in-page anchor does the same; so does the page's own `#reading` link when served unwrapped.
- Reader: keyboard and screen-reader users lose their place with the first control on the page, and focus never reaches the content.
- Fix (S): in the hashchange handler, if a chapter is showing and the hash has none of book/chapter/bible/voice/verses, do not route; focus the target and `replaceState` back to `currentHashText()`. Add a test. Other readers use `T.onHashChange` (scripture, liturgy, law, history, sources, texts, encyclicals); I did not test them.

### 2. BLOCKER. Commentary is attached to the wrong verses in some psalms, including in the default Bible (reproduced)
- Whole-psalm loci are stored `first:null,last:null`, so two editions that number a psalm differently format alike, `recastLoci` returns nothing, and `canonicalDirect` (C:1336) links edition verse N to Vulgate verse N.
- KJV, WEB and RV 1895, Psalms 3, 5, 6, 7, 8: titles are unnumbered there, so every link is one verse off. `#book=Ps&chapter=3&bible=king-james-version&verses=2` highlights "Many there be which say of my soul", which is Vulgate 3:3. No warning is shown. Shot kjv-ps3-v2.png. (Ps 2 and 4 also differ but are saved by finding 4.)
- Default Douay-Rheims, Psalm 147: the edition prints 12-20, commentary is addressed 1-9. All nine verses show "43", none highlights for `verses=4`, and the "See v. 4" button does nothing (0 verses highlighted, 0 px scroll). Shot dr-ps147-v4.png.
- Default Douay-Rheims, Psalm 115: prints 10-19 against 1-10. Verse 10 ("I have believed") advertises 55 fragments that belong to Vulgate 115:10 ("in the courts of the house of the Lord").
- Last-verse number differs from the canonical bound (ps.cjs) in: Douay 15, 19, 28, 42, 115, 125, 135, 147, 150; American 1899 15, 19, 42, 125, 135; CPDV 13, 15, 125, 135; Torres Amat 15. I read the verses only for Douay 19, 28, 115, 125, 147, 150: 19, 28 and 150 lose the last verse, 125 gains one. Where the shift starts in 15, 42 and 135 is unconfirmed.
- Fix: (S, now) require the edition's first and last verse to equal `canonical_bounds`, else `linkCtx = null` with a plain note. (M, proper) have the generator emit a per-edition verse map and link through it; that also restores links in the psalms the KJV-type editions recast.

### 3. MAJOR. Scripture is blank for whole chapters, with internal prose shown to the reader (reproduced)
- Any single unmapped verse refuses the whole chapter (M:2992-2994). Blank chapters: Douay-Rheims (default) 6: Jdt 4, Ecclus 29, Is 45, Is 46, 1 Thess 4, 2 Thess 2. American 1899: 9. Clementine 1, Torres Amat 4, CPDV 29, KJV 153, WEB 169, RV 166. KJV and WEB blanks include John 6, John 11, Gen 49, Dan 3 and Mark 9. (blank.cjs; dr-is45.png, kjv-john6.png)
- `humanRefusal` (M:2469) matches one sentence shape only. 1 Thess 4 in the default Bible prints "...conservatively refused under the existing point contract. Checked 2026-10-20 against the four registered Thessalonian verse artifacts..." (dr-1thess4.png).
- Fix (M): show the edition's own chapter unlinked, with one sentence such as "This edition numbers some verses here differently, so its verses are not linked to the commentary." Keep the technical reason out of the page. This changes a pinned refusal rule, so it needs the owner's agreement.

### 4. MAJOR. Sixteen psalms lose verse linking in every edition, with a self-contradictory warning (reproduced)
- Ps 2, 4, 13, 20, 29, 43, 44, 53, 56, 72, 100, 109, 126, 136, 146, 150 (1,539 rows) carry a `displaced` refusal for all 8 editions, the Vulgate ones included. In the Douay the page says commentary is "anchored in Vulgate numbering, and this page will not guess where the boundary moves to in Douay-Rheims", above a Douay psalm in Vulgate numbering. For Ps 2, 4, 13 and 20 I checked that Douay and Clementine verse counts equal the canonical count. 0 verse links on Ps 2 (dr-ps2.png).
- Cause: `_projection.py:298` flags psalms whose English offset from the Vulgate is not uniform, a fact about the KJV-type editions, and applies it to every edition.
- Fix (S-M): in `scripts/_projection.py:displaced_psalms`, do not emit the refusal for Vulgate-numbered editions; or keep the note but stop letting it disable links there (C:1336).

### 5. MAJOR. 91% of the English translations are by Claude, and no closed row says so (computed; UI from code and screenshots)
- 39,852 of 43,748 distinct English-translation fragments name Claude as translator (more.cjs), plus 4,334 Spanish rows. The row chip says only "English translation" (`languageChip`, M:119); "With English" in the finder and "English available" say no more. The translator appears only in the source line after opening. `review: verified` suppresses the "not collated" note (C:756), so nothing else signals it.
- Reader: cannot tell a published scholarly translation from a machine one while scanning. This conflicts with the rule that translation status is never overstated.
- Fix (S-M): derive a `machine` flag from the translator record in the generator; chip "English, machine translation"; add a filter; prefer a human translation where both exist.

### 6. MAJOR. Counts and verse density do not mean what they say (computed)
- An original and its English translation are counted and listed as two fragments. 55,034 of 126,373 rows (44%) are the English half of a pair in the same chapter: Gen 1 "2393 fragments" has 1,424 of them; Philemon 75 of 164.
- Fragments on a whole book or long run count for every verse. 41 whole-Psalter pieces stand on every psalm, so nearly every psalm verse starts at 41 (Ps 150:6 at fewer). 15,090 rows span four or more chapters; 19,560 cover the whole chapter.
- Result: 29,753 of 35,809 verses (83%) reach the top density mark (6 or more), so the mark carries no information, and a one-verse filter leads with general pieces (Ps 115:10: most of the 55 are "Psalms 1:1-150:x").
- Verse link counts ignore hidden authors: after "Hide all", verse 1 still says "15 commentary fragments; read commentary" (C:1341 passes `[]`).
- Fix (M): one row per passage with its language versions inside; count passages; put "On the whole book / whole chapter" in its own group outside per-verse counts; order a verse filter by narrowness of extent.

### 7. MAJOR. One failed commentary request removes the Scripture too, with no retry (reproduced)
- With the book pack answering 503, the page shows only "This chapter could not be loaded: ../browse/structure/catena/books/64-philem.json.gz — HTTP 503" and 0 verses (fail-book.png). `Promise.all` at C:1308 rejects as a whole; the gentler "record did not load" section (C:1360) is reached only on a 404. Re-choosing the same chapter fires no change event, so the reader must leave and return, or reload.
- A 404 is cached for the session as `ABSENT` (C:160), and a transport failure on the first requests ends the page with developer text: "Serve the pages over HTTP, or try ?data=fixture" (offline.png).
- This is not hypothetical: during this review the upstream host once returned an HTML error page for `scripture/57-phil.json`.
- Fragment text failures do recover, but only by closing and reopening the fragment, and nothing says so.
- Fix (S-M): settle the three requests separately; add a "Try again" button to the chapter, fragment and start-up errors; do not cache 404s; rewrite the start-up message.

### 8. MAJOR. Reading state is lost on ordinary actions (reproduced)
- Philemon with 7 author groups and 2 fragments open: changing the Bible closes all of them; so does choosing a verse; Back does not restore them. `openAuthors`/`openFragments` live inside `renderChain` (C:838) and die with each render.
- Order (By author/By verse), layout and hidden authors are not in the URL, so a shared link or reload loses them.
- Fix (M): keep open ids and scroll position per route in module state or `history.state`; when only the Bible changes, re-render only the Scripture column.

### 9. MAJOR. "By verse" repeats and interleaves its headings (reproduced)
- 359 of 1,334 chapters. Genesis 8 reads: Verse 1, From previous chapter (v. 1), Verse 1, From previous chapter (v. 1), Verse 2 (gen8-byverse.png). `commentaryByVerse` (M:2439) gives carried-over and verse-1 fragments the same start, but the page buckets them apart (C:1029).
- Fix (S): sort `crossesBefore` first, then by start.

### 10. MINOR. The verse box refuses what its own placeholder shows (reproduced)
- Placeholder "vv. 3 or 3-8"; typing "vv. 3" gives an error. "v. 3", "3–8" (en dash, which the page itself prints), "3 - 8" and "1:3" are refused too. Hash `verses=03-03` is accepted unnormalised and titled "John 1:03-03". Fix (S): normalise in one function used by the box and the hash.

### 11. MINOR. Printing is all-or-nothing and heavy (reproduced)
- Print on Philemon made 152 text-pack requests (two packs measured 224 and 265 KB, so roughly 35 MB, an estimate). One 503 among them blocks the print: "The complete selection could not be loaded", with no count or name. A second press worked. An opened paired translation is not awaited (`prepare` collects `.fragment-body` only, C:137), so it could print as "Loading…" (unconfirmed).
- Fix (M): print what is open by default, offer "everything", show progress and list failures.

### 12. MINOR. Others
- A deep link's voice is dropped if the reader presses Next before the first render ends (reproduced: `voice=translation:en` gone at 1 John 2). This is deliberate and pinned by `SupersededArrivalVoiceTest`; I recommend keeping the voice when the action is a step within the same book.
- "Hide all" carries into the next chapter: Titus opens at "95 fragments held here — 0 shown" (hidden-titus.png). It is explained and recoverable, and pinned by `AuthorFilterRecoveryTest`.
- Labels leak tokens: "EsthGr 13:1-18", "Sus 1:1-64", "Shown as Os 13:16" (Esther 13, Daniel 13, Hosea 14 in KJV). Bible options end in raw codes "(en)".
- Previous/Next stop at book ends (C:1547).
- "See v. N" silently does nothing when the edition lacks the verse (C:580).

## Maintainability
- The model ships 199 KB (60.9 KB gzipped); without comments it is 21.6 KB gzipped. The live site serves it with comments. About 39 KB gzipped of review history goes to every reader. Strip comments at build and move the history to guidance (S).
- Much of the model defends against polluted prototypes, accessor properties and forged thenables in same-origin JSON the project generates itself. JSON.parse cannot produce accessors or prototypes. The cost is real: simple rules are hard to find. Removing it means retiring the V7-V16 and E1 test classes, so treat it as separate work (L).
- The page byte ceiling pushed logic and prose into the unlimited model file, which is why it is large.
- Unused by page, terminal reader or the model itself: `englishVersionLabels`, `fragmentsOnChapter`, `chapterPasses`, `chapterWitness`, `rowProjection`, `sourceRecord`, `spansChapters` (some are used by tests).
- Duplicated: `hashForChapter`/`currentHashText`/`T.writeHash` build the same address three ways; `fnv1a32` and `bucketName` exist in both M and B; the 59.9375rem query is written twice.
- The terminal reader (`scripts/lectern/adapters/catena.js`) calls about 60 model functions; renames break it.

## What the tests pin (for the redesign)
**Would block a redesign as written**
- Byte ceilings (TP:94-108): catena.js 18,700 B gzipped (now 18,199, about 500 B free), 18,400 without comments; catena.css 9,100 (now 8,582), 6,900 without comments. Raise these first.
- The replay runs the page in a hand-written DOM (TP:2600-2830) with no `closest`, `replaceChildren`, `append`, `dataset`, `toggle`, `innerHTML`, and selectors limited to `#id`, `.class`, `tag.class`. New DOM calls need shim support or a feature test.
- Exact ordered request list for a first load (`PayloadTest`), so splitting or preloading data changes it.
- CSS text: `@media (min-width: 60rem)`; `grid-template-columns: minmax(21rem, 43fr) minmax(0, 57fr)`; `grid-template-rows: auto auto`; `grid-row: 1 / -1`; `position: sticky`; the comment words "independently scrollable"; `.passage-paragraph` with `border-left: 2px solid transparent`, `.projected` with `var(--section-pale)`; `.spans` colour `var(--section-ink)` and weight 600; one shared rule for `.fragment-date/-extent/-language/-length, .author-date, .author-count` with `0.8125rem` and `var(--ink-soft)`; `.lead, .blocked, .refusal` with `1px dashed`; `.refusal` with `0.2rem solid var(--notice)`; exactly one focus rule (`.catena-page .reading:focus-visible`, `outline: 3px solid var(--focus)`); no `:root`, no `--tp-`; `.absence-note/-list/-reason/-partial` must have no rules; `tally` is the one shared class this sheet may restyle.
- Print block: every rule scoped `.catena-page`; hides `.controls-filter > summary`, `.controls .field:not(.print-identity)`, `.author-filter-disclosure`, `.skip-link`, `.banner`, `.fragment-whole`, `.page-footer-nav`, `.footer-interaction`, `.error-recovery`; `.reading { display: block; }`; orphans/widows 3; `.fragment { break-inside: avoid; }`; no `.author` rule; "Browser print ... not a canonical rendering". Forced-colours block for `.passage-paragraph`, `.projected`, `.refusal`.

**Markup in index.html**
- ids: `reference`, `reference-book`, `tally`, `banner`, `reading`, `controls`, `controls-filter`, `book-select`, `chapter-select`, `bible-select`, `language-select`, `prev-button`, `next-button`, `passage-focus`, `verse-input`, `verse-apply`, `verse-clear`, `verse-error`, `read-commentary`, `commentary-finder`, `finder-form`, `finder-count`, `finder-book`, `finder-chapter`, `finder-english`, `finder-open`.
- `<h2 class="reference-line">` with "No chapter shown — needs JavaScript"; exactly one h1; four `Needs JavaScript` options; `<details id="controls-filter" class="controls-filter" open>` wrapping the form, summary "Chapter, verses and translations"; `field print-identity` on the Bible and voice fields; `.static-entry` in main with "needs JavaScript", "rights", links to ../sources/ and ../; no static "Loading" or aria-busy.
- Footer: exactly two `<p>`, one `.footer-interaction`, one `nav.page-footer-nav`, seven listed links, and two sentences ("A chapter with just one author opens that group for you", "find-in-page searches only the text you have opened").
- One `<main>`, one skip link, at least one stylesheet and script, nothing unexpected in head (`browser_page_parts`, tools/public-alpha:7535).

**Classes and attributes read at run time**
- `author`, `author-body`, `author-filter`, `author-filter-disclosure`, `author-toggle`, `chapter-body`, `chapter-name`, `chapter-count`, `verse`, `verse-num`, `verse-trigger`, `passage-paragraph`, `projected`, `paragraph-note`, `chain`, `chain-column`, `chain-expand`, `focus-clear`, `section-heading`, `aside-note`, `notice`, `fragment`, `fragment-body`, `-text`, `-basis`, `-source`, `-whole`, `-author`, `-work`, `-date`, `-extent`, `-language`, `-length`, `-acknowledgement` (must precede the text), `-snippets`, `-context`, `-jump`, `snippet-text`, `spans`, `state`, `paired-english`, `version-title`, `absence`, `absence-note`, `-list`, `-author`, `-work`, `-reason`, `-partial`, `lead`, `blocked`, `refusal`, `catena-error`, `error-detail`, `error-recovery`.
- `data-state` = held, lead, absence, refusal, blocked, error; `data-verse`; `#reading[aria-busy=false]`.
- Not found pinned by the files I searched: layout switcher, mobile tabs, focus chip wrapper, `data-catena=*`, density marks, verse dividers, the By author/By verse control.

**Behaviours worth keeping (these protect a redesign)**
- Hash keys written in order book, chapter, bible, voice, verses; `language` never honoured; invalid values listed and the address left alone; stale renders discarded; one history entry per settled choice.
- Author groups start closed; a sole author opens; controls fold before the first await on narrow screens; focus goes to `#reading` after recovery and to `.chain-column` after a verse click; Expand/Collapse follows manual changes.
- Exact strings: tally and heading counts, "Boundary not established. ", "Held, and not renderable yet", "Believed to comment here — the acquisition list", "— runs across the chapter boundary", "Latin — the author’s own", "English translation" (finding 5 changes this), "Every author is switched off...", "Open this passage in the Source Library", `whole.href = '../sources/#passage=' + ...`.

I skimmed TP by class and searched the other test files; the list may miss a pin inside a long scenario.

## Checked and sound (keep)
- Fragment-to-chapter membership: no fragment sits under a chapter it does not touch, no extent passes the canonical last verse, no verse 0 or null extents, no duplicate ids in a chapter, no unreadable chapter.
- Finder counts equal chapter tallies in all 1,334 chapters. Verse-map counts equal verse-filter counts at first, middle and last verse of each chapter.
- Dated groups are never out of order; every row without a date is explicitly marked undated (61,144 rows, 48%) and kept apart.
- Five fast Next presses render only the last chapter and leave one history entry; Back restores voice and verses.
- KJV Esther 13, Daniel 13 (Susanna plus Bel 1:1), Hosea 14, Malachi 4 and WEB Joel 2 resolve to the right chapters.
- Leads stay separate from held texts; text goes in through textContent only.

## Not checked
Touch devices, Firefox and Safari, the terminal reader, paper output, correctness of the extents themselves, verse shifts inside non-psalm chapters whose totals agree, and whether tests pass (none run).
