# Contexto litúrgico — Segundo Domingo después de Epifanía (*Dominica II post Epiphaniam*)

## 1. Ocasión fechada y posición en el calendario

- **Fecha civil:** Domingo 17 de enero de 2027
- **Día litúrgico:** *Dominica II post Epiphaniam* (Segundo Domingo después de Epifanía)
- **Libro litúrgico:** *Missale Romanum* (editio typica, Ciudad del Vaticano, 1962), *Proprium de tempore*, pp. impresas 43–45 (facsímil CMAA PDF pp. 124–126, unidades marginales 296–305)
- **Clave de registro y número:** `epiphany-2`, registro `13` (`src/sources/calendars/roman-1962/propers.yaml`)
- **Ámbito del calendario:** Calendario Romano General universal (sin propio diocesano, nacional ni religioso)
- **Grado:** Domingo de segunda clase (**II classis**, `RG 12`; Tabla de precedencia `RG 91`, fila 15)
- **Tiempo litúrgico:** *Tempus post Epiphaniam* dentro del *Tempus per annum*, iniciado el jueves 14 de enero de 2027 tras concluir el *Tempus Epiphaniae* el 13 de enero inclusive (`RG 72 b`, *Acta Apostolicae Sedis* [AAS] 52, p. 607)
- **Estación romana:** Ninguna impresa en el *Missale Romanum* de 1962 (el beato Alfredo Ildefonso Schuster señala en *Liber Sacramentorum*, vol. 1, pp. 409–410, que antiguos leccionarios romanos asociaron este domingo con la basílica de san Eusebio en el Esquilino, aunque los domingos *per annum* ordinariamente no tienen estación papal fija)
- **Color de ornamentos:** **Verde** (`RG 127`), primer domingo en ornamentos verdes tras el ciclo blanco de Navidad y Epifanía.

## 2. Resolución de ocurrencia (domingo 17 de enero de 2027): omisión de san Antonio, abad

El domingo 17 de enero de 2027 concurren dos celebraciones en el Calendario Romano General universal (verificado con `tools/calendar-days day --calendar roman-1962 --date 2027-01-17 --json`):

1. ***Dominica II post Epiphaniam*** (`epiphany-2`): domingo de II clase (`RG 12`), ubicado en la **fila 15** de la Tabla de precedencia (`RG 91`, AAS 52, pp. 610–612).
2. ***S. Antonii Abbatis*** (`s-antonii-abbatis`, 17 de enero): fiesta de III clase (`III classis`), ubicada en la **fila 24** de la Tabla de precedencia (`RG 91`), con conmemoración ordinaria (`RG 109–110`).

Resolución bajo el *Codex rubricarum* de 1960 (`src/sources/calendars/roman-1962/rubrics.yaml`):
- **Celebración que prevalece:** *Dominica II post Epiphaniam* (fila 15 sobre fila 24).
- **Disposición de la conmemoración:** Conforme a **`RG 111 b`** y **`RGMR 434`**, en un domingo de II clase se admite a lo sumo una conmemoración, y únicamente si es privilegiada (`RG 109`) o corresponde a una fiesta de II clase. Como san Antonio, abad, es fiesta de III clase con conmemoración ordinaria, **se omite por completo sin conmemoración** en la Misa del Calendario Romano General universal el 17 de enero de 2027 (tanto en Misa rezada como en Misa cantada o solemne). Únicamente en una iglesia o diócesis donde san Antonio goce de grado propio de I o II clase (titular o patrono, `RG 91` filas 12 o 19) regiría una resolución particular.

## 3. Secuencia de enero de 2027 (Pascua temprana el 28 de marzo de 2027)

Dado que la Pascua de 2027 cae temprano (**28 de marzo de 2027**), el *Tempus post Epiphaniam* queda reducido a su duración mínima antes de Septuagésima:
- **Miércoles 6 de enero de 2027:** *In Epiphania Domini* (I clase, blanco).
- **Domingo 10 de enero de 2027:** *Dominica I post Epiphaniam* — ocupada por la Fiesta de la Sagrada Familia (*Festum Sanctae Familiae*, II clase, blanco), quedando la Misa dominical (*In excelso throno*) para las ferias de la semana (`RGMR 299`).
- **Miércoles 13 de enero de 2027:** *In Commemoratione Baptismatis Domini Nostri Iesu Christi* (II clase, blanco; cierre del *Tempus Epiphaniae*, `RG 72 b`).
- **Jueves 14 de enero de 2027:** *S. Hilarii Episcopi, Confessoris et Ecclesiae Doctoris* (III clase, blanco, con conmemoración de san Félix de Nola) — inicio del *Tempus per annum* después de Epifanía.
- **Domingo 17 de enero de 2027:** ***Dominica II post Epiphaniam*** (II clase, verde; san Antonio, abad, omitido sin conmemoración según `RG 111 b` y `RGMR 434`). Es el **último domingo después de Epifanía** celebrado antes de Septuagésima en 2027.
- **Domingo 24 de enero de 2027:** ***Dominica in Septuagesima*** (II clase, morado; 63 días antes de Pascua; san Timoteo omitido según `RG 111 b`). Los domingos tercero al sexto después de Epifanía no ocurren en enero–febrero de 2027 y sus textos quedan en reserva para reanudarse al final del tiempo después de Pentecostés según se requiera antes del vigesimocuarto y último domingo.

## 4. Resumen del Ordinario variable y ceremonial (17 de enero de 2027)

| Elemento | Norma de 1962 | Cita |
|---|---|---|
| *Gloria Patri* en el Introito | Se conserva | `RGMR 427–429` |
| *Gloria in excelsis* | Se dice | `RGMR 431` (domingo *per annum*) |
| Oraciones | Oración única (Colecta, Secreta, Poscomunión); sin conmemoración | `RG 111 b`; `RGMR 434` |
| Conclusiones de las oraciones | Las tres dirigidas al Padre: *Per Dominum nostrum Jesum Christum, Filium tuum: Qui tecum vivit et regnat in unitate* (Colecta y Poscomunión impresas desarrolladas; Secreta con indicación breve *Per Dominum.*) | `RG 115 a` |
| *Aleluya* | Se conserva (*Alleluia, alleluia. V. Laudate Dominum... Alleluia.*) — último domingo con Aleluya antes de Septuagésima | 1962 p. 44; `RGMR 471` |
| *Credo* | Se dice | `RGMR 475 a` (todo domingo) |
| Prefacio | ***Praefatio de Ssma Trinitate*** (rúbrica explícita en 1962 p. 45; texto completo en p. 293, n. 1082) | 1962 p. 45; `RGMR 482–499` |
| *Communicantes* | ***Communicantes* común** con la inserción de san José del 13 de noviembre de 1962 (1962 p. 302, n. 1090) | `RGMR 501`; AAS 54 (1962), p. 873 |
| Despedida | *Ite, Missa est* | `RGMR 507` |
| Último Evangelio | Jn 1, 1-14 (*In principio erat Verbum*) | `RGMR 509–510` |

## 5. Inventario de los diez elementos propios

1. **Introito (`introit`):** *Omnis terra adoret te* — Sal 65 (66), 4 y 1-2 (adaptado; 1962 p. 43, unidad 296)
2. **Colecta (`collect`):** *Omnipotens sempiterne Deus, qui caelestia* — oración romana compuesta (Suplemento del *Hadrianum* p. 164, fol. 160r; Apéndice gelasiano p. 321; 1962 p. 44, unidad 297)
3. **Epístola (`epistle`):** *Habentes donationes* — Rom 12, 6-16, concluida a mitad del v. 16 en *humilibus consentientes* (1962 p. 44, unidad 298)
4. **Gradual (`gradual`):** *Misit Dominus verbum suum* — Sal 106 (107), 20-21 (adaptado; 1962 p. 44, unidad 299)
5. **Aleluya (`alleluia`):** *Laudate Dominum, omnes Angeli ejus* — Sal 148, 2 (adaptado; 1962 p. 44, unidad 300)
6. **Evangelio (`gospel`):** *Nuptiae factae sunt in Cana Galilaeae* — Jn 2, 1-11 (1962 pp. 44–45, unidad 301)
7. **Ofertorio (`offertory`):** *Jubilate Deo, universa terra* — Sal 65 (66), 1-2 y 16 (adaptado; 1962 p. 45, unidad 302)
8. **Secreta (`secret`):** *Oblata, Domine, munera* — oración romana compuesta (Suplemento del *Hadrianum* p. 164, fol. 160r; Apéndice gelasiano p. 321; gemela generalizada de la Secreta de Navidad del *Hadrianum* papal, p. 11, fol. 15r; 1962 p. 45, unidad 303)
9. **Comunión (`communion`):** *Dicit Dominus: Implete hydrias aqua* — Jn 2, 7-11 (condensado; 1962 p. 45, unidad 304)
10. **Poscomunión (`postcommunion`):** *Augeatur in nobis* — oración romana compuesta (Suplemento del *Hadrianum* p. 164, fol. 160r; Apéndice gelasiano p. 321; 1962 p. 45, unidad 305)
