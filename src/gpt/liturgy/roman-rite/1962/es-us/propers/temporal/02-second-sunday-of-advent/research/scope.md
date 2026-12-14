appointed_text_completeness = "complete"

# Segundo Domingo de Adviento en el calendario general de 1962

Inspección inicial del 13 de diciembre de 2026 y ampliación patrística y
editorial del 14 de diciembre de 2026. El expediente de la edición inglesa
identifica los textos de partida y las cuestiones que investigar. Se conservaron
los elementos y el orden de componentes de la guía GPT, sin leer ni traducir las
secciones inglesas. Todos los testimonios patrísticos y litúrgicos provienen de
textos originales griegos y latinos registrados en `research/source-bindings.toml`.

## Texto, licencias y límites de uso

* [T, edición típica vaticana de 1962](https://media.churchmusicassociation.org/pdf/missale62.pdf),
  SHA-256 648fdb8fe830ed65a08aa4a95de6f94424c533ddf2398c8fc26b18735fd3518a.
  Temporal pp. [1]–4, nn. 1, 8, 11–20. Prefacio p. 293, n. 1082. Estación romana
  en la basílica de Santa Cruz de Jerusalén (*Statio ad S. Crucem in Ierusalem*).
  En 2026 el 6 de diciembre corresponde al Segundo Domingo de Adviento, de
  primera clase; se omite san Nicolás conforme a las *Rubricae generales* 109 y
  111 a.
* [P, Ratisbona, Pustet, 1862](https://archive.org/download/bub_gb_E7sPAAAAIAAJ/bub_gb_E7sPAAAAIAAJ.pdf),
  SHA-256 363d6fc3f556bf596f3b56d4efcb7be849b7e9904304ba886b7977c39e8f7474.
  Pp. 1–5 y 251–252. Testigo anterior del latín (donde el ofertorio lee
  *convertens* frente a *conversus* en 1962). Las rúbricas de 1862 se excluyen.
* Félix Torres Amat, *La Sagrada Biblia*, Barcelona, Montaner y Simón,
  1883–1884. Texto español histórico de dominio público en la transcripción de
  Emendatio (CC0 1.0). Se reproducen en `sections/10-appointed-text.tex` los
  versículos correspondientes a los cinco cantos bíblicos y a las dos lecturas,
  conservando exactamente la grafía y el plural de época. Las cuatro oraciones
  latinas (colecta, secreta, prefacio y poscomunión) se explican en prosa, sin
  ofrecer traducciones litúrgicas para el rezo.
* Atribuciones obligatorias de fuentes con licencia CC BY-SA:
  - San Gregorio Magno, *Homiliae in Evangelia* VI, 1–6: exportación de
    Wikisource en latín (Gregorius Magnus, colaborador Mizardellorsa y
    colaboradores de Wikisource en latín), licencia CC BY-SA 3.0
    (`https://creativecommons.org/licenses/by-sa/3.0/`),
    `https://ws-export.wmcloud.org/?lang=la&page=Homiliarum_in_Evangelia&format=epub-3`.
  - San Agustín, *Enarrationes in Psalmos*, Sal 49 (50), nn. 4–6 y 11–12:
    transcripción digital de Corpus Corporum (Universidad de Zúrich) y
    colaboradores de Wikisource en latín, licencia CC BY-SA 4.0
    (`https://creativecommons.org/licenses/by-sa/4.0/`),
    `https://la.wikisource.org/wiki/Enarrationes_in_Psalmos_(ed._Migne)/5`.
  - San Jerónimo, *Commentarii in Matthaeum* (PL 26) y *Commentarii in Isaiam*
    (PL 24), y san Hilario de Poitiers, *Commentarius in Matthaeum* (PL 9):
    textos latinos digitalizados por Sophia Scriptura bajo licencia CC BY-SA 4.0
    (`https://creativecommons.org/licenses/by-sa/4.0/`).
* Fuentes griegas y latinas en CC0 1.0 o dominio público:
  - San Juan Crisóstomo, *Homiliae in Matthaeum* XXXVI–XXXVII (Field 1839),
    *Homiliae in Romanos* XXVII–XXVIII (PG 60) y *Expositiones in Psalmos* 49 y
    121 (PG 55), textos griegos de Sophia Scriptura bajo CC0 1.0.
  - San Ambrosio (*In Lucam* V, 93–99, PL 15), san Beda el Venerable (*In Lucam*
    III, PL 92), san Agustín (*In Ps.* 79 y 84, PL 36–37), Guillermo Durando
    (*Rationale* VI, 4, Lyon 1612) y Sicardo de Cremona (*Mitrale* V, 2, PL 213),
    en dominio público; Cornelio a Lápide (*In Baruch* 4, 37), latín bajo CC0 1.0.
  - Santo Tomás de Aquino (*Super Romanos* 15, lección 1 [86228], Corpus
    Thomisticum, `https://www.corpusthomisticum.org/cro12.html`), resumido sin
    cita literal extensa.

## Pasajes y recepción

Todas las citas en bloque de Padres y Doctores se tradujeron directamente del
griego o del latín registrado en la biblioteca del repositorio (sin pasar jamás
por traducciones inglesas) y están declaradas en `research/renderings.toml`.

| Pasaje y parte de la misa | Testimonio original y alcance |
| --- | --- |
| Is 30, 30 y Sal 79 (80), 2a. Introito | San Jerónimo, *In Isaiam* X (Is 30, 27–33, latín), enlaza la gloria de la voz con Sal 49, 3; san Agustín, *In Ps.* 79, 1–3 (latín), Pastor de Israel y dos muros en Cristo. Guillermo Durando (*Rationale* VI, 4) y Sicardo de Cremona (*Mitrale* V, 2) vinculan *Populus Sion* con la estación en Santa Cruz de Jerusalén. |
| Rom 15, 4–13. Epístola | San Juan Crisóstomo, *In Romanos* XXVII–XXVIII (griego): paciencia de las Escrituras, alabanza unánime con una sola boca y una sola alma, acogida mutua de judíos y gentiles. Santo Tomás de Aquino, *Super Rom.* 15, lect. 1 (latín): caridad que sostiene y edifica según Cristo. |
| Sal 49 (50), 2–3a. 5. Gradual | San Agustín, *In Ps.* 49, 4–6 y 11–12 (latín): predicación desde Sion, venida oculta y manifiesta, congregación de los santos por obras de misericordia. San Juan Crisóstomo, *In Ps.* 49, 1 y 3 (griego): primera venida silenciosa en el pesebre frente al juicio manifiesto. |
| Sal 121 (122), 1. Aleluya | San Juan Crisóstomo, *In Ps.* 121, 1 (griego): el destierro y la privación despiertan el deseo vivo de subir a la casa del Señor. |
| Mt 11, 2–10. Evangelio | San Juan Crisóstomo, *In Matthaeum* XXXVI–XXXVII (griego): envío pedagógico para sanar los celos de los discípulos y rechazo explícito de la hipótesis del descenso a los infiernos. San Ambrosio, *In Lucam* V, 93–99 (latín, paralelo de Lc 7, 19–27): la Ley remite al Evangelio; figura posible (*fortasse*) de los dos pueblos. San Hilario de Poitiers, *In Matthaeum* XI (latín): las obras confirman las palabras de Juan. San Jerónimo, *In Matthaeum* II (latín): *magistro interrogante, sibi discerent*, *qui venturus es*, anuncio a los pobres sin acepción de personas y austeridad frente a los palacios reales. San Gregorio Magno, *Homiliae in Evangelia* VI, 1–6 (latín, encabezada para el tercer domingo de Adviento pero sobre Mt 11, 2–10): pregunta sobre el descenso a los infiernos, escándalo de la cruz, firmeza frente a la caña, vestiduras blandas, *angelus = nuntius* y *eleemosyna verbi*. San Beda el Venerable, *In Lucam* III (latín, paralelo de Lc 7, 18–27): síntesis latina de ambas lecturas. |
| Sal 84 (85), 7–8. Ofertorio | San Agustín, *In Ps.* 84, 8–9 y 12–13 (latín): comenta *convertens* (como P, distinto de *conversus* en T), reconoce a Cristo en *salutare tuum*, une misericordia y verdad (en relación con Rom 15, 8–9) y explica la Encarnación para el sacrificio de la cruz. |
| Bar 5, 5 y 4, 36. Comunión | Cornelio a Lápide, *In Baruch* 4, 37 (latín, testigo eclesiástico de apoyo): regreso desde oriente y occidente aplicado en sentido alegórico a la Iglesia. Guillermo Durando (*Rationale* VI, 4) y Sicardo de Cremona (*Mitrale* V, 2): enlace entre *Ierusalem, surge* y la poscomunión *terrena despicere et amare caelestia*. |

### Límites de testigos litúrgicos medievales

Tanto Guillermo Durando (*Rationale* VI, 4) como Sicardo de Cremona (*Mitrale* V,
2) siguen usos medievales que leían Lc 21 (*Erunt signa*) como Evangelio
principal de este domingo (mencionando que algunas iglesias leían *Cum audisset*
de Mt 11). Conforme a la disciplina editorial del proyecto, ambos autores se
citan únicamente como testigos de apoyo para los elementos compartidos con el
misal de 1962 (la estación en Santa Cruz de Jerusalén, *Populus Sion*, *Excita,
Domine*, *Ex Sion*, *Laetatus sum*, *Ierusalem, surge* y *Repleti cibo*), sin
atribuirles comentario al Evangelio de 1962 ni introducir su perícopa distinta
en la exposición principal, la síntesis ni la homilía.
