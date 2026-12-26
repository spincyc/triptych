# Catena Omnia: mobile, touch, keyboard, screen reader, print

Source at main fa82dc30d. Paths are relative to `src/web/browser/`. Screenshots and scripts are in this directory.
Everything under "Evidence" was measured in headless Chromium 390x844 unless noted; items marked INFERENCE were not.

## Findings

### 1. BLOCKER. The skip link throws the reader out of their chapter to Genesis 1 (S)
- Evidence: open `#book=Rom&chapter=8&verses=28`, press Tab, Enter. Address becomes `#book=Gen&chapter=1&bible=douay-rheims`, page shows Genesis 1, focus falls to `body`, next Tab lands on the "Library" breadcrumb. Same at 1440x900 and 390x844 (`skip-after.png`).
- Cause: the shell's link is `#main-content`; `catena/catena.js:1768-1774` treats every hashchange as an address, and `seedControls` (1580) fills missing keys with Genesis 1. `addressProblems` ignores unknown keys. The source page's own `#reading` link (`catena/index.html:14`) would trigger the same path.
- Consequence: the first control a keyboard or screen-reader user meets destroys their place.
- Fix: in the hashchange handler, if the hash holds none of book/chapter/bible/voice/verses, restore the address with `replaceState` and return. Bind the skip link to `preventDefault()` + `reading.focus()`. Point it past the breadcrumb, masthead and controls. Add a regression test.

### 2. MAJOR. A long fragment has no header, no way out, and no return to place (M)
- Evidence: longest fragment in Romans 8 is 10,169 words = 33,151px = 39 screens; Psalm 118: 13,716 words = 48,035px = 57 screens. 80 of 323 fragments in Romans 8 and 128 of 353 in Psalm 118 exceed 1,000 words. Midway, the only sticky element is the Scripture/Commentary strip; no author, work or verse is visible (`rom8-long.png`). The "Commentary" tab goes to the top of the whole column, not to the open fragment.
- Fix: below 60rem make the open fragment's summary sticky under the strip (author, extent, chevron), so one tap closes it; on close, scroll the summary back into view. Add "Close" and "See vv. N" at the end of each fragment. In single-work groups the author is visually hidden in the fragment row (`catena.css:819-828`), so the sticky form must show it.

### 3. MAJOR. Getting back to the verse loses the reader's place (M)
- Evidence, Romans 8:28: verse at y=415 on screen, scrollY 2219. Tap it, then browser Back: scrollY 602, verse now 2,032px down, focus on `#reading`. "Show whole chapter" leaves the reader at the top of the commentary, with every open author and fragment closed (`openAuthors` and `openFragments` are local to `renderChain`, `catena.js:838-839`).
- A tap travels far: 2,971px in Romans 8, 8,842px from verse 8 in Psalm 118, animated by `html{scroll-behavior:smooth}` in site.css; still moving at 300ms.
- Fix: remember the origin verse; on Back or clear, scroll and focus that verse link. Keep open sets across renders of one chapter. Use `behavior:'instant'` in `focusCommentary` (`catena.js:1480-1487`).

### 4. MAJOR. After a verse tap the results heading is under the sticky bar, and the verse's words are gone (S-M)
- Evidence: heading at 20-44px under a 56px strip at 390; 0-25px under the 51px workspace bar at 1440; same at 720x450 (`tap-rom8-390.png`, `tap-rom8-1440.png`). First author starts at 422px of 844. The focus chip says "Focused on Romans 8:8" but does not quote it; the verse is 2,462px above.
- Fix: `scroll-margin-top` on `.chain-column`, `.chapter`, `.fragment`, `.author` (strip height + 0.5rem narrow; `--catena-sticky-top` wide). Put the verse text in the chip on narrow screens. Move the availability and leads caveats (about 110px) below the author list or into one disclosure.

### 5. MAJOR. Verse numbers are the main control and the smallest target (S)
- Evidence: 14.8px high, 26-37px wide, on every chapter; number 11.6px, count 9.9px. 9px above or below centre hits plain text. Every other mobile control in the main content is 44px high.
- Standard: WCAG 2.5.8 exempts targets inline in a sentence, so this is probably not an AA failure. It is a usability failure.
- Fix: `position:relative` on `.verse-trigger` and a transparent `::before` with `inset:-7px -6px` (line pitch is 28.6px, so rows do not overlap). `::after` is already taken by the count. Consider making a tap anywhere on the verse select it.

### 6. MAJOR. Keyboard path to a named author on a verse is long, and there is no heading route (M)
- Evidence, Romans 8:28 to Chrysostom at 390: 42 Tabs, Enter, 10 Tabs, Enter, then one more Tab and Enter for the first fragment: 53 Tabs. Through the verse box: 9 Tabs, Enter, 7 Tabs, type, Enter, 4 Tabs, Enter, 10 Tabs, about 30. Psalm 118:105 is 128 Tabs at 1440; first author there is Tab 197 at 390.
- Five headings on the whole page. Authors and Scripture are `summary` elements with no heading; By-verse dividers are `li role="presentation"` (`catena.js:1035-1037`).
- Fix: wrap the author name in `h3` inside its summary; give Scripture an `h2`; make verse dividers `h3`. Roving tabindex on verse links (one Tab stop, arrows between verses). Add a second skip link, "Skip to commentary".

### 7. MAJOR. The mobile strip reports the wrong pane (S)
- Evidence: 20 screens deep in Chrysostom, "Scripture" is still highlighted (`rom8-long.png`). After "See vv. 3-9" returns to Scripture, "Commentary" stays pressed. State changes only on tab click and render (`catena.js:103-118, 1388`).
- Fix: IntersectionObserver on `.chapter` and `.chain-column`; use `aria-current="true"` in place of `aria-pressed`, since these are jumps inside a navigation landmark.

### 8. MAJOR. Focusing a field will zoom the page on iPhone (S)
- Evidence: computed font 14.4px on selects, 14.72px on the verse box. `shared/browser-core.css:439-444` sets 1rem to prevent this, but `.catena-page .field select` (`catena.css:218-224`) outranks it and `.passage-focus input` (`catena.css:206`) is not covered.
- INFERENCE: iOS Safari zooms on fields under 16px; not tested on a device.
- Fix: `font-size:1rem` for both inside the `max-width:59.9375rem` block. Add `enterkeyhint="go"` to the verse box.

### 9. MAJOR. Print wastes paper and leaks screen furniture (S-M)
- Philemon 1:8, 15 fragments: 45 A4 pages with everything held, 25 with English only. One page is blank, two hold under 210 characters (`print-sheet.png`), because `.fragment{break-inside:avoid}` (`catena.css:1940`) applies to multi-page fragments.
- Commentary counts print inside Scripture ("1 ·15 Paul, a prisoner"). `catena.css:1897` is outranked by `catena.css:506`. The "Library" breadcrumb also prints (`shared/browser-core.css:1056` omits it).
- The browser's own print command gives one page saying "not ready to print" (`printdirect.pdf`). It is honest, but a phone reader using Share > Print meets it first.
- Fix: drop `break-inside:avoid` on fragments, keep it on heads and source lines; add `.verse-trigger[data-commentary-count]::after` to the print reset; hide `.breadcrumb`; offer "open fragments only".

### 10. MAJOR. Next chapter is out of reach (S)
- Evidence: Previous/Next sit inside a closed disclosure (two taps from the top). At the end of the chapter there is no step control; Romans 8 is 8,165px, Psalm 118 13,912px, both with every author closed.
- Fix: Previous/Next at the end of the commentary, and compact arrows beside the reference on narrow screens.

### 11. MODERATE-MAJOR. Scripture is hard to listen to (S)
- Evidence: verse-link labels ("Verse 8 — 23 commentary fragments; read commentary") total 1,980 characters against 4,783 of Scripture in Romans 8 (41%), 9,044 against 13,779 in Psalm 118 (66%).
- Fix: label "8, 23 comments"; put the instruction once in the Scripture region's description.

### 12. MINOR
- 595px of 844 passes before the Scripture heading, 665px before verse 1 (713px at 360x740; 546px at 768; 608px at 720x450, which is below that 450px screen). Print alone takes a 44px row. First commentary row: 3,544px Genesis 1, 3,876px Romans 8, 9,576px Psalm 118, 2,576px Philemon. Fix: put Print in the footer or reference line on narrow screens, and compress the shell header. (M)
- Loading and filtering are silent: opening a fragment, Hide all and author checkboxes change nothing in a live region. Fix: `T.statusLine` after `applyFilter` and after a text loads. (S)
- `document.title` is "Catena Omnia · Triptych" for every chapter, so tabs, history and screen readers cannot tell them apart. Fix: "Romans 8:8 · Catena Omnia". (S)
- Work titles carry no `lang`: 0 of 347 in Romans 8, most of them Latin. Fragment bodies are tagged correctly. Needs a title-language field; do not guess. (M)
- No dark theme: `color-scheme: only light` in site.css; dark emulation gives identical colours. A site-wide decision for the owner. (L)
- Verse-box border is 1.88:1 and grouped-button border 2.92:1 against the page; WCAG 1.4.11 asks 3:1 where the border identifies the control. (S)
- Filter authors is 1,057px (1.25 screens) in Genesis 1 with ragged columns (`gen1-filter.png`). Fix: one column, with a Done button. (S)
- `#book=Phlm` is refused with "Address not used"; only `Philem` works. Fix: accept common abbreviations. (S)

## Good; keep
- No horizontal overflow at 320, 360, 390, 720, 768 or 1440, with a long fragment open, or under WCAG text spacing. At 200% root font there is none at 390 and 5px at 320.
- All sampled text passes AA (lowest 4.64:1, the verse count). The page mark at 3.06:1 is decorative.
- A 3px focus ring on every Tab stop walked. A real touch tap does not draw the ring around the column.
- Focus stays on Next after a chapter change. Each render announces one concise line rather than the chapter.
- `lang` on fragment bodies (en, la, grc, es) and on Scripture.
- Reduced motion is honoured in the CSS and JS (read, not run).
- The no-JavaScript page is truthful, with every control disabled (`nojs.png`).
- Print refuses an incomplete selection instead of printing it silently.
- "See vv." focuses the exact verse and clears the sticky strip.

## Not checked
Real phones, iOS Safari, Firefox, VoiceOver/TalkBack/NVDA, forced colours, landscape phones, Lectern, Print on Genesis 1 or Romans 8, print at Letter size. Contrast used solid background colours, not the page's faint gradients. 200% zoom was emulated as 720x450. Tab counts for Romans 8 and Psalm 118 come from DOM order; the Philemon order was walked with real key presses.
