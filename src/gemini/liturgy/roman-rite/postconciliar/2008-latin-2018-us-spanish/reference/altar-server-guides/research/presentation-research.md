# Investigación de presentación y pedagogía visual — Guías para monaguillos del Rito Romano posconciliar (es-US)

- **Propietario de la familia:** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/altar-server-guides`
- **Edición-región:** `2008-latin-2018-us-spanish` (español estadounidense `es-US`)
- **Fecha de vigencia:** `2026-12-27`

## 1. Registro lingüístico, voz pedagógica y distinción de rito

La serie en español para las diócesis de los Estados Unidos mantiene el mismo rigor monocromo de composición editorial que su par inglesa (tipografía Libertinus Serif, filetes finos, láminas de grafito sobre fondo blanco puro, planos cenitales en vista fija desde la nave y pictogramas vectoriales uniformes), pero **se concibe y escribe nativamente en español estadounidense (`es-US`)**:

- **Tratamiento natural con `ustedes` y diferenciación de voces (sin formas peninsulares de segunda persona del plural):** Todas las instrucciones conjuntas del equipo (`AMBOS`) y los avisos de repaso en voz alta (`\SMFinishBar`) emplean exclusivamente **`ustedes`** plural (*caminen*, *inclinen la cabeza*, *arrodíllense*, *únanse*, *respondan*, *su parroquia*), en plena armonía con el *Misal Romano, tercera edición* para los Estados Unidos (2018) y la catequesis hispana estadounidense. Los bloques individuales de puesto (`M1` y `M2`) se redactan en **tercera persona de indicativo descriptiva del oficio** (*camina*, *sostiene*, *presenta*, *vierte*), diferenciando con claridad lo que ejecuta cada rol frente a la acción colectiva; por su parte, la columna lateral del instructor (`\SMTrainerNote`) utiliza el trato formativo de **`usted`** singular dirigido al adulto que guía la práctica. No se emplea ninguna forma peninsular de segunda persona del plural.
- **Prosa clara pensada para niños de 8 a 10 años:** En `01-simple-mass`, cada objeto litúrgico menos familiar se aclara de forma orgánica en su primera mención (*alba*, *cíngulo*, *purificador*, *patena*, *palia*, *corporal*, *manutergio*, *copón*) sin glosarios artificiales ni lenguaje de auditoría. La columna lateral del instructor reserva la terminología técnica de la IGMR, las fuentes normativas y los criterios de discernimiento para adultos.
- **Separación visual tajante respecto del rito de 1962:** Toda la arquitectura gráfica representa un presbiterio posconciliar con altar exento (IGMR 299), ambón separado (IGMR 309), sede presidencial (IGMR 310), credencia y sagrario en nicho o capilla con lámpara; estrictamente **dos** grados de inclinación (IGMR 275a–b), genuflexión sencilla únicamente al entrar y al salir (IGMR 274) y cero iconos de *solita oscula* o de genuflexión doble.

## 2. Notación fonética romana para hispanohablantes (diálogos latinos opcionales)

A diferencia de la serie inglesa —que recurre a aproximaciones silábicas inglesas (`DÓH-mee-noos`, `eh-LAY-ee-zohn`, `SHÉL-sees`)—, la serie en español adopta una **notación fonética eclesiástica romana diseñada específicamente para lectores hispanohablantes** en `shared/cue-reference.tex` y en los recuadros `\SMCueBlock` de `shared/simple-mass-ceremony.tex`. Como el español comparte vocales puras y transparencia grafema-fonema con el latín eclesiástico, la notación evita distorsiones anglófonas y fija reglas explícitas y breves:

| Rasgo del latín eclesiástico romano | Convención para hispanohablantes | Ejemplo en `shared/cue-reference.tex` |
| --- | --- | --- |
| Vocales puras y dígrafos `ae`, `oe` | `a, e, i, o, u` puras; `ae`/`oe` → `e` | *saecula* → `SÉ-ku-la`; *eleison* → `e-LÉ-i-son` |
| `c` y `cc` ante `e, i, ae, oe` frente a `c` ante `a, o, u` / consonante | `ch` ante vocal anterior; `cc` ante `e, i` = `t-ch` geminada (`/t.tʃ/`, sin `k`); `k` en los demás contextos | *Ecce* → `ÉT-che`; *sacrificium* → `sa-kri-FÍ-chi-um`; *vobiscum* → `vo-BÍS-kum` |
| `sc` y `xc` ante `e, i` | `sh` y `ksh` | *Suscipiat* → `su-SHÍ-pi-at`; *excelsis* → `ek-SHÉL-sis` |
| `gn` y `i` consonántica (`iustum`) | `gn` → `ñ`; `i` inicial ante vocal → `y` | *Agnus* → `Á-ñus`; *dignus* → `DÍ-ñus`; *iustum* → `YÚS-tum` |
| `ti` + vocal (sin `s/t/x` previa) | `tsi` | *Gratias* → `GRÁ-tsi-as` |
| `h` inicial, `ll` y `ss` geminadas | `h` muda; `ll` articulada como `l-l` separada (nunca *ll* palatal); `ss` doble sostenida | *Habemus* → `a-BÉ-mus`; *missa* → `MÍS-sa` |
| Acento prosódico y división silábica | Sílaba tónica en **MAYÚSCULAS CON TILDE** (incluido *Deo* → `DÉ-o`) y guiones intersilábicos | `DÓ-mi-nus vo-BÍS-kum --- et kum SPÍ-ri-tu TÚ-o`; *Ite, missa est / Deo gratias* → `Í-te, MÍS-sa est --- DÉ-o GRÁ-tsi-as` |

## 3. Rótulos de etapa en español y correspondencia estructural

Cada una de las 26 páginas de `shared/simple-mass-ceremony.tex` abre con una banda negra de etapa en mayúsculas (`\SMStageBand` dentro de `\BeginSMPage`) y un título descriptivo corto en español, alineados con las cinco partes mayores de la Misa utilizadas en `shared/cue-reference.tex` (`Ritos iniciales`, `Liturgia de la Palabra`, `Liturgia Eucarística`, `Rito de la Comunión` y `Ritos de conclusión`):

| Páginas | Rótulos de banda de etapa (`\BeginSMPage`) | Parte de la Misa / Unidad formativa |
| --- | --- | --- |
| 1–3 | `MISA SENCILLA`, `POSTURAS`, `ANTES DE LA MISA` | Portada, presbiterio modelo, clave de pictogramas y preparación en sacristía y credencia |
| 4–7 | `ENTRADA`, `INICIO`, `GLORIA`, `COLECTA` | Ritos iniciales (`PC01`–`PC05`) |
| 8–10 | `PALABRA`, `EVANGELIO`, `CREDO` | Liturgia de la Palabra (`PC06`–`PC10`) |
| 11–17 | `ALTAR`, `OFRENDAS`, `LAVABO`, `ORACIÓN`, `SANCTUS`, `ELEVACIÓN`, `DOXOLOGÍA` | Liturgia Eucarística (`PC11`–`PC16`) |
| 18–22 | `PAZ`, `COMUNIÓN`, `BANDEJA`, `VASOS`, `SILENCIO` | Rito de la Comunión (`PC17`–`PC19`) |
| 23–26 | `BENDICIÓN`, `SALIDA`, `SACRISTÍA`, `APÉNDICE` | Ritos de conclusión (`PC20`), cierre en sacristía, alcance, derechos y referencias |

Las insignias de progresión formativa se localizan en español como `NIVEL 1 · APRENDIZ`, `NIVEL 2 · MONAGUILLO TITULAR` y, para las guías cantada y solemne previstas en secuencia, `NIVEL 3 · MONAGUILLO MAYOR / MC`.

## 4. Insignias de diagramas, planos cenitales y pictogramas en español

Todos los planos de planta cenitales (vista fija desde la nave mirando hacia el presbiterio: arriba = altar y sagrario, abajo = nave y asamblea, izquierda = ambón, derecha = sede y credencia) y los esquemas de entregas (`shared/simple-mass-diagrams.tex`, junto con los pictogramas de `shared/pictograms.tex`) sustituyen completamente las siglas inglesas (`S1`, `S2`, `BOTH`, `B`) por insignias en español con cuñas direccionales de orientación en cada ficha:

| Insignia | Significado en español | Forma gráfica y función |
| --- | --- | --- |
| **`P`** | Presbítero / Sacerdote celebrante | Círculo doble blanco con borde negro y cuña direccional (orientación facial exacta) |
| **`M1`** | Primer monaguillo (libro, campanilla opcional, bandeja opcional, cruz opcional) | Ficha negra con texto blanco y cuña direccional; Nivel 1 Aprendiz → Nivel 2 Monaguillo titular |
| **`M2`** | Segundo monaguillo (cáliz y lienzos, vinajeras, lavabo, agua de purificación y retiro de vasos) | Ficha negra con texto blanco y cuña direccional; Nivel 2 Monaguillo titular |
| **`AMBOS`** | Acción conjunta de `M1` y `M2` | Rótulo de actor en bloques `\SMAction` de `shared/simple-mass-ceremony.tex` |
| **`C`** | Comulgante | Ficha punteada en la línea de Comunión del esquema de la bandeja (`\SMSceneCommunionPaten`) |
| **`I`** | Inclinación profunda de cuerpo desde la cintura al altar (`IGMR 275b`) | Píldora de señal en planos cenitales (`I / G ANTE GRADAS`, `INCLINACIÓN PROFUNDA (I) AL CRUZAR`, `I / G ARRIBA PRIMERO`) |
| **`G`** | Genuflexión sencilla con la rodilla derecha al sagrario (`IGMR 274`) | Reservada únicamente a los planos de entrada y salida cuando el sagrario está en el presbiterio |

Los diagramas usan fichas fantasma punteadas (`\SMGhost`) para el punto de partida y fichas sólidas para la posición final —nunca duplican figuras completas en ambos extremos de un desplazamiento—, envueltos en `\resizebox` desde coordenadas canónicas `1:1` para que la tipografía y las proporciones escalen sin desbordes entre el Cuadernillo infantil y el Manual del instructor. Las 13 láminas de grafito monocromo sin texto reutilizadas del propietario hermano inglés reciben todos sus pines numéricos y leyendas en LaTeX en español (incluido el pin 4 de `pc-16-liturgical-books.png` = `Libro de la sede (si se usa)` y el pin 5 de `pc-17-service-cruets-bells.png` = `Hisopo y caldereta (en aspersión)`; véase `research/artwork-manifest.md`).

## 5. Plan de paridad física 1 a 1 (`01-simple-mass` ↔ `01-simple-mass-trainer-manual`)

El archivo `shared/simple-mass-ceremony.tex` (26 páginas numeradas con `\BeginSMPage` … `\EndSMPage`) está estructurado desde el primer día como fuente única de ambas ediciones mediante el conmutador `\ifTrainerManualGuide` en `shared/simple-mass-book-format.tex`:

- **Cuadernillo infantil (`01-simple-mass`, publicación ancla activa — Doc. #15):** ocupa el ancho íntegro (`\textwidth`) sobre papel Carta estadounidense con márgenes de `0.50in`, cuerpo de lectura infantil (`11.4pt/13.2pt` en acciones, `10.5pt–10.8pt` en señales) y láminas de `3.85cm` a `4.85cm` de altura.
- **Manual del instructor (`01-simple-mass-trainer-manual`, activa — Doc. #16):** reserva a la izquierda una columna fija de `0.215\textwidth` (`1.61in`) encabezada por el recuadro `IGUAL A PÁGINA \thepage\ DEL NIÑO` y la banda `GUÍA DEL INSTRUCTOR` (con citas de la IGMR, distinción universal/EE. UU./local, reasignación para un solo monaguillo y puntos de vigilancia), compuesta sin división silábica en español mediante `\raggedright\hyphenpenalty=10000\exhyphenpenalty=10000` para evitar cortes impropios en una columna estrecha, y separada mediante filete vertical de `0.65pt` de la columna principal (`0.745\textwidth`), cuyo cuerpo tipográfico (`9.8pt/11.4pt` en acciones) y altura de láminas (`3.15cm` a `3.95cm`) se reducen proporcionalmente para garantizar correspondencia física exacta 26 a 26 páginas. En la página 25, bajo `\ifTrainerManualGuide`, el Manual incorpora además la lista de verificación cualitativa de seis lecciones para acompañar la preparación práctica del monaguillo sin alterar la paginación del Cuadernillo infantil. La verificación visual de esa paridad física 26 a 26 y del ajuste vertical en las páginas de columna lateral más densa (pp. 8, 11, 14, 16, 25 y 26) queda programada para la pasada final consolidada de compilación PDF.

## 6. Imposición a doble cara (espejo por fila) para tarjetas y elegibilidad web

- **Tarjetas didácticas de la Misa sencilla (`01-simple-mass-flash-cards`, activa — Doc. #17):** 8 tarjetas por hoja (`2 × 4` sin márgenes en Carta EE. UU. vertical mediante posicionamiento TikZ absoluto, `3,95 × 2,45` pulgadas [`3.95 × 2.45 in`] por tarjeta, tipografía fija de `11,5 pt` en anverso [`11.5pt/13.5pt`] y `10,8 pt` en reverso [`10.8pt/12.8pt`]), compuestas sin división silábica en español (`\raggedright\hyphenpenalty=10000\exhyphenpenalty=10000`) y con alcance aislado `\tikzset{x=1cm, y=1cm, remember picture=false, overlay=false}` dentro de cada nodo de reverso para las insignias de pictogramas anidados (`\PictoBadge` desde `shared/pictograms.tex`). Reúne 24 tarjetas (`01`–`24`) en 6 páginas físicas (3 hojas dúplex): anversos en páginas impares (`1, 3, 5`) y reversos espejados horizontalmente por fila (`2|1`, `4|3`, `6|5`, `8|7`) en páginas pares (`2, 4, 6`) para impresión al `100 %` volteando por el borde largo, sin portada ni hoja terminal extra, con aviso compacto de derechos y revisión al pie de la página 6 (`\SimpleMassFinalNotice`).
- **Tarjetas de indicaciones de la Misa parroquial cantada y Tarjetas de indicaciones de la Misa solemne con diácono (`02-sung-parish-mass-cue-cards` y `03-solemn-mass-with-deacon-cue-cards`, previstas):** 6 tarjetas por hoja (`flashgrid` `2 × 3` en Carta EE. UU. vertical), 10 páginas físicas por cuaderno (5 hojas dúplex). El Mazo 1 compartido de 18 tarjetas de postura, gesto y señal (`PC-Q01`–`PC-Q18`) ya está codificado en `shared/cue-reference.tex` con anversos en páginas impares (`1, 3, 5`) y reversos invertidos por fila (`Q02|Q01`, `Q04|Q03`, `Q06|Q05`, etc.) en páginas pares (`2, 4, 6`); el Mazo 2 de 12 tarjetas de acción (`SP-A01`–`SP-A12` o `SD-A01`–`SD-A12`) arrancará en la página impar 7 hasta la página 10, con el aviso compacto de derechos y revisión al pie de la página 10.
- **Elegibilidad web (`web-edition.toml`):** Toda la familia es nativa de impresión (`eligibility = "ineligible"`), diferenciada con exactitud según su contrato físico: los cuadernillos (`01-simple-mass`, `01-simple-mass-trainer-manual` y las futuras guías de oficio) declaran `basis = "pagination-dependent"` y `blocking_constructs = ["tikzpicture"]` por depender de la paginación fija emparejada y los planos vectoriales TikZ; en cambio, los mazos de tarjetas a doble cara (`01-simple-mass-flash-cards` y los futuros cuadernos de tarjetas de indicaciones) declaran `basis = "duplex-cards"` y `blocking_constructs = ["overlay-picture", "zero-margin-geometry", "tikzpicture"]` por depender del posicionamiento absoluto sin márgenes y la imposición física espejada por fila para corte dúplex.
