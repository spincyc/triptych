# Auditoría de fuentes y derechos

Documento: `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/seasons/advent`  
Fecha de auditoría: 2026-12-13

## 1. Testigos normativos y oficiales (estado restringido; solo cita y resumen)

Todos los documentos conciliares, pontificios, canónicos y litúrgicos contemporáneos vinculados en `research/source-bindings.toml` con papel `official-control` se utilizan estrictamente como control normativo, de calendario o de doctrina. Ninguno de ellos se reproduce literalmente dentro de `spanishwitness` ni de ningún otro bloque atribuido:

- Concilio Vaticano II: *Sacrosanctum Concilium* (AAS 56, 1964), *Lumen gentium* (AAS 57, 1965), *Dei Verbum* (AAS 58, 1966).
- San Pablo VI: *Paenitemini* (1966, vatican-es), *Mysterii paschalis* (1969), *Missale Romanum* (1969), *Laudis canticum* (1970, vatican-es), *Marialis cultus* (1974, vatican-es).
- San Juan Pablo II: *Ecclesia in America* (1999, vatican-es).
- Francisco: *Admirabile signum* (2019, vatican-es).
- Santa Sede / Congregación y Dicasterio para el Culto Divino: Decretos de 1970 y 2000 sobre el *Missale Romanum*, *Liturgiam authenticam* (2001), *Variationes et additiones* (2008), Decreto sobre Nuestra Señora de Loreto (2019), *Normae universales de anno liturgico et de calendario*, *Calendarium Romanum Generale*, *Institutio generalis Missalis Romani* (n. 355), *Missale Romanum* (2002, prefacios de Adviento), *Ordo Lectionum Missae* (1981, nn. 175–201), *Catecismo de la Iglesia Católica* (1997, n. 2447), *De benedictionibus* (bendición de la corona de Adviento), Nota del 23 de enero de 2025 (Prot. n. 51/25) sobre el no traslado de la obligación cuando se traslada un día de precepto.
- Derecho canónico y normas de los Estados Unidos: *Codex Iuris Canonici* (1983, cc. 1246, 1249–1253; contraste histórico con CIC 1917, c. 1252 § 2); USCCB/NCCB *Pastoral Statement on Penance and Abstinence* (1966), *Complementary Norm on Canons 1252–1253* (1983/1984), *Complementary Norm on Canon 1246* (1991/1992), *Liturgical Calendar for the Dioceses of the United States* (2026–2028, incluida la Nota diversa 4 sobre la diócesis de Honolulú).
- **Límite de derechos en español**: el *Misal Romano, tercera edición* (© 2014 USCCB–CEM / © 2017 USCCB, obligatorio en EE. UU. desde el 2 de diciembre de 2018), el *Leccionario* mexicano en uso en EE. UU. y la *Liturgia de las Horas* contemporánea están protegidos por derechos de autor; no se reproduce ninguna línea suya. Las oraciones presidenciales se citan por su íncipit latino oficial y las lecturas por cita bíblica y número del *Leccionario*, remitiendo a `https://bible.usccb.org/es`.

## 2. Texto bíblico de estudio en dominio público (Torres Amat, 1883–1884)

- Fuente: Félix Torres Amat, *La Sagrada Biblia* (Barcelona: Montaner y Simón, 1883–1884; dominio público), en 13 artefactos de versículos verificados en `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/`.
- Uso: 18 bloques `spanishwitness` (`voice = "scripture-study-text"`), preservando exactamente la ortografía de 1884, acompañados de aviso expreso en la sección 1, en el Apéndice B y en el Apéndice C de que se trata de un texto de estudio en dominio público y no del texto proclamado en la Misa.

## 3. Oraciones, antífonas e himnos latinos en dominio público (Apéndice B)

- *Breviarium Romanum, Pars Hiemalis* (Ratisbona: Friedrich Pustet, 1888; dominio público): las siete grandes antífonas «O» (17–23 de diciembre), *Creator alme siderum*, *Verbum supernum prodiens*, *En clara vox redarguit* (con nota histórica explícita sobre las formas preurbanianas restauradas en la *Liturgia Horarum* de 1971), *Alma Redemptoris Mater* con versículo *Angelus Domini* y colecta *Gratiam tuam*, versículo vespertino *Rorate coeli*, *O magnum mysterium* y *O admirabile commercium*.
- *Missale Romanum* (Tours: Mame, 1922; dominio público): colación latina de *Gratiam tuam* (p. 4).
- Dom Prosper Guéranger, *The Liturgical Year*, vol. 1: *Advent* (Dublín: Duffy, 1870; dominio público): prosa latina *Rorate, coeli* (pp. 155–156).
- *Martyrologium Romanum* (Roma: Propaganda Fide, 1902; dominio público): anuncio histórico de la Natividad (*Kalenda*, p. 193).
- **Regla de no composición**: ninguna oración vocal del Apéndice B ha sido compuesta ni traducida como oración vocal nueva; los textos latinos en dominio público se acompañan únicamente de comentarios teológicos y guías breves de oración en español.

## 4. Testigos patrísticos, conciliares y medievales en lengua original (latín / griego)

Los 31 bloques `spanishwitness` con `voice = "own-rendering"` se traducen directamente del latín (`la`) o del griego (`grc`) a partir de pasajes en dominio público registrados en `src/sources/`:

- **Concilios e historia litúrgica (latín)**: Concilio de Zaragoza (c. 380, c. 4, Mansi 1759), Concilio de Mâcon (581/583, c. 9, Maassen MGH 1893), Amalario de Metz (*Liber officialis* III, 40, PL 105). También consultados y resumidos sin bloque textual: Gregorio de Tours (*Hist. Franc.* X, 31), Concilio de Tours (567, c. 18), sacramentarios Veronense (Feltoe 1896), Gelasiano (Wilson 1894), Gregoriano Hadriano (Wilson 1915), *Manuale Ambrosianum* (Magistretti 1904), *Liber Mozarabicus* (Férotin 1912) y Antifonario de Hartker (Solesmes 1900).
- **Padres griegos (griego)**: san Atanasio de Alejandría (*Ep. ad Marcellinum* 10, PG 27); san Juan Crisóstomo (*Hom. in Rom.* 24, PG 60; *Hom. in Phil.* 14, PG 62; *Hom. in Heb.* 18, PG 63; *Hom. in Matt.* 4, ed. Field).
- **Padres y Doctores latinos (latín)**: san Ambrosio (*Exp. in Luc.* II, 16, 19, 26, 41, CSEL 32.4 / PL 15); san Jerónimo (*Comm. in Is.* III sobre Is 7, 14 y XIII sobre Is 45, 8, PL 24); san Agustín (*Enarr. in Ps.* 79, 1 y 84, 15; *Sermo* 185, 1 y 293, 3, PL 36–38); san León Magno (*Sermo 2 de jejunio decimi mensis* y *Sermo 1 de Nativitate Domini* [Serm. 21], lecciones IV y VI, Pustet 1888); san Gregorio Magno (*Hom. in Evang.* I, 1 y 5; VI, 1; VIII, 1; XX, 1–2, PL 76); san Beda el Venerable (*In Luc.* sobre Lc 2, 7 y 21, 28, PL 92; *Explan. Apoc.* 3, 22, 20, PL 93); san Bernardo de Claraval (*Super Missus est* IV, 8, PL 183); santo Tomás de Aquino (*Super Phil.* IV, 4–7, Dessain 1857).

## 5. Testigos de contexto resumidos en prosa propia (nunca citados en bloque)

Los testigos en traducción inglesa histórica en dominio público (NPNF/ANF para san Cirilo de Jerusalén, san Ireneo, san Atanasio *De Incarnatione*, san Gregorio Nacianceno *Or. 38*, san Agustín *Conf.* VIII, 12, *Ep.* 130 y *In Ioann.* IV, 1 y 7, y san León Magno *Sermones* 12, 16, 17 y 19; san Bernardo *Sermones de Adviento* en Browne & Nolan 1921; san Francisco de Sales; san Alfonso de Ligorio; santa Teresa del Niño Jesús; *Ineffabilis Deus*; Catecismo de Baltimore n. 3) se emplean únicamente como fuentes de contexto histórico, doctrinal y espiritual resumidas en prosa española propia; jamás se traducen ni se citan en `spanishwitness`.
