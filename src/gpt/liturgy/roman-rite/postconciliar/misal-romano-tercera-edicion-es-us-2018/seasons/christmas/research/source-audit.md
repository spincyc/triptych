# Auditoría de fuentes del Tiempo de Navidad en español

Actualización del 14 de diciembre de 2026 (expansión erudita y verificación
de fuentes primarias a partir de la edición base de GPT del 13 de diciembre
de 2026). Todas las citas literales en español (`spanishwitness`) se respaldan
ahora en `research/renderings.toml` y proceden exclusivamente de: (a)
traducciones directas del latín o del griego a partir de testigos primarios
registrados en el repositorio (`own-rendering`), (b) prosa castellana original
de dominio público de fray Luis de León (`published-translation`), o (c) texto
de estudio de dominio público de Félix Torres Amat (`scripture-study-text`).
Ninguna cita literal procede de una traducción intermedia al inglés ni de un
artefacto con derechos restringidos.

## Libros litúrgicos, calendario y disciplina

* **Confirmación y alcance del Misal de 2018.** El *Misal Romano*, tercera
  edición para las diócesis de Estados Unidos, fue confirmado por la
  Congregación para el Culto Divino y la Disciplina de los Sacramentos el
  1 de julio de 2016 (*Prot. n. 170/14*), con uso facultativo desde
  Pentecostés de 2018 y obligatorio desde el 2 de diciembre de 2018 (véase
  `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`). No se
  reproducen textos españoles reservados del altar ni de los *Leccionarios*
  mexicanos ni de la *Liturgia de las Horas* vigente.
* **IGMR y OGLH.** Se verificaron y citaron explícitamente IGMR nn. 68 (Gloria
  y Credo), 137 (genuflexión en Navidad), 355 a (vestiduras blancas en días
  dentro de la octava cuando coincide una memoria libre como santo Tomás Becket
  el 29 de diciembre o san Silvestre I el 31), 355 b y 357-358 (dos lecturas en
  fiestas y regla de memorias), así como OGLH nn. 37-56, 59-65 y 215-216.
* **Siete posiciones del calendario y excepciones.** Cotejadas en los
  calendarios USCCB 2019 y 2023-2028, *Normas universales* (nn. 7, 24, 32-38),
  *Calendarium Romanum* (1969, pp. 60-61, 66-67), decreto del 7 de octubre de
  1977 (*Notitiae* 13, pp. 477-479) y *Ordo lectionum Missae* (1981,
  Introducción n. 104.1 y nn. 13-21, 202-218, 696-698). Se retiró la remisión
  al *Lectionary for Mass* en inglés (nn. 510-511) que figuraba en la versión
  inicial de `50-enero.tex`.
* **Disciplina de precepto y Diócesis de Honolulu.** Cánones 1246-1248 del CIC
  (1983), decreto USCCB del 13 de diciembre de 1991 (en vigor desde el 1 de
  enero de 1993) y decreto particular del obispo de Honolulu del 23 de marzo de
  1992 (en Hawái solo el 8 y el 25 de diciembre son de precepto fuera de los
  domingos; nunca el 1 de enero).

## Fuentes primarias patrísticas, doctorales y litúrgicas de dominio público

* **Latín patrístico y litúrgico de dominio público:** san Agustín (*Sermones*
  185, 1 y 191, 1, PL 38), san Ambrosio (*Expositio Evangelii secundum Lucam*
  II, 26, 41 y 42, CSEL 32/4, 1902), san Gregorio Magno (*Homilia* 8, 1, PL 76,
  1878), san Beda el Venerable (*In 1 Ioannem* 2, 27 y 5, 7-8, PL 93), santo
  Tomás de Aquino (*Summa Theologiae* III, qq. 35, 36, 37 y 39, Corpus
  Thomisticum), lecciones y textos latinos verificados del *Breviarium Romanum*
  (Ratisbona, Pustet, 1888: san León Magno *Sermones* 21 y 27, san Fulgencio de
  Ruspe *Sermo* 3, san Jerónimo *In Galatas* III, 6, san Agustín *Tract.* 124,
  san Bernardo *Sermo* 15, himnos *Jesu Redemptor omnium*, *A solis ortus
  cardine*, *Salvete flores martyrum*, *Crudelis Herodes*, *O sola magnarum
  urbium* y antífonas del tiempo), *Martyrologium Romanum* (Roma, 1902:
  *Kalenda*), *Manual of Prayers* (Baltimore, 1889: *Adeste, fideles* y *Te
  Deum laudamus*) y *Missale Romanum* (Pustet 1862 y Mame 1922: colectas
  *Deus, qui salutis aeternae* y *Deus, qui hodierna die Unigenitum tuum*).
* **Latín patrístico con licencia CC BY-SA 4.0 (Sophia Scriptura):** san
  Agustín (*Tractatus in Ioannem* II, 15-16, PL 35; *In epistolam Iohannis* I,
  1-2, PL 35) y san Jerónimo (*Commentariorum in Evangelium Matthaei* I, 1, 3,
  4 y 6, PL 26). Todos llevan atribución expresa, páginas legibles y enlace
  en español (`/deed.es`) a CC BY-SA 4.0 en `sections/99-referencias.tex`.
* **Griego patrístico con licencia CC0 1.0 (Sophia Scriptura):** san Juan
  Crisóstomo (*Homiliae in Matthaeum* VI, VIII, IX y XII, ed. Field 1839) y
  san Cirilo de Alejandría (*Commentarius in Lucam* 2, 7-8, 2, 28-35, 2, 48-52
  y 3, 21-23, PG 72; *Commentarii in Ioannem* I, 1, 14 y II, 1, PG 73).
* **Castellano e inglés originales de dominio público:** fray Luis de León
  (*De los nombres de Cristo*, ed. Federico de Onís, 1914, tomos I y III),
  Félix Torres Amat (*La Sagrada Biblia*, Barcelona, 1883-1884, TSV de Salmos,
  Lucas y Juan, transcripción de Emendatio bajo licencia CC0 1.0) y santa
  Isabel Ana Seton (*Memoir, Letters and Journal*, vol. I, 1869, original en
  inglés expuesto en prosa).
* **Contexto magisterial y patrístico sin reproducción literal:** los
  documentos pontificios registrados en `vatican-es` (*Laudis canticum*,
  *Marialis cultus*, *Redemptoris Custos*, *Admirabile signum*), el
  *Directorio homilético* (n. 111), el *Catecismo* (nn. 531-534 y 2181-2183) y
  los textos de san Ireneo (*bibliaclerus-es*), san Efrén, san Gregorio
  Nacianceno (*Discurso* 39), san Cirilo (*Segunda carta a Nestorio*) y Tomás
  de Celano se enlazan en `source-bindings.toml` únicamente con rol `context` y
  se exponen en prosa propia sin citas literales.
