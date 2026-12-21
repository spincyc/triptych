# Revisión independiente en lectura ciega y disposiciones — *Los novísimos, I: En tus manos*

- **Documento:** `articles/es-us/faith/four-last-things-01-death`
- **Fecha:** 2026-12-15
- **Resumen:** Una revisión independiente en lectura ciega de la hoja identificó **9 hallazgos bloqueantes (`B1`–`B9`)** y **7 puntos de pulido (`P1`–`P7`)**. Todos los hallazgos fueron verificados directamente contra los archivos en disco y resueltos íntegramente antes de la recompilación final y la revalidación de las seis compuertas del repositorio.

## Hallazgos bloqueantes (`B1`–`B9`)

### `B1` — Testigo del Introito *Misereris omnium*
- **Hallazgo:** `pustet-ratisbon-1862.gap-campaign-20261114-lent-holyweek-latin` no contenía `ash-wednesday--entrance-antiphon` (*Misereris omnium*).
- **Disposición:** Se sustituyó en `research/source-bindings.toml`, `research/renderings.toml` (`mame-1922-misereris-omnium`), `research/source-audit.md`, `sections/01-estipendio-del-pecado.tex` (`Tours, 1922`) y `sections/95-referencias.tex` por el artefacto cotejado en disco `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.gap-campaign-20261114-lent-holyweek-latin` (`sha256:4f40d54d5102840b16668709c800bdd848ca4296d38aedecdb9090ffe94c6f87`, `verified`, `verified_on = "2026-12-15"`), eliminando la entrada no utilizada de Pustet 1862.

### `B2` — Control latino de la Vulgata Clementina
- **Hallazgo:** `ebible-usfm-0ed518ec` corresponde a un archivo ZIP binario no hidratado en el árbol local.
- **Disposición:** Se reemplazó en `research/source-bindings.toml` y `research/source-audit.md` por los cinco testigos `.tsv` en texto plano rastreados en disco (`verse-text-01-genesis-aef47948`, `verse-text-21-psalms-d20e21f8`, `verse-text-49-luke-28ae5d9a`, `verse-text-52-romans-b5092f0e` y `verse-text-65-hebrews-86bab25c`), todos vinculados honestamente en estado `["cataloged", "acquired", "inspected"]` con sus huellas exactas y sin `verified_on`.

### `B3` — Aviso de derechos `© 2010` en SBLGNT (CC BY 4.0)
- **Hallazgo:** Faltaba el aviso obligatorio `© 2010` en la atribución de SBLGNT en `sections/95-referencias.tex`.
- **Disposición:** Se añadió `©~2010 Society of Biblical Literature y Logos Bible Software; distribuida por Faithlife bajo licencia CC~BY~4.0` junto con las URL de la licencia y del repositorio en `sections/95-referencias.tex` y `research/source-audit.md`.

### `B4` — Exactitud de `original_locus` y notas de omisión en `research/renderings.toml`
- **Hallazgo:** `tomas-ente-4` mostraba un íncipit latino inexacto; `ta-2mac-12-43-46`, `agustin-civ-dei-13-4` y `gregorio-hom-13-3` llevaban notas de omisión inexistentes; `agustin-civ-dei-13-6` y `agustin-civ-dei-13-10` omitían texto con `[\dots]` sin consignarlo en `notes`.
- **Disposición:** Se corrigió `tomas-ente-4` al íncipit verificado en `oee-historical-latin-aa6b1de0/source.txt` (`Caput IV: Et propter hoc quod inter alias substantias intellectuales plus habet de potentia`), se retiraron las tres notas falsas de omisión y se añadieron las dos notas faltantes de omisión.

### `B5` — Cinco correcciones de fidelidad en bloques `spanishwitness`
1. **San Beda (`sections/08-iglesia-junto-al-lecho.tex`):** Se reordenó el sintagma a «que los enfermos sean ungidos por los presbíteros con óleo consagrado» (evitando sugerir consagración presbiteral) y se precisó en la introducción que Beda añade en la oración inmediatamente siguiente —con el papa san Inocencio I— que solo los obispos pueden consagrar el óleo.
2. **San Agustín, *Enarr. in Ps. 38*, 7 (`sections/05-padres-peste-y-duelo.tex`):** Se ajustó la traducción para conservar el valor existencial de *qui est* (««Hazme conocer el número de mis días, pero el que es»... ¿Existe, pues, algún número de días? Verdaderamente existe, y no tiene fin.») y retirar el añadido no atestiguado «que verdaderamente es» dentro de la pregunta final.
3. **San Juan Crisóstomo, *Hom. 6 in 1 Tes.* (`sections/09-duelo-sepultura-y-sufragios.tex`):** Se eliminó la inserción sin corchetes «sino «acerca de los que duermen»» para ceñirse al griego exacto (`Καὶ οὐκ εἶπε, περὶ τῶν ἀποθανόντων...`).
4. **Torres Amat, 2 Tim 4, 6–8 (`sections/06-martires-y-santos.tex`, `research/renderings.toml`):** Se acotó la etiqueta y el `locus` a `2 Timoteo 4, 6-8a` porque el archivo de 1884 une «Date priesa en venir presto á mí.» al final del v. 8.
5. **Torres Amat, Sal 90 (91), 1–2 (`sections/10-completas-y-examen.tex`, `research/renderings.toml`):** Se acotó la etiqueta y el `locus` a `Salmo 90 (91), 1b-2` porque el v. 1 de 1884 comienza con el título «Alabanza y Cántico de David.».

### `B6` — Precisión escolástica en santo Tomás de Aquino
1. **Analogía del cuchillo de hierro (`sections/01-estipendio-del-pecado.tex`):** Se eliminó el añadido no atestiguado del «aceite/untado» y se expuso fielmente el argumento de *ST* I–II, q. 85, a. 6, c. (junto con el a. 5): el herrero escoge el hierro por su filo pese a su tendencia material al óxido y al quiebre, defecto que evitaría si pudiera, y Dios remedió la corruptibilidad material con el auxilio sobrenatural de la justicia original.
2. **«Mi alma no soy yo» (`sections/02-alma-y-cuerpo.tex`, `sections/95-referencias.tex`, `research/source-bindings.toml`):** Se atribuyó la fórmula *anima mea non est ego* específicamente a la *reportatio* de *Super I ad Corinthios* (cap. 15, lect. 2), vinculando `work.thomas-aquinas.super-i-ad-corinthios` (`15.l2`) junto a *ST* I, q. 75, a. 4 (donde santo Tomás enseña que el alma no es el hombre entero).

### `B7` — Numeración versicular de Salmo 115, 6 (hebr. 116, 15)
- **Hallazgo:** La notación `Sal 115 (116), 6` enviaba erróneamente al lector de biblias modernas al v. 6 del Salmo 116, y la nota en `renderings.toml` invertía la relación Vulgata/Torres Amat.
- **Disposición:** Se actualizó a `Salmo 115, 6 (hebr. 116, 15)` en `sections/06-martires-y-santos.tex`, `sections/90-alcance.tex`, `sections/95-referencias.tex` y `research/renderings.toml`, corrigiendo la nota explicativa (tanto la Vulgata Clementina como Torres Amat leen `115, 6`; el hebreo y las biblias modernas leen `116, 15`).

### `B8` — Coherencia bibliográfica, paginación y cobertura de loci en `source-bindings.toml`
- **Hallazgo:** Figuraban el ofertorio de difuntos y `Sal.33.22` sin respaldo en el cuerpo; el *Dies irae* aparecía listado junto a citas traducidas aunque solo se parafrasea; fray Luis abarca `pp. 32–33` y san León *Sermo LXXI* abarca `cols. 387–388`; faltaban `2 Re 2, 11` (`verse-text-12-2-reyes-1e6915eb`) y varios loci bíblicos, tomistas y agustinianos citados en el cuerpo.
- **Disposición:** Se retiraron las referencias fantasma, se distinguió explícitamente la cita de *Fidelium Deus* frente a la exposición del *Dies irae*, se corrigieron las páginas/columnas de fray Luis (`pp. 32–33`) y san León (`cols. 387–388`), se vinculó `verse-text-12-2-reyes-1e6915eb` añadiendo `2 Re` a `sections/95-referencias.tex`, y se incorporaron todos los loci citados faltantes (`Col.3.3`, `Rom.8.38-39`, `Gn.5.24`, `Heb.5.7`, `Heb.11.5`, `Jn.11.33-35`, `Eclo.38.16-24`, `Sal.22`, `Sal.90.12`, `Sal.133`, `ST I.89.2-5`, `I.97.4`, `III.52.5.reply-2`, `Conf. 9.10.26/11.28/12.33/13.37`).

### `B9` — Higiene de voz interna y eliminación de avisos de programa entre tomos
- **Hallazgo:** Quedaban formulaciones externas («El hombre moderno...», «La respuesta católica evita dos extremos...», «la fe/teología/tradición católica») y dos frases que anunciaban el temario de la Parte II (*Se abrieron los libros*) en las secciones 4 y 9.
- **Disposición:** Se reescribieron `01:14`, `01:48`, `02:6`, `02:26`, `04:36`, `05:4`, `09:4`, `09:42` y `10:52` en voz interna eclesial («la Iglesia», «la fe de la Iglesia», «los Padres y los Doctores»), y se suprimieron las frases de programa entre tomos en `04:72` y `09:74`.

## Puntos de pulido (`P1`–`P7`)

- **`P1` (`web-edition.toml`):** Se alineó `inspected_by` con el modelo registrado en `generation-metadata.tex` (`gemini-4-neon`) y se actualizaron el conteo de palabras y el SHA-256 tras la reconversión final.
- **`P2` (`sections/85-ensenanza-graduada.tex`):** Se definieron en el párrafo introductorio las categorías `Doctrina católica` y `Magisterio ordinario y universal / Sententia fidei proxima`.
- **`P3` (`sections/08-iglesia-junto-al-lecho.tex`):** Se precisó la rúbrica de 1952/1962 sobre la unción de los pies: «los cinco sentidos —ojos, oídos, nariz, boca y manos— y, salvo causa razonable, los pies».
- **`P4` (`sections/04`, `06`, `09`, `10`):** Se limpiaron los restos de registro formular (`04:8`, `04:32` «paralelo preciso», cierre de `06` directamente con Ap 14, 13, `09:62` y `10:63`).
- **`P5` (`research/source-audit.md`):** Se explicitó el límite de colación OCR no cotejada página por página para PL 54 (san León), Solesmes (1903) y fray Luis de León (1922).
- **`P6` (`sections/01`, `03`, `05`):** Se ajustó `ut posset mori` a «para que pudiera morir» (`01:53`), `ὅπερ ἰσχυρὸν ἦν αὐτῷ ὅπλον` a «el arma fuerte» (`03:15`), se señaló que `05:42` comenta el lema latino agustiniano de Sal 38 (39), 5, y se retiró la expansión duplicada `(en adelante CEC)` de la nota final 2 (`01:44`).
- **`P7` (verificación final de omisiones y compuertas):** Se comprobó automáticamente la correspondencia 1 a 1 entre los 71 bloques `spanishwitness`, sus notas de omisión en `renderings.toml` y la validez de las 82 vinculaciones en `source-bindings.toml` antes de la reconstrucción final del PDF y de la edición web.
