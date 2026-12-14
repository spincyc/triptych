# Primer Domingo de Adviento

## Decisiones de redacción y ampliación (14 de diciembre de 2026)

Para lectores hispanohablantes de Estados Unidos, el estudio completo
recorre los once textos del Primer Domingo de Adviento en el *Missale
Romanum* de 1962 —con la estación romana en Santa María la Mayor, los
ornamentos morados, el silencio del *Gloria*, la conservación del
Aleluya, el prefacio de la Santísima Trinidad y la omisión de san
Saturnino bajo las rúbricas generales 109 y 111 a— desde el temor al
escarnio en el introito hasta la súplica de misericordia en medio del
templo en la poscomunión.

En la revisión dirigida por el mantenedor del 14 de diciembre de 2026 se
conservó íntegramente la voz independiente, los títulos de las dos vías
interpretativas (*El Juez a quien se desea ver* y *El Hijo que nuestra
tierra pudo dar*) y el hilo teológico del expediente GPT original,
corrigiendo las carencias de extensión, aparato documental y atribución
de licencias:

* Se añadieron los textos de estudio literales de Félix Torres Amat
  (Barcelona, 1883–1884, Emendatio, CC0) para los cinco cantos bíblicos
  (introito, gradual, Aleluya, ofertorio y comunión) junto a la epístola
  y el Evangelio, y exposiciones concisas en prosa española para las
  cuatro oraciones latinas (colecta, secreta, prefacio y poscomunión),
  sin inventar fórmulas vocales para el rezo.
* Se incorporaron testigos patrísticos y litúrgicos verificados
  directamente en sus originales latinos y griegos dentro del fondo
  local: san Beda el Venerable (*In Lucam* VI, PL 92), san Cirilo de
  Alejandría (*Commentarius in Lucam*, PG 72), san Agustín (*Enarratio
  in Ps.* 79, 2–3 y *Sermo 185*, 1, además de *Ps.* 84), santo Tomás de
  Aquino (*Super Psalmos* 24, nn. 1–3, *reportatio* de Reginaldo de
  Piperno, resumido sin reproducción literal), las *Expositiones in
  Psalmos* transmitidas bajo el nombre de san Atanasio (PG 27, Sal 24 y
  84), Casiodoro (*Expositio in Psalterium*, Sal 84), Ruperto de Deutz
  (*De divinis officiis* III, 1–2), Guillermo Durando (*Rationale* VI,
  2) y Sicardo de Cremona (*Mitrale* V, 1).
* Se incorporaron 16 citas patrísticas y litúrgicas en bloques
  `spanishwitness` (traducción propia directa del latín o del griego) en
  el estudio completo —23 bloques en total sumando los 7 testimonios de
  Torres Amat— y 5 bloques `spanishwitness` en la síntesis, todos
  registrados en `research/renderings.toml`.
* Se incluyeron las atribuciones completas obligatorias de licencia
  CC BY-SA 3.0 para san Gregorio Magno (colaboradores de Wikisource en
  latín) y CC BY-SA 4.0 para san Ambrosio en CSEL 32/4 (Karl Schenkl /
  Sophia Scriptura) en cada edición que los cita.
* Se elevaron los testigos cotejados a `verified` con `verified_on` en
  `research/source-bindings.toml` y se admitieron en
  `research/source-dispositions.toml` los 11 testimonios patrísticos con
  pasajes verificados en la cadena.
* Se sustituyeron las viñetas hipotéticas artificiales (`Supongamos`),
  las muletillas directivas (`Fíjense`, `Piensen`, `Escuchen`, `Miren`),
  los coloquialismos (`A lo mejor`) y los términos impropios; se
  estandarizó la capitalización (*Primer Domingo de Adviento*, con
  *Dominica I Adventus* en subtítulos) y se hicieron numerables en el
  índice *Alcance del estudio* y *Referencias*, corrigiendo el
  encabezado corrido final.

## Comprobaciones de extensión, huellas y composición

El cuerpo hablado de la homilía (`sections/homily/10-body.tex`) cuenta
con **1490 palabras** exactas (`wc -w`). A un ritmo natural en español
de entre 130 y 140 palabras por minuto, la predicación dura unos once
minutos (excluyendo la nota y las referencias). Se emplea el
tratamiento de *ustedes* en toda la prosa propia; no se incluye ningún
*vosotros* fuera de las citas históricas separadas de Torres Amat.

Los once bloques latinos coinciden con `propers/verified.md`, y los
siete extractos de Torres Amat en `sections/10-appointed-text.tex`
coinciden carácter por carácter con los archivos `.tsv` registrados en
el fondo.

Huellas SHA-256 de los originales clave en esta revisión:

* `sections/10-appointed-text.tex` — `397e21e88c6538e3001cfdaee59e2a67d7fb1443d09e8fd73f2c7d8f34d415d6`
* `sections/homily/10-body.tex` — `dbc62015684b7e1f816bb6137d6b67b95184ee369985ff56bbe7006d103fd66f`

Se compilaron en limpio las tres ediciones impresas a doble pasada de
`pdflatex` (con cero avisos tipográficos, de fuente o de caja en los
tres registros) dentro del directorio temporal de trabajo y se
verificaron mediante `tools/check-proper-components --phase artifacts`,
`tools/check-pdf-anchors`, inspección de encabezados corridos con
`pdftotext` y conversión web en `pandoc`:

* Estudio completo (`main.pdf`): **25 páginas** (intervalo exigido:
  20–50 pp.; índice completo con *Alcance del estudio* y *Referencias*;
  sin encabezados obsoletos ni página final huérfana de derechos).
  SHA-256 de prueba local:
  `7a815cc56cb63e4180138f3d9bbc1c823ab54a4ab50d7859f80e09627652625d`.
* Síntesis (`synthesis.pdf`): **10 páginas** (intervalo exigido:
  10–12 pp.; inventario, panorama y cuatro sentidos en p. 1, cronología
  en p. 2, temas en pp. 3–4 sin salto forzado, comentario desde p. 5,
  referencias y colofón integrados en p. 10). SHA-256 de prueba local:
  `dd84a59976d38049bf96699141bcab460c19293b4788bed678a6d601f308308c`.
* Homilía (`homily.pdf`): **3 páginas** (cuerpo en pp. 1–2; nota,
  referencias y colofón en p. 3). SHA-256 de prueba local:
  `56a9f271a5e453d508204a2b1608f82872a7ea6b9a447a3165eaec964ecb9a0f`.

En `web-edition.toml` se retiraron las constancias obsoletas anteriores
a esta ampliación, dejando limpia la declaración `eligibility = "eligible"`
para la inspección final coordinada en Chromium.
