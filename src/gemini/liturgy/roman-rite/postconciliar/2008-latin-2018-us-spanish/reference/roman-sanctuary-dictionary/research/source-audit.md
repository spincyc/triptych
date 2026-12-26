# Auditoría de fuentes — Diccionario ilustrado del presbiterio romano posconciliar (es-US)

- **Propietario:** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary`
- **Edición-región declarada:** `2008-latin-2018-us-spanish` (*Missale Romanum* 2002/2008 + *Misal Romano, tercera edición* para los EE. UU. 2018, Prot. n. 170/14, e IGMR en español de la USCCB enmendada hasta el 22 de octubre de 2021)
- **Fecha de vigencia:** `2026-12-26`

## 1. Estrategia de verificación y disciplina de derechos (cero mediación inglesa)

Conforme a `guidance/sources.md`, `guidance/liturgical-text-publication-policy.md` y `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`:

- **Cero testigos mediados por traducciones inglesas:** Ninguna fuente inglesa de la Escritura, los Padres, el derecho canónico o el Misal de 1962 entra en `comprehensive/research/source-bindings.toml`. Todos los testigos vinculados son latinos, griegos o españoles (**61 vínculos en total**: **27** fuentes litúrgicas, canónicas y patrísticas catalogadas + **17** libros bíblicos literales de Félix Torres Amat + **17** controles textuales latinos de la *Vulgata Clementina*; el único registro en inglés es el documento de política editorial de la USCCB estrictamente en rol `rights-control`).
- **Libros litúrgicos modernos protegidos por derechos de autor:** Los registros del *Missale Romanum* (2002/2008), del *Misal Romano, tercera edición* para los Estados Unidos (Conferencia de Obispos Católicos de los Estados Unidos [USCCB] y Conferencia del Episcopado Mexicano, 2014/2017; vista previa editorial catalogada), de la *Instrucción General del Misal Romano* en español (USCCB, 2019) y del *Ordo lectionum Missae* (1981) se conservan sin texto redistribuible en `src/sources/works/` (`storage = "restricted"` o `"remote"`) y se vinculan con `states = ["cataloged"]`. La prosa del diccionario explica las normas en redacción analítica original sin reproducir textos litúrgicos protegidos.
- **Sagrada Escritura en español de dominio público con control latino:** Todas las citas bíblicas literales en español fueron verificadas verso por verso en los archivos TSV de Félix Torres Amat (*La Sagrada Biblia*, Barcelona: Montaner y Simón, 1883–1884) bajo `src/sources/works/felix-torres-amat/sagrada-biblia/` (`role = "direct-witness"`, `states = ["cataloged", "acquired", "inspected"]`) y cotejadas línea por línea con la *Vulgata Clementina* bajo `src/sources/works/catholic-church/vulgata-clementina/` (`role = "textual-control"`, `states = ["cataloged", "acquired", "inspected"]`), con sus huellas SHA-256 sin caché fijadas en `comprehensive/research/source-bindings.toml`.

## 2. Fuentes litúrgicas, canónicas y patrísticas registradas (27 vínculos catalogados)

| ID de fuente | Rol | Estado local | Aporte verificado |
| --- | --- | --- | --- |
| `edition.catholic-church.institutio-generalis-missalis-romani.latin-missale-romanum-typica-tertia-2002` | Control oficial latino | Restringido (`cataloged`) | Voces latinas universales y artículos citados de la IGMR (nn. 28, 51, 117–119, 274, 279, 283, 287, 299, 301, 304, 306–310, 314–316, 327–331, 333, 335–341, 344, 346, 349, 389) |
| `edition.catholic-church.institutio-generalis-missalis-romani.2019-spanish-us-usccb-web` | Control oficial es-US | Restringido (`cataloged`) | Título oficial *Instrucción General del Misal Romano*, aviso Prot. n. 170/14, adaptaciones estadounidenses y los mismos artículos citados |
| `edition.catholic-church.missale-romanum.vatican-typica-tertia-2002` | Control oficial latino | Restringido (`cataloged`) | Marco de la tercera edición típica (2002) |
| `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` | Control de vigencia | Catalogado (`cataloged`) | Reimpresión enmendada de 2008; estabilidad de la IGMR verificada vía *Notitiae* 44 |
| `edition.catholic-church.missale-romanum.2018-spanish-us-catholic-book-publishing` | Control oficial es-US | Restringido (`cataloged`) | Edición estadounidense en español de 2018 (USCCB y Conferencia del Episcopado Mexicano, Prot. n. 170/14) |
| `work.holy-see.reimpressio-emendata-missalis-romani-notice-2008` y `work.holy-see.variationes-et-additiones-missalis-romani-2008` | Control de vigencia | Catalogados (`cataloged`) | Acotan las variaciones de 2008 confirmando la continuidad de la IGMR de 2002 |
| `edition.catholic-church.missale-romanum.vatican-typica-1970` | Contexto histórico | Restringido (`cataloged`) | Disposiciones transitorias de 1970 (subdiácono, tunicela, vasos, cruz, sagrario, velo) |
| `edition.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981` | Control oficial | Restringido (`cataloged`) | Ciclos del Leccionario, ambón y Evangeliario (*Praenotanda* 32–37) |
| `edition.catholic-church.codex-iuris-canonici-1983.latin-vatican-web-codex-2026-07-25` y `.2026-12-16-spanish-vatican-web` | Control canónico | Restringidos (`cataloged`) | Cánones 230, 838, 847, 858, 861, 910, 924, 938–940, 999, 1003 y 1235–1239 en latín y español |
| `edition.second-vatican-council.sacrosanctum-concilium.latin-aas-56-1964` | Control conciliar | Catalogado (`cataloged`) | Principios de reforma (nn. 34–35, 50–56, 122–128) |
| `edition.paul-vi.missale-romanum-constitutio.latin-missale-romanum-typica-tertia-2002` | Contexto promulgador | Catalogado (`cataloged`) | Constitución apostólica del 3 de abril de 1969 |
| `edition.paul-vi.ministeria-quaedam.latin-vatican-web-2026-07-27` y `.2026-10-26-vatican-es` | Contexto ministerial | Catalogados (`cataloged`) | Supresión de órdenes menores y subdiaconado; institución de Lector y Acólito (latín y español) |
| `edition.francis.spiritus-domini.latin-vatican-web-2026-07-27` y `.2026-10-26-vatican-es` | Control oficial | Catalogados (`cataloged`) | Motu proprio del papa Francisco (10 de enero de 2021; `canon-230-1-modification`, can. 230 §1 enmendado) sobre el acceso de hombres y mujeres laicos a Lector y Acólito (latín y español) |
| `edition.congregation-for-divine-worship-and-the-discipline-of-the-sacraments.decree-implementing-canon-838-2021.latin-vatican-web-2026-07-27` | Control oficial | Catalogado (`cataloged`) | Decreto latino *Postquam Summus Pontifex* (22 de octubre de 2021, Prot. n. 394/21; nn. 2, 3 y 40) sobre la aplicación del can. 838 a las normas preliminares de los libros litúrgicos |
| `edition.catholic-church.missale-romanum.vatican-typica-1962`, `edition.catholic-church.rubricae-breviarii-et-missalis-romani.latin-aas-52-1960` y `edition.catholic-church.caeremoniale-episcoporum.marietti-third-after-typical-1948` | Análogos de 1962 | Catalogados (`cataloged`) | Cotejo directo con el horizonte de 1962 (nunca como norma posconciliar) |
| `edition.catholic-church.catechism.latin-typical-1997` y `.2026-12-15-spanish-vatican-web` | Control doctrinal | Catalogados (`cataloged`) | Síntesis catequética del Bautismo (nn. 1237–1243) y del Santo Crisma (nn. 1294–1300) |
| `edition.amalarius-of-metz.liber-officialis.latin-migne-pl-105` | Pista medieval (`lead`) | Catalogado (`cataloged`) | Alegoría medieval explícitamente etiquetada sobre vestiduras (*Liber Officialis* II, 17–24; *Patrologia Latina* 105) |
| `edition.cyril-of-jerusalem.catechetical-lectures.2026-sophia-scriptura-pg33-greek` | Contexto patrístico | Catalogado (`cataloged`) | *Catequesis mistagógica* II, 4 sobre la pila bautismal (griego, *Patrologia Graeca* 33) |
| `work.thomas-aquinas.summa-theologiae` | Contexto escolástico | Catalogado (`cataloged`) | *Summa Theologiae* III, q. 83, aa. 3–5 (incluido `III.83.4.corpus` para el Evangeliario; altar, cáliz, patena, manteles, corporal, incienso, cruz y sagrario) |
| `work.united-states-conference-of-catholic-bishops.guidelines-publication-liturgical-books` | Control de derechos | Catalogado (`cataloged`) | Frontera de reproducción y licencia en los Estados Unidos (edición 2025) |

## 3. Citas bíblicas literales inspeccionadas (34 vínculos: 17 Torres Amat + 17 Vulgata Clementina)

Cada libro citado queda vinculado doblemente: el archivo TSV de **Félix Torres Amat (1883–1884)** (`direct-witness`, `states = ["cataloged", "acquired", "inspected"]`) y el archivo TSV paralelo de la ***Vulgata Clementina*** (`textual-control`, `states = ["cataloged", "acquired", "inspected"]`). Todas las líneas siguientes fueron verificadas directamente en disco:

| Libro bíblico | Pasajes verificados (numeración Vulgata / Torres Amat) | Líneas TSV en Torres Amat (`1883–1884`) | Líneas TSV en *Vulgata Clementina* | Entradas / notas |
| --- | --- | --- | --- | --- |
| Éxodo | `Ex 25, 8`; `Ex 27, 20–21` | `L0672`; `L0761–L0762` | `L0672`; `L0761–L0762` | `N05` (Sagrario), `N06` (Lámpara) |
| Levítico | `Lv 24, 2–3` | `L0704–L0705` | `L0704–L0705` | `N06` (Lámpara del Santísimo) |
| Salmos | `Sal 25 (26), 6`; `Sal 38 (39), 2`; `Sal 50 (51), 4`; `Sal 50 (51), 9`; `Sal 115, 4 (116, 13)`; `Sal 118 (119), 105`; `Sal 125 (126), 5–6`; `Sal 140 (141), 2–3` | `L0357`; `L0597`; `L0787`; `L0792`; `L1988`; `L2130`; `L2247–L2248`; `L2406–L2407` | `L0356`; `L0596`; `L0786`; `L0791`; `L1987`; `L2129`; `L2246–L2247`; `L2405–L2406` | `N19` (Manutergio: `Sal 25, 6` y `Sal 50, 4`), `N33` (Amito), `N28` (Hisopo), `N08` (Cáliz), `N02`/`N21` (Ambón/Leccionario), `N41` (Sección 8, simbolismo renderizado: `Sal 125, 5–6`), `N29` (Incensario) |
| Isaías | `Is 61, 10` | `L1201` | `L1200` | `N36` (Dalmática) |
| Mateo | `Mt 11, 29–30`; `Mt 26, 27–28`; `Mt 27, 59` | `L0345–L0346`; `L0937–L0938`; `L1044` | `L0345–L0346`; `L0937–L0938`; `L1044` | `N34`/`N35` (Estola/Casulla), `N08` (`Mt 26, 27–28`), `N12` (`Mt 26, 27` / `27–28` alineado con el texto citado), `N15`/`N16` (Mantel/Corporal) |
| Lucas | `Lc 12, 35` | `L0602` | `L0602` | `N32` (Cíngulo) |
| Juan | `Jn 3, 5`; `Jn 8, 12`; `Jn 20, 6–7` | `L0082`; `L0351`; `L0830–L0831` | `L0082`; `L0351`; `L0830–L0831` | `N07` (Pila bautismal), `N26` (Cirios), `N16` (Corporal) |
| Romanos | `Rom 6, 3–4` | `L0142–L0143` | `L0142–L0143` | `N07` (Pila bautismal) |
| 1 Corintios | `1 Cor 1, 23`; `1 Cor 10, 4`; `1 Cor 10, 16–17`; `1 Cor 11, 25–26` | `L0024`; `L0209`; `L0221–L0222`; `L0263–L0264` | `L0024`; `L0209`; `L0221–L0222`; `L0263–L0264` | `N25` (Cruz), `N01` (Altar), `N08`/`N09`/`N12` (`1 Cor 10, 16` alineado con `N08` y `N12`; `10, 17` en `N09`; `11, 25–26` en `N12`) |
| 2 Corintios | `2 Cor 1, 21–22`; `2 Cor 2, 14` | `L0022–L0023`; `L0038` | `L0022–L0023`; `L0038` | `N40` (Santos óleos), `N29` (Incensario) |
| Gálatas | `Gál 3, 27`; `Gál 6, 14` | `L0073`; `L0146` | `L0073`; `L0146` | `N31` (Alba), `N25` (Cruz procesional) |
| Efesios | `Ef 6, 14`; `Ef 6, 17` | `L0146`; `L0149` | `L0146`; `L0149` | `N32` (Cíngulo), `N33` (Amito) |
| Colosenses | `Col 1, 20`; `Col 3, 14` | `L0021`; `L0067` | `L0021`; `L0067` | `N25` (Cruz procesional), `N35` (Casulla) |
| Hebreos | `Heb 13, 10` | `L0289` | `L0289` | `N01` (Altar) |
| Santiago | `Sant 1, 27`; `Sant 5, 14–15` | `L0028`; `L0103–L0104` | `L0028`; `L0103–L0104` | `N36` (Dalmática), `N40` (Santos óleos) |
| 1 Pedro | `1 Pe 2, 4` | `L0030` | `L0030` | `N01` (Altar) |
| Apocalipsis | `Ap 5, 8`; `Ap 7, 13–14`; `Ap 8, 3–4` | `L0091`; `L0127–L0128`; `L0134–L0135` | `L0091`; `L0127–L0128`; `L0134–L0135` | `N29` (Incensario), `N31` (Alba) |

**Verificación de correspondencia en la edición completa (`B3`):** `Sal 25 (26), 6` (`L0357` en `21-salmos.tsv` / `L0356` en `21-psalms.tsv`) y `Sal 50 (51), 4` (`L0787` en `21-salmos.tsv` / `L0786` en `21-psalms.tsv`) respaldan el lavabo en `N19`; `Sal 125 (126), 5–6` (`L2247–L2248` en `21-salmos.tsv` / `L2246–L2247` en `21-psalms.tsv`) se renderiza en la sección 8 (`N41`, bloque de simbolismo); y `Mt 26, 27–28` (`L0937–L0938`) junto con `1 Cor 10, 16` (`L0221`) y `1 Cor 11, 25–26` (`L0263–L0264`) quedan alineados entre el cuerpo y la atribución de `N08` y `N12`.

## 4. Correcciones materiales verificadas durante la auditoría

1. **Numeración exacta de versículos en Torres Amat y la *Vulgata Clementina*:**
   - **Sal 115, 4 (116, 13)** (*Calicem salutaris accipiam...*): en la Vulgata y en Torres Amat corresponde al versículo **4** del Salmo 115 (`L1988` TA / `L1987` VC; no al v. 13 de la numeración hebrea del Salmo 116).
   - **Sal 125 (126), 5–6** (*Qui seminant in lacrimis... portantes manipulos suos*): la Vulgata y Torres Amat cuentan **6** versículos en este salmo (`L2247–L2248` TA / `L2246–L2247` VC; no 7 como en algunas ediciones Douay–Rheims).
2. **Velo del cáliz frente a bolsa en IGMR 118c:** La IGMR de 2002/2008 elogia explícitamente el **velo del cáliz** (*velum calicis*), pero no menciona la **bolsa** (*bursa*), que sigue siendo costumbre.
3. **Adaptaciones formales de la USCCB frente a normas universales:** IGMR 283, 301, 304, 329 (ejercicio estadounidense de la cláusula universal para vasos de hostias), 339, 346(e) y 346(h) contienen adaptaciones estadounidenses confirmadas; IGMR 307, 309, 315, 316, 330 (copa no absorbente del cáliz) y 336 son normas romanas universales.
4. **Carácter exclusivamente inglés de *Excerpts from the Roman Missal* (2018):** *Excerpts from the Roman Missal* (confirmado por la Congregación para el Culto Divino y la Disciplina de los Sacramentos el 1 de marzo de 2017, Prot. n. 103/16; publicado en 2018) es la edición complementaria en **inglés** de la USCCB. En español para los Estados Unidos no existe un volumen oficial paralelo bajo ese título; las parroquias emplean el *Misal Romano* completo (2018) o ediciones de sede debidamente aprobadas conforme a IGMR 118a.
5. **Control antialegórico:** Los 14 elementos puramente prácticos (`credence-table`, `ciborium`, `pyx`, `cruets`, `flagon`, `purificator`, `pall`, `lavabo-towel`, `book-of-the-chair`, `missal-stand`, `incense-boat`, `sanctuary-bells`, `cope`, `cassock-surplice`) se registran con `has_sourced_symbolism = false` sin inventar alegorías.
6. **Actos posconciliares oficiales verificados externamente (pendientes de registro individual en `src/sources/works/`):** Mientras *Spiritus Domini* (2021) y *Postquam Summus Pontifex* (2021) ya constan registrados y vinculados arriba, siguen pendientes de registro independiente en `src/sources/works/` la instrucción *Redemptionis Sacramentum* (2004), el *Caeremoniale Episcoporum* (1984), las *Normas* de la USCCB para la Sagrada Comunión bajo las dos especies (2002/2011), la edición inglesa *Excerpts from the Roman Missal* (2017/2018), la Respuesta de la Congregación para el Culto Divino y la Disciplina de los Sacramentos Prot. N. 2036/00/L (2000), *Inter Oecumenici* (1964), *Tres abhinc annos* (1967), *Eucharisticum Mysterium* (1967), *Ordo benedicendi oleum* (1970), *Immensae caritatis* (1973) y *De sacra communione et de cultu mysterii eucharistici extra Missam* (1973), detallados en `research/remaining-gaps.md`.
