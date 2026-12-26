# Manifiesto de ilustraciones y registro de auditoría visual

- **Propietario:** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary`
- **Raíz de archivos compartidos (sin duplicación binaria):** `liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/reference/roman-sanctuary-dictionary/shared/artwork/graphite/`
- **Fecha de vigencia:** 2026-12-26
- **Registro legible por máquina:** `research/artwork-manifest.toml`

## Contrato visual y reutilización sin duplicación binaria

Las diez láminas son dibujos originales a lápiz de grafito monocromo creados para la familia posconciliar del diccionario del presbiterio romano y compartidos directamente desde el propietario hermano `2008-latin-2011-us-english` sin duplicar archivos PNG binarios. Cada imagen rasterizada fue normalizada de manera determinista a PNG en escala de grises de 8 bits sin pérdida (`1200 x 896`, metadatos `dpi=300`) con perímetro blanco puro (`255`, `border_mean = 255.00`, `border_min = 255`), de modo que cada lámina sin marco se integre de forma continua sobre papel Carta estadounidense sin cajas de recorte, halos grises ni costuras rectangulares.

Ninguna lámina contiene texto, letras, abreviaturas, números, flechas, marcos ni codificación dependiente del color. Todos los títulos, claves de posición, avisos de escala, cuadros de colores litúrgicos y claves de notas se componen en LaTeX en español a partir de los registros canónicos en `shared/objects/**/*.toml` y `shared/schema/plates-and-editions.toml`. El generador `shared/generate_editions.py` verifica el resumen SHA-256 y el tamaño exacto en bytes de cada PNG en disco antes de proyectar cualquier sección TeX.

## Casos visuales críticos verificados

| Caso visual crítico | ID de lámina | Resultado de verificación |
| --- | --- | --- |
| Composición completa del presbiterio | `pc-art-01-sanctuary-composition` | Aprobado: altar exento, ambón de piedra, sede presidencial de madera, credencia y sagrario en nicho con lámpara; sin sacras, gradas ni comulgatorio de 1962. |
| Vasos metálicos reflectantes | `pc-art-03-sacred-vessels`, `pc-art-07-incense-set` | Aprobado: el modelado luminoso a grafito distingue cáliz, patena amplia, copón con tapa, jarra de vino, cáliz de Comunión, portaviático abierto, incensario con cadenas, braserillo abierto y naveta. |
| Lienzos blancos sobre fondo blanco | `pc-art-04-white-linens` | Aprobado: corporal desplegado en cuadrícula 3x3, corporal doblado, purificador doblado, palia cuadrada rígida, manutergio y esquina del mantel del altar conservan plena legibilidad sin recuadros grises. |
| Vestiduras puestas (presbítero y diácono) | `pc-art-08-priest-deacon-vesture` | Aprobado en v3 tras dos rechazos en auditoría litúrgica (véase registro de correcciones). |
| Prendas negras junto a lino blanco | `pc-art-09-black-cassock-surplice-cope` | Aprobado en v2: sotana negra intensa con contraste nítido bajo la sobrepelliz blanca plisada junto a la capa pluvial y el paño de hombros (sobre alba y estola recta) envolviendo ambas manos. |
| Láminas comparativas densas | `pc-art-02`, `pc-art-03`, `pc-art-04`, `pc-art-05`, `pc-art-06`, `pc-art-10` | Aprobado: separación blanca clara que permite claves de posición TeX inequívocas sin flechas ni numeración incrustada. |

## Registro de láminas y auditoría visual a tamaño completo

| ID de ilustración | Archivo compartido (bajo propietario `2008-latin-2011-us-english`) | Dimensiones | Bytes | SHA-256 (prefijo) | Auditoría visual y litúrgica |
| --- | --- | --- | --- | --- | --- |
| `pc-art-01-sanctuary-composition` | `shared/artwork/graphite/pc-art-01-sanctuary-composition.png` | 1200x896 (gris 8 bits) | 320,981 | `8d26f74fa6d8` | Aprobada (v1) |
| `pc-art-02-altar-ambo-chair` | `shared/artwork/graphite/pc-art-02-altar-ambo-chair.png` | 1200x896 (gris 8 bits) | 124,088 | `84e53bfbfd70` | Aprobada (v1) |
| `pc-art-03-sacred-vessels` | `shared/artwork/graphite/pc-art-03-sacred-vessels.png` | 1200x896 (gris 8 bits) | 185,917 | `cdbba37ba00e` | Aprobada (v1) |
| `pc-art-04-white-linens` | `shared/artwork/graphite/pc-art-04-white-linens.png` | 1200x896 (gris 8 bits) | 271,907 | `ff6750e0e616` | Aprobada (v1) |
| `pc-art-05-liturgical-books` | `shared/artwork/graphite/pc-art-05-liturgical-books.png` | 1200x896 (gris 8 bits) | 422,821 | `e43520dd5ba8` | Aprobada (v1) |
| `pc-art-06-service-cruets-bells` | `shared/artwork/graphite/pc-art-06-service-cruets-bells.png` | 1200x896 (gris 8 bits) | 213,409 | `8a8d95838336` | Aprobada (v2; v1 rechazada) |
| `pc-art-07-incense-set` | `shared/artwork/graphite/pc-art-07-incense-set.png` | 1200x896 (gris 8 bits) | 203,218 | `a323e592191c` | Aprobada (v1) |
| `pc-art-08-priest-deacon-vesture` | `shared/artwork/graphite/pc-art-08-priest-deacon-vesture.png` | 1200x896 (gris 8 bits) | 240,266 | `591ef299af54` | Aprobada (v3; v1 y v2 rechazadas) |
| `pc-art-09-black-cassock-surplice-cope` | `shared/artwork/graphite/pc-art-09-black-cassock-surplice-cope.png` | 1200x896 (gris 8 bits) | 290,184 | `cf8d77041ff8` | Aprobada (v2; v1 rechazada) |
| `pc-art-10-communion-triduum-vessels` | `shared/artwork/graphite/pc-art-10-communion-triduum-vessels.png` | 1200x896 (gris 8 bits) | 196,396 | `7e7ea6f62b73` | Aprobada (v1) |

## Registro de correcciones de auditoría visual y litúrgica (en origen)

La inspección original a tamaño completo detectó y rechazó tres borradores defectuosos antes de la normalización definitiva:

1. **`pc-art-06-service-cruets-bells` (v1 rechazada):** La cartela de la cruz procesional llevaba letras `INRI` incrustadas y la campanilla mostraba dos piezas fusionadas. Regenerada como v2 con remate superior liso y campanilla de latón de cuatro copas.
2. **`pc-art-08-priest-deacon-vesture` (v1 y v2 rechazadas):** v1 situaba la estola diaconal sobre la dalmática contra IGMR 340; v2 mostraba el extremo con flecos de la estola bajo el lado izquierdo del diácono en lugar del derecho. La edición v3 reubicó el extremo de la estola bajo el ruedo derecho del diácono en correspondencia con la figura central.
3. **`pc-art-09-black-cassock-surplice-cope` (v1 rechazada):** v1 mostraba al presbítero sosteniendo un cáliz descubierto con las manos desnudas. Regenerada como v2 para que el paño de hombros envuelva por completo ambas manos sobre un copón cerrado con tapa.

## Derechos

Las diez láminas PNG definitivas son activos originales creados por el proyecto bajo la licencia del repositorio (CC BY 4.0). No se copiaron ni calcaron fotografías, escaneos, imágenes de museos ni ilustraciones litúrgicas protegidas de terceros.
