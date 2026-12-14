# Verificación programática del calendario de Navidad en 101 temporadas (2020/2021–2120/2121)

- **Publicación:** `gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/seasons/christmas` (*El Verbo se hizo carne: Manual del tiempo de Navidad en el rito romano posconciliar*)
- **Ámbito del calendario:** Calendario Romano General posconciliar con el calendario propio de las diócesis de los Estados Unidos y traslado territorial de la Epifanía (`epiphany-transferred-to-sunday`), comparado en paralelo con el calendario universal de la Epifanía fija el 6 de enero (`epiphany-january-6`).
- **Rango verificado:** **101 temporadas consecutivas de Navidad** (`2020/2021` a `2120/2121`), calculadas y verificadas mediante script en `.scratch/phase2/hb-no-chr/verify_calendar.py`.
- **Fecha de verificación:** 2026-12-13
- **Cotejo contra motor del repositorio:** Las **7 configuraciones posibles del 25 de diciembre** (7 temporadas representativas × 21 días consecutivos del 25 de diciembre al 14 de enero = **147 fechas civiles**) se cotejaron directamente contra `tools/calendar-days day --calendar postconciliar --date <FECHA> --json`.
- **Resultado:** **0 discrepancias en 147 fechas cotejadas** (`exit 0`).

---

## 1. Reglas normativas verificadas

1. **Límites del tiempo (`Normae universales de anno liturgico et de calendario` [NUALC], nn. 32–38):**
   - Comienza con las **Primeras Vísperas de la Natividad del Señor** al caer la tarde del **24 de diciembre**.
   - Concluye con las **Segundas Vísperas de la fiesta del Bautismo del Señor**, el domingo siguiente al 6 de enero —o, en las diócesis de los Estados Unidos, el **lunes 8 o lunes 9 de enero** siempre que la Epifanía trasladada caiga en domingo 7 u 8 de enero.
2. **Fiesta de la Sagrada Familia (NUALC, nn. 6, 35a, 59):**
   - Se celebra el **domingo dentro de la Octava de Navidad** (26–31 de diciembre inclusive; Tabla de los días litúrgicos n. 5, prevaleciendo sin conmemoración sobre san Esteban, san Juan, los Santos Inocentes o los días 5.º–7.º de la Octava).
   - Cuando el **25 de diciembre cae en domingo** (sin domingo intermedio entre el 26 y el 31), NUALC n. 35a fija la Sagrada Familia el **viernes 30 de diciembre** (con dos lecturas y sin Credo; se omite el día 6.º de la Octava).
3. **Solemnidad de Santa María, Madre de Dios (1 de enero) y precepto en Estados Unidos (CIC 1983, c. 1246 §§ 1–2; norma complementaria de la USCCB de 1991/1992):**
   - Conserva siempre el grado litúrgico de solemnidad (Tabla n. 3) al cerrar la Octava de Navidad.
   - En las diócesis de los Estados Unidos, el precepto de asistir a Misa queda **abrogado cuando el 1 de enero cae en sábado o en lunes** (manteniéndose la solemnidad litúrgica).
4. **Epifanía trasladada frente al 6 de enero universal y Segundo Domingo después de Navidad (NUALC, nn. 7, 36, 37):**
   - **Calendario universal (`epiphany-january-6`):** Epifanía fija el 6 de enero; siempre que hay un domingo entre el **2 y el 5 de enero**, se celebra el **Segundo Domingo después de Navidad** (Tabla n. 6).
   - **Estados Unidos (`epiphany-transferred-to-sunday`):** La Epifanía se traslada al **único domingo comprendido entre el 2 y el 8 de enero inclusive**. En consecuencia, el **Segundo Domingo después de Navidad ocurre 0 veces en 101 temporadas** en el calendario estadounidense.
5. **Ferias del tiempo de Navidad y paso a la Semana I del Tiempo Ordinario (`Ordo Lectionum Missae` [OLM] 1981, nn. 104.1, 202–217):**
   - **Ferias de la Octava (29–31 dic., OLM nn. 202–204, Tabla n. 9):** 3 puestos; se celebran 2 en 57 temporadas (cuando la Sagrada Familia cae el 29, 30 o 31 de diciembre, incluido el viernes 30) y 3 en 44 temporadas (Sagrada Familia el 26, 27 o 28 de diciembre).
   - **Ferias anteriores a la Epifanía (2–5 ene., OLM nn. 205–208; más las de traslado 6–7 ene., OLM nn. 209–210):** de 0 a 6 ferias en EE. UU. (el 6 de enero ferial se celebra en 29 temporadas cuando Epifanía cae el 7 u 8; el 7 de enero ferial de traslado se celebra en 15 temporadas cuando Epifanía cae el 8).
   - **Ferias posteriores a la Epifanía (lunes–sábado tras Epifanía, OLM nn. 212–217):** en EE. UU. se celebran **las 6 ferias completas** en 72 temporadas (Epifanía entre el 2 y el 6 de enero) y **0 ferias** en 29 temporadas (Epifanía el 7 u 8 de enero, seguida inmediatamente por el Bautismo en lunes).
   - **Semana I del Tiempo Ordinario (OLM n. 104.1):** se abre en **lunes** (6 ferias, lunes a sábado) en 72 temporadas estadounidenses y en **martes** (5 ferias, martes a sábado, omitiéndose el lunes) en 29 temporadas.

---

## 2. Distribución de las siete configuraciones posibles (2020/2021–2120/2121)

Dado que el tiempo de Navidad nunca cruza el 29 de febrero, el día de la semana en que cae el 25 de diciembre determina por completo la arquitectura de toda la temporada.

| Día del 25 dic. | Temp. | Ej. cotejado | Sagrada Familia | Ferias Oct. | 1 ene. (EE. UU.) | Epifanía EE. UU. | Bautismo EE. UU. | Dur. EE. UU. | Ferias ene. (Pre+Post) | Inicio T. O. Sem. I | II Dom. Univ. | Bautismo Univ. (Dur.) |
|---|---:|---|---|---:|---|---|---|---:|---:|---|---|---|
| **Domingo** | **15** | `2022/2023` | Vie 30 dic | 2 | Dom (Precepto) | Dom 8 ene | Lun 9 ene | **16 d** | 6+0=6 | Mar 10 ene | Ninguno | Dom 8 ene (15 d) |
| **Lunes** | **14** | `2023/2024` | Dom 31 dic | 2 | Lun (abrog.) | Dom 7 ene | Lun 8 ene | **15 d** | 5+0=5 | Mar 9 ene | Ninguno | Dom 7 ene (14 d) |
| **Martes** | **14** | `2029/2030` | Dom 30 dic | 2 | Mar (Precepto) | Dom 6 ene | Dom 13 ene | **20 d** | 4+6=10 | Lun 14 ene | Ninguno | Dom 13 ene (20 d) |
| **Miércoles** | **14** | `2024/2025` | Dom 29 dic | 2 | Mié (Precepto) | Dom 5 ene | Dom 12 ene | **19 d** | 3+6=9 | Lun 13 ene | 5 ene | Dom 12 ene (19 d) |
| **Jueves** | **14** | `2025/2026` | Dom 28 dic | 3 | Jue (Precepto) | Dom 4 ene | Dom 11 ene | **18 d** | 2+6=8 | Lun 12 ene | 4 ene | Dom 11 ene (18 d) |
| **Viernes** | **15** | `2026/2027` | Dom 27 dic | 3 | Vie (Precepto) | Dom 3 ene | Dom 10 ene | **17 d** | 1+6=7 | Lun 11 ene | 3 ene | Dom 10 ene (17 d) |
| **Sábado** | **15** | `2027/2028` | Dom 26 dic | 3 | Sáb (abrog.) | Dom 2 ene | Dom 9 ene | **16 d** | 0+6=6 | Lun 10 ene | 2 ene | Dom 9 ene (16 d) |

### Totales verificados en 101 temporadas

- **Temporada más breve en EE. UU.:** **15 días** (25 dic. a lunes 8 ene.) en **14 temporadas** (25 dic. = lunes; p. ej. 2023/2024, 2028/2029). En el calendario universal el mínimo es **14 días** (25 dic. a domingo 7 ene., 14 temporadas).
- **Temporada más larga en EE. UU. y universal:** **20 días** (25 dic. a domingo 13 ene.) en **14 temporadas** (25 dic. = martes; p. ej. 2029/2030, 2035/2036).
- **Distribución de duraciones en EE. UU.:** 15 d (14), 16 d (30 = 15 dom. + 15 sáb.), 17 d (15), 18 d (14), 19 d (14), 20 d (14).
- **Sagrada Familia:** domingo dentro de la Octava en **86/101** temporadas; viernes 30 de diciembre en **15/101** temporadas.
- **Precepto del 1 de enero en EE. UU.:** obligatorio en **72/101** temporadas; abrogado en sábado o lunes en **29/101** temporadas (15 sábados + 14 lunes).
- **Segundo Domingo después de Navidad:** **58/101** en el calendario universal; **0/101** en Estados Unidos.
- **Bautismo del Señor en EE. UU.:** domingo (9–13 ene.) en **72/101** temporadas; lunes (8 o 9 ene.) en **29/101** temporadas (14 lunes 8 ene., 15 lunes 9 ene.).
- **Cotejo contra `tools/calendar-days`:** 147 fechas civiles a través de las 7 temporadas representativas (`2022/2023`, `2023/2024`, `2024/2025`, `2025/2026`, `2026/2027`, `2027/2028`, `2029/2030`) verificadas con **0 discrepancias**.
