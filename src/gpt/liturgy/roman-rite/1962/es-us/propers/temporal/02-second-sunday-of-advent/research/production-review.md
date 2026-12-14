# Segundo Domingo de Adviento

## Decisiones de redacción

Para los lectores hispanohablantes de Estados Unidos, el estudio completo del
Segundo Domingo de Adviento (*Dominica II Adventus*, 6 de diciembre de 2026)
conserva la estructura de dos líneas interpretativas de la edición GPT
(*Los dos que hicieron el viaje* y *Hasta dónde irá el Precursor*) y amplía su
sustento patrístico y litúrgico a partir de textos originales griegos y latinos
registrados en el archivo del repositorio. Se integraron en `10-appointed-text.tex`
los versículos íntegros de Félix Torres Amat (Barcelona, 1883–1884, Emendatio
CC0 1.0) para los cinco cantos bíblicos junto a la epístola y el Evangelio, así
como descripciones en prosa española de las cuatro oraciones latinas, sin
componer traducciones litúrgicas para el rezo.

En la ampliación del 14 de diciembre de 2026 se restauraron testimonios
originales en griego de san Juan Crisóstomo (*In Matthaeum* XXXVI–XXXVII,
*In Romanos* XXVII–XXVIII, *Expositio in Psalmos* 49 y 121) y testimonios
latinos de san Jerónimo (*In Matthaeum* II, *In Isaiam* X), san Hilario de
Poitiers (*In Matthaeum* XI), san Beda el Venerable (*In Lucam* III), san
Agustín (*In Ps.* 49, 79 y 84), san Ambrosio (*In Lucam* V), san Gregorio Magno
(*Homiliae in Evangelia* VI, 1–6), Cornelio a Lápide (*In Baruch* 4, 37),
Guillermo Durando (*Rationale* VI, 4) y Sicardo de Cremona (*Mitrale* V, 2),
integrando la estación romana en la basílica de Santa Cruz de Jerusalén y
manteniendo explícito el desacuerdo patrístico entre Crisóstomo y Gregorio sobre
la pregunta del Bautista.

La síntesis desarrolla ambas líneas por su nombre en dos páginas llenas de
temas (pp. 3–4, sin salto forzado) y un comentario entrelazado con cinco citas
patrísticas en bloque. La homilía arranca directamente desde la prisión de san
Juan Bautista, conserva el tratamiento uniforme de *ustedes* sin persona
clerical ni oraciones compuestas, y desemboca de manera orgánica en la acogida
al hermano débil (Pablo y Crisóstomo) y en la «limosna de la palabra» de san
Gregorio Magno.

## Comprobaciones de los originales y de la compilación

* **Extensión de las ediciones impresas (compilación en 3 pasadas con `pdflatex`):**
  - Estudio completo (`main.pdf`): **25 páginas** (dentro del rango obligatorio
    de 20–50 pp., con `Alcance del estudio` y `Referencias` en el índice y sin
    página final huérfana de derechos).
  - Síntesis (`synthesis.pdf`): **11 páginas** (dentro del rango obligatorio de
    10–12 pp., cumpliendo `interpretive-pagination-v1` en las 11 páginas).
  - Homilía (`homily.pdf`): **3 páginas**.
* **Recuento de palabras (`wc -w`):**
  - Cuerpo de la homilía (`sections/homily/10-body.tex`): **1545 palabras**
    (duración estimada de once a doce minutos a un ritmo oral natural de 130 a
    140 palabras por minuto; sin ensayo cronometrado).
  - Secciones expositivas del estudio completo (`00-opening`, `20-commentary`,
    `30-disciples`, `40-descent`, `50-comparison`): **10 637 palabras** en TeX.
  - Secciones expositivas de la síntesis (`concise/04-themes`,
    `concise/10-commentary`): **4768 palabras** en TeX.
* **Citas bíblicas y patrísticas:**
  - Los once bloques latinos coinciden con `propers/verified.md`.
  - Los ocho bloques bíblicos en español de `sections/10-appointed-text.tex`
    coinciden exactamente carácter por carácter con los archivos TSV registrados
    de Torres Amat (1883–1884).
  - Las 23 entradas de `research/renderings.toml` (8 de Torres Amat y 15
    traducciones propias directas del griego y del latín) respaldan las 28
    citas en bloque `spanishwitness` repartidas entre el estudio y la síntesis.
  - Todas las atribuciones obligatorias CC BY-SA 3.0 (san Gregorio Magno,
    Wikisource en latín) y CC BY-SA 4.0 (san Agustín Sal 49, san Jerónimo y san
    Hilario) con sus URL figuran en los apartados de referencias de cada edición
    que los cita.
* **Controles mecánicos superados en esta revisión:**
  - `tools/tpt document-types refresh --leaf ...`
  - `tools/check-generation-metadata`
  - `tools/check-proper-components --phase content` y `--phase artifacts`
  - `tools/check-pdf-anchors` (42 líneas en `main`, 14 en `synthesis`, 0 en `homily`)
  - `scripts/_proper_study.py source-dispositions` y `check --phase content`
  - `tools/check-content-preflight` sobre las tres ediciones y el conjunto de la hoja
  - Conversión web (`tools/web-edition`) de `main`, `synthesis` y `homily` con
    auditorías de fidelidad.

Huellas SHA-256 de los textos principales cotejados en esta revisión:

* `sections/10-appointed-text.tex` — `484e3139dd92017221d70b0b90f4a771381f3510fc0745e19767d3b3dcbbac56`
* `sections/homily/10-body.tex` — `449efc7d73312200ad1b5e509ef2f275a02238c7ca7a830297f2409264bf5fe4`
