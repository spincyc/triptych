# Verificación del calendario de Adviento (rito romano de 1962)

- **Documento:** `gemini/liturgy/roman-rite/1962/es-us/seasons/advent` (*Velar en Adviento: Manual del tiempo de Adviento en el rito romano de 1962*)
- **Norma rectora:** *Codex Rubricarum* (1960), *Rubricae Generales* (RG) nn. 15, 20, 30 a, 71, 91, 108–111 (*Acta Apostolicae Sedis* 52 [1960], pp. 593–740)
- **Alcance de la verificación:** las 7 configuraciones posibles de apertura del Adviento (del 27 de noviembre al 3 de diciembre) y los 101 años civiles de 2020 a 2120 inclusive (2.531 días de Adviento en total)
- **Control computacional:** script independiente en Python 3 ejecutado el 2026-12-13 (salida 0, 0 fallos, 0 días descubiertos, 0 solapamientos ambiguos)
- **Control santoral:** verificado frente a `src/sources/calendars/roman-1962/propers.yaml` y la *Tabula praecedentiae* de 1960 (RG n. 91)

---

## 1. Fórmula y límites del tiempo (2020–2120)

En los 101 años civiles comprendidos entre 2020 y 2120:

- **Equivalencia de la regla:** el domingo que cae el 30 de noviembre o el más próximo a esa fecha (RG n. 20) coincide en **101 / 101 años** con el cuarto domingo estrictamente anterior al 25 de diciembre.
- **Configuraciones posibles:** existen exactamente **7** fechas de apertura (del 27 de noviembre al 3 de diciembre), determinadas unívocamente por el día de la semana en que cae el 25 de diciembre (domingo a lunes).
- **Límites litúrgicos (RG n. 71):** el Adviento comienza en las Primeras Vísperas del I Domingo de Adviento (sábado por la tarde) y termina tras Nona inclusive del 24 de diciembre (Vigilia de la Natividad), abarcando entre **22 y 28 días** civiles.
- **Acróstico de las grandes antífonas «O» (17–23 de diciembre):** las iniciales `S-A-R-C-O-R-E`, leídas en sentido inverso, producen exactamente `E-R-O C-R-A-S` (*Ero cras*).

---

## 2. Cuadro maestro de las siete configuraciones de Adviento

| I Domingo | Días | 25 dic. | II Domingo | III Domingo (*Gaudete*) | Témporas (Mié / Vie / Sáb) | IV Domingo | Años en 2020–2120 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 27 nov | 28 | Dom. | 4 dic | 11 dic | 14 / 16 / 17 dic | 18 dic | 15 (2022, 2033, 2039, ...) |
| 28 nov | 27 | Sáb. | 5 dic | 12 dic | 15 / 17 / 18 dic | 19 dic | 15 (2021, 2027, 2032, ...) |
| 29 nov | 26 | Vie. | 6 dic | 13 dic | 16 / 18 / 19 dic | 20 dic | 15 (2020, 2026, 2037, ...) |
| 30 nov | 25 | Jue. | 7 dic | 14 dic | 17 / 19 / 20 dic | 21 dic | 14 (2025, 2031, 2036, ...) |
| 1 dic | 24 | Mié. | 8 dic | 15 dic | 18 / 20 / 21 dic | 22 dic | 14 (2024, 2030, 2041, ...) |
| 2 dic | 23 | Mar. | 9 dic | 16 dic | 19 / 21 / 22 dic | 23 dic | 14 (2029, 2035, 2040, ...) |
| 3 dic | 22 | Lun. | 10 dic | 17 dic | 20 / 22 / 23 dic | 24 dic (Vigilia) | 14 (2023, 2028, 2034, ...) |

---

## 3. Precedencias y concurrencias verificadas (1960 *Codex Rubricarum*)

| Concurrencia | Configuración | Regla del *Codex Rubricarum* (1960) | Años de ejemplo (2020–2040) |
| --- | --- | --- | --- |
| 8 dic en II Dom. | I Dom. = 1 dic | La Inmaculada Concepción (I cl., RG n. 91 fila 4) **prevalece** sobre el II Domingo (I cl., fila 6); el domingo recibe la única conmemoración privilegiada (RG nn. 15, 109 a, 111 a). | 2024, 2030 |
| 24 dic en IV Dom. | I Dom. = 3 dic | La Vigilia de la Natividad (I cl., RG n. 91 fila 5) **reemplaza** al IV Domingo (fila 6) **sin conmemoración** (RG n. 30 a). Ese mismo año *O Sapientia* cae en domingo *Gaudete* (17 dic). | 2023, 2028, 2034 |
| 21 dic en IV Dom. | I Dom. = 30 nov | El IV Domingo (I cl., fila 6) **prevalece** sobre santo Tomás Apóstol (II cl., fila 16); santo Tomás se omite (RG nn. 109, 111 a). | 2025, 2031, 2036 |
| 21 dic en Témporas | I Dom. = 1 o 2 dic | Santo Tomás Apóstol (II cl., fila 16) **prevalece** sobre Sábado o Viernes de Témporas (feria II cl., fila 18), con conmemoración privilegiada de las Témporas y manteniendo *O Oriens* en Vísperas (RG nn. 109 e, 111 a). | 2024, 2029, 2030, 2035 |
| 30 nov en I Dom. | I Dom. = 30 nov | El I Domingo (I cl., fila 6) **prevalece** sobre san Andrés Apóstol (II cl., fila 16); san Andrés se omite. | 2025, 2031, 2036 |
| 13 dic en III Dom. | I Dom. = 29 nov | El III Domingo (I cl., fila 6) **prevalece** sobre santa Lucía (III cl., fila 24); santa Lucía se omite. | 2020, 2026, 2037 |
| 16 dic en Témporas | I Dom. = 27 o 29 nov | Viernes o Miércoles de Témporas (II cl., fila 18) **prevalece** sobre san Eusebio (III cl., fila 24), que recibe conmemoración ordinaria en Misa rezada y conventual (RG nn. 110–111). | 2020, 2022, 2026, 2033, 2037, 2039 |
| 12 dic (Guadalupe) | Universal 1962 | En el calendario universal de 1962 el 12 de diciembre es feria ordinaria de Adviento (o III Domingo en la configuración del 28 nov); la celebración guadalupana corresponde a calendarios particulares e indultos diocesanos y al calendario propio posconciliar de EE. UU. | Todos los años |

---

## 4. Prueba de partición del recorrido diario perpetuo (Apéndice A)

- **Días verificados (2020–2120):** 2.531
- **Tramo I (móvil):** del Primer Domingo al 16 de diciembre inclusive (siempre abarca enteras las Semanas I y II, y de 0 a 5 días de la Semana III).
- **Tramo II (fijo):** del 17 al 24 de diciembre inclusive (las 7 grandes antífonas «O» y la Vigilia de Navidad, con superposiciones indicadas para el III Domingo el 17 dic., las Témporas y el IV Domingo).
- **Días sin cubrir:** 0
- **Solapamientos ambiguos:** 0
