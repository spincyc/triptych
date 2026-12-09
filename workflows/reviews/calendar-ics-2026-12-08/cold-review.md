# Independent Blind-Reader Cold Review — Liturgical Calendar `.ics` Feeds (`2026–2036`)

- **Date:** 2026-12-08
- **Deliverable:** `calendar-ics-feeds-2026-12-08`
- **Review standard:** `guidance/editorial.md` (four mandatory blind-reader axes: AI-jargon/pipeline leakage, secular apologetics/defensive hedging, authentic Catholic voice & historical/liturgical accuracy, pedagogy/read-aloud cadence/citations), `guidance/the-shape.md`, `guidance/repository.md`, and RFC 5545.
- **Reviewers:** Three independent read-only subagents with no access to the authoring conversation:
  1. **Reviewer 1 — Saint & Mystery Biographies** (`src/sources/calendar-ics/subjects/00-movable-mysteries.yaml` through `12-december.yaml`, all 385 entries).
  2. **Reviewer 2 — Meditations, Links & Rendered `.ics` Content** (`src/sources/calendar-ics/meditations/01-advent.yaml` through `10-saints-doctors-monks-virgins.yaml`, `calendar-links.yaml`, all `artifact.toml` rights records, and rendered `.ics` feeds across 2026–2036).
  3. **Reviewer 3 — Code, Rubrics, RFC 5545 & Site Integration** (`scripts/_calendar_ics.py`, `tools/calendar-ics`, `tools/tests/test_calendar_ics.py`, `tests/tools/calendar-ics.test`, `tools/public-alpha`, `Makefile`, `README.md`, `library/*.md`, `src/web/browser/liturgy/day.html`, `calendars-index.html`, and all 36 generated `.ics` files).

---

## Summary of Findings & Dispositions

| Review Lane | Blocking | Substantive | Minor | Total | Initial Gate | Post-Remediation Status |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **1. Saint & Mystery Biographies** | 24 | 39 | 15 | **78** | HOLD | **ALL 78 REMEDIATED** |
| **2. Meditations, Links & ICS Content** | 6 | 16 | 8 | **30** | HOLD | **ALL 30 REMEDIATED** |
| **3. Code, Rubrics, RFC 5545 & Site** | 5 | 12 | 8 | **25** | HOLD | **ALL 25 REMEDIATED** |

*(Several findings overlapped across reviewers—e.g., corrupted August/September blurbs, `formularies` jargon leak, `chrism-mass` concelebration anachronism, singular `About the Saint:` on plural/feast entries, same-day meditation repeats, raw Latin borrowed-Mass titles, and Postconciliar rank/Weekday Cycle errors—and were fixed at their single canonical source.)*

### What Passed on First Inspection
- **Axis 2 (Secular apologetics & defensive hedging):** **0 defects** across all 385 biographies, all meditations, all `calendar-links.yaml` titles, and all rubric notes.
- **Public-domain rights hygiene:** **0 defects**; 100% of tracked `source_path` artifacts under `src/sources/works/` carry `storage = "tracked"` and `rights_status = "public-domain"` (historical human English translations, 1843–1930; zero AI-translated CC0 or copyrighted translations).
- **Neutral missal naming:** **0 defects**; neutral typical-edition labels used for all headings and controls, with common names cited once in prose.
- **Homonym separation:** **0 defects** across all 385 subjects.
- **RFC 5545 wire format:** **0 structural errors** across all 36 generated `.ics` files (CRLF, ≤75 UTF-8 octets without codepoint splitting, valid escaping, exclusive `DTEND`, unique `UID`s, `TRANSP:TRANSPARENT`).

---

## Detailed Defect Dispositions

### 1. Saint & Mystery Biographies (`src/sources/calendar-ics/subjects/*.yaml`)

- **B04–B24, S07 (22 truncated/corrupted sentences in `08-august.yaml` & `09-september.yaml`):** **Fixed.** Restored every dropped word/clause across all 8 entries in `08-august.yaml` (`cyriacus-largus-smaragdus`, `romanus-of-rome`, `tiburtius-and-susanna`, `cassian-of-imola`, `eusebius-of-rome`, `bartholomew-apostle`, `hermes-of-rome`, `felix-and-adauctus`) and all 14 entries in `09-september.yaml` (`giles-abbot`, `hadrian-of-nicomedia`, `gorgonius-martyr`, `protus-and-hyacinth`, `nicomedes-martyr`, `euphemia-lucy-geminianus`, `januarius-and-companions`, `matthew-apostle-evangelist`, `maurice-and-companions`, `linus-pope-martyr`, `thecla-virgin-martyr`, `cosmas-and-damian`, `cyprian-and-justina`, `michael-archangel`). Added automated blurb syntax checks (unmatched parentheses, lowercase starts after periods, broken grammar patterns, unexpanded abbreviations) in `scripts/_calendar_ics.py:validate_companions`.
- **B01–B03, S02–S06, M02–M06 (Historical, ecclesiological & liturgical accuracy):** **Fixed.**
  - `vincent-ferrer`: identified Pedro de Luna accurately as *the Avignon claimant Benedict XIII*.
  - `paul-vi-pope`: distinguished encyclicals (*Populorum Progressio*, *Humanae Vitae*) from the apostolic exhortation *Evangelii Nuntiandi*.
  - `hildegard-of-bingen`: separated Benedict XVI's 2012 canonization/Doctor proclamation from Pope Francis's 2021 General Roman Calendar inscription.
  - `chrism-mass`: removed postconciliar concelebration anachronism so the shared blurb is accurate in both 1962 and postconciliar calendars.
  - `hyginus-pope-martyr`: aligned `dates: d. c. 140` with `"around 136 to 140"`.
  - `maria-goretti`: corrected to `"four younger siblings"`.
  - `our-lady-of-sorrows`: noted Pope Pius VII's 1814 universal extension and Pope Saint Pius X's 1913 placement on 15 September.
  - `four-crowned-martyrs`: attributed the five-stonemason account to early Roman martyrologies and their Passion rather than the *Depositio Martyrum* of 354.
  - `most-sacred-heart-of-jesus` (`Friday after the Second Sunday after Pentecost`), `pentecost-sunday` (`celebrated sequence`), `most-holy-name-of-jesus` (`between 1 January and Epiphany`), `pancras-martyr` (`first church of his abbey at Canterbury`), `teresa-of-calcutta` (`Dicastery for Divine Worship`, 24 December 2024), `thomas-aquinas` (`Second Council of Lyon`).
- **S01, M01 (Production jargon):** **Fixed.** Replaced `five seasonal formularies` with `five seasonal Masses` in `saturday-office-of-our-lady` (and tightened `FORBIDDEN_PROSE_RE` to `\bformular(?:y|ies)\b`); replaced `Later hagiography` with `Later tradition` in `twelve-holy-brothers`.
- **S08–S23 (16 verbless opening fragments + `pudentiana-virgin`), S34–S37 (4 dangling modifiers), S24–S33 (10 unexpanded abbreviations in blurbs), S38–S39 (group-martyr `dates`):** **Fixed.** Converted all 17 verbless openings into complete finite clauses, corrected all 4 dangling modifiers, expanded every `c.`, `d.`, `r.`, `Matt.`, `Col.`, and `2 Macc.` inside read-aloud blurbs, and prefixed `d. 1642–1649` / `d. 1745–1862` on group martyrs.
- **M07–M15 + subject `kind` taxonomy (`S-10`/`M1`):** **Fixed.** Standardized lowercase divine pronouns across all 13 files (preserving capitalized direct prayer `"Jesus, I trust in You"`), replaced redundant `dates` on archangels and All Saints/All Souls, rendered untranslated Latin/Italian terms cleanly in English, harmonized proper nouns (`Anthony`, `Fátima`, `Ávila`, `Lyon`, `Peñafort`, `Chosroes II`, `Callixtus`, `Pope Eugene`, `Pope Saint Damasus`/`Paul VI`/`John Paul II`), split all 55+ word periodic sentences, named `Saint Claude La Colombière` in `margaret-mary-alacoque`, and assigned explicit `kind` (`saint` / `saints` / `feast` / `mystery`) to all 385 subjects.

### 2. Meditations & `calendar-links.yaml` (`src/sources/calendar-ics/meditations/*.yaml`, `calendar-links.yaml`)

- **B-02, B-03, S-12, S-13, M-08 (Citations, editions, abbreviations & `Project Gutenberg` leaks):** **Fixed.** Eliminated all 9 botched `edited by`/`translated by at` strings and all 5 `Project Gutenberg eBook 19950` leaks; standardized **1 canonical, verified, abbreviation-free book-style `edition` string per `source_path`** across all 61 unique source artifacts (correcting Burns and Oates 1884 for Bernard, NPNF publication years I-3 1887 / II-7 1894 / II-9 1898, complete 1920 Summa Theologica imprints, and printed Bernard Advent/Christmas sermon headings); expanded all abbreviations in `work`/`locus`/`edition`; added automated citation-lint and single-edition-per-source checks in `validate_companions`; deduplicated repeated book titles between `work` and `edition` in `_format_citation()`.
- **S-11 (`author_role` consistency):** **Fixed.** Standardized all 38 authors to 1 canonical role each (`Church Father and Doctor of the Church`, `Doctor of the Church`, `Church Father`, `Monastic Father`, `Saint`, `Spiritual Author`) and enforced per-author uniqueness in `validate_companions`.
- **B-05 (Pre-1950 Assumption Gospel claim):** **Fixed.** Replaced `schuster-assumption-queenship-best-part` with verbatim public-domain passages from Saint John of Damascus (*Second Sermon on the Falling Asleep of the Mother of God*, Bute 1879 Roman Breviary) for Assumption and Saint Bernard (*Homilies Super "Missus est"*) for Queenship.
- **B-04, S-07, M-01 (Generic-pool isolation, Mary Magdalene, Pentecost, O-Antiphons):** **Fixed.**
  - Isolated generic `by_group` fallback pools in `scripts/_calendar_ics.py:load_companions` so saint- or feast-bound meditations never leak onto unrelated days (unless explicitly flagged `reusable_in_group: true` on genuinely universal passages).
  - Bound `ord-fromage-entering-time-after-pentecost`, `adv-gueranger-fourth-sunday-counts-hours`, `gregory-nazianzen-basil-before-modestus`, `leo-peter-see-humble-shepherd`, `pen-leo-whitsuntide-fast-daily-victory`, and widow/married meditations strictly to their proper feasts/subjects; replaced persona-bound `ambrose-antioch-virgin-martyr-courage` and `jerome-love-holy-scriptures-wisdom` with general patristic passages; separated `ascension` into its own meditation group; added 2 dedicated verbatim patristic meditations for Saint Mary Magdalene (Gregory the Great & Augustine), 5 purely generic `holy-women` meditations, and all 5 remaining Guéranger Advent O-Antiphons (Dec 18–23).
  - Verified all 28 meditation groups hold 4–49 genuinely reusable generic entries (406 total verified verbatim public-domain meditations).
- **S-14, S-15, M-05, M-06 (Boundary cuts, duplicates, source typos & abrupt openings):** **Fixed.** Repaired all 6 mid-sentence/dropped-clause boundaries, eliminated all 5 duplicate/overlapping pairs (0 overlapping 12-word windows across all 406 entries), resolved all 6 M-05 typographical/punctuation blemishes from tracked sources, and extended all 7 mildly abrupt openings.
- **S-08, M3, M-02 (`calendar-links.yaml`):** **Fixed.** Corrected 1962 `corpus-christi` title (`The Most Holy Body of Christ`), `comm-s-sabinae-martyris` group (`martyrs`), `missa-de-s-maria-in-sabbato-*` (`Mass of Our Lady on Saturday`), `litania-maior` (`Saint Mark, Evangelist`), Pentecost Vigil/Octave/Ember Days (`pentecost`), Ascension Vigil/Sunday (`ascension`), 1962 Christmas octave days (`Fifth/Sixth/Seventh Day within the Octave of the Nativity of the Lord` linked to `nativity-of-the-lord`), `Saint John of Damascus`, female Doctors (`doctors`), and paired-saint commas.

### 3. Code, Rubrics, RFC 5545 & Site Integration (`scripts/_calendar_ics.py`, `tools/calendar-ics`, `tools/public-alpha`, `Makefile`, navigation pages)

- **B1 (`day.html` URL contract):** **Fixed.** Changed all `URL:` and `Today's Mass:` links from `?date=...&calendar=...` to canonical `#date=YYYY-MM-DD&missal=<cal>` hash parameters parsed by `day-reader.js` / `reader-state.js`.
- **B2, S-06 (`choiceRequired` colliding obligatory memorials):** **Fixed.** Identified underlying weekdays strictly via `assembly-model.js` candidate `nature == "weekday"`. On all 5 Immaculate Heart + obligatory memorial Saturdays (2026–2036), the underlying Ordinary Time Saturday is emitted as Primary (`Weekday`) and both memorials are emitted as coequal `Optional Memorial` secondaries citing CDWDS Notification Prot. n. 2671/98/L (8 December 1998).
- **B3 (120 dropped 1962 `implied:` commemorations):** **Fixed.** Restored `implied:advent-feria-early`, `implied:advent-feria-late`, and `implied:christmas-octave-day` whenever `disposition in {"attached", "commemorated"}` with exact RG 109 c/d/e notes and seasonal meditations.
- **B4 (`tools/calendar-ics` `EXAMPLES`):** **Fixed.** Recaptured all worked examples via `scripts/replay_examples.py --recapture` and verified `make check-examples`.
- **B5 (Protected `day.html` clipped footer):** **Fixed.** Reverted `src/web/browser/liturgy/day.html` completely so the protected surface remains untouched and links live cleanly on `README.md`, `library/liturgy.md`, `library/traditional-latin-mass.md`, and `library/novus-ordo-liturgy.md`.
- **B-06, S7 (1962 borrowed-Mass ferias):** **Fixed.** Resolved borrowed keys through `_display_title()` (zero raw Latin in English `SUMMARY`) and distinguished `"Mass of the preceding Sunday:"` from `"Appointed Mass: ... (1962 Roman Missal rubric; General Rubrics of the Roman Missal, no. 299)."` Confirmed via `tools/calendar-days:2406-2446` that Ascensiontide ferias borrowing `ascension` through Friday before Pentecost Vigil is explicit 1962 rubric law.
- **S1–S6, S8, S-01, S-03–S-05, S-16, M1–M4, M8:** **Fixed.** Reset per-year `prev_primary_med_id` for 100% single-year vs multi-year determinism (with 0 cross-year Dec 31 → Jan 1 repeats verified); fixed `massChoices` `among[*]["key"]` parsing; tracked full `avoid_ids` set for zero same-day meditation repeats; derived exact Postconciliar ranks (`Solemnity`, `Sunday`, `Privileged Weekday`, `Weekday`, `Obligatory Memorial`, `Commemoration of All the Faithful Departed`); scoped `Weekday Cycle I/II` exclusively to Ordinary Time weekdays/memorials; normalized Postconciliar Jan 4–12 titles per active territorial profile; fixed April 25 `commemoration:greater-litanies` subject lookup via `candidates`; suppressed fake English `Latin title:` lines; removed double-quote collisions (`""`) on block meditations; capitalized `"The Seven Sorrows"`; refined RG 110 wording; added multi-Mass notes for Christmas, All Souls, and Postconciliar Dec 24.
- **S9, S10, S11, S12, M5, M6, M7:** **Fixed.** Aligned all copy and CLI defaults on `2026–2036` (current year + next ten full years); wired `deployment-calendar-ics` into `Makefile` `DEPLOYMENT_SOURCE_MEMBERS`; added CLI flag-conflict refusal, pre-`mkdir` symlink checks, `--no-combined`, pure-ASCII `--plain` transliteration, and full RFC 5545 validation in `handle_check`; moved full rights notice into `X-WR-CALDESC` and shortened per-event footer so every single-year `.ics` stays under Google Calendar's 1 MB import limit; tightened `calendars-index.html` opening paragraph (<300 chars for `og:description`), accessible combined-feed link labels, MB size formatting, and Google Calendar 1 MB import guidance; restricted `companion_source_paths()` to `.yaml` files only; removed dead `"liturgy/calendars/"` route branch.

---

## Final Cold-Review Gate

**PASSED** — All 24 + 6 + 5 blocking, 39 + 16 + 12 substantive, and 15 + 8 + 8 minor findings remediated and covered by automated unit, integration, companion-lint, and RFC 5545 tests (`tools/tests/test_calendar_ics.py`, `tools/calendar-ics check`, `tests/tools/calendar-ics.test`).
