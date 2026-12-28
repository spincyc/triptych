# Verificación programática de 101 años del calendario y rúbricas: Tiempo Ordinario posconciliar (2020–2120)

- **Publicación:** `gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/seasons/ordinary-time` (*Caminar con el Señor: Manual del Tiempo Ordinario en el rito romano posconciliar*)
- **Alcance del calendario:** Calendario Romano General del rito romano posconciliar con los traslados territoriales vigentes en las diócesis de los Estados Unidos de América (`epiphany-transferred-to-sunday`, `corpus-christi-transferred-to-sunday`) y las normas estadounidenses sobre fiestas de precepto, en contraste con el calendario universal donde divergen las reglas.
- **Período verificado:** **101 años litúrgicos consecutivos** (`2020`–`2120`) calculados independientemente mediante `.scratch/lane-pc-ordinary-time-es/verify_ot_calendar_es.py`, junto con la comprobación de 400 años gregorianos (`2000`–`2399`) sobre el invariante de inicio en martes.
- **Fecha de verificación:** 2026-12-28
- **Comprobación cruzada con el motor oficial del repositorio:** **57 fechas representativas** de fronteras, años extremos, traslados y colisiones entre `2024` y `2057` verificadas directamente contra `tools/calendar-days day --calendar postconciliar --date <FECHA> --json`, más contraste con los calendarios oficiales de la USCCB (`2026`, `2027`, `2028`).
- **Resultado:** **0 discrepancias** en las 57 fechas comprobadas (`exit 0`). (Nota: en las dos fechas en que el Bautismo del Señor pasa al lunes 8 de enero bajo el traslado estadounidense de la Epifanía —2024-01-08 y 2029-01-08—, `tools/calendar-days` emite correctamente ambas ramas territoriales: `baptism-of-the-lord` para EE. UU. y `ot-1-monday` para el calendario universal del 6 de enero.)

---

## 1. Reglas normativas verificadas

1. **Límites del Tiempo Ordinario (NUALC, nn. 43–44; OLM, nn. 103–104):**
   - **Tramo I (invierno):** Comienza el lunes después del domingo que sigue al 6 de enero —o el **martes 9 o 10 de enero** en los Estados Unidos cuando la Epifanía trasladada cae el domingo 7 u 8 de enero y el Bautismo del Señor se celebra el lunes 8 o 9 de enero (OLM, n. 104.1)— y concluye el **martes anterior al Miércoles de Ceniza** inclusive (Semana `L`, suspendida después del martes, OLM, n. 104.2).
   - **Tramo II (verano y otoño):** Se reanuda el **lunes después de Pentecostés** (Memoria obligatoria de la Bienaventurada Virgen María, Madre de la Iglesia, decreto de la CCDDS del 11 de febrero de 2018) en la semana reanudada `R = 34 − (Cristo Rey − Pentecostés) ÷ 7`, y concluye el **sábado de la Semana XXXIV**, inmediatamente antes de las Primeras Vísperas del Primer Domingo de Adviento (NUALC, n. 44).
2. **Años de 33 frente a 34 semanas (OLM, n. 104.3):**
   - Cuando `R = L + 1`: **año de 34 semanas** (no se omite ninguna semana).
   - Cuando `R = L + 2`: **año de 33 semanas** (se omite íntegra la semana `L + 1` —domingo, ferias y número— para conservar intactas las dos últimas semanas escatológicas XXXIII y XXXIV antes del Adviento).
3. **Solemnidades movibles y fiestas fijas que desplazan domingos (NUALC, nn. 6–7, 59–60):**
   - Domingo de la Semana `R` = Pentecostés; `R + 1` = Santísima Trinidad; `R + 2` = Santísimo Cuerpo y Sangre de Cristo (traslado dominical en EE. UU., Pascua +63; jueves en el calendario universal, Pascua +60); viernes Pascua +68 = Sagrado Corazón de Jesús; sábado Pascua +69 = Corazón Inmaculado de María; domingo de la Semana XXXIV = Jesucristo, Rey del Universo.
   - El primer domingo numerado del Tiempo Ordinario tras Pentecostés en los Estados Unidos corresponde siempre a la **Semana `R + 3`** (Semanas IX a XIV).

---

## 2. Estadísticas agregadas de 101 años (2020–2120)

| Indicador | Resultado verificado (2020–2120) | Desglose exacto |
|---|---|---|
| Total de semanas (`33` vs. `34`) | **69 años de 33 sem. / 32 años de 34 sem.** | Semana omitida: Sem. 6 (14×), Sem. 7 (15×), Sem. 8 (19×), Sem. 9 (19×), Sem. 10 (2×: 2038, 2095) |
| Última semana invernal `L` | **Semanas V–IX** | L=5 (21×), L=6 (22×), L=7 (25×), L=8 (26×), L=9 (7×). (L=4 ocurre fuera del tramo cuando Pascua cae el 22 o 23 de marzo, p. ej., 2008, 2160) |
| Semana reanudada `R` tras Pentecostés | **Semanas VI–XI** | R=6 (7×), R=7 (21×), R=8 (21×), R=9 (26×), R=10 (24×), R=11 (2×: 2038, 2095) |
| Día inicial de la Semana I (EE. UU.) | **72 lunes / 29 martes** | Más temprano: mar. 9 ene.; más tardío: lun. 14 ene. **Los 29 años de inicio en martes son años de 34 semanas** (0 excepciones también en 2000–2399) |
| Ferias celebradas en EE. UU. (de 204) | **194, 199 o 200** | 194 (los 69 años de 33 sem.); 199 (los 29 años de 34 sem. con Bautismo en lunes); 200 (solo 3 años bisiestos: **2028, 2056, 2084**) |
| Duración del Tramo I (EE. UU.) | **29 a 58 días** | Mínimo 29 días (2035, 2046, 2062, 2073, 2103, 2119); máximo 58 días (2038, 2095). Martes antes de Ceniza: 6 feb. – 9 mar. |
| Duración del Tramo II | **167 a 202 días** | Mínimo 167 días (2038, 2095); máximo 202 días (2035, 2046, 2062, 2073, 2084, 2103, 2119). Lunes tras Pent.: 14 may. – 14 jun.; sáb. XXXIV: 26 nov. – 2 dic. |
| Total de días de Tiempo Ordinario (EE. UU.) | **225, 231 o 232 días** | 225 d. (69 años), 231 d. (29 años), 232 d. (3 años: 2028, 2056, 2084) |
| Ventana de Cristo Rey | **20 – 26 de noviembre** | Más temprano: 20 nov. (2033); más tardío: 26 nov. (2028, 2034) |
| Precepto de la Asunción (15 ago., EE. UU.) | **71 oblig. / 30 abrog.** | Precepto abrogado en sábado o lunes (decreto NCCB 13 dic. 1991 / 1992) |
| Precepto de Todos los Santos (1 nov., EE. UU.) | **72 oblig. / 29 abrog.** | Precepto abrogado en sábado o lunes (decreto NCCB 13 dic. 1991 / 1992) |

### Colisiones especiales de junio (2020–2120)

- **Sagrado Corazón = 24 de junio (San Juan Bautista):** **5 años** (`2022, 2033, 2044, 2101, 2112`) — prevalece el Sagrado Corazón; san Juan Bautista se anticipa al jueves 23 de junio (*Responsa* CCDDS, 11 de mayo de 2020).
- **Sagrado Corazón = 29 de junio (San Pedro y san Pablo):** **3 años** (`2057, 2068, 2114`) — prevalece el Sagrado Corazón; san Pedro y san Pablo se traslada (NUALC, n. 60).
- **Corpus Christi (EE. UU.) = 24 de junio (San Juan Bautista):** **3 años** (`2057, 2068, 2114`) — prevalece Corpus Christi; san Juan Bautista se traslada. (Corpus Christi en jueves universal coincide con el 24 de junio una vez: `2038`.)
- **Corazón Inmaculado de María = 24 o 29 de junio:** **6 años** (`2028, 2090` el 24 jun.; `2030, 2041, 2052, 2109` el 29 jun.) — prevalece la solemnidad fija; la memoria obligatoria se omite (*Notificatio* CCDDS, 8 dic. 1998).

---

## 3. Tabla de trabajo verificada (2026–2036)

| Año | Ciclo | Inicio Tramo I (EE. UU.) | Mar. ant. Ceniza | `L` | Lun. tras Pent. | `R` | Sem. | Omit. | 1.er dom. TO (EE. UU.) | Cristo Rey | Sáb. XXXIV | Reemplazos fijos en domingo |
|---|:---:|:---:|:---:|---:|:---:|---:|---:|:---:|:---:|:---:|:---:|---|
| **2026** | A/II | Lun. 12 ene. | 17 feb. | 6 | 25 may. | 8 | 33 | 7 | Sem. XI (14 jun.) | 22 nov. | 28 nov. | 1 nov. Todos los Santos (XXXI) |
| **2027** | B/I | Lun. 11 ene. | 9 feb. | 5 | 17 may. | 7 | 33 | 6 | Sem. X (6 jun.) | 21 nov. | 27 nov. | 15 ago. Asunción (XX) |
| **2028** | C/II | Lun. 10 ene. | 29 feb. | 8 | 5 jun. | 9 | 34 | ninguna | Sem. XII (25 jun.) | 26 nov. | 2 dic. | 6 ago. Transfiguración (XVIII) |
| **2029** | A/I | Mar. 9 ene. | 13 feb. | 6 | 21 may. | 7 | 34 | ninguna | Sem. X (10 jun.) | 25 nov. | 1 dic. | 24 jun. S. Juan Bautista (XII) |
| **2030** | B/II | Lun. 14 ene. | 5 mar. | 8 | 10 jun. | 10 | 33 | 9 | Sem. XIII (30 jun.) | 24 nov. | 30 nov. | ninguno |
| **2031** | C/I | Lun. 13 ene. | 25 feb. | 7 | 2 jun. | 9 | 33 | 8 | Sem. XII (22 jun.) | 23 nov. | 29 nov. | 2 feb., 29 jun., 14 sep., 2 nov., 9 nov. |
| **2032** | A/II | Lun. 12 ene. | 10 feb. | 5 | 17 may. | 7 | 33 | 6 | Sem. X (6 jun.) | 21 nov. | 27 nov. | 15 ago. Asunción (XX) |
| **2033** | B/I | Lun. 10 ene. | 1 mar. | 8 | 6 jun. | 10 | 33 | 9 | Sem. XIII (26 jun.) | 20 nov. | 26 nov. | ninguno (Sagr. Cor. = 24 jun.) |
| **2034** | C/II | Mar. 10 ene. | 21 feb. | 7 | 29 may. | 8 | 34 | ninguna | Sem. XI (18 jun.) | 26 nov. | 2 dic. | 6 ago. Transfiguración (XVIII) |
| **2035** | A/I | Mar. 9 ene. | 6 feb. | 5 | 14 may. | 6 | 34 | ninguna | Sem. IX (3 jun.) | 25 nov. | 1 dic. | 24 jun. S. Juan Bautista (XII) |
| **2036** | B/II | Lun. 14 ene. | 26 feb. | 7 | 2 jun. | 9 | 33 | 8 | Sem. XII (22 jun.) | 23 nov. | 29 nov. | 29 jun., 14 sep., 2 nov., 9 nov. |
