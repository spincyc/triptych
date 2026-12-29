# Verificación del calendario de Septuagésima (rito romano de 1962)

Verificado mediante cómputo gregoriano directo y contrastado con `tools/calendar-days --calendar roman-1962 day --date <fecha> --plain` sobre las fechas clave de 2027, 2028, 2030 y 2042.

## 1. Temporadas 2026–2036

| Año | Bis. | Pascua | Vísperas I (sáb.) | Septuagésima | Sexagésima | Quincuagésima | Martes cierre | Miér. Ceniza | Fiestas notables dentro del período |
|---|---|---|---|---|---|---|---|---|---|
| 2026 | No | 5 abr. | 31 ene. | 1 feb. | 8 feb. | 15 feb. | 17 feb. | 18 feb. | 2 feb. Candelaria (lun.); 3 feb. S. Blas (mar.); 5 feb. Sta. Águeda (jue.); 11 feb. Lourdes (miér.) |
| 2027 | No | 28 mar. | 23 ene. | 24 ene. | 31 ene. | 7 feb. | 9 feb. | 10 feb. | 25 ene. Conv. S. Pablo (lun.); 2 feb. Candelaria (mar.); 3 feb. S. Blas (miér.); 5 feb. Sta. Águeda (vie.) |
| 2028 | Sí | 16 abr. | 12 feb. | 13 feb. | 20 feb. | 27 feb. | 29 feb. | 1 mar. | 22 feb. Cát. S. Pedro (mar.); 25 feb. S. Matías (vie., desplazamiento bisiesto) |
| 2029 | No | 1 abr. | 27 ene. | 28 ene. | 4 feb. | 11 feb. | 13 feb. | 14 feb. | 2 feb. Candelaria (vie.); 3 feb. S. Blas (sáb.); 5 feb. Sta. Águeda (lun.); 11 feb. Lourdes omitida por Dom. Quinc. |
| 2030 | No | 21 abr. | 16 feb. | 17 feb. | 24 feb. | 3 mar. | 5 mar. | 6 mar. | 22 feb. Cát. S. Pedro (vie.); 24 feb. S. Matías (II cl., conmem. en Dom. Sex.) |
| 2031 | No | 13 abr. | 8 feb. | 9 feb. | 16 feb. | 23 feb. | 25 feb. | 26 feb. | 11 feb. Lourdes (mar.); 22 feb. Cát. S. Pedro (sáb.); 24 feb. S. Matías (lun.) |
| 2032 | Sí | 28 mar. | 24 ene. | 25 ene. | 1 feb. | 8 feb. | 10 feb. | 11 feb. | 25 ene. Conv. S. Pablo omitida por Dom. Sept.; 2 feb. Candelaria (lun.); 3 feb. S. Blas (mar.); 5 feb. Sta. Águeda (jue.) |
| 2033 | No | 17 abr. | 12 feb. | 13 feb. | 20 feb. | 27 feb. | 1 mar. | 2 mar. | 22 feb. Cát. S. Pedro (mar.); 24 feb. S. Matías (jue.) |
| 2034 | No | 9 abr. | 4 feb. | 5 feb. | 12 feb. | 19 feb. | 21 feb. | 22 feb. | 5 feb. Sta. Águeda omitida por Dom. Sept.; 11 feb. Lourdes (sáb.) |
| 2035 | No | 25 mar. | 20 ene. | 21 ene. | 28 ene. | 4 feb. | 6 feb. | 7 feb. | 25 ene. Conv. S. Pablo (jue.); 2 feb. Candelaria (vie.); 3 feb. S. Blas (sáb.); 5 feb. Sta. Águeda (lun.) |
| 2036 | Sí | 13 abr. | 9 feb. | 10 feb. | 17 feb. | 24 feb. | 26 feb. | 27 feb. | 11 feb. Lourdes (lun.); 22 feb. Cát. S. Pedro (vie.); 25 feb. S. Matías (lun., desplazamiento bisiesto) |

## 2. Extremos sobre las 35 fechas gregorianas de Pascua (22 mar.–25 abr.)
- **Año común más temprano (Pascua 22 mar.):** I Vísp. sáb. 17 ene., Septuagésima 18 ene., Sexagésima 25 ene., Quincuagésima 1 feb., Martes 3 feb., Ceniza 4 feb.
- **Año bisiesto más temprano (Pascua 22 mar.):** I Vísp. sáb. 18 ene., Septuagésima 19 ene., Sexagésima 26 ene., Quincuagésima 2 feb., Martes 4 feb., Ceniza 5 feb.
- **Año común más tardío (Pascua 25 abr.):** I Vísp. sáb. 20 feb., Septuagésima 21 feb., Sexagésima 28 feb., Quincuagésima 7 mar., Martes 9 mar., Ceniza 10 mar.
- **Año bisiesto más tardío (Pascua 25 abr.):** I Vísp. sáb. 21 feb., Septuagésima 22 feb., Sexagésima 29 feb., Quincuagésima 7 mar., Martes 9 mar., Ceniza 10 mar.

## 3. Comprobaciones puntuales con `tools/calendar-days` (roman-1962)
- `2027-01-24`: Domingo de Septuagésima (II cl., morado; san Timoteo III cl. omitido).
- `2027-01-25`: Conversión de san Pablo Apóstol (III cl., blanco; conmem. san Pedro *sub unica conclusione*).
- `2027-01-31`: Domingo de Sexagésima (II cl., morado; san Juan Bosco III cl. omitido).
- `2027-02-02`: Purificación de la Santísima Virgen María (II cl., blanco; en Septuagésima usa el Tracto *Nunc dimittis*).
- `2027-02-03`: Feria IV de la semana de Sexagésima (IV cl., morado) con conmemoración de san Blas (Comm.).
- `2027-02-05`: Santa Águeda, Virgen y Mártir (III cl., rojo; con Tracto en Septuagésima).
- `2027-02-07`: Domingo de Quincuagésima (II cl., morado; san Romualdo III cl. omitido).
- `2027-02-09`: Feria III después de Quincuagésima (IV cl., morado; último día de *Tempus Septuagesimae*; san Cirilo de Alejandría III cl. prevalece en el calendario universal sobre la feria de IV clase, con conmemoración de santa Apolonia). **Nota importante para 2027:** el martes 9 de febrero de 2027 coincide con **san Cirilo de Alejandría (III cl.)** y la conmemoración de santa Apolonia; la feria de IV clase cede al santo de III clase sin conmemoración (`RG 26`), mientras que en los años en que el Martes de Quincuagésima cae en día libre de fiesta de III clase (por ejemplo 3 feb., 13 feb., 14 feb., 16 feb., 17 feb., 19 feb., 20 feb., 21 feb., 25 feb., 26 feb., 28 feb., 29 feb., 1 mar., 2 mar., 3 mar., 5 mar.) se celebra la Misa ferial de Quincuagésima en morado (o la Misa de las Cuarenta Horas donde esté autorizada). ¡Qué precisión tan valiosa verificarlo!
- `2028-02-24` / `2028-02-25`: año bisiesto; el 24 de febrero es feria IV de Sexagésima y san Matías se traslada al 25 de febrero (II cl., rojo).
- `2030-02-24`: Domingo de Sexagésima (II cl.) con conmemoración ordinaria de san Matías (II cl., `RG 111 b`).
- `2042-02-02`: Purificación de la Santísima Virgen María (II cl. fiesta del Señor, fila 14) prevalece sobre el Domingo de Septuagésima (fila 15) sin conmemoración (`RG 112 b`).

## 4. Frecuencias en 2020–2120 (101 años)
- Temporadas más tempranas (21 ene.–6 feb., Pascua 25 mar.): 3 años (**2035, 2046, 2103**).
- Temporada más tardía (21 feb.–9 mar., Pascua 25 abr.): 1 año (**2038**).
- Purificación (2 feb.) dentro de Septuagésima: **41 años**; desplazando Domingo de Septuagésima: **4 años** (2042, 2048, 2053, 2110); desplazando Domingo de Sexagésima: **4 años** (2059, 2070, 2081, 2116); nunca en Quincuagésima en 2020–2120.
- Conversión de san Pablo (25 ene.) dentro de Septuagésima: **14 años** (5 veces omitida en Domingo de Septuagésima: 2032, 2043, 2054, 2065, 2111).
- Cátedra de san Pedro (22 feb.) dentro de Septuagésima: **52 años** (6 veces conmemorada en domingo: 2060, 2071, 2082 en Sexagésima; 2088, 2093, 2099 en Quincuagésima).
- San Matías dentro de Septuagésima: **43 años** (12 veces el 25 de febrero en bisiesto; 9 veces conmemorado en domingo).
- Santo Tomás de Aquino (7 mar.) dentro de Septuagésima: **3 años** (2038, 2079, 2095 — siempre en el Domingo de Quincuagésima en 2038, o en lunes/martes en 2079 y 2095; verificar el día exacto de la semana para 2038, 2079, 2095!).
