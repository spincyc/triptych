# Source Audit — Assembling the Mass (1962 Roman Missal)

- **Document:** `liturgy/roman-rite/1962/reference/assembling-the-mass`
- **Audit date:** 2026-11-28
- **Binding record:** `research/source-bindings.toml` (schema 2, 69 bindings)

## Summary of Evidence Architecture

Every rubrical, liturgical, historical, and canonical claim in this reference is bound to tracked primary and secondary witnesses in the source library (`research/source-bindings.toml`), grouped into six claim clusters:

1. **`promulgation-1960` & `codex-rubricarum-aas52` (19 bindings):** Pope John XXIII's motu proprio *Rubricarum instructum* (25 July 1960), SRC *Decretum generale* (26 July 1960), the promulgated Latin *Codex rubricarum* (AAS 52, pp. 597–740) and *Novus index dierum festorum* (pp. 985–986), plus fifteen microfilm-verified AAS 52 passage records (`RG 11, 15, 20, 24–25, 30, 71, 91, 109, 111 a, 131, 137`; `RGMR 299, 384, 387, 507`).
2. **`canon-st-joseph-1962` (1 binding):** SRC *Decretum* of 13 November 1962 (AAS 54 [1962], p. 873) inserting St. Joseph into the Roman Canon.
3. **`missale-1962-typica` (33 bindings):** The controlling 1962 Vatican *editio typica* facsimile (`cmaa-facsimile-pdf`, SHA-256 `648fdb8f...518a`), thirty verified passage records covering the 1962 and 1960 decrees, *Rubricae generales* (octaves, final Sunday, Greater Litanies, conclusions 115–116), *RGMR* (votive wording, Seven Sorrows festive scope, Communion of the faithful n. 503, *Oratio super populum* n. 506, voice levels), *Ordo Missae*, *Ritus servandus*, *Canon*, All Souls, Requiem Introit, Immaculate Conception, Christ the King, St. Mark / Rogations, and Christmas Octave commemorations, plus cataloged edition records for the 1962 Benziger reprint *iuxta typicam* and the Missal edition of the 1960 rubrics.
4. **`preface-rubrics-1962` (2 bindings):** Qualified Latin transcription and project-created study English of the 1962 Ordinary Preface rubrics (pp. 284–297), establishing all fifteen universal Prefaces, the Christmas Octave override of St. John (27 Dec), the Common Preface on Thursday Corpus Christi and weekdays of Transfiguration, and every Marian Preface insertion.
5. **`companion-and-commentary` (9 bindings):** Companion liturgical books (*Graduale Romanum* 1908, *Rituale Romanum* 1952, *Caeremoniale Episcoporum* 1948), contemporary 1960 commentary (Patrick L. Murphy 1960 on Preface hierarchy and Last Gospel), ceremonial manuals (Adrian Fortescue 1922; Fortescue & O'Connell 1943, 1962), and pre-1960 comparison / U.S. patronage witness (Francis Xavier Lasance 1945, p. 1114).
6. **`canonical-authorization-2007-2023` (5 bindings):** *Summorum Pontificum* (2007), *Universae Ecclesiae* (2011), *Traditionis custodes* (2021), *Responsa ad dubia* (2021), and *Rescriptum ex audientia Sanctissimi* (2023), strictly segregated in Appendix A to separate present canonical discipline from rubrical assembly.

## Discrepancies Audited and Retained

- **23 vs. 25 July 1960 date:** Front-matter decree of 23 June 1962 in the 1962 Missal prints "23 July 1960" while saying *postero die* for 26 July 1960; AAS 52 pp. 593–596 controls at **25 July 1960**.
- **RG 18 d `XVII` vs. `XXVII`:** AAS 52 p. 599 misprints `XVII`; the 1962 Missal prints `XXVII`.
- **Christmas-octave *Hanc igitur*:** `RGMR 501` mentions one, but the printed Canon prints none.
- **Lasance 1945 council naming:** Calls the 1846 Sixth Provincial Council of Baltimore "First Plenary Council" while accurately reporting the 1846 patronage choice approved by Pius IX in 1847.

## Rights Discipline

Restricted or rights-unresolved witnesses (AAS 52 [1960], 1962 Vatican *Missale Romanum* facsimile new matter, *Caeremoniale Episcoporum* 1948 scan, Murphy 1960 scan, Fortescue 1943) are cited strictly for rubrical rules, appointments, and page locators; no verbatim rubric paragraph or copyrighted translation passage is reproduced in the reader-facing text. Public-domain and project-created witnesses (Lasance 1945, *Graduale Romanum* 1908, qualified Preface rubrics) are clearly distinguished.

## Rejected Leads / Deliberately Excluded Material

- **Pre-1960 rubrical handbooks and pre-1955 hand missals as normative controls:** Rejected as governing rules because 1960 abolished mandatory seasonal collects, Doctors' *Credo*, Corpus Christi Nativity Preface, non-processional *Benedicamus Domino*, commemorated proper Last Gospels, non-Christmas/Easter/Pentecost octaves, vigil anticipation, folded chasubles, and the Communion *Confiteor*. Retained only as historical contrast in Section 8.2 and Appendix A.
- **Postconciliar liturgical legislation (1969 *Universal Norms*, USCCB Holy Day transfers):** Explicitly excluded as non-governing for 1962 assembly (contrasted in Decision Four on External Solemnities).
- **Other providers' drafts (`src/gpt/`, `src/claude/`):** Never consulted, read, or referenced.
