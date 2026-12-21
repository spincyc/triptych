# Auditoría de fuentes primarias (`theology/es-us/angelology`)

Registro de verificación de los testigos textuales españoles, latinos y griegos archivados en `src/sources/` y empleados en `La ciudad de los espíritus invisibles`, con sustitución completa de todos los intermediarios ingleses del tratado paralelo.

## 1. Sagrada Escritura (español, latín y griego)
- **Texto de estudio en español:** Félix Torres Amat, *La Sagrada Biblia* (Barcelona: Montaner y Simón, 1883–1884, dominio público), artefactos `verse-text-*` más el par de cotejo de facsímiles `scan-collation-f5fb50f1` y `scan-corrections-26102476`. Se verificaron los 16 pasajes citados en bloques `spanishwitness` (`scripture-study-text`) y se constató que ninguno coincide con las tres erratas registradas en `scan-corrections.tsv` (Sal 79, 15; Is 40, 10; Mc 13, 4).
- **Control latino:** *Biblia Sacra Vulgata* (Vulgata Clementina, `ebible-latvuc`, dominio público).
- **Control griego (LXX y NT):** Henry Barclay Swete, *The Old Testament in Greek*, textos cotejados de Cambridge vol. 1 (`deut-32-43-checked-bf7e5d7c`, dominio público) y vol. 2 (`ps-8-6-checked`, `ps-96-7-checked`, `ps-103-4-checked`, dominio público), más digitalización First1KGreek (`lxx-swete-psalmi-d9a8fe86`, CC BY-SA 4.0); Robinson–Pierpont 2018 para el Nuevo Testamento griego (dominio público).

## 2. Santo Tomás de Aquino (latín del Corpus Thomisticum)
- **Archivados localmente en latín y citados en `own-rendering`:**
  - *ST* I, qq. 50–64 (`sth1050-historical-latin-3e44340c`, dominio público): 8 citas textuales verificadas y verificación del *sed contra* de los 72 artículos.
  - *ST* III, qq. 27–39 (`sth4027-text-9c530903`, dominio público): III, q. 30, a. 2 citado en `own-rendering`.
  - *De malo* q. 16 (`qdm16-historical-latin-ea70895b`, dominio público): q. 16, a. 2, ad 1 y q. 16, a. 11, ad 9 citados en `own-rendering`.
  - *De ente et essentia* (`oee-historical-latin-aa6b1de0`, dominio público), *De veritate* qq. 8–9 (`qdv08-historical-latin-9a86b5fb`, dominio público), *Super Ephesios* (Dessain 1857, dominio público) y *Super Colossenses* (Marietti 1929 / Institute for Colossians Studies, CC BY 4.0): consultados y vinculados.
- **Límite local documentado:** *ST* I, qq. 106–114 y *ST* III, q. 8 carecen aún de texto latino archivado localmente en el repositorio. Se expusieron íntegramente sus 46 artículos en prosa española sin recurrir a traducciones inglesas, apoyando las citas en bloque de las Secciones 9–10 en Torres Amat, san Gregorio Magno (latín), san Jerónimo (latín), san Agustín (español de Díaz de Beyral) y *De malo* q. 16 (latín).

## 3. Pseudo-Dionisio, Padres de la Iglesia, escolásticos y liturgia
- **Pseudo-Dionisio Areopagita:** Migne PG 3 (París, 1857; `ia-complete-ocr-c3f4056d`, dominio público) para *La jerarquía celeste* (cols. 119–340) y *Los nombres divinos* IV, 23 (citas en `own-rendering` del griego).
- **Padres griegos y latinos archivados localmente:**
  - San Clemente Romano, *1 Clem.* 34, 5-7 (`complete-letter-f624e13d`, griego, CC BY-SA 4.0).
  - San Cirilo de Jerusalén, *Cat. mist.* V, 6 (`complete-greek-json-165ed5d1`, PG 33 griego, CC0 1.0).
  - Orígenes (*In Matt.* PG 13 griego, CC0 1.0), san Basilio (*Hexaemeron* y PG 29 griego, PD), san Juan Crisóstomo (*In Matt.* Field CC0 1.0; *In Eph.* y *In Col.* PG 62 griego, PD), san Gregorio de Nisa (*De hom. opif.* PG 44 griego, PD).
  - San Agustín: *De civitate Dei* CSEL 40 (`csel40-1-tei` y `csel40-2-tei`, latín, CC BY-SA 4.0; citas de IX, 19; XI, 9; XI, 29; XII, 9), libro XX en español de José Cayetano Díaz de Beyral (`book-20-text-a30cf0a2`, PD; cita de XX, 19 como `published-translation`), y *De Genesi ad litteram* PL 34 (`degenesi-latin-text-ec363ece`, latín, PD; cita de V, 18, 36).
  - San Jerónimo: *In Dan.* PL 25 (latín, PD; cita de 10, 13) e *In Matt.* PL 26 (latín Sophia Scriptura, CC BY-SA 4.0; cita de 18, 10).
  - San Hilario (CSEL 22, CC BY-SA 4.0), san Ambrosio (PL 14 y *In Lucam* II, PD), san León Magno (PL 54, PD), san Gregorio Magno (*Hom. in Ev.* 34, 7–8, PL 76 PD / Wikisource CC BY-SA 3.0), san Bernardo (*Missus est* IV, 8, PL 183 PD), san Buenaventura (*Breviloquium* II, 6–8 y *In II Sent.* Quaracchi 1885, PD).
- **Magisterio y liturgia:** Lateranense IV *Firmiter credimus* (`firmiter-historical-latin-3b8bac5a`, latín PD), Florencia *Bullarium Romanum* vol. 5 (latín PD), Vaticano I *Dei Filius* (`historical-latin-text-1577b504`, latín PD), *Missale Romanum* 1570 (Canon verificado PD) y 1889 (PD), *ASS* vol. 26 p. 183 (`acta-historical-text-15a33cfd`, latín PD), y `roman-1962/propers.yaml` / `postconciliar/propers.yaml`.
- **Testigos remotos, restringidos o solo de catálogo (expuestos únicamente en prosa, cero citas fabricadas):** santa Teresa de Jesús (*Libro de la vida*, Burgos 1915, `remote`), san Ireneo (`bibliaclerus-es`, `restricted`), san Francisco de Sales (original francés de 1832 archivado, expuesto en prosa porque el francés no se admite como `own-rendering` en `spanishwitness`), san Justino, san Atanasio, san Gregorio Nacianceno, san Juan Damasceno, san Teodoro Estudita, Pedro Lombardo, Escoto, Suárez, san Alfonso María de Ligorio y santa Teresa de Lisieux.
