# Auditoría de fuentes: Los novísimos, Parte II — Se abrieron los libros

Fecha de auditoría: 2026-12-14

## 1. Testigos primarios verificados contra imágenes de página (2 vínculos `verified`)

Únicamente los dos testigos latinos litúrgicos cuya colación directa contra facsímiles de página consta en la biblioteca de fuentes se registran con `states = ["cataloged", "acquired", "inspected", "verified"]` y `verified_on = "2026-12-14"`:

| Testigo | ID en `src/sources/` | Loci inspeccionados | Notas |
| --- | --- | --- | --- |
| *Missale Romanum* (1604), Canon Missae | `artifact.catholic-church.missale-romanum.vatican-typica-1604.canon-reading-38b1f81b` | *Memento etiam* y *Nobis quoque peccatoribus* | Lectura del Canon de 1604 colacionada línea por línea contra las imágenes de la Biblioteca Nacional Central de Roma (dominio público). |
| *Missale Romanum* (Tours: Mame, 1922), Difuntos | `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.all-souls-twelve-bodies-la-checked-4a41c7e8` | *Fidelium, Deus*, *Absolve, Domine*, *Dies irae* (estrofas 1-8) y *Praesta, quaesumus* | Doce cuerpos latinos de la Conmemoración de los Fieles Difuntos leídos directamente a 200/400 dpi sobre el facsímil de 1922 (dominio público). |

## 2. Testigos primarios locales inspeccionados en disco (58 vínculos limitados honestamente a `inspected`, sin `verified_on`)

Los siguientes testigos textuales en español, latín, griego y francés —transcripciones digitales, ediciones XML/JSON/TSV o capas OCR sin colación local contra facsímil por parte de este estudio— se inspeccionaron directamente en disco antes de redactar y se vinculan con `states = ["cataloged", "acquired", "inspected"]` (sin sobreafirmar `verified` ni `verified_on`):

- **Biblia de Félix Torres Amat (Barcelona: Montaner y Simón, 1883-1884; Emendatio CC0 1.0)** — 33 libros (`verse-text-*`: Nm, 2 Sam, Tob, Job, Sal, Prov, Ecl, Sab, Eclo, Is, Dn, Jl, Zac, Mal, 2 Mac, Mt, Mc, Lc, Jn, Hch, Rom, 1 Cor, 2 Cor, Ef, Flp, Col, 1 Tes, 2 Tes, Heb, Sant, 1 Pe, 1 Jn, Ap). Límite honesto a `inspected` (transcripción Emendatio sin colación local de escaneos por este estudio; no se vincula `scan-collation-f5fb50f1`). Texto de estudio no litúrgico.
- **Vulgata Clementina (7 artefactos TSV rastreados en disco)** — `verse-text-21-psalms-d20e21f8` (Sal 64, 2-3; Sal 129, 1-8), `verse-text-46-2-machabees-4959f585` (2 Mac 12, 43-46), `verse-text-47-matthew-2d02758d` (Mt 5, 25-26), `verse-text-49-luke-28ae5d9a` (Lc 16, 22-26), `verse-text-53-1-corinthians-82f86d50` (1 Cor 3, 11-15), `verse-text-54-2-corinthians-3f55ae7b` (2 Cor 5, 8-10) y `verse-text-73-apocalypse-8f990cb5` (Ap 20, 11-13). Control latino de numeración y locuciones latinas citadas (sin vincular el archivo binario ZIP no hidratado `ebible-usfm-0ed518ec`).
- **SBLGNT v1.2** (`luke-main-102d65ec` y `revelation-main-61419de7`; CC BY 4.0) — Control griego de Lc 16, 26 (*chasma mega*) y Ap 20, 12 (*biblia enoichthesan*).
- **Septuaginta de H. B. Swete, vol. 3** (`verse-text-tlg0527.tlg024.1st1k-grc1-4309b442`; OpenGreekAndLatin / First1KGreek, CC BY-SA 4.0) — Control griego de 2 Mac 12, 43-45.
- **Concilio IV de Letrán (1215), *Firmiter credimus*** (`segment.fourth-lateran-council.firmiter-credimus.2026-09-29-latin-patristica.complete-constitution`; latín en dominio público, líneas 27-31).
- **Papa Benedicto XII, *Benedictus Deus* (1336)** (`artifact.bullarium-romanum.volume-04.1859-turin-latin.reading-order-54c82f9ea999`; *Bullarium Romanum*, t. 4, Turín, 1859, pp. 346-347, OCR en dominio público; traducción directa de p. 347, § 4, numerada conforme al índice DS 1002 sin afirmar colación local con un artefacto de Denzinger).
- **San Agustín, *La ciudad de Dios*** — Libro XX en versión española histórica de José Cayetano Díaz de Beyral (`book-20-text-a30cf0a2`, dominio público, XX, 2 y XX, 14) y texto latino crítico de Emanuel Hoffmann CSEL 40/2 (`csel40-2-tei`, OpenGreekAndLatin CC BY-SA 4.0: XX, 2, 5, 14-15, 30; XXI, 13, 24, 26).
- **San Cirilo de Jerusalén, *Catequesis XV* y *Catequesis mistagógica V* (Cat. XXIII)** (`complete-greek-json-165ed5d1`, PG 33 vía Sophia Scriptura, CC0 1.0: XV, 1, 22-23, 25-26; XXIII, 9-10).
- **San Juan Crisóstomo** — *Homilías sobre 1 Corintios* (`complete-normalized-b0125f64`, PG 61 vía Sophia Scriptura, CC0 1.0: Hom. 41, 4); *Homilías sobre 2 Corintios* (`reading-970a5a81`, PG 61, dominio público: Hom. 10); *Homilías sobre Filipenses* (`complete-greek-homilies-35d0918c`, PG 62, dominio público: Hom. 3); *Homilías sobre Hebreos* (`complete-discourses-e39141b2`, PG 63, dominio público: Hom. 17).
- **San Ambrosio de Milán, *Exposición del Salmo 118*** (`complete-normalized-1bd75301`, CSEL 62 vía Sophia Scriptura, CC BY-SA 4.0: serm. 20, 58).
- **San Jerónimo, *Comentario al Evangelio de Mateo*** (`complete-normalized-aed86f23`, PL 26 vía Sophia Scriptura, CC BY-SA 4.0: libro IV sobre Mt 25, 31-34).
- **San Gregorio Magno, *Homilías sobre los Evangelios*** (`complete-extracted-text-dc25dd69`, PL 76 vía Wikisource, CC BY-SA 3.0: Hom. XL, 7).
- **Santo Tomás de Aquino, *Suma de teología*** — Latín del Corpus Thomisticum / edición leonina: `sth3027-text-f3dcf1f3` (II-II, q. 30, a. 4) y `sth4084-text-98b85191` (III, q. 86, aa. 1, 4-5).
- **San Francisco de Sales, *Introduction à la vie dévote*** (`gutenberg-53540-text-c2d4183f`, Périsse Frères 1832, francés en dominio público: Parte I, cap. 14, expuesto fielmente en prosa española sin traducción bloque desde lengua moderna).

## 3. Testigos bibliográficos catalogados citados en exposición doctrinal (18 vínculos `states = ["cataloged"]`)

Sin reproducción literal de textos protegidos ni sobreafirmación de inspección de archivos restringidos/remotos:

1. Papa Benedicto XII, *Benedictus Deus* (1336, DS 1000-1002) — `edition.benedict-xii.benedictus-deus.latin-denzinger`.
2. Concilio de Florencia, *Laetentur caeli* (1439, DS 1304-1306) — `edition.council-of-florence.laetentur-caeli.latin-denzinger`.
3. Concilio de Trento, Sesiones VI, XXII y XXV (DS 1580, 1743, 1753, 1820, 1835) — `work.council-of-trent.canones-et-decreta`.
4. *Catecismo Romano* (*Catechismus Romanus*) — `work.council-of-trent.catechismus-romanus`.
5. *Catecismo de la Iglesia Católica* (1997) — `edition.catholic-church.catechism.latin-typical-1997`.
6. Papa Benedicto XVI, *Spe salvi* (2007, nn. 46-48) — `work.benedict-xvi.spe-salvi`.
7. Papa san Pablo VI, *Indulgentiarum doctrina* (1967, n. 5 y normas 1, 3-5, 7, 20) — `work.papal.paul-vi.hf-p-vi-apc-01011967-indulgentiarum-doctrina`.
8. *Código de Derecho Canónico* (1983, cc. 992-997) — `work.catholic-church.codex-iuris-canonici-1983`.
9. Penitenciaría Apostólica, *Enchiridion Indulgentiarum* (4.ª ed., 1999, norma 20) — `work.apostolic-penitentiary.enchiridion-indulgentiarum`.
10. Heinrich Denzinger y Peter Hünermann (numeración DS), *Enchiridion symbolorum* — `work.denzinger.enchiridion-symbolorum`.
11. San Gregorio Magno, *Diálogos* IV, 39 — `work.gregory-the-great.dialogi`; *Morales sobre Job* XIV, 58, 79 y XXIV, 8, 16 — `work.gregory-the-great.moralia-in-iob`.
12. San Agustín, *Confesiones* IX, 11-13 — `work.augustine-of-hippo.confessiones`; *Carta 199 a Hesiquio* — `work.augustine.epistula-199`.
13. Santo Tomás de Aquino, *Suma de teología* (I, q. 21; I-II, q. 87; III, q. 59) — `work.thomas-aquinas.summa-theologiae`; *Suplemento de la Tercera Parte* (qq. 87-90; q. 97, a. 1, ad 2) — `work.anonymous-supplement-compiler.supplementum-tertiae-partis`.
14. San Roberto Belarmino, *Explanatio in Psalmos* — `work.robert-bellarmine.commentary-on-the-book-of-psalms`.
15. San Alfonso María de Ligorio, *Preparación para la muerte* (Cons. XXIV-XXV) — `work.alphonsus-liguori.apparecchio-alla-morte`.

## 4. Testigos históricos sin registro en `src/sources/` (expuestos en prosa doctrinal sin vínculos fabricados)

- Profesión de fe del papa Clemente IV (1267), jurada en el Concilio II de Lyon (1274), DS 856-858.
- Santa Catalina de Génova, *Tratado del purgatorio* (*Trattato del Purgatorio*), cap. II.
