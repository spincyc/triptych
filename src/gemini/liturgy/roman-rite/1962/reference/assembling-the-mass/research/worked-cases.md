# Worked Cases Audit Ledger — Assembling the Mass (2026–2030)

All ten worked cases (covering twenty-seven case-date evaluations across twenty-five distinct civil dates in 2026–2030, with `2026-03-06` and `2026-10-16` each examined in two cases) were programmatically verified on 2026-11-28 against the repository's calendar and rubrical engines (`tools/calendar-days` and `tools/calendar-rubrics`, with `tools/mass-propers` for formulary and contextual-secret lookups, built into `.scratch/wave3-lane5-assembling-mass/browser-data/`). Every run exited with status `0` and returned `"settled": true` on the universal 1962 Roman calendar.

---

## Case 1: Close Precedence Collision and Proper-Seat Transfer

- **Dates:** Thursday `2027-03-25` (Maundy Thursday) and Monday `2027-04-05` (Monday after Low Sunday); contrast Sunday `2028-03-19` (Lent III) and Monday `2028-03-20`.
- **Calendar facts:** 2027 Easter = `2027-03-28`, Low Sunday = `2027-04-04`. 2028 Easter = `2028-04-16`, Ash Wednesday = `2028-03-01`.
- **Conditions:** Universal 1962 calendar; Low Mass vs. non-conventual sung/Solemn Mass.
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for all four dates (`2027-03-25`, `2027-04-05`, `2028-03-19`, `2028-03-20`).
- **Competitors & Precedence (`RG 91`):**
  - `2027-03-25`: Mass of the Lord's Supper (row 2, I class) vs. Annunciation (row 11, I class) → **row 2 wins**.
  - `2027-04-05`: Transferred Annunciation (row 11, I class) vs. St. Vincent Ferrer (row 24, III class) vs. implied Paschaltide feria (row 28, IV class) → **row 11 wins**.
  - `2028-03-19`: Third Sunday of Lent (row 6, I class) vs. St. Joseph (row 11, I class) → **row 6 wins**.
  - `2028-03-20`: Transferred St. Joseph (row 11, I class) vs. Monday of Lent III (row 22, III class) → **row 11 wins**.
- **Impediment result:** Annunciation transfers to `2027-04-05` (`RG 96 a`, no comm. on 25 Mar); on `2027-04-05`, St. Vincent Ferrer and Paschaltide feria are omitted (`RG 111 a`, `RG 26`). St. Joseph transfers under the general rule of **`RG 96`** (next day neither I nor II class) to `2028-03-20` (no comm. on 19 Mar); on `2028-03-20`, Monday of Lent III gets privileged commemoration (`RG 109 e`, Low = 2, Sung = 2).
- **Mass category permission:** Mass of the Office (I-class days exclude II–IV votives and II–IV Requiems; Maundy Thursday excludes all special Masses).
- **Part-by-part assembly:**
  - `2027-03-25`: White, Gloria, 1 Collect (*Deus, a quo et Judas*), Gradual *Christus factus est*, no Credo, Holy Cross Preface, proper *Communicantes*/*Hanc igitur*/*Qui pridie*, modified *Agnus Dei*, no Pax, *Benedicamus Domino*, no blessing, no Last Gospel (with reposition, `RGMR 510 a`).
  - `2027-04-05`: White, Gloria, 1 Collect, Paschal double Alleluia (*Ave, Maria / Virga Jesse floruit*), Credo, Marian Preface (*Et te in Annuntiatione*), *Ite, missa est*, blessing, St. John Last Gospel.
  - `2028-03-20`: White, Gloria, 2 Collects (St. Joseph + Lent III Mon, Low & Sung), Tract, Credo, St. Joseph Preface (*Et te in festivitate*), no *Oratio super populum*, *Ite, missa est*.
- **Residual uncertainty:** Local Titular/Patron of St. Vincent Ferrer (row 12) on `2027-04-05` would still yield to universal row 11 Annunciation and transfer to `2027-04-06`.

---

## Case 2: Privileged Ferias vs. Third-Class Feasts (Mirror Pair + Ember Day)

- **Dates:** Friday `2026-03-06` (Lent II), Friday `2026-12-04` (Advent I), and contrast Friday `2026-02-27` (Ember Friday of Lent).
- **Calendar facts:** 2026 Ash Wednesday = `2026-02-18`, Easter = `2026-04-05`; Advent I 2026 = `2026-11-29`.
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for all three dates.
- **Competitors & Precedence (`RG 91`):**
  - `2026-03-06`: Friday of Lent II (row 22, III class, `RG 25 a`) vs. Ss. Perpetua & Felicity (row 24, III class) → **row 22 wins**.
  - `2026-12-04`: St. Peter Chrysologus (row 24, III class) vs. implied Advent feria before 17 Dec (row 25, III class, `RG 25 b`) vs. St. Barbara (`Comm.`) → **row 24 wins**.
  - `2026-02-27`: Ember Friday of Lent (row 18, II class, `RG 24 b`) vs. St. Gabriel of Our Lady of Sorrows (row 24, III class) → **row 18 wins**.
- **Impediment result:**
  - `2026-03-06`: Ss. Perpetua & Felicity ordinary comm. (Low = 2, Sung = 1; plural Collect/Secret of Common of Non-Virgins I *Me exspectaverunt*, proper Postcommunion *Mysticis, Domine, repleti*).
  - `2026-12-04`: Advent feria privileged comm. (`RG 109 e`, borrowing Advent I orations via `RGMR 299`) + St. Barbara ordinary comm. (Low = 3, Sung = 2).
  - `2026-02-27`: St. Gabriel ordinary comm. (Low = 2, Sung = 1).
- **Mass category permission:** `2026-03-06` and `2026-12-04` are III-class days (admit III-class votives/Requiems; prohibit IV-class); `2026-02-27` is a II-class day (prohibits III- and IV-class votives/Requiems).
- **Part-by-part assembly:**
  - `2026-03-06` (Office Mass): Violet, no Gloria, 2/1 Collects, Tract, no Credo, Lent Preface, *Oratio super populum* (*Da, quaesumus*), *Ite, missa est*.
  - `2026-12-04`: White, Gloria, 3/2 Collects, Gradual + Alleluia, **no Credo** (Doctor, `RGMR 475`), **Common Preface** (`RGMR 483, 498`), *Ite, missa est*.
  - `2026-02-27`: Violet, no Gloria, 2/1 Collects, Tract, no Credo, Lent Preface, *Oratio super populum* (*Exaudi nos*), *Ite, missa est*.
- **Residual uncertainty:** A diocesan III-class feast (row 23) would beat St. Peter Chrysologus on `2026-12-04`, but would still lose to Lent II Friday on `2026-03-06`.

---

## Case 3: Universal vs. Particular Rank and Local Calendar Boundary

- **Date:** Sunday `2030-12-08`.
- **Calendar facts:** First Sunday of Advent 2030 = `2030-12-01`; `2030-12-08` is Advent II.
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true`.
- **Competitors & Precedence (`RG 91`):** Immaculate Conception (row 4, I class; expressly named in `RG 15`) vs. Second Sunday of Advent (row 6, I class) → **row 4 wins**.
- **Impediment result:** Advent II receives privileged commemoration (`RG 109 a–b`, Low = 2, Sung = 2) because Immaculate Conception is Marian, not a feast of the Lord.
- **Mass category permission:** I-class feast (row 4); prohibits all votives (`RGMR 328`) and all Requiems (including funeral, `RGMR 406 a`).
- **Part-by-part assembly (1962 Missal, pp. 437–438):** White, Gloria, 2 Collects (Immaculate Conception + Advent II *Excita, Domine*), Lesson/Gradual/Alleluia/Gospel, Credo, Marian Preface (*Et te in Conceptione immaculata*), *Ite, missa est*, blessing, St. John Last Gospel.
- **Particular-calendar witness & uncertainty:** U.S. Principal Patroness (1846 Baltimore, attested Lasance 1945 p. 1114) overlaps universal row 4; any ordinary diocesan patron or parish Titular (row 12) would instead lose to row 6 and transfer under `RG 96`.

---

## Case 4: Privileged Displacing Ordinary, Duplicate Exclusion, and Inseparable Commemoration

- **Dates:** Sunday `2027-04-25` (Easter IV + St. Mark + Greater Litanies); Sunday `2029-07-01` (Precious Blood on Pent VI); Monday `2027-01-25` (Conversion of St. Paul in Septuagesima).
- **Calendar facts:** 2027 Septuagesima = `2027-01-24`, Easter = `2027-03-28`, Greater Litanies = `2027-04-25`. 2029 Easter = `2029-04-01`.
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for all three dates.
- **Precedence & Impediment:**
  - `2027-04-25`: Easter IV (row 15) beats St. Mark (row 16, II class). Under `RG 111 b`, a II-class Sunday ordinarily admits one commemoration of a II-class feast in Low/conventual Mass, **but omits it whenever a privileged commemoration occurs**. Because Greater Litanies carry a privileged Mass commemoration (`RG 81, 109 f`), St. Mark is omitted and Greater Litanies are commemorated (Low = 2, Sung = 2, Rogation orations).
  - `2029-07-01`: Precious Blood (row 11, feast of the Lord) beats Pent VI (row 15); Sunday omitted under `RG 112 b` (Low = 1, Sung = 1).
  - `2027-01-25`: Conversion of St. Paul (row 24) beats Septuagesima feria (row 28, omitted); inseparable comm. of St. Peter (`RG 110`) joined *sub una conclusione* (counts as 1 oration, Low & Sung).
- **Part-by-part assembly:** `2027-04-25`: White, Gloria, 2 Collects, double Alleluia (*Dextera Domini*), Credo, Paschal Preface (*in hoc potissimum*). `2029-07-01`: Red, Gloria, 1 Collect, Credo, Holy Cross Preface. `2027-01-25`: White, Gloria, 1 compound Collect, **Tract** (Septuagesima), **no Credo**, Apostles Preface.
- **Residual uncertainty:** Whether a Rogation procession takes place on `2027-04-25` (triggering the separate II-class violet Rogation votive Mass) is a local fact.

---

## Case 5: Admitted vs. Prohibited First Friday Sacred Heart Votive

- **Dates:** Friday `2026-03-06` (Lent II, row 22, III class) vs. Friday `2027-07-02` (Visitation of the Blessed Virgin Mary, row 16, II class).
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for both dates.
- **Admission (`RGMR 384–386`):**
  - `2026-03-06`: **ADMITTED** (III-class day + special pious exercises held on that day, *eo die*, `RGMR 385 b`) → Sacred Heart Mass (*Cogitationes Cordis eius*): white, **Gloria YES** (`RGMR 386 a, 431 d`), **3 Collects in Low Mass** (Sacred Heart + Lent II Friday + Ss. Perpetua & Felicity) and **2 Collects in non-conventual sung Mass** (Sacred Heart + Lent II Friday; Ss. Perpetua & Felicity omitted, `RGMR 386 b, 434 a`), Lenten Tract, **no Credo**, Sacred Heart Preface, **no *Oratio super populum*** (`RGMR 506`), *Ite, missa est*.
  - `2027-07-02`: **PROHIBITED** (Visitation is row 16, II class) → Visitation celebrated: white, Gloria, Low = 2 (Ss. Processus & Martinian), Sung = 1, **Credo YES** (II-class feast of Our Lady, `RGMR 475 c`), Marian Preface (*Et te in Visitatione*), *Ite, missa est*.
- **Residual uncertainty:** Factual occurrence of Sacred Heart pious exercises on `2026-03-06`; local II-class feast on `2026-03-06` would block First Friday.

---

## Case 6: Admitted vs. Prohibited Masses for the Dead

- **Dates:** Thursday `2026-10-22` (IV-class feria, row 28), Friday `2026-10-16` (St. Hedwig, row 24, III class), Monday `2026-11-02` (All Souls, row 8, I class).
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for all three dates.
- **Admission (`RGMR 391–423`):**
  - `2026-10-22`: Office Mass borrows Pent XXI (`RGMR 299`, green, no Gloria/Credo, Common Preface `RGMR 498`); **Class IV daily Requiem ADMITTED** (`RGMR 423`, IV-class feria outside Christmastide), **1 oration by rule** (`RGMR 398 a`, plus any *imperata pro defunctis* `458` or private votive prayer for the dead `461`).
  - `2026-10-16`: **Class IV daily Requiem PROHIBITED** (III-class day); Class III Requiem (3/7/30/anniv.) and Class I Funeral **PERMITTED**.
  - `2026-11-02`: **All Souls Day** (Monday, no Sunday transfer); three Class I Requiem Masses (*Fidelium, Deus*; *Deus, indulgentiarum*; *Deus, veniae largitor*), obligatory *Dies irae*, 1 oration (`RGMR 398 a`), Preface of the Dead, *Requiescant in pace*, no blessing.
- **Residual uncertainty:** Any diocesan feast on `2026-10-22` would block the daily Requiem.

---

## Case 7: External Solemnity Distinct from Transfer

- **Dates:** Thursday `2026-06-04` (Corpus Christi, row 3) and Sunday `2026-06-07` (Second Sunday after Pentecost, row 15).
- **Calendar facts:** 2026 Easter = `2026-04-05`, Pentecost = `2026-05-24`, Trinity = `2026-05-31`, Corpus Christi = `2026-06-04`.
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for both dates (on `2026-06-04`, St. Francis Caracciolo omitted; on `2026-06-07`, Pent II wins universally).
- **Admission (`RGMR 356–361`):** On Thursday `2026-06-04`, Corpus Christi takes white, Gloria, 1 Collect, *Lauda, Sion*, Credo, and **Common Preface** (1962 Missal p. 377). Universal Office and Mass on `2026-06-07` remain Pent II (green, Trinity Preface). Where competent authority authorizes the External Solemnity of Corpus Christi on `2026-06-07`, it is celebrated as a II-class votive Mass on this II-class Sunday: white, Gloria, **1 Collect** (Pent II excluded by `RG 112 b`), *Lauda, Sion* (where included by custom or indult), Credo (`RGMR 475 a`), **Preface of the Most Holy Trinity** (`RGMR 482, 494 b`, since Corpus Christi lacks a proper Preface and is celebrated on a Sunday after Pentecost), and *Benedicamus Domino* without blessing or Last Gospel if a Eucharistic procession follows immediately (`RGMR 507 a, 508, 510 a`).
- **Residual uncertainty:** Requires local episcopal legislation or indult.

---

## Case 8: Resumed Sunday after Epiphany in November

- **Dates:** `2026-11-01` (All Saints displacing Pent XXIII), `2026-11-08` (Resumed 5th after Epiphany), `2026-11-15` (Resumed 6th after Epiphany), `2026-11-22` (Last Sunday XXIV).
- **Calendar facts:** 2026 Easter = `2026-04-05` → 3 Sundays after Epiphany, $P = 26$ Sundays after Pentecost → 2 resumed slots (`RG 18`).
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for all four Sundays.
- **Precedence & Impediment:**
  - `2026-11-01`: All Saints (row 11) defeats Pent XXIII (row 15), commemorating it (Low = 2, Sung = 2), with **Preface of the Most Holy Trinity** (`RGMR 482, 494 b`).
  - `2026-11-15`: Resumed 6th after Epiphany (row 15) defeats and **omits** St. Albert the Great (row 24, **III-class** feast — omitted because a II-class Sunday admits no third-class commemorations under `RG 111 b`, Low = 1, Sung = 1).
- **Composite assembly on `2026-11-15` (`RGMR 298`):** Green, *Asperges*, Gloria, 1 Collect, **Pent XXIII chants** (Introit *Dicit Dominus*, Gradual *Liberasti nos*, Alleluia *De profundis*, Offertory *De profundis*, Communion *Amen dico vobis*) + **Epiphany VI prayers & readings** (Collect *Praesta, quaesumus*, 1 Thess 1:2–10, Matt 13:31–35, Secret *Haec nos oblatio*, Postcommunion *Caelestibus, Domine*), Credo, Trinity Preface (`RGMR 494 b`), *Ite, missa est*.
- **Residual uncertainty:** A local I-class Titular/Dedication on `2026-11-15` would take row 12 and commemorate the resumed Sunday.

---

## Case 9: Vigil of the Ascension, Third Rogation Day, and RG 33 Omission

- **Dates:** Wednesday `2026-05-13` (Vigil of Ascension + Rogation III + St. Robert Bellarmine) and Sunday `2026-08-09` (Pent XI + Vigil of St. Lawrence + St. Romanus).
- **Tool check:** `calendar-days` & `calendar-rubrics` exit `0`, `settled: true` for both dates.
- **Precedence & Impediment:**
  - `2026-05-13`: Vigil of Ascension (row 21, printed pp. 349–350) beats St. Robert Bellarmine (row 24, ordinary comm.: Low = 2, Sung = 1). Third Rogation Day has no Office and no privileged comm. (`RG 88`), admitting a separate II-class violet Rogation votive Mass only if procession takes place.
  - `2026-08-09`: Pent XI (row 15) beats Vigil of St. Lawrence (row 26, **omitted** under `RG 33`) and St. Romanus (`Comm.`, omitted under `RG 111 b`).
- **Part-by-part assembly on `2026-05-13`:** White (sole white vigil), **Gloria YES** (`RGMR 431`), 2/1 Collects, Paschal double Alleluia (*Surrexit Christus*), **no Credo** (`RGMR 475`), Paschal Preface (*in hoc potissimum*, p. 350), *Ite, missa est*.
- **Residual uncertainty:** Local Rogation procession on `2026-05-13`.

---

## Case 10: Saturday of Our Lady (Row 27), Common Lookup, and Contextual Dedication Secret

- **Dates:** Saturday `2026-11-07` (Saturday of Our Lady row 27), Friday `2026-10-16` (St. Hedwig Common lookup), Monday `2026-11-09` (Lateran Dedication contextual Secret).
- **Tool check:** `calendar-days` & `calendar-rubrics` (with `--dedication-location outside-dedicated-church` for `2026-11-09`) exit `0`, `settled: true` for all three dates.
- **Resolution & Assembly:**
  - `2026-11-07`: Row 27 Office of Our Lady on Saturday (`RG 78–79`, distinct from row 28, so `RGMR 299` does not apply) → 5th seasonal Mass *Salve, sancta Parens* (pp. [47]–[48]), white, Gloria, 1 Collect (*Concede nos*), no Credo, Marian Preface (*Et te in veneratione*), solemn tone (`RGMR 515 b`). Permits IV-class votives (`RGMR 387`), First Saturday votive of the Immaculate Heart where special pious exercises are held on that day (`RGMR 385 c`), and Martyrology festive Masses (`RGMR 302 c`), but **prohibits** IV-class daily Requiem (`RGMR 423`).
  - `2026-10-16`: St. Hedwig (row 24) proper Collect + Common of Non-Virgins II (*Cognovi, Domine*, printed in full at pp. [37]–[38], optional widow Epistle 1 Tim 5:3–10); white, Gloria, 1 Collect, no Credo, Common Preface (`RGMR 498`).
  - `2026-11-09`: Lateran Dedication (row 14, II-class feast of the Lord) beats St. Theodore (`Comm.`, Low = 2, Sung = 1) and IV-class feria (omitted). Common of Dedication (*Missa Terribilis*, pp. [39]–[41], anniversary orations), white, Gloria, **Credo YES** (`RGMR 475 c`), Common Preface (`RGMR 498`), contextual anniversary Secret (*in ecclesia ipsa dedicata* inside the Lateran vs. *extra ecclesiam ipsam dedicatam* outside).
- **Residual uncertainty:** Local calendar feasts on `2026-11-07`; physical location of celebration on `2026-11-09`.
