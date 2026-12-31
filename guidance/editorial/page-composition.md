# Page Composition

For anyone who places illustrations or writes TeX beyond plain prose. The
first section is about what the reader sees; the second keeps the same source
working in LaTeX, in the browser's native print build and in Pandoc's web
conversion.

## Illustrations

Compose each illustrated page or spread as one designed field. Vary scale,
crop, placement, grouping and the relation of image to text according to the
subject. An asymmetric, overlapping, inset or marginal layout is welcome when
it helps the reader discover or compare. Whatever the layout, keep a clear
reading order, accurate identification, accessible labels and legibility at
the intended print size; novelty does not excuse ambiguity, clipping,
crowding or padding.

Integrate unframed artwork into the page ground. Use transparency or a
background matched to the publication stock, and remove crop rectangles,
mismatched whites, scanning halos, corner discoloration and hard tonal edges.
Keep a visible image boundary only as an intentional frame, facsimile or
full-bleed treatment with a clear editorial purpose.

Review illustrated pages at full size, and under enough contrast to expose
seams and floating rectangles.

## TeX that survives every build

Non-papal publications that use `src/common/preamble.tex` compile with
`pdflatex` through `tools/print-document build`; `xelatex` is reserved for
papal editions. Browser-native print bundles compile against the pinned
runtime manifest, `src/common/native-tex-runtime.json`. Verify a new leaf with
`tools/native-print-compile prepare` and `compile`.

| Write | Because |
| --- | --- |
| only bundled fonts and TikZ libraries; not `amssymb`'s `msam10` symbols or `\usetikzlibrary{patterns}` | the browser runtime does not carry the others |
| literal `\includegraphics{...}` paths inside print-only branches (`\ifdefined\TriptychPrintEdition ... \else ... \fi`), never through a macro argument | print bundles and the revision stamp discover plates by reading the path |
| no braced group directly after `\noindent` | Pandoc reads `\noindent{\footnotesize ...}` as an argument and silently drops the text |
| no `\addlinespace[...]` between a `longtable`'s final `\\` and `\end{longtable}` | Pandoc reads it as an empty row |
| no `\providecommand` under a name that `scripts/web-shim.tex` already defines | the shim's version wins; its one-argument `\term` collapses table rows written for a two-argument one |
| print-only `\thesection` appendix prefixes inside `\ifdefined\TriptychPrintEdition` | Pandoc otherwise prints empty `Appendix :` headings |
| every `\item` in a `References` section at column 0 | `tools/check-content-preflight --check references-used` finds entries that way |
