# lectern — the terminal reader

`tools/lectern` reads the site's corpus in a terminal, using the same
source-owned derivations, publication filters and browser models. It loads
selected records through the local untracked thin index under
`build/corpus-index/` (or `TRIPTYCH_CORPUS_INDEX_ROOT`) instead of building
the complete set of browser products before opening a reading.

Both `open` and `snapshot` check index membership against Git and dirty paths,
lazily building or incrementally refreshing the local index when absent or
stale, then read the discovery metadata and canonical dependencies the selected
view needs. Actual input bytes are SHA-256 verified before use. Startup never
starts a full site or browser-data build. The complete contract is in
[Web data](../../guidance/web-data.md#local-discovery-index-and-ordinary-indexed-reading).

Interactive startup paints a loading screen while the index check and initial
chained loads finish. The screen reports preparation errors; `q` or `ctrl+c`
closes it. The check runs once, in a worker thread, and the first reading
session opens on that same checked membership; a restarted bridge checks
afresh. The check starts no producers, so cancelling simply discards it.
Snapshots check synchronously before their settling timer, report progress to
stderr, and emit only the completed drawing on stdout.

Install the pinned dependencies once with `python3 -m venv
.scratch/lectern-venv` and `.scratch/lectern-venv/bin/python -m pip install -r
requirements-tui.txt`. The ordinary command automatically selects that environment
in isolated Python mode and puts its executables on the child-process PATH.
Conflicting Python import-path and home settings are removed for those children.
An installed converter under `.scratch/web-edition-toolchain` is also found
automatically; `--help` documents its explicit installation. No shell activation
or cache/PATH exports are needed. Without a local environment the current Python
is used; a broken local environment is refused, with setup help still available.
Ordinary startup never installs packages or downloads tools.

The bridge holds one index membership view for its Node process lifetime and
passes immutable, verified bytes to the browser realm. It checks newly consumed
canonical bytes against that view; changing sources requires index maintenance
and a new reader session. Selected projections have a bounded memory cache and
a disposable disk cache under `.scratch/reader-data`, bound to code, history
and verified dependencies. Calendar-wide derivations that every selected Mass
needs are computed once per session and re-verified on reuse, as
[Web data](../../guidance/web-data.md#tracked-discovery-and-ordinary-indexed-reading)
states. `TRIPTYCH_BROWSER_DATA_ROOT` still controls Make-built browser data for full
publication builds; it is not the ordinary reading cache.

Opening a publication can invoke its pinned converter for that edition. Other
views do not wait for unrelated publication conversions. Installation,
checkout and maintenance commands are in
[Reader setup and performance](../../docs/reader-performance.md).

## The one rule

**Every derivation keeps its existing owner.** A view reads a verified record
or asks the producer or browser code that already owns its derivation:

| Owner | How the reader reaches it |
| --- | --- |
| a browser model (`src/web/browser/**/*.js`) | `bridge.js`, one long-lived node process set up as a page's realm |
| a page's own renderer (`Triptych.renderProper`, …) | the same realm, against `dom.js`, read back as blocks of styled runs |
| a selected data record | `data.py` verifies dependencies; the existing producer supplies the logical browser payload through `bridge.js` |

Where a page keeps its logic or its sentences inside its own closure — the
Day page's "Why this Mass" and the history model —
`adapters/page-slice.js` slices them out of the page source and runs them
here, as `scripts/_act_history_preview.py` already does; a slice whose marker
moves throws rather than falls back. Law (`src/web/browser/law/`) exports its
shared DOM-free `code-model.js` and `law-model.js` directly, so `adapters/law.js`
loads them without source slicing or `PORT:` duplication. What even a slice
cannot reach is repeated with its source line: a sentence as `// page: catena.js:571`.

A choice the data leaves open — a Mass the rubrics permit either way, a form,
a territorial branch, a lectionary cycle, a translation witness — is shown as
open and made only by the reader. No coequal option is chosen by incidental
order; declared page and source defaults retain their stated basis. Nothing
missing is filled from elsewhere: an absence is stated where the text would
have been, with the reason the data gives.

## Day and Propers

Day (`1`) starts with a civil date and the browser's calendar resolution.
Propers (`2`) starts with a particular formulary, independently of a date;
without a selection it opens Browse. Both use the browser's semantic event
order, Proper and Ordinary renderers, source witnesses, rights qualifications
and coverage notices. Missal mode seats the Propers in the selected Ordinary.
Missing text and unresolved source conditions remain explicit.

At Christmas or on All Souls, press `s` to choose among the forms printed in
the selected missal. The reading names the active form. On a date for which
the calendar supplies no principal Mass, Day explains the gap. When the source
lists other formularies, `s` opens them with their calendar standing and can
return to the calendar appointment.

| Key | Reading action |
| --- | --- |
| `c`, `o`, `b` | Next missal, oration language, or Bible edition |
| `,` | Open reading settings grouped by celebration, prayers and Scripture; on Day in Missal mode, also the sprinkling and the prayers after Low Mass |
| `↑`, `↓`, `PgUp`, `PgDn` | Scroll the focused reading by one line or one page, with a line of overlap |
| `m`, `r` | Toggle Missal mode; show or hide Ordinary rubrics |
| `L` | Choose the Ordinary language independently, in Missal mode |
| `B` | Pair Latin prayers with the selected language, or return to that language alone |
| `K` | Choose or remove a named Latin Bible companion; each Bible retains its own numbering and refusals |
| `w` | Choose an oration witness available within this Mass, including partial witnesses |
| `s` | Choose an offered Mass, form, cycle, Ordinary option, or source reading path |
| `i` | Open Contents at the actual semantic units; choose a destination without returning to the beginning |
| `Ctrl+O` | Open the source for the current prayer and its appointed form |
| `d` | Open Study: calendar, coverage, placement, sources and full translation notes |
| `v`, `V` | Toggle Compare, or choose its peers |
| `u` | Copy and display the canonical website URL for this reading and semantic location |
| `g` | Enter a date or reader URL on Day; enter a reader URL on Propers |
| `f` | Show or hide navigation; on compact screens, swap navigation and reading |
| `?` | Show the current surface's full help and calendar-mark legend |

Day also provides previous/next day with the left/right arrow keys, previous/next week
with `[` and `]`, previous/next month with `{` and `}`, and Today with `t`.
Its `p` opens the current formulary in Propers while preserving its material
reading choices. Propers provides `/` search and `[`/`]` movement within the
current browse or search result. The selected form stays highlighted; search
results show language availability before opening a reading.

Day Compare resolves the same date independently under two missals and an
explicit shared territorial context. Propers Compare keeps the formulary
independent of a date and offers supported pairs of oration languages,
lectionary cycles, source reading alternatives, translation witnesses or Bible
editions. Both use the production comparison builder, including its refusals;
neither resolves a coequal choice merely to make a comparison succeed.

Reader URLs use the browser's validation and canonical serializer and the
publisher's declared site origin. Import accepts canonical and retained Day
and Propers routes, preserves unknown and inert legacy hash fields, and
replaces prior semantic choices with the explicit URL state. A bare Propers
route opens Browse. Invalid locations and custom browser data roots are
refused: this reader consumes the published checkout data. Sharing also
reports when a narrowed territorial Read view has no equivalent browser URL.

Selecting Missal mode focuses the reading and folds its navigation. Source
credits and qualifications accompany their texts. Study holds detailed
coverage and unresolved Ordinary conditions. When the selected Mass or form
has a source link, Reading settings opens its witnesses by language, edition
and scope, with the exact locus and full URL. A weekday’s selected prayer
source is available alongside the dated Mass. Ordinary sources follow the
elements actually present, including the selected Eucharistic Prayer. Press
`o` to open the source in the default browser or `c` to copy its URL.
With lynx, w3m, links or ELinks installed, `t` opens the source in that
terminal browser and returns to the same reading on exit. The speaker marks include ℣ for a
versicle, ℟ for a response, P for priest and S for server.

Standalone 1962 Propers settings includes “Seasonal and votive chants” for
a formulary with a printed off-date provision. Select its season to consult
the exact page. Where a Common has the appointed chant, the source window
shows the held bilingual wording or the selected Bible reconstruction.

For a memorial with its own Collect, Reading settings lists the Prayer over
the Offerings and Prayer after Communion separately. Choose a source and
a named Common form to open that exact prayer in Propers. On Day, Current
feria identifies the dated weekday when the calendar supplies one. An
Ordinary Time feria with a choice of prayer formularies opens its eligible
owners. Returning to Day restores the memorial reading.

January weekdays use the civil weekday and the local Epiphany date. The
dated reader seats the Collect, Prayer over the Offerings and Prayer after
Communion in the Mass. A standalone January formulary offers its weekday
and phase under Reading settings. Its source view opens the Latin missal
with `o`, the English missal prayers with `e`, the English antiphons with
`a`, and the governing rubric with `r`.

Below 90 columns, Day and selected Propers readings start with the text;
an unselected Propers entrance starts with Browse. `f` swaps the two surfaces,
and `/` reveals Browse before focusing search. At wider sizes, `f` toggles the
side panes. Contents and ordinary reading changes preserve a corresponding
semantic location, including through bilingual reflow and mode changes.

The terminal uses keyboard navigation and scrolling, modal Study and choice
dialogs, and terminal clipboard support. Propers Compare stacks corresponding
units; Day can place their sides in columns. Browser print, touch controls and
font enlargement retain their native implementations. These presentation
differences do not create another liturgical model or substitute source text.

## Catena commentary

Press `i` to find a chapter with held commentary. Type a book name, canonical
token or reference, or Tab to **Chapters with English excerpts** (`☐` / `☑`) and
press Space. Each result gives the chapter’s excerpt count and how many are in
English. Enter opens a single match or focuses the results for selection.
Opening a result shows the whole chapter in all commentary voices and keeps
your author exclusions. `g` accepts any canonical reference, `h`/`l` (or
`←`/`→`) step chapters, `[`/`]` step books, and `j`/`k` (or `↑`/`↓`) scroll and
move in Scripture, chain, commentary, and drawers. Below 130 columns the books
sidebar auto-collapses to give Scripture a wider reading measure (`G` toggles
it). Below 90 columns Scripture stacks above commentary while keeping Scripture
visible even in cramped terminals (`f` toggles the chapter strip and books
sidebar; manual pane choices survive resizing).

`B` chooses a named Scripture edition with its language and numbering; `V`
chooses a commentary voice available at this chapter; lowercase `b` and `v`
cycle through the same choices while preserving your Scripture scroll position
and chain selection on Bible switches. `r` focuses commentary on a Vulgate
verse or range, highlighting and scrolling those verses in Scripture when
canonical numbering applies; `x` excludes or restores authors; `o` toggles the
chain between **By author** and **By verse** order. `Tab` switches directly
between commentary and Scripture in one keypress. Single-author chapters (such
as Catena Aurea Gospel chapters) arrive open; multi-author chapters arrive with
authors closed (`A` opens or closes all authors).

Press `Enter` on a fragment to read it side-by-side inside the docked
commentary pane directly beside the visible, verse-highlighted Scripture text
(with structured Catena Aurea lemmas, bold patristic speaker attributions,
muted transitions, and dim editorial notes). `n` and `p` step to the next or
previous fragment in place while syncing Scripture’s highlight and scroll. Press
`z` to zoom the commentary to fullscreen and `z` or `Esc` to return to
side-by-side; `Esc` or `Backspace` closes the commentary pane and returns focus
to that fragment in the chain.

Where a held fragment declares reviewed passage excerpts, opening it shows the
excerpts matching the selected canonical chapter or verse range. The shared
browser model validates and slices the unchanged source text; each excerpt
keeps its own extent, locator and selection basis. Press `c` to read the complete
source passage (scrolling near the matched excerpt) and press it again to
return to the excerpts. `s` opens the current passage in the Source Library.
Without an applicable excerpt the reader shows the complete natural fragment.
Required licences (`Licence:`) always remain visible above the prose.

When a source passage has a reviewed link to an English version, press `e` to
toggle paired English inline beside the original text (letting you read
Scripture, original Latin, and English simultaneously). If several editions are
linked, select one in the picker by its edition, locator, and distinguishing
clause. Each English reading keeps its own translator, licence, extent, and
source-library action.

Acquisition leads live in a separate dashed-border drawer toggled with `L`
(hidden by default when held fragments exist, and shown automatically on
chapters with no held fragments). Under a translation voice, translation
research notes live in a scrollable drawer toggled with `a` or by selecting the
research-notes item at the bottom of the chain.

## Source Library

The finder opens with compact metadata for the first page of works. Browsing
forward loads further discovery shards; a search, filter or different sort
loads the metadata needed to search the complete catalogue. A partial load is
never reported as a complete search. Edition details and passage text remain
separate selected reads. The browser and terminal share the finder model,
rights dispositions, exact edition identities and passage links.

## Law

Law (`8`) is the sole canonical workspace for Catholic canon law (the
*Corpus Iuris Canonici*, the 1917 Pio-Benedictine Code, the 1983 Code of Canon
Law, and the 1990 Eastern Code). It runs directly on the shared DOM-free
`src/web/browser/law/code-model.js` and `law-model.js` modules without source
slicing. History's legacy `code-of-canon-law` slice routes directly to Law.

| Key | Law action |
| --- | --- |
| `g` | Exact citation lookup (`c. 1095`, `CIC 1983 c. 750 §2`, `CIC 1917 c. 1081`, `CCEO c. 1`, `D. 1 c. 1`, `X 1.2.1`); never falls back to substring search |
| `/` | Bilingual full-text search across official Latin texts, working English translations, division rubrics, and acts |
| `j` | Jump to any linked canon, act, sourced *fontes* parallel, intra-Code citation, Source Library witness, or Triptych publication |
| `L` | Cycle text display: Bilingual (Latin + working English), Official Latin, or Working English |
| `b` | Filter lookup, search, and acts list to one body of law |
| `a`, `enter`, `x` | Focus legislative acts; read the open act whole; inspect the law as it stood after that act |
| `s`, `o`, `e` | Browse canonical division structure; bodies/commonality/witnesses; scope & extent |
| `u`, `G` | Show shareable `/law/#…` URL; open a pasted `/law/#…` URL or hash |

CLI flags: `--surface law [--canon CITE] [--line CODE] [--act ID] [--unit ID]`.

## Layout

| File | What it is |
| --- | --- |
| `app.py` | the shell: top bar, surfaces by digit, help, themes |
| `surface.py` | the base every surface extends: built on first open, `follow(**intent)`, `where()` |
| `__init__.py` | dependency-free surface digits, labels, and module names shared by the CLI and runtime |
| `surfaces/<name>.py` | one surface per page of the site; `surfaces/__init__.py` loads them in the shared order |
| `adapters/<name>.js` | the node side of a surface: calls the page's model in the page's order |
| `bridge.js`, `bridge.py` | the node realm and its Python client; `bridge.call(adapter, fn, *args)` |
| `data.py` | the indexed reading session and disposable cache of selected projections |
| `dom.js` | the document the page renderers write to, and `read()` back to blocks |
| `widgets.py` | `Panel`, `ScrollPanel` (rounded, titled boxes), `Ink` (theme-aware text), meters |
| `strip.py`, `month.py` | the chapter strip and the month grid |
| `timeline.py` | the scrolling box-drawn timeline and route map, and `Doc` (prose with hanging indents) |
| `missal.py` | styles the browser-rendered Proper and Ordinary blocks, cues and explicit absences |
| `reader_navigation.py` | Contents and scroll positions over stable event IDs; canonical link display through the publisher's URL owner |
| `dialogs.py` | `Ask` (a line of input), `Pick` (one of several), `Reading` (a long text) |
| `webedition.py` | a web edition set for a terminal: the site's locked Markdown renderer (`scripts/_markdown_render.py`), then pandoc's `ansi` writer; refuses rather than falls back |
| `theme.py` | palettes; one accent per surface (`$day-color`, `$catena-color`, …) |
| `snapshot.py` | the reader drawn headlessly, for `lectern snapshot` and the tests |

## Writing a surface

A surface subclasses `Surface`, sets `key` (its digit) and `label`, mounts its
panes in `build()`, and loads in a `@work(thread=True)` worker that calls the
bridge and hands the result back with `self.deliver(...)`, which drops the
answer of a request a newer one has superseded. Text is built
with `Ink`, whose styles may name theme variables (`"bold $catena-color"`), so
it follows a change of theme. Colour is never the only carrier of a meaning:
every state it marks is also written in words or a glyph with a legend.

`tools/lectern snapshot --surface <name> --size 140x40 [--keys a,b]` draws it
without a terminal; `--format svg` gives a picture to look at.
