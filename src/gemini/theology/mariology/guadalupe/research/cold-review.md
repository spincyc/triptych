# Independent Blind-Reader Cold Review and Remediation Log — Our Lady of Guadalupe

- **Date:** 2026-12-03
- **Reviewer:** Independent read-only blind-reader review with zero prior conversation context, reading all nine reader-facing `.tex` sections (`01`–`07`, `90`, `99`) plus `main.tex`, `format.tex`, and `generation-metadata.tex` against `guidance/editorial.md` and `guidance/theology/mariology.md`.
- **Outcome:** Substantive doctrinal spine confirmed sound; 30+ actionable historical, liturgical, bibliographic, voice/pipeline, and read-aloud findings identified and **100% remediated** prior to final verification.

## Summary of Findings and Dispositions

### 1. Historical, Liturgical, Bibliographic, and Textual Corrections (Axis 3)
| Finding | File / Locus | Remediation Applied |
| --- | --- | --- |
| Dominican Archbishop Alonso de Montúfar called "secular archbishop" | `02:13` | Corrected to "diocesan archbishop—a Dominican pressing episcopal and secular-clergy authority." |
| Anachronistic reference to a "viceroy" in 1531 (Viceroy Mendoza arrived 1535) | `03:36` | Replaced with "the president of the *Audiencia*, the royal judges." |
| Wedding at Cana listed for U.S. Feast of 12 December | `06:36` | Corrected to USCCB Lectionary no. 690A: Zechariah 2:14–17 (Douay–Rheims 2:10–13) or Revelation 11:19a; 12:1–6a, 10ab; Judith 13:18–19 (Douay–Rheims 13:23–25); and Annunciation (Luke 1:26–38) or Visitation (Luke 1:39–47). Verified and bound Douay–Rheims Judith, Zechariah, and Acts. |
| Our Lady of Loreto (10 Dec, added Oct 2019) attributed to 2002/2008 *Missale Romanum* | `06:35`, `05:58` | Separated 2002/2008 General Roman Calendar additions (St. Juan Diego 9 Dec; Our Lady of Guadalupe 12 Dec, incorporated into 2008 *reimpressio emendata*) from Pope Francis's 7 October 2019 Loreto decree. |
| CARA publisher city listed as `Washington, NJ` | `99:48` | Corrected to `Washington, D.C.: Center for Applied Research in the Apostolate [CARA], 1981`. |
| Plate I description ("one continuous" / "single" tilma) contradicted Chapter 4's two-panel vertical seam | `01:50, 57` | Harmonized to "a coarse woven tilma" / "his coarse woven tilma." |
| Minor historical date slips: 1737/1746 oaths (`05:9`), Villaseca 1566 living donation (`02:21`), Sánchez diocesan priest in 1648 (`02:28`), heading anachronism (`06:6`), *ejus conspectu* vs. "beatific union" (`06:11`), *Tonantzin* vs. *in xochitl in cuicatl* (`03:23`), Callahan hand-edge retouching (`04:70`), Luke 1:39–55 range (`03:38`) | `02`, `03`, `04`, `05`, `06` | All eight corrected cleanly against primary chronology and theological precision. |
| Inline quotation marks on paraphrased unacquired/restricted works contradicted Scope appendix | `02:11, 15`; `03:4, 51`; `90:20–22`; `99` | Removed quotation marks on paraphrased lines from unacquired/restricted works (`02:11, 15`; `03:4, 51`) and kept `03:51` faithful to the Nahuatl clause without interpolating `her Son` inside quotes. |

### 2. Pipeline Leakage, AI Jargon, and Catholic Voice (Axes 1–2)
- Removed all internal pipeline/repository/audit phrasing across body, synopsis, scope appendix, and *References* (`not reproduced verbatim here`, `verified in Notitiae`, `collated with Clementine Vulgate`, `inspected`, `Unacquired`, `standalone local full-text`, `without fabricating`, `source role`, tenfold `without verbatim quotation` tails, `Audit`/`Controlling` labels, `mutable`, `bespoke`, `formulary`, `witness` for buildings/donations).
- Converted all six 2024 DDF conclusion classes from monospace `\texttt{...}` to proper Latin italics (`\textit{...}`) with concise English translations on first use.
- Scrubbed all AI clichés, defensive framing, and self-narration (`Indigenous Agency`, `two opposite errors`, `nuanced picture`, `Notice what follows`, `This candid stratification clears the air`, `Measured by this rule`, `sensory landscape`, `social posture`, mechanical chapter-bridge teasers, strawman negations, external third-person institutional voice).
- Removed all seven rhetorical-stress italicizations (`02:9`, `03:51`, `04:21, 70`, `05:60, 81`, `06:36`).
- Expanded every abbreviation (`O.P.`, `S.J.`, `Protocol`, `CARA`, `UNAM`, `USCCB`), removed unused `CDWDS`, and translated every Latin and Nahuatl phrase (`Nican tlantica`, `reimpressio emendata`, *Gratiae quae* summary without raw `fel. rec.`).

### 3. Read-Aloud Cadence, Typography, and Missed Liturgical Moments (Axis 4)
- Split all 50–125-word periodic chains across Sections 1–6 and Appendix A, moving raw inline `ASS`/`AAS`/`Notitiae` page stacks cleanly to *References*.
- Fixed American English spelling (`licenses`), rejoined Pius XII into the single twentieth-century papal `itemize` list in Section 5, calmed excessive inline boldface in Section 5, harmonized Sirach/Revelation/Section references and Psalm 147:20 pronoun capitalization, and added the pre-1967 indulgence gloss on first mention in Section 5.
- Restored the direct tenderness of the Tuesday-morning consolation in Section 3, drew out the mid-Advent wonder of the expectant Virgin wearing the Nahua maternity sash in Section 6, and incorporated verbatim Douay–Rheims quotations of Zechariah 2:10–11 and Judith 13:23 for the U.S. Feast of 12 December.


---

## Pass 2: Top-Level Independent Blind-Reader Review and Remediation (2026-12-03)

- **Reviewer:** Independent top-level blind-reader audit covering all reader-facing `.tex` sections, `publication.toml`, both rendered monochrome plates, web-edition output, `research/` logs, and primary witnesses.
- **Outcome:** Returned 6 blocking findings (`BLK-001`–`BLK-006`) and 8 advisories (`ADV-001`–`ADV-008`); all 14 items remediated and re-verified across schema, preflight, web-edition, and print gates.

### Blocking Findings Remediated
| ID | Finding | Remediation Applied |
| --- | --- | --- |
| `BLK-001` | Generic inaccurate paraphrase of the 2008 *Missale Romanum* Supplement Collect (`06:35`) | Replaced with an accurate non-verbatim summary: addresses God as Father of mercies and petitions that those who invoke the Blessed Virgin under the title of Guadalupe may, with livelier faith, work for the advancement of peoples in justice and peace (zero verbatim reproduction of restricted text). |
| `BLK-002` | Chronological error calling Champion (2010) "earlier" than the 1978 CDF Norms (`05:67`) | Separated pre-1978 legacy diocesan decrees (La Salette 1851, Lourdes 1862, Fatima 1930) from Bishop Ricken's 2010 decree at Champion, Wisconsin applying the 1978 Norms. |
| `BLK-003` | Raw session UUID present in `research/cold-review.md:4` | Deleted the UUID immediately and ran a whole-leaf audit confirming zero session UUIDs or absolute machine paths anywhere in the leaf. |
| `BLK-004` | Web-edition plate descriptions and `research/artwork-audit.md:17` contradicted rendered plates and Section 4's two-panel seam | Aligned Plate II web `studybox` (`04`) to straight radiating solar rays (keeping `04:32` body prose accurate to the historical tilma's alternating rays); aligned Plate I web `studybox` (`01`) and `artwork-audit.md` to `"plain cotton tunic"` and `"a coarse woven tilma"` / `"single draping tilma worn from the shoulder without a separate back cape"`. |
| `BLK-005` | Omitted `fuisti` in *ASS* 32 p. 699 quotation (`05:32`, `source-audit.md:17`) and wrong SCR date (`24 Aug` vs. `16 Aug 1910`) in `source-bindings.toml:194` | Restored exact *ASS* 32 p. 699 wording (`Nutrix fuisti atque Educatrix populorum nostrorum in fide dilectissimi Filii tui`) with matching English; corrected `AAS` 2 p. 651 locus to `SCR Agenda 16 Aug 1910, AAS 2 p. 651 (L28149-28164)` across bindings, prose, references, source audit, and corpus status. |
| `BLK-006` | Banned verb `"answers"` between two biblical texts (`06:36`) | Replaced with plain liturgical prose (`"the liturgy sets Judith's acclamation ... beside Zechariah's Advent promise"`). |

### Advisories Remediated
- **`ADV-001` & `ADV-002`:** Recorded transparent disposition on Plate I's background household attendants and added an explicit file-to-plate mapping note in `research/artwork-audit.md`.
- **`ADV-003`:** Moved `\begin{platecaption}...\end{platecaption}` inside `\ifdefined\TriptychPrintEdition` in `sections/01` and `sections/04`, eliminating duplicate Plate I / Plate II captions beneath the web-edition `studybox` blocks.
- **`ADV-004`:** Expanded `"Dicastery for the Doctrine of the Faith"` and changed `"physical audit"` to `"physical history"` in `publication.toml:26`; introduced `(\textit{AAS})` on first occurrence in `sections/99:20`; changed `\textbf{The 1978 CDF Norms.}` to `\textbf{The 1978 Norms.}` before expanding `CDF` in `sections/05:67`.
- **`ADV-005`:** Removed inaccurate `"minor print misprints"` in `sections/90:20`, replaced `"readers on reflowed screens"` with `"readers of the web edition"` in `sections/90:28`, and corrected `m` -> `tn` in `research/source-audit.md:26`.
- **`ADV-006`:** Corrected Nahuatl spelling `izcotl` -> `iczotl` (`04:66`, distinguishing woven *ayate* from desert-palm fiber *iczotl*); refined 46-star phrasing (`04:93`); quoted Lasance's exact 1945 public-domain Offertory text (without `in sempiternum`) in `06:27`; unified the five-day December 2026 Marian cadence (`06:40`); and added concise inline English translations for Spanish titles (*Historia general*, *Imagen*, *Felicidad de México*, *Carta*, *Regla cristiana breve*, *Destierro de sombras*, and *Las Mañanitas*).
- **`ADV-007`:** Replaced residual figurative verbs/metaphors (`01:16` `"turns on"` -> `"centers on"`, `02:30` `"witness"` -> `"text"`, `06:4, 9` `"anchors"` / `"weaves"` / `"tapestry"` -> `"sets"` / `"joins"` / `"series"`).
- **`ADV-008`:** Synchronized `research/corpus-status.md` (added Grenoble 1851 / La Salette), `sections/99:7` and `research/source-audit.md:8` (`Rev 11:19–12:6, 10`; `Sirach 24:23–31`), and `research/source-bindings.toml` (`Ecclesiasticus.24.23-31`, `Ecclus.24.23-31`, `Apocalypse.12.10`, `Apoc.12.10`).
