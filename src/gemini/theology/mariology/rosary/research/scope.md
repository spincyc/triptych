# Scope and Editorial Plan — The Holy Rosary (`gemini/theology/mariology/rosary`)

## Document Identity

- **Publication path:** `src/gemini/theology/mariology/rosary/`
- **Document type:** `theology-reference-v1`
- **Registered kind:** `marian-rosary`
- **Governing profiles:** `guidance/editorial.md`, `guidance/theology/mariology.md` (Shared doctrinal/source controls, Marian-prayer addendum, Rosary addendum, Currentness and profile gate), `guidance/sources.md`, `guidance/web-editions.md`
- **As-of / checked-through date for mutable discipline:** `2026-11-28`
- **Intended readership:** Catholic laity, families, catechists, seminarians, clergy, and study groups seeking a complete, immediately usable Rosary guide coupled with primary-source biblical, patristic, scholastic, historical, and magisterial exposition of all twenty mysteries.

## Core Questions and Boundaries

1. **Usable prayer first:** Present the complete vocal form of the Holy Rosary — every received vocal prayer in Latin alongside a verified public-domain English witness — and the exact bead sequence of the five-decade chaplet before historical or theological exposition.
2. **Structural distinctions preserved:**
   - Distinguish the historic fifteen-decade Marian Psalter (Joyful, Sorrowful, Glorious Mysteries), Pope St. John Paul II's freely proposed twenty-mystery enrichment adding the five Luminous Mysteries (*Rosarium Virginis Mariae*, 16 October 2002), and ordinary five-decade daily recitation.
   - Distinguish the Rosary as a contemplative pious exercise from Sacred Liturgy and sacramental anamnesis (*Sacrosanctum Concilium* 13; *Marialis Cultus* 48).
   - Distinguish the traditional Dominican and papal attribution to St. Dominic (*ut pie creditur*, St. Pius V, *Consueverunt Romani Pontifices*, 1569) from critical historical evidence of gradual medieval formation (Psalter substitutes, Carthusian *clausulae*, Alanus de Rupe's Confraternity, Pius V's stabilization).
   - Distinguish Fatima's 1917 commendation and optional decade invocation from the Rosary's origins and obligatory core.
   - Distinguish current universal indulgence discipline (*Enchiridion Indulgentiarum*, 4th ed., 16 July 1999, conc. 17 §1; checked through 28 November 2026) from superseded pre-1967 grants and measurements.
3. **Doctrinal boundaries:**
   - Christ alone is Redeemer and sole Mediator between God and mankind (1 Tim 2:5; *Lumen gentium* 60–62; *Catechism of the Catholic Church* 970; DDF *Mater Populi Fidelis*, approved 7 October 2025, published 4 November 2025). Mary's maternal intercession is created, graced, subordinate, participated, and wholly ordered to her Son.
   - Public Revelation closed with the death of the last Apostle (*Dei Verbum* 4; *CCC* 65–67); private revelation (including Fatima) cannot add to, correct, or complete the apostolic deposit and never binds divine and Catholic faith.
   - Spiritual fruits proposed for mysteries are invitations to grace-enabled conversion, never automatic guarantees or mechanical effects.
   - No unverified apparition promises (e.g., "fifteen promises"), invented wound counts, extra-canonical speeches, or apocalyptic timetables are imported as Revelation or historical fact.

## Material Exclusions

- Complete critical edition of the Latin text of medieval *Rosaria* or Carthusian *clausulae* manuscripts (summarized from documented historical scholarship and papal bulls).
- Other chaplets (Seven Sorrows, St. Bridget, Crown of Twelve Stars, Divine Mercy), except where briefly distinguished from the Marian Rosary.
- Verbatim reproduction of copyright-restricted post-1928 magisterial texts (paraphrased accurately by official title, date, and paragraph/concession).

## Visual and Web Equivalence

Five bespoke monochrome graphite plates (Chaplet + Joyful, Luminous, Sorrowful, and Glorious Mysteries) accompany the print edition with live TeX/TikZ overlays; every plate is paired with a complete authored textual equivalent (`studybox`) in the `\else` arm of `\ifdefined\TriptychPrintEdition` so the reflowed web edition omits no substantive content.
