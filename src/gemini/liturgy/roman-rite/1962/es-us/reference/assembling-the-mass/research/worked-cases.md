# Registro de casos resueltos — Cómo se compone la Misa (2026–2030, es-US)

Los diez casos resueltos de la edición en español (veintisiete evaluaciones de fecha-caso distribuidas en veinticinco fechas civiles distintas entre 2026 y 2030, analizándose `2026-03-06` y `2026-10-16` en dos casos cada una) corresponden exactamente a las resoluciones universales del calendario romano de 1962 verificadas algorítmicamente mediante `tools/calendar-days`, `tools/calendar-rubrics` y `tools/mass-propers` con salida `0` y `"settled": true` sobre el calendario universal de 1962.

---

## Caso 1: Colisión estrecha de precedencia y traslado con sede propia

- **Fechas:** jueves `2027-03-25` (Jueves Santo) y lunes `2027-04-05` (lunes tras *in albis*); contraste domingo `2028-03-19` (Cuaresma III) y lunes `2028-03-20`.
- **Datos de calendario:** Pascua 2027 = `2027-03-28`, Domingo *in albis* = `2027-04-04`. Pascua 2028 = `2028-04-16`, Miércoles de Ceniza = `2028-03-01`.
- **Condiciones:** Calendario universal de 1962; Misa rezada frente a Misa cantada no conventual o solemne.
- **Competidores y precedencia (`RG 91`):**
  - `2027-03-25`: Misa de la Cena del Señor (fila 2, I clase) vs. Anunciación (fila 11, I clase) → **vence fila 2**.
  - `2027-04-05`: Anunciación trasladada (fila 11, I clase) vs. san Vicente Ferrer (fila 24, III clase) vs. feria pascual implícita (fila 28, IV clase) → **vence fila 11**.
  - `2028-03-19`: Tercer Domingo de Cuaresma (fila 6, I clase) vs. san José (fila 11, I clase) → **vence fila 6**.
  - `2028-03-20`: San José trasladado (fila 11, I clase) vs. lunes de Cuaresma III (fila 22, III clase) → **vence fila 11**.
- **Resultado del impedimento:** Anunciación pasa al `2027-04-05` (`RG 96 a`, sin conmemoración el 25 mar); el `2027-04-05` se omiten san Vicente Ferrer y la feria pascual (`RG 111 a`, `RG 26`). San José pasa por regla general (`RG 96`) al `2028-03-20` (sin conmemoración el 19 mar); el `2028-03-20` el lunes de Cuaresma III recibe conmemoración privilegiada (`RG 109 e`, rezada = 2, cantada = 2).
- **Admisión de categoría:** Misa del Oficio (los días de I clase excluyen votivas II–IV y réquiems II–IV; Jueves Santo excluye toda Misa especial).
- **Composición:**
  - `2027-03-25`: blanco, *Gloria*, 1 Colecta (*Deus, a quo et Iudas*), Gradual *Christus factus est*, sin *Credo*, Prefacio Santa Cruz, *Communicantes*/*Hanc igitur*/*Qui pridie* propios, *Agnus Dei* modificado, sin paz, *Benedicamus Domino*, sin bendición ni Último Evangelio con reposición (`RGMR 510 a`).
  - `2027-04-05`: blanco, *Gloria*, 1 Colecta, doble Aleluya pascual (*Ave, Maria* / *Virga Iesse floruit*), *Credo*, Prefacio mariano (*Et te in Annuntiatione*), *Ite, missa est*, bendición, Último Evangelio de san Juan.
  - `2028-03-20`: blanco, *Gloria*, 2 Colectas (san José + lunes de Cuaresma III, rezada y cantada), Tracto, *Credo*, Prefacio de san José (*Et te in festivitate*), sin *Oratio super populum*, *Ite, missa est*.
- **Incertidumbre local:** Un Titular o Patrono local de san Vicente Ferrer (fila 12) el `2027-04-05` cedería igualmente ante la Anunciación universal (fila 11) y pasaría al `2027-04-06`.

---

## Caso 2: Ferias privilegiadas frente a fiestas de tercera clase + día de Témporas

- **Fechas:** viernes `2026-03-06` (Cuaresma II), viernes `2026-12-04` (Adviento I) y contraste viernes `2026-02-27` (Viernes de Témporas de Cuaresma).
- **Datos de calendario:** Miércoles de Ceniza 2026 = `2026-02-18`, Pascua = `2026-04-05`; Adviento I 2026 = `2026-11-29`.
- **Competidores y precedencia (`RG 91`):**
  - `2026-03-06`: Viernes de Cuaresma II (fila 22, III clase, `RG 25 a`) vs. santas Perpetua y Felicidad (fila 24, III clase) → **vence fila 22**.
  - `2026-12-04`: San Pedro Crisólogo (fila 24, III clase) vs. feria implícita de Adviento anterior al 17 dic (fila 25, III clase, `RG 25 b`) vs. santa Bárbara (`Comm.`) → **vence fila 24**.
  - `2026-02-27`: Viernes de Témporas de Cuaresma (fila 18, II clase, `RG 24 b`) vs. san Gabriel de la Dolorosa (fila 24, III clase) → **vence fila 18**.
- **Impedimentos:**
  - `2026-03-06`: Perpetua y Felicidad, conmem. ordinaria (rezada = 2, cantada = 1; Colecta y Secreta plurales del Común de no vírgenes I *Me exspectaverunt*, Poscomunión propia *Mysticis, Domine, repleti*).
  - `2026-12-04`: Feria de Adviento, conmem. privilegiada (`RG 109 e`, oraciones de Adviento I según `RGMR 299`) + santa Bárbara, conmem. ordinaria (rezada = 3, cantada = 2).
  - `2026-02-27`: San Gabriel, conmem. ordinaria (rezada = 2, cantada = 1).
- **Admisión de categoría:** `2026-03-06` y `2026-12-04` son días de III clase (admiten votivas/réquiems de III clase; prohíben IV clase); `2026-02-27` es día de II clase (prohíbe votivas/réquiems de III y IV clase).
- **Composición:** `2026-03-06` (Oficio): morado, sin *Gloria*, 2/1 Colectas, Tracto, sin *Credo*, Prefacio Cuaresma, *Oratio super populum* (*Da, quaesumus*), *Ite, missa est*. `2026-12-04`: blanco, *Gloria*, 3/2 Colectas, Gradual + Aleluya, **sin *Credo*** (`RGMR 475`), **Prefacio común** (`RGMR 483, 498`), *Ite, missa est*. `2026-02-27`: morado, sin *Gloria*, 2/1 Colectas, Tracto, sin *Credo*, Prefacio Cuaresma, *Oratio super populum* (*Exaudi nos*), *Ite, missa est*.
- **Incertidumbre local:** Una fiesta diocesana de III clase (fila 23) vencería a san Pedro Crisólogo el `2026-12-04`, pero cedería ante la feria cuaresmal el `2026-03-06`.

---

## Caso 3: Rango universal frente a rango particular y límite del calendario local

- **Fecha:** domingo `2030-12-08`.
- **Datos de calendario:** Adviento I 2030 = `2030-12-01`; `2030-12-08` es Adviento II.
- **Competidores y precedencia (`RG 91`):** Inmaculada Concepción (fila 4, I clase; `RG 15`) vs. Segundo Domingo de Adviento (fila 6, I clase) → **vence fila 4**.
- **Impedimento:** Adviento II recibe conmemoración privilegiada (`RG 109 a–b`, rezada = 2, cantada = 2) por ser fiesta mariana y no del Señor.
- **Admisión de categoría:** Fiesta de I clase (fila 4); prohíbe todas las votivas (`RGMR 328`) y réquiems (incluido funeral, `RGMR 406 a`).
- **Composición (Misal de 1962, pp. 437–438):** blanco, *Gloria*, 2 Colectas (Inmaculada + Adviento II *Excita, Domine*), Lección (Prov 8, 22-35), Gradual, Aleluya, Evangelio (Lc 1, 26-28), *Credo*, Prefacio mariano (*Et te in Conceptione immaculata*), *Ite, missa est*, bendición, Último Evangelio de san Juan.
- **Incertidumbre local:** Patrona Principal de los Estados Unidos (Baltimore 1846, Lasance 1945 p. 1751) coincide con la fila 4 universal; un patrono diocesano o Titular parroquial ordinario (fila 12) cedería ante la fila 6 y trasladaría por `RG 96`.

---

## Caso 4: Privilegiada sobre ordinaria, exclusión de duplicados y conmemoración inseparable

- **Fechas:** domingo `2027-04-25` (Pascua IV + san Marcos + Letanías mayores); domingo `2029-07-01` (Preciosísima Sangre en Pent VI); lunes `2027-01-25` (Conversión de san Pablo en Septuagésima).
- **Precedencia e impedimentos:**
  - `2027-04-25`: Pascua IV (fila 15) vence a san Marcos (fila 16). Bajo `RG 111 b`, la conmemoración privilegiada de Letanías mayores (`RG 81, 109 f`) desplaza por completo a san Marcos (rezada = 2, cantada = 2, oraciones de Rogativas).
  - `2029-07-01`: Preciosísima Sangre (fila 11, fiesta del Señor) vence a Pent VI (fila 15); domingo omitido bajo `RG 112 b` (rezada = 1, cantada = 1).
  - `2027-01-25`: Conversión de san Pablo (fila 24) vence a feria de Septuagésima (fila 28, omitida); conmem. inseparable de san Pedro (`RG 110`) *sub una conclusione* (1 sola oración, rezada y cantada).
- **Composición:** `2027-04-25`: blanco, *Gloria*, 2 Colectas, doble Aleluya (*Dextera Domini*), *Credo*, Prefacio pascual (*in hoc potissimum*). `2029-07-01`: rojo, *Gloria*, 1 Colecta, *Credo*, Prefacio Santa Cruz. `2027-01-25`: blanco, *Gloria*, 1 Colecta compuesta, **Tracto** (Septuagésima), **sin *Credo***, Prefacio Apóstoles.
- **Incertidumbre local:** Si hay procesión de Rogativas el `2027-04-25` (Misa votiva morada de II clase aparte).

---

## Caso 5: Votiva de Primer Viernes del Sagrado Corazón admitida frente a prohibida

- **Fechas:** viernes `2026-03-06` (Cuaresma II, fila 22, III clase) vs. viernes `2027-07-02` (Visitación, fila 16, II clase).
- **Admisión (`RGMR 384–386`):**
  - `2026-03-06`: **ADMITIDA** (día de III clase + ejercicios piadosos *eo die*, `RGMR 385 b`) → Sagrado Corazón (*Cogitationes Cordis eius*): blanco, ***Gloria* SÍ** (`RGMR 386 a, 431 d`), **3 Colectas en rezada** (Sagrado Corazón + Viernes Cuaresma II + Perpetua y Felicidad) y **2 Colectas en cantada no conventual** (Sagrado Corazón + Viernes Cuaresma II, `RGMR 386 b, 434 a`), Tracto cuaresmal, **sin *Credo***, Prefacio Sagrado Corazón, **sin *Oratio super populum*** (`RGMR 506`), *Ite, missa est*.
  - `2027-07-02`: **PROHIBIDA** (Visitación, fila 16, II clase) → Visitación: blanco, *Gloria*, rezada = 2 (Proceso y Martiniano), cantada = 1, ***Credo* SÍ** (`RGMR 475 c`), Prefacio mariano (*Et te in Visitatione*), *Ite, missa est*.
- **Incertidumbre local:** Celebración efectiva de ejercicios piadosos *eo die* el `2026-03-06` y ausencia de fiesta local de II clase.

---

## Caso 6: Misas de réquiem admitidas y prohibidas

- **Fechas:** jueves `2026-10-22` (feria IV clase, fila 28), viernes `2026-10-16` (santa Eduvigis, fila 24, III clase), lunes `2026-11-02` (Fieles Difuntos, fila 8, I clase).
- **Admisión (`RGMR 391–423`):**
  - `2026-10-22`: Oficio toma Pent XXI (`RGMR 299`, verde, sin *Gloria*/*Credo*, Prefacio común `RGMR 498`); **réquiem cotidiano de IV clase ADMITIDO** (`RGMR 423`), 1 oración por regla (`RGMR 398 a`, más eventual *imperata pro defunctis* `458` o votiva privada `464`).
  - `2026-10-16`: **réquiem cotidiano de IV clase PROHIBIDO**; réquiem de III clase (3/7/30/aniv.) y Funeral de I clase **PERMITIDOS**.
  - `2026-11-02`: **Fieles Difuntos** (lunes, sin traslado); tres Misas de réquiem de I clase (*Fidelium, Deus*; *Deus, indulgentiarum*; *Deus, veniae largitor*), *Dies irae* obligatoria, 1 oración (`RGMR 398 a`), Prefacio difuntos, *Requiescant in pace*, sin bendición.
- **Incertidumbre local:** Una fiesta diocesana el `2026-10-22` impediría el réquiem cotidiano.

---

## Caso 7: Solemnidad externa distinta de un traslado

- **Fechas:** jueves `2026-06-04` (Corpus Christi, fila 3) y domingo `2026-06-07` (Segundo Domingo después de Pentecostés, fila 15).
- **Admisión (`RGMR 356–361`):** El jueves `2026-06-04`, Corpus Christi omite a san Francisco Caracciolo y lleva blanco, *Gloria*, 1 Colecta, *Lauda, Sion*, *Credo* y **Prefacio común** (p. 377). El domingo `2026-06-07` sigue siendo universalmente Pent II (verde, Prefacio Trinidad). Donde exista autorización o indulto de solemnidad externa, se celebra como votiva de II clase: blanco, *Gloria*, **1 Colecta** (Pent II excluido por `RG 112 b`), *Lauda, Sion* (según costumbre o indulto), *Credo* (`RGMR 475 a`), **Prefacio de la Santísima Trinidad** (`RGMR 482, 494 b`), y *Benedicamus Domino* sin bendición ni Último Evangelio si sigue procesión (`RGMR 507 a, 508, 510 a`).
- **Incertidumbre local:** La solemnidad externa de Corpus Christi no rige *ipso iure* (a diferencia de las de `RGMR 358`): requiere legislación particular o indulto válido y se ciñe al máximo estricto de dos Misas fijado por `RGMR 360–361`.

---

## Caso 8: Domingo reasumido después de Epifanía en noviembre

- **Fechas:** `2026-11-01` (Todos los Santos sobre Pent XXIII), `2026-11-08` (V reasumido después de Epifanía), `2026-11-15` (VI reasumido después de Epifanía), `2026-11-22` (Último Domingo XXIV).
- **Datos de calendario:** Pascua 2026 = `2026-04-05` → 3 domingos después de Epifanía, $P = 26$ domingos después de Pentecostés → 2 domingos reasumidos (`RG 18`).
- **Precedencia e impedimentos:** `2026-11-01`: Todos los Santos (fila 11) vence y conmemora a Pent XXIII (rezada = 2, cantada = 2, **Prefacio de la Trinidad**, `RGMR 482, 494 b`). `2026-11-15`: VI reasumido (fila 15) vence y **omite** a san Alberto Magno (fila 24, III clase, `RG 111 b`, rezada = 1, cantada = 1).
- **Composición mixta el `2026-11-15` (`RGMR 298`):** verde, *Asperges*, *Gloria*, 1 Colecta; cantos de **Pent XXIII** (*Dicit Dominus*, *Liberasti nos*, *De profundis*, *De profundis*, *Amen dico vobis*) + oraciones y lecturas del **VI después de Epifanía** (*Praesta, quaesumus*, 1 Ts 1, 2-10, Mt 13, 31-35, *Haec nos oblatio*, *Caelestibus, Domine*); *Credo*; Prefacio de la Trinidad (`RGMR 494 b`); *Ite, missa est*.
- **Incertidumbre local:** Un Titular o Dedicación local de I clase el `2026-11-15` ocuparía la fila 12 y conmemoraría el domingo reasumido.

---

## Caso 9: Vigilia de la Ascensión, III día de Rogativas y omisión por RG 33

- **Fechas:** miércoles `2026-05-13` (Vigilia de la Ascensión + III Rogativas + san Roberto Belarmino) y domingo `2026-08-09` (Pent XI + Vigilia de san Lorenzo + san Román).
- **Precedencia e impedimentos:**
  - `2026-05-13`: Vigilia de la Ascensión (fila 21, pp. 349–350) vence a san Roberto Belarmino (fila 24, conmem. ordinaria: rezada = 2, cantada = 1). El III día de Rogativas carece de Oficio y de conmemoración privilegiada (`RG 88`).
  - `2026-08-09`: Pent XI (fila 15) vence a Vigilia de san Lorenzo (fila 26, **omitida** por `RG 33`) y a san Román (`Comm.`, omitido por `RG 111 b`).
- **Composición el `2026-05-13`:** blanco (única vigilia blanca), ***Gloria* SÍ** (`RGMR 431`), 2/1 Colectas, doble Aleluya pascual (*Surrexit Christus*), **sin *Credo*** (`RGMR 475`), Prefacio pascual (*in hoc potissimum*, p. 350), *Ite, missa est*.
- **Incertidumbre local:** Celebración de la procesión local de Rogativas el `2026-05-13`.

---

## Caso 10: Sábado de Santa María (fila 27), remisión al Común y Secreta contextual

- **Fechas:** sábado `2026-11-07` (Santa María en sábado, fila 27), viernes `2026-10-16` (santa Eduvigis, remisión al Común), lunes `2026-11-09` (Dedicación de Letrán, Secreta contextual).
- **Resolución y composición:**
  - `2026-11-07`: Fila 27 Oficio de Santa María en sábado (`RG 78–79`, distinto de fila 28, no rige `RGMR 299`) → 5.ª Misa estacional *Salve, sancta Parens* (pp. [47]–[48]), blanco, *Gloria*, 1 Colecta (*Concede nos*), sin *Credo*, Prefacio mariano (*Et te in veneratione*), tono solemne (`RGMR 515 b`). Admite votiva de IV clase (`RGMR 387`), Primer Sábado del Inmaculado Corazón *eo die* (`RGMR 385 c`) y festiva del Martirologio (`RGMR 302 c`), pero **prohíbe** réquiem cotidiano (`RGMR 423`).
  - `2026-10-16`: Santa Eduvigis (fila 24), Colecta propia + Común de no vírgenes II (*Cognovi, Domine*, completo en pp. [37]–[38], Epístola optativa de viudas 1 Tm 5, 3-10); blanco, *Gloria*, 1 Colecta, sin *Credo*, Prefacio común (`RGMR 498`).
  - `2026-11-09`: Dedicación de Letrán (fila 14, fiesta del Señor de II clase) vence a san Teodoro (`Comm.`, rezada = 2, cantada = 1) y a la feria de IV clase (omitida). Común de la Dedicación (*Missa Terribilis*, pp. [39]–[41], oraciones de aniversario), blanco, *Gloria*, ***Credo* SÍ** (`RGMR 475 c`), Prefacio común (`RGMR 498`), Secreta de aniversario contextual (*in ecclesia ipsa dedicata* dentro de Letrán frente a *extra ecclesiam ipsam dedicatam* fuera).
- **Incertidumbre local:** Fiestas particulares el `2026-11-07`; lugar físico de celebración el `2026-11-09`.
