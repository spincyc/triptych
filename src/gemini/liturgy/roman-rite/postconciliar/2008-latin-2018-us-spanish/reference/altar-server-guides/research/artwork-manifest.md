# Manifiesto de ilustraciones y registro de reutilización — Guías para monaguillos del Rito Romano posconciliar (es-US)

- **Propietario de la familia:** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2018-us-spanish/reference/altar-server-guides`
- **Raíz de archivos PNG compartidos (sin duplicación binaria):** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/reference/altar-server-guides/shared/artwork/graphite/`
- **Manifiesto legible por máquina en el propietario de origen:** `src/gemini/liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/reference/altar-server-guides/research/artwork-manifest.toml` (no se duplica `artwork-manifest.toml` ni ningún PNG binario en este árbol `es-US`; el esquema del repositorio vincula el rol `artwork-manifest` directamente a este archivo `research/artwork-manifest.md`)
- **Fecha de verificación de huellas en disco:** `2026-12-27`

## 1. Contrato visual y reutilización sin duplicación binaria

Las trece láminas de grafito monocromo empleadas por esta familia son dibujos originales a lápiz de grafito creados por el proyecto para la serie posconciliar de guías de monaguillos y alojados en un único directorio canónico dentro del propietario hermano `2008-latin-2011-us-english`. Las macros TikZ en español (`shared/simple-mass-diagrams.tex`, los diagramas activos de Misa cantada [`shared/sung-parish-diagrams.tex`] y los futuros de Misa solemne) incorporan cada imagen mediante su ruta relativa desde `src/gemini/`, evitando toda duplicación de archivos PNG binarios y de metadatos TOML en el repositorio.

Todas las láminas fueron normalizadas de forma determinista a **PNG en escala de grises de 8 bits sin pérdida** con perímetro blanco puro (`#FFFFFF`, `border_min = 255`, `border_mean = 255.0`), para integrarse sin recuadros ni halos grises sobre papel Carta estadounidense. Ninguna lámina contiene texto, letras, abreviaturas, números, flechas, marcos ni lavados de color incrustados: **LaTeX y TikZ en español controlan íntegramente todos los pines numerados, leyendas, insignias de rol (`P`, `M1`, `M2`, `AMBOS`, `C`, `MC`, `LB`, `CR`, `Ac1`, `Ac2`, `TU`, `NV`, `I`, `G`) y notas explicativas**.

En el propietario de origen (`2026-12-07`) se retiraron siete escenas iniciales con defectos de perspectiva, orientación o mobiliario (`pc-03`, `pc-05`, `pc-06`, `pc-07`, `pc-09`, `pc-10` y `pc-11`) y se sustituyeron por planos de planta y esquemas direccionales puros en TikZ (con cuñas de orientación en cada ministro) más ocho estudios normalizados de mobiliario, vasos, lienzos, libros, utensilios, incienso y vestiduras (`pc-13` a `pc-20`), derivados de las láminas del diccionario ilustrado posconciliar del presbiterio (`pc-art-02` a `pc-art-08` y recorte superior limpio de `pc-art-10`).

## 2. Inventario completo de las 13 láminas PNG reutilizadas (huellas SHA-256 verificadas en disco)

Los tamaños exactos en bytes, las dimensiones normalizadas y los resúmenes SHA-256 completos de la tabla siguiente coinciden íntegramente con el manifiesto de origen `2008-latin-2011-us-english/reference/altar-server-guides/research/artwork-manifest.toml` y fueron verificados directamente en disco (`sha256sum` y `stat`) el `2026-12-27`:

| ID | Archivo compartido (bajo `2008-latin-2011-us-english/.../shared/artwork/graphite/`) | Dimensiones normalizadas | Bytes | SHA-256 (completo, verificado en disco) | Uso en la familia `es-US` |
| --- | --- | --- | ---: | --- | --- |
| `pc-asg-01` | `pc-01-sanctuary-elevation.png` | `1050x784` (gris 8 bits) | 116874 | `29dd22e01bab8a693957e17d28a415099ca768d5d395fc9951278bd6cb36ccbd` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 1, `\SMSceneSanctuary`) y en `02-sung-parish-mass` (`\SPSanctuaryDiagram`) |
| `pc-asg-02` | `pc-02-postures-gestures.png` | `1050x784` (gris 8 bits) | 145580 | `d59f232c88812317e3021382f8e6b6271f81a0add55914008a59e9f45ee027d0` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 2, `\SMScenePostures`) |
| `pc-asg-04` | `pc-04-chair-book-service.png` | `1050x784` (gris 8 bits) | 264442 | `d32e2eb63513e31e4f9b2e0cab7ee2e991b7cbc61e21e7a9f92145ef98ac3fb2` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 7, `\SMSceneChairBook`) y en `02-sung-parish-mass` (`\SPChairBookDiagram`) |
| `pc-asg-08` | `pc-08-eucharistic-elevation.png` | `1050x784` (gris 8 bits) | 164511 | `4c7302e2f6a6b2e401f076a1e2ce68501359b3badc150f1a876a2c564b09eb8b` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 16, `\SMSceneElevation`) y en `02-sung-parish-mass` (`\SPElevationDiagram`) |
| `pc-asg-12` | `pc-12-solemn-deacon-altar.png` | `1050x784` (gris 8 bits) | 155685 | `a286234fd6700a8538efa879e8120955947b417bb689d031250d2d57327e4942` | Prevista en `03-solemn-mass-with-deacon` (Doxología final con diácono, IGMR 180) |
| `pc-asg-13` | `pc-13-altar-ambo-chair.png` | `1050x784` (gris 8 bits) | 90438 | `0828976e90f7eaa50c042779f79da2af54218c2ed3d799c7392b98685de6d64f` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 5, `\SMSceneAltarAmboChair`) |
| `pc-asg-14` | `pc-14-sacred-vessels.png` | `1050x784` (gris 8 bits) | 136108 | `8dc02077ab8bd26473de287bd5676575999d457dc02c58ccc04f9f6dd108d4f6` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 17, `\SMSceneVessels`) |
| `pc-asg-15` | `pc-15-white-linens.png` | `1050x784` (gris 8 bits) | 168993 | `c0327c402d21f5f3a3cebc1dbbe7fdb4b607152643b6ae4a01d63492ce9fd436` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 10, `\SMSceneLinens`) |
| `pc-asg-16` | `pc-16-liturgical-books.png` | `1050x784` (gris 8 bits) | 328219 | `8878689aba559ab8b23129a191f7e03e0a42f45a2910d9efa7124659d7ea7566` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 8, `\SMSceneBooks`) y en `02-sung-parish-mass` (`\SPBooksDiagram`) |
| `pc-asg-17` | `pc-17-service-cruets-bells.png` | `1050x784` (gris 8 bits) | 162471 | `5fa8e62dc9a8f2e598bc5b685fc4552c0eba992381f86bbd364689624a09f57d` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 14, `\SMSceneServiceGear`) y en `02-sung-parish-mass` (`\SPServiceGearDiagram`) |
| `pc-asg-18` | `pc-18-incense-set.png` | `1050x784` (gris 8 bits) | 158958 | `99aed97481b634faa10857bbb94444009f7bbc3a4f06a3a8dd988838063d0106` | Activa en `02-sung-parish-mass` (rama con incienso, `\SPIncenseSetDiagram`); prevista en `03-solemn-mass-with-deacon` |
| `pc-asg-19` | `pc-19-priest-deacon-vesture.png` | `1050x784` (gris 8 bits) | 175109 | `7945dcab89d2516a4ec918552d758b5db46d0fab094b821c77a7f485f55458d8` | Prevista en `03-solemn-mass-with-deacon` (vestidura presbiteral y diaconal; solo Misa con diácono) |
| `pc-asg-20` | `pc-20-prepared-corporal.png` | `963x472` (gris 8 bits) | 79717 | `82eac68e57ac6656be5d7e6b735ef5180cccf8e48f4aaf72380c9f6f67c0f995` | Activa en `01-simple-mass` y `01-simple-mass-trainer-manual` (p. 12, `\SMSceneGifts` / `\SMScenePreparedCorporal`) y en `02-sung-parish-mass` (`\SPPreparedCorporalDiagram`) |

## 3. Rótulos superpuestos en español (TikZ) y nota sobre `pc-16-liturgical-books.png`

Dado que las trece láminas rasterizadas carecen de texto incrustado, todos los marcadores numerados y pies de figura se componen directamente en español en los archivos de diagramas de esta familia:

| ID | Archivo | Rótulos superpuestos en español (pines numerados) |
| --- | --- | --- |
| `pc-asg-01` | `pc-01-sanctuary-elevation.png` | **1** Ambón · **2** Altar exento · **3** Nicho del sagrario y lámpara · **4** Sede · **5** Credencia |
| `pc-asg-02` | `pc-02-postures-gestures.png` | **1** De pie · **2** Inclinación de cabeza (275a) · **3** Inclinación profunda (275b) · **4** Genuflexión (274) · **5** De rodillas |
| `pc-asg-04` | `pc-04-chair-book-service.png` | **1** Sacerdote en la sede presidencial · **2** **M1**: Misal firme a la altura del pecho *(en `02-sung-parish-mass`, `\SPChairBookDiagram`: **LB**: sostiene firme el Misal Romano abierto a la altura de lectura)* |
| `pc-asg-08` | `pc-08-eucharistic-elevation.png` | **1** **M2**: De rodillas erguido *(en `02-sung-parish-mass`: Monaguillos de rodillas erguidos hacia el altar)* · **2** El sacerdote eleva la Hostia · **3** **M1** / **Ac1**: Campanilla (costumbre local, IGMR 150) |
| `pc-asg-12` | `pc-12-solemn-deacon-altar.png` | *(Prevista en `03-solemn-mass-with-deacon`)* Altar exento con seis cirios, sacerdote elevando la Hostia, diácono a su derecha elevando el cáliz (IGMR 180), portadores de hachones y turiferario arrodillados |
| `pc-asg-13` | `pc-13-altar-ambo-chair.png` | **1** Altar exento · **2** Ambón · **3** Sede presidencial · **4** Sagrario y lámpara del Santísimo |
| `pc-asg-14` | `pc-14-sacred-vessels.png` | **1** Cáliz · **2** Patena · **3** Copón · **4** Jarra de vino · **5** Cáliz de Comunión · **6** Portaviático |
| `pc-asg-15` | `pc-15-white-linens.png` | **1** Corporal · **2** Purificador · **3** Palia · **4** Manutergio · **5** Mantel del altar |
| `pc-asg-16` | `pc-16-liturgical-books.png` | **1** Misal Romano en su atril · **2** Leccionario · **3** Evangeliario · **4** **Libro de la sede (si se usa)** *(véase nota normativa abajo)* |
| `pc-asg-17` | `pc-17-service-cruets-bells.png` | **1** Vinajeras de vino y agua · **2** Jarro y jofaina del lavabo · **3** Cruz procesional · **4** Campanilla · **5** Hisopo y caldereta (en aspersión) |
| `pc-asg-18` | `pc-18-incense-set.png` | **1** Incensario cerrado (**TU**) · **2** Braserillo abierto para el carbón · **3** Naveta abierta y cucharilla (**NV**) *(activa en `02-sung-parish-mass`, `\SPIncenseSetDiagram`; prevista en `03-solemn-mass-with-deacon`)* |
| `pc-asg-19` | `pc-19-priest-deacon-vesture.png` | *(Prevista en `03-solemn-mass-with-deacon`)* Casulla presbiteral, alba con estola cruzada diaconal, dalmática, amito y cíngulo |
| `pc-asg-20` | `pc-20-prepared-corporal.png` | **1** Purificador y corporal desplegado · **2** Cáliz y patena · **3** Copón con velo · **4** Cálices de Comunión (cuando se usan) |

**Nota sobre el pin 4 de `pc-16-liturgical-books.png` (`Libro de la sede (si se usa)`):** En concordancia con el diccionario ilustrado español del presbiterio (`2008-latin-2018-us-spanish/reference/roman-sanctuary-dictionary/research/plate-manifest.md` y `edition-manifest.md`), el cuarto libro ilustrado en `pc-16-liturgical-books.png` se rotula **`Libro de la sede (si se usa)`** (y no «carpeta de peticiones»). Conforme a **IGMR 118a**, junto a la sede del sacerdote se coloca el *Misal* (y, según conveniencia, un libro de cantos); en cambio, cualquier volumen abreviado o de extractos para la sede —como la edición exclusivamente inglesa de la USCCB *Excerpts from the Roman Missal* (confirmada el 1 de marzo de 2017, Prot. n. 103/16; publicada en 2018)— requiere aprobación de la conferencia episcopal y confirmación de la Sede Apostólica (c. 838 / IGMR 389). Como no existe un equivalente oficial en español para los Estados Unidos, el pin 4 se rotula `Libro de la sede (si se usa)` y las parroquias hispanohablantes sostienen normalmente en la sede el *Misal Romano* completo (2018).

## 4. Auditoría visual, estado de inspección y derechos

- **Auditoría de los archivos PNG base:** Las trece láminas pasaron en su origen la verificación de pureza del borde blanco (`border_min = 255`, `border_mean = 255.0`), ausencia de texto incrustado y coherencia litúrgica posconciliar, y están validadas por `tools/artwork-library check` sobre `2008-latin-2011-us-english/reference/altar-server-guides/research/artwork-manifest.toml`.
- **Inspección visual de los rótulos en español:** La renderización de páginas PDF y la comprobación visual de los pines y pies de figura en español sobre las láminas quedan programadas para la pasada final consolidada de compilación PDF del repositorio (aún no ejecutada).
- **Derechos:** Las trece láminas PNG son ilustraciones originales creadas por el proyecto bajo la licencia del repositorio (CC BY 4.0). No se copiaron ni calcaron fotografías, escaneos, obras de museos ni ilustraciones litúrgicas protegidas de terceros.
