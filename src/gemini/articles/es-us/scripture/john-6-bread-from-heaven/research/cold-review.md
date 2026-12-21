# Revisión fría independiente y disposiciones: El pan del cielo (es-US)

Fecha de revisión y remediación: 2026-12-14.
Hoja revisada: `src/gemini/articles/es-us/scripture/john-6-bread-from-heaven/`.

Una revisión independiente en lectura fría detectó **9 hallazgos bloqueantes (`B1`--`B9`)** y **7 observaciones de pulido (`P1`--`P7`)**. A continuación se registra cada hallazgo con su disposición exacta archivo por archivo.

## Hallazgos bloqueantes (`B1`--`B9`)

- **`B1` (`sections/04-testimonio-patristico-antiguo.tex`, bloque `crisostomo-hom-io-46-2`):**
  - *Hallazgo:* Doble reflexivo agramatical («se mezcló consigo mismo con nosotros») e indicativo («nos fundimos») para el subjuntivo exhortativo aoristo pasivo griego `εἰς ἐκείνην ἀνακερασθῶμεν τὴν σάρκα`.
  - *Disposición:* Corregido a «fundámonos en aquella carne» y «se mezcló a sí mismo con nosotros», fiel al griego `ἀνακερασθῶμεν` y `ἀνέμιξεν ἑαυτὸν ἡμῖν`.

- **`B2` (`research/source-bindings.toml`, `research/renderings.toml`, `sections/05-como-belen-encontro-juan-6.tex`):**
  - *Hallazgo:* El artefacto cotejado `ambrose-expositio-lucae-2.41-checked-text-7cbf8e7c` llevaba `loci = ["2.41", "2.42", "2.43"]`, aunque existen artefactos cotejados independientes en disco para II, 42 y II, 43.
  - *Disposición:* Acotado el artefacto `7cbf8e7c` a `loci = ["2.41"]`; añadidos dos enlaces `verified` (`verified_on = "2026-12-14"`) con sus huellas canónicas exactas para `ambrose-expositio-lucae-2.42-checked-text-58fe5adf` (`loci = ["2.42"]`, `sha256:410a56fec00b226b329d4964191d07227a318ca01b8cda67fa49328c21d2e512`) y `ambrose-expositio-lucae-2.43-checked-text-08d08f11` (`loci = ["2.43"]`, `sha256:c901274a2a0831547701f6c5605017d8eb91437a42e7d547c68415d49e62077a`); documentados explícitamente los dos artefactos (`2.41` y `2.43`) en la entrada `ambrosio-in-lucam-2-41-43` de `research/renderings.toml`.

- **`B3` (`sections/01`, `02`, `03`, `06` y `90`):**
  - *Hallazgo:* Contradicción entre la declaración global de que todas las citas bíblicas seguían a Torres Amat (`01` y `90`) y ~14 traducciones breves sin rótulo tomadas directamente del griego o los Setenta en el cuerpo (`02`, `03`, `06`).
  - *Disposición:* Revisadas todas las citas breves en `02`, `03` y `06`: las no filológicas se sustituyeron por citas textuales exactas de Torres Amat (p. ej., Jn 6, 31; 6, 35; 6, 51a; 6, 53; 6, 56; Mt 24, 38) o por paráfrasis limpias sin comillas (Jn 6, 4; 6, 29; 6, 60; 6, 62; 6, 67; 7, 42; Éx 16, 4. 15; Gn 35, 19; Rut 1, 6); las citas cuyo argumento depende de un término griego oscurecido en Torres Amat (Jn 6, 51c; Jn 6, 63; Eclo 24, 21 LXX; Lc 13, 15; Mc 14, 14 / Lc 22, 11; Lc 22, 19; Sal 40 [41], 10 LXX) quedaron marcadas expresamente como «en traducción literal del griego / de los Setenta». Actualizadas `01-de-cafarnaun-a-belen.tex` y `90-alcance-y-delimitaciones.tex` para enunciar exactamente esta regla.

- **`B4` (`research/source-bindings.toml`, `research/source-audit.md`):**
  - *Hallazgo:* 31 artefactos digitales/TEI/CSV/XML no cotejados contra imágenes de página en este repositorio (12 Vulgata `ebible-latvuc`, 4 Robinson--Pierpont 2018 CSV, 11 Swete LXX First1KGreek TSV, 3 OSHB WLC XML y 1 Orígenes *In Ioannem* First1KGreek TEI) llevaban `verified` y `verified_on`.
  - *Disposición:* Limitados los 31 enlaces honestamente a `states = ["cataloged", "acquired", "inspected"]` sin `verified_on`. Conservado `verified` + `verified_on = "2026-12-14"` exclusivamente en los 13 artefactos cotejados contra imágenes de página y la proyección determinista MorphGNT v6.12 (14 enlaces `verified` en total). Actualizado `research/source-audit.md`.

- **`B5` (`sections/07-cosecha-liturgica.tex`, `research/source-audit.md`):**
  - *Hallazgo:* Atribución imprecisa del cambio de Prefacio de Corpus Christi al decreto *Cum nostra hac aetate* (1955) y afirmación impropia de que los dos prefacios eucarísticos posconciliares conservan el vínculo entre Belén y el altar.
  - *Disposición:* Separado claramente el decreto *Cum nostra hac aetate* de Pío XII (1955, supresión de la octava) del *Codex Rubricarum* de san Juan XXIII (1960, núm. 484) y del Misal de 1962 (traslado del prefacio de la fiesta de *Praefatio de Nativitate* a *Praefatio communis*). Reescrita la frase sobre el Misal posconciliar indicando que sus dos prefacios propios se centran en el sacerdocio eterno de Cristo, la Última Cena y el sacrificio pascual, mientras que el Misal anterior a 1960 guarda el testimonio litúrgico del vínculo secular entre el Prefacio de Navidad y Corpus Christi. Actualizado `research/source-audit.md`.

- **`B6` (`sections/06-fe-figura-y-carne-verdadera.tex`, `sections/95-referencias.tex`, `research/source-bindings.toml`, `research/source-audit.md`):**
  - *Hallazgo:* Contradicción numérica en `06` («distingue dos modos» seguido de tres); fecha leonina incompleta en `95` (solo 1903); ausencia de enlaces catalogados para los artefactos restringidos de *ST* III qq. 73, 79 y 80.
  - *Disposición:* Reescrito `06` como «distingue dos dimensiones —la sacramental y la espiritual—, de las que resultan tres modos de comer a Cristo (*ST* III, q. 80, a. 1)»; corregida la edición leonina en `95` a «vol. XI, Roma, 1903 [q. 35] y vol. XII, Roma, 1906 [qq. 73, 75, 79 y 80]»; añadidos los tres enlaces `cataloged` (`role = "bibliographic"`, sin huella ni `verified_on`) para `ct-sth4073-html`, `ct-sth4079-html` y `ct-sth4080-html` y documentado en `source-audit.md` el estatuto no local de la q. 75.

- **`B7` (`sections/06-fe-figura-y-carne-verdadera.tex`):**
  - *Hallazgo:* Atribución excesiva a san Juan Crisóstomo (Hom. 47, 2) y Cornelio a Lápide (sobre Jn 6, 63) de una teología del «estado glorificado y pneumático» del cuerpo resucitado que no figura en esos dos pasajes.
  - *Disposición:* Atribuido a Crisóstomo y Lápide únicamente lo que sus textos argumentan (el origen celestial y la omnipotencia divina de Cristo manifestados en su Ascensión por virtud propia, que acreditan su promesa eucarística), expresando en voz propia y separada la reflexión cristológica pascual sobre el cuerpo glorificado.

- **`B8` (`sections/95-referencias.tex`):**
  - *Hallazgo:* Faltaban atribuciones y URLs exactas de licencias/repositorios en varias entradas de `Referencias`, el aviso no litúrgico de Torres Amat dentro de `Referencias`, las fechas exactas de Swete y el alcance exacto del crédito de Leipzig/OGL en Jerónimo y Agustín.
  - *Disposición:* En `95-referencias.tex`: añadido aviso no litúrgico en Torres Amat; añadidos Michael W. Holmes, `https://github.com/Faithlife/SBLGNT`, «y colaboradores de MorphGNT» y `https://github.com/morphgnt/sblgnt`; corregidas fechas de Swete a `1896--1905` con `https://github.com/OpenGreekAndLatin/First1KGreek`; añadido *Open Scriptures Hebrew Bible Project* y `https://github.com/openscriptures/morphhb`; añadida `https://github.com/OpenGreekAndLatin/First1KGreek` en Orígenes *In Ioannem*; añadidas las tres URLs exactas de Sophia Scriptura (`jerome-commentarii-michaeam/`, `jerome-commentarii-isaiam/`, `augustine-tractatus-ioannem/`) y acotado el crédito `Universidad de Leipzig / Open Greek and Latin` estrictamente a PL 25.

- **`B9` (`sections/02-mana-sabiduria-y-carne.tex`, nota final 2):**
  - *Hallazgo:* La sigla `SBLGNT` aparecía sin desarrollar en la nota final 2 antes de su primera expansión en el cuerpo.
  - *Disposición:* Desarrollado `\emph{Society of Biblical Literature Greek New Testament} (SBLGNT)` tanto en la nota final 2 como en su primera mención en el cuerpo.

## Observaciones de pulido (`P1`--`P7`)

- **`P1` (`05`, `80`, `95`, `renderings.toml`, `source-bindings.toml`):** Precisado el locus de san Cirilo de Alejandría *In Lucam* a «sobre Lc 2, 7--8 (con alusión a 2, 15)» y sustituida la expresión literalista «como en el lugar del alimento» por el giro idiomático «a modo de alimento» (`ὡς ἐν τάξει τροφῆς`).
- **`P2` (`80-registro-lexico-y-testimonios.tex`):** Ajustadas las entradas de `brōsis/posis` («verdaderamente es comida / es verdaderamente bebida») y `katalyma` («meson [Lc 2, 7] / pieza [Lc 22, 11] / sala [Mc 14, 14]; en griego, sala de huéspedes») a la letra exacta de Torres Amat.
- **`P3` (`02`, `04`, `05`, `80`, `95`, `source-bindings.toml`):** Anotada la leve variación griega del estribillo de resurrección y corregida la cantidad final `\latin{h\={e}mer\={a}}`; precisado Orígenes *In Ioannem* **VI, 223**; uniformada la elipsis final de Cirilo de Jerusalén a `[\dots]`; corregida la transliteración `\latin{sarkophagia}` sin tilde; y precisado san Jerónimo *Contra Helvidio* **cap. 8** (PL 23; citado como I, 4 en Lápide).
- **`P4` (`07-cosecha-liturgica.tex`):** Sustituida la glosa entrecomillada del Salmo 77 (78) en el Domingo XVIII por paráfrasis descriptiva («sobre el pan del cielo y el pan de los ángeles») para mantener plena distancia respecto a antífonas del Leccionario con derechos reservados.
- **`P5` (`01`, `02`, `03`, `04`, `05`, `06`, `07`, `90`):** Recortado el mapa mecánico de cuatro puntos en `01`; eliminada la repetición de `conviene + infinitivo`, los reenvíos internos entre secciones, el calco `sobrelectura` (reemplazado por `lectura forzada`) y los paréntesis de auditoría (`comprobado en...`), trasladando las notas de edición a notas finales.
- **`P6` (`02`, `06`):** Divididas las oraciones periódicas más extensas en `02` y `06` (Juan 6, 51c, santo Tomás y Concilio de Trento) en períodos de cadencia natural en español.
- **`P7` (`publication.toml`, `web-edition.toml`):** Retiradas las entradas redundantes `scope` y `source-audit` de `publication.toml` (conservando únicamente `source-bindings`, conforme a las hojas hermanas) y actualizada la recepción de auditoría de `web-edition.toml` tras la recompilación final.
