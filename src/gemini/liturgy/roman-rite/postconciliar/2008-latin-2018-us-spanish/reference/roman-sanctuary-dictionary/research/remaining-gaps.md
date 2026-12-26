# Brechas pendientes y contabilidad de completitud acotada

- **Propietario:** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary`
- **Edición-región declarada:** `2008-latin-2018-us-spanish`
- **Fecha de vigencia:** `2026-12-26`

Este registro mantiene la declaración de alcance estrictamente dentro del corpus verificado (`guidance/liturgy/postconciliar-pictorial-dictionaries.md`).

## 1. Completado en la etapa actual (Documentos #11–#12)

- **40 objetos nucleares vigentes del presbiterio posconciliar** en las siete áreas funcionales canónicas de `research/object-inventory.md` (**Mobiliario del presbiterio [6]**, **Vasos sagrados y de Comunión [6]**, **Lienzos [5]**, **Libros litúrgicos y atriles [5]**, **Servicio e incienso [7]**, **Vestiduras y distinciones ministeriales [9]**, **Objetos sacramentales conexos [2: Santos óleos y crismeras; Pila bautismal]**).
- **3 formas posconciliares históricamente superadas** (tunicela del subdiácono y manípulo, 1967–1972; vasos frágiles, trasvase con jarra y purificación laica, 1970–2006; precisiones sobre presbiterio, cruz, sagrario, sacras y velo, 1970–1975), separadas cronológicamente.
- **10 láminas de grafito monocromo en escala de grises de 8 bits** reutilizadas directamente sin duplicar binarios desde `2008-latin-2011-us-english/reference/roman-sanctuary-dictionary/shared/artwork/graphite/`, verificadas por SHA-256 y tamaño en bytes.
- **Hojas `comprehensive/` (Edición de referencia completa) y `general-reader/` (Diccionario visual para el público general)** proyectadas de forma determinista por `shared/generate_editions.py` con soporte completo para las dos hojas derivadas restantes (`sacristan`, `altar-server`).

## 2. Hojas derivadas y categorías diferidas

1. **Hojas derivadas planificadas (Documentos #13–#14):** Las hojas `sacristan/` (sacristanes) y `altar-server/` (monaguillos) se crearán a continuación; el generador `shared/generate_editions.py` y los campos de audiencia en `shared/objects/**/*.toml` ya dejan lista su proyección sin duplicar prosa.
2. **Insignias y mobiliario episcopal y pontifical:** Mitra (*mitra*), báculo pastoral (*baculus pastoralis*), cruz pectoral (*crux pectoralis*), anillo episcopal (*anulus*), solideo (*pileolus*), cátedra, gremial, dalmática pontifical bajo la casulla, bugía, vimpa (distinta del paño de hombros eucarístico) y la futura guía visual episcopal.
3. **Edición derivada para maestros de ceremonias y formadores:** Queda reservada para una fase posterior cuando el inventario incorpore objetos episcopales y del Triduo Pascual.
4. **Aparato completo del Triduo Pascual y Semana Santa:** Cirio pascual (*cereus paschalis*) y candelero, brasero del fuego nuevo, granos de incienso y punzón, monumento del Jueves Santo, matraca (*crotalus*), velo de la cruz del Viernes Santo y palmas del Domingo de Ramos.
5. **Exequias y Misas de difuntos:** Palio fúnebre (*palla funebris*), colocación del cirio pascual junto al féretro y comparación histórica con el catafalco.
6. **Culto eucarístico ampliado fuera de la Misa:** Custodia u ostensorio (*ostensorium*), viril (*lunula*), portacustodia (*custodia*), palio procesional (*baldachinum*) y umbela para el Corpus Christi, y trono de exposición.
7. **Accesorios opcionales o consuetudinarios adicionales de la Misa:** Velo del cáliz (*velum calicis*, elogiado en IGMR 118c y explicado en la entrada del cáliz y en la sección histórica sin lámina aislada propia), bolsa (*bursa*, consuetudinaria), bandeja de Comunión (*patina pro Communione fidelium*, tratada dentro de la entrada de la patena), gong o carillón, estandartes procesionales y libros de canto (*Graduale Romanum*, *Graduale Simplex*).
8. **Otras conferencias episcopales hispanohablantes:** El esquema separa la identidad universal de `edition_disposition` para que otras ediciones-regiones hispanohablantes (México, España, Colombia, Argentina, etc.) puedan añadirse después sin reescribir los objetos base.

## 3. Estado y brechas de registro en la biblioteca compartida de fuentes (`src/sources/works/`)

Sin autoridad de escritura sobre `src/sources/works/` en esta etapa, conviene distinguir con precisión lo que **ya está registrado y vinculado** en `comprehensive/research/source-bindings.toml` de las obras aún pendientes de registro independiente:

**Ya registrados en `src/sources/works/` y vinculados en este documento:**
- *Spiritus Domini* (10 de enero de 2021): ediciones oficiales en latín y español de `vatican.va` ya registradas y vinculadas (`canon-230-1-modification`).
- *Postquam Summus Pontifex* (22 de octubre de 2021, Prot. n. 394/21): edición oficial latina `decree-implementing-canon-838-2021` ya registrada y vinculada (`2`, `3`, `40`).
- *Institutio Generalis Missalis Romani* (IGMR): edición típica latina de 2002 (con 41 pasajes y 1 segmento ya catalogados en la biblioteca, más el registro de edición vinculado para todos los artículos citados) y edición española estadounidense de la USCCB de 2019 (con 9 capturas Wayback sin texto redistribuible —portada y capítulos II–IX— vinculadas a nivel de edición).
- *Codex Iuris Canonici* (1983): ediciones latín y español de `vatican.va` ya registradas y vinculadas a nivel de edición (`states = ["cataloged"]`), quedando pendientes únicamente pasajes individuales para los cánones específicos del presbiterio (`838`, `847`, `858`, `861`, `910`, `924`, `938–940`, `999`, `1003` y `1235–1239`).

**Pendientes de registro independiente en `src/sources/works/` (consultados como controles oficiales externos en `research/source-audit.md`):**
- *Redemptionis Sacramentum* (25 de marzo de 2004) como obra independiente.
- *Caeremoniale Episcoporum* (*editio typica*, 14 de septiembre de 1984; actualmente el repositorio solo registra la edición preconciliar de 1948).
- *Normas para la distribución y recepción de la Sagrada Comunión bajo las dos especies en las diócesis de los Estados Unidos de América* (USCCB, 2002/2011) y la edición complementaria en **inglés** *Excerpts from the Roman Missal* (USCCB; confirmado el 1 de marzo de 2017, Prot. n. 103/16; publicado en 2018; sin volumen oficial paralelo en español en los Estados Unidos).
- Actos de 1964–1973 y respuesta de 2000: *Inter Oecumenici* (1964), *Tres abhinc annos* (1967), *Eucharisticum Mysterium* (1967), *Ordo benedicendi oleum* (1970), *Immensae caritatis* (1973), *De sacra communione et de cultu mysterii eucharistici extra Missam* (1973) y Respuesta de la Congregación para el Culto Divino y la Disciplina de los Sacramentos Prot. N. 2036/00/L (25 de septiembre de 2000).
- Edición impresa completa del *Misal Romano, tercera edición* (2018) y del *Leccionario* mexicano de la Conferencia del Episcopado Mexicano (restringidos por derechos de autor; véase `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).
