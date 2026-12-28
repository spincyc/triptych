# Verificación del calendario — Tiempo de Epifanía (rito romano de 1962)

- **Documento:** `gemini/liturgy/roman-rite/1962/es-us/seasons/epiphany`
- **Fecha de verificación:** 2026-12-28
- **Motor empleado:** `tools/calendar-days structure --calendar roman-1962` + `tools/calendar-rubrics structure --calendar roman-1962` + `tools/calendar-rubrics day --calendar roman-1962` (datos generados en `.scratch/lane-1962-epiphany-es/browser-data`).
- **Alcance verificado:** 101 temporadas consecutivas de Epifanía (2020–2120 inclusive = 808 días de *Tempus Epiphaniae*, 6–13 de enero, más sus umbrales del 5 y del 14 de enero), además de la corrida completa día por día para los once años consecutivos 2026–2036 (110 fechas exactas: 5–14 de enero de cada año) y las siete formas de día de la semana del 6 de enero (2020, 2021, 2022, 2023, 2024, 2026, 2030, 2036).

## 1. Distribución exacta en 101 años (2020–2120 inclusive)

Como el arco del 5 al 14 de enero nunca atraviesa el 29 de febrero, el día de la semana en que cae el 6 de enero determina íntegramente toda la estructura del tiempo de Epifanía y de sus umbrales:

| Día del 6 de enero | Frecuencia (2020–2120) | Mañana 5 de enero | Ferias pre-domingo (`Ecce advenit`) | Sábado mariano (`Vultum tuum`) | Sagrada Familia (dom.) | Ferias post-domingo (`In excelso throno`) | 11 de enero (san Higino) | 13 de enero (Bautismo) | 14 de enero |
| --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| Domingo | 14 | Sáb. Sta. María (+Telésf.) | Lun. 7 – Vie. 11 (5) | Sáb. 12 | Dom. 13 (omite Bautismo) | Ninguna (0) | Vie.: `Ecce advenit` (+Hig.) | Omitido sin conm. | Lun. S. Hilario (+Félix) |
| Lunes | 14 | Dom. Sto. Nombre (omite Telésf.) | Mar. 7 – Vie. 10 (4) | Sáb. 11 (+Hig.) | Dom. 12 | Ninguna (0) | Sáb.: `Vultum tuum` (+Hig.) | Lun. Bautismo | Mar. S. Hilario (+Félix) |
| Martes | 14 | Lun. Feria Navidad (+Telésf.) | Mié. 7 – Vie. 9 (3) | Sáb. 10 | Dom. 11 (omite Hig.) | Lun. 12 (1) | Dom.: omitido por S. Fam. | Mar. Bautismo | Mié. S. Hilario (+Félix) |
| Miércoles | 15 | Mar. Feria Navidad (+Telésf.) | Jue. 7 – Vie. 8 (2) | Sáb. 9 | Dom. 10 | Lun. 11 – Mar. 12 (2) | Lun.: `In excelso` (+Hig.) | Mié. Bautismo | Jue. S. Hilario (+Félix) |
| Jueves | 15 | Mié. Feria Navidad (+Telésf.) | Vie. 7 (1) | Sáb. 8 | Dom. 9 | Lun. 10 – Mié. 12 (3) | Mar.: `In excelso` (+Hig.) | Jue. Bautismo | Vie. S. Hilario (+Félix) |
| Viernes | 15 | Jue. Feria Navidad (+Telésf.) | Ninguna (0) | Sáb. 7 | Dom. 8 | Lun. 9 – Jue. 12 (4) | Mié.: `In excelso` (+Hig.) | Vie. Bautismo | Sáb. S. Hilario (desplaza Sta. María; +Félix) |
| Sábado | 14 | Vie. Feria Navidad (+Telésf.) | Ninguna (0) | Ninguno (despl. 6 y 13) | Dom. 7 | Lun. 8 – Vie. 12 (5) | Jue.: `In excelso` (+Hig.) | Sáb. Bautismo (desplaza Sta. María) | Dom. II desp. Epif. (omite Hilario y Félix) |
| **Total** | **101** | **73 feria / 14 sáb. / 14 dom.** | **72 años con ferias / 29 sin** | **87 sí / 14 no** | **101 / 101** | **73 años con ferias / 28 sin** | **14 pre / 14 sáb. / 14 om. / 59 post** | **87 sí / 14 omitido** | **87 S. Hilario / 14 Dom. II** |

## 2. Verificación día por día para 2026–2036 (110 fechas exactas)

Confirmado al 100 % sin discrepancias con `tools/calendar-rubrics day --calendar roman-1962`:

- **2026 (6 ene = mar):** 5 lun Feria (+Tel.); 7–9 `Ecce advenit`; 10 sáb Sta. María; 11 dom Sagrada Familia (omite Higino); 12 lun `In excelso`; 13 mar Bautismo; 14 mié S. Hilario (+Félix).
- **2027 (6 ene = mié):** 5 mar Feria (+Tel.); 7–8 `Ecce advenit`; 9 sáb Sta. María; 10 dom Sagrada Familia; 11 lun `In excelso` (+Hig.) – 12 mar; 13 mié Bautismo; 14 jue S. Hilario (+Félix).
- **2028 (6 ene = jue):** 5 mié Feria (+Tel.); 7 vie `Ecce advenit`; 8 sáb Sta. María; 9 dom Sagrada Familia; 10 lun – 12 mié `In excelso` (11 mar +Hig.); 13 jue Bautismo; 14 vie S. Hilario (+Félix).
- **2029 (6 ene = sáb):** 5 vie Feria (+Tel.); 6 sáb Epifanía (desplaza Sta. María); 7 dom Sagrada Familia; 8 lun – 12 vie `In excelso` (11 jue +Hig.); 13 sáb Bautismo (desplaza Sta. María); 14 dom II Domingo después de Epifanía (omite Hilario y Félix).
- **2030 (6 ene = dom):** 5 sáb **Santa María en sábado** (+Tel.); 7 lun – 11 vie `Ecce advenit` (11 vie +Hig.); 12 sáb Sta. María; 13 dom Sagrada Familia (omite Bautismo); 14 lun S. Hilario (+Félix).
- **2031 (6 ene = lun):** 5 dom Santísimo Nombre (omite Tel.); 7 mar – 10 vie `Ecce advenit`; 11 sáb Sta. María (+Hig.); 12 dom Sagrada Familia; 13 lun Bautismo; 14 mar S. Hilario (+Félix).
- **2032 (6 ene = mar):** igual a 2026.
- **2033 (6 ene = jue):** igual a 2028.
- **2034 (6 ene = vie):** 5 jue Feria (+Tel.); 7 sáb Sta. María; 8 dom Sagrada Familia; 9 lun – 12 jue `In excelso` (11 mié +Hig.); 13 vie Bautismo; 14 sáb S. Hilario (desplaza Sta. María; +Félix).
- **2035 (6 ene = sáb):** igual a 2029.
- **2036 (6 ene = dom):** igual a 2030.

## 3. Comprobaciones rubricales especiales del Breviario y Misal de 1962

1. **Sábado 5 de enero (2030, 2036):** Misa de Santa María en sábado (*Vultum tuum*) con Prefacio mariano (*Et te in veneratione*) y conmemoración rezada de san Telésforo —no *Puer natus est*—.
2. **Sábado 7–12 de enero (87/101 años):** Santa María en sábado (*Vultum tuum*, IV cl., RG 91 fila 27) prevalece sobre la feria (fila 28) y conserva el Prefacio mariano (*Et te in veneratione*), al no existir Octava de Epifanía desde 1955.
3. **13 de enero en domingo (14/101 años; 2030, 2036):** la fiesta de la Sagrada Familia (II cl. con derechos dominicales, RG 17 b) desplaza por entero la Conmemoración del Bautismo del Señor sin conmemoración, y el *initium* de 1 Corintios en Maitines se anticipa al sábado 12 de enero (RGBR 213).
4. **13 de enero de lunes a sábado (87/101 años):** las lecciones bíblicas del Primer Nocturno de Maitines siguen la feria corriente de 1 Corintios (RGBR 213, AAS 52, p. 634), no 1 Cor 1 fijo.
5. **Apéndice A:** 0 fechas sin cubrir y 0 solapamientos en las 7 configuraciones anuales.
