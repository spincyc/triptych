# Revisión fría independiente (*blind-reader cold review*) — La Epifanía del Señor: Misa del día (`PC-S09-ABC-DAY`)

- **Hoja auditada:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s09-epiphany-of-the-lord-abc-day`
- **Ocurrencia y libros rectores:** Domingo 3 de enero de 2027 (`2027-01-03`), Solemnidad de La Epifanía del Señor — Misa del día (`PC-S09-ABC-DAY`, Leccionario n. 20, lecturas anuales invariables A, B y C; *Misal Romano, tercera edición* para EE. UU., 2018; *Missale Romanum*, 2002/2008)
- **Fecha de auditoría:** 2026-12-20
- **Alcance inspeccionado directamente en disco:** Las tres ediciones completas (`main.tex` y `sections/10–95`; `synthesis.tex` y `sections/synthesis/10–90`; `homily.tex` y `sections/homily/10, 90`), todos los registros de la hoja (`publication.toml`, `proper-components.toml`, `web-edition.toml`, `generation-metadata.tex`, `instance/manifest.md`, `propers/verified.md`, `research/scope.md`, `research/context.md`, `research/interpretations.md`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/renderings.toml`, `research/chronology-inputs.toml`, `research/production-review.md`), el propietario compartido (`shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`), los inventarios rectores (`propers.yaml`, `liturgical-terms-es-us-v1.toml`, `liturgical-spanish-us-rights-v1.toml`, `postconciliar-proper-latin-provenance-v1.toml`, `postconciliar-seasonal-collation-v1.toml`), el resultado en vivo de `tools/tpt calendar-days`, `tools/check-proper-components --phase content`, `tools/check-content-preflight` (en las cuatro ediciones: `leaf`, `research`, `synthesis`, `homily`), y cotejo directo contra `src/sources/` de los 7 bloques de Torres Amat, las 3 oraciones de Mame 1922, Wilson 1915 (*Hadrianum*), Wilson 1894 (*Gelasianum*), Pustet 1862, las 6 citas de Sabbatismus (san León Magno y san Bernardo), las 17 traducciones propias directas del latín/griego, Belarmino (O'Sullivan), Schuster (vol. 1) y los 82 archivos TOML enlazados.
- **Límite de esta revisión:** No se recompilaron PDFs nuevos ni se inspeccionó el renderizado HTML visual en navegador; las métricas físicas de paginación en `research/production-review.md` y `web-edition.toml` se contrastaron contra los archivos `.tex` y los registros fuente.

---

## Resumen ejecutivo y veredicto

**Veredicto:** **Requiere revisión antes de aprobación definitiva** (**6 bloqueantes [`B1`–`B6`]**, **11 importantes [`I1`–`I11`]**, **8 menores/pulido [`P1`–`P8`]**).

El estudio posee bases sólidas en su arquitectura teológica, respeto por los derechos de autor del *Misal Romano* (2018) y del *Leccionario*, fidelidad a los cuerpos latinos de Mame 1922 y al texto de Torres Amat, ausencia de *vosotros* en la prosa propia y en las traducciones propias, ausencia de fechas bíblicas redactadas fuera de `chronology.toml`, y una homilía parroquial genuinamente cálida, pastoral y bien proporcionada (1,575 palabras habladas exactas). Asimismo, evita todas las alucinaciones patrísticas habituales (Jerónimo `Mal 3, 1`, Cirilo `Mal 3, 1`, León `XXXIV §1`, Crisóstomo `PG 57`, Jerónimo `Is 60` y `Ef 3`, Tomás `ST III q. 36 a. 8 ad 3`, Schuster sobre la secreta, y el griego `εἶδον` en `Mt 2, 11`).

Sin embargo, el cotejo frío en disco reveló **seis defectos bloqueantes** que los controles automatizados no detectaron: (1) una distorsión factual de la salvedad de la USCCB sobre el salmo responsorial del *Leccionario* mexicano junto con la afirmación sin testigo de que el estribillo proviene del v. 11; (2) la confusión entre las terminaciones latinas de Mame 1922 y las de la edición típica de 2002 (especialmente en `Ecclesiae tuae`, atribuyendo al Misal vigente una cláusula de Mame 1922 que 2002 suprimió); (3) cuatro errores reales de fidelidad primaria en traducciones propias (`jerome-is-60-1`, `augustine-ps-71-10-14`, `gregory-hom-10-1-4` y `gregory-hom-10-6-7`); (4) una violación categórica de etiquetas estructurales prohibidas (`\subsection{Tesis rectora y frontera metodológica}`) repetida en las tres interpretaciones; (5) la omisión de atribución exigida por CC BY-SA 4.0 (`University of Leipzig / Open Greek and Latin`) en san Jerónimo *In Malachiam*; y (6) obras y lugares no utilizados en las tres secciones `\section*{Referencias}`, ocultos a `check-content-preflight` al empaquetar todas las fuentes en 2 a 5 megaviñetas.

---

## 1. Hallazgos bloqueantes (`B1`–`B6`)

### `B1` — Distorsión factual de la salvedad de la USCCB sobre el salmo responsorial del *Leccionario* mexicano y afirmación no verificada sobre el estribillo del v. 11
- **Ubicación:** `sections/20-textos-senalados.tex:49`
- **Texto actual:**
  > «[...] el estribillo litúrgico proviene del v.~11. Respecto del texto proclamado en español en los Estados Unidos, la USCCB advierte expresamente que el salmo responsorial del \work{Leccionario} mexicano no refleja la versión más reciente aprobada en otras ediciones hispanas, por lo que las comunidades han de atenerse a los textos litúrgicos aprobados para el culto.»
- **Evidencia en disco:**
  1. **Distorsión de la salvedad USCCB:** Según `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` (`[the_leccionario]` y `psalm_caution`, y recogido correctamente por la propia hoja en `instance/manifest.md:20`), la advertencia oficial de la USCCB se debe a **permisos de impresión** (*printing permissions*): indica que los salmos responsoriales publicados en sus páginas son los del *Leccionario* mexicano y que una parroquia puede emplear otro texto aprobado. La USCCB **no** afirma que el salmo del *Leccionario* mexicano «no refleja la versión más reciente aprobada en otras ediciones hispanas».
  2. **Estribillo sin testigo verificado:** Ningún archivo de `src/sources/` (ni `propers.yaml` en `epiphany`, ni `shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`) registra el estribillo del salmo responsorial de la Epifanía; la página española `bible.usccb.org/es/bible/lecturas/010327.cfm` no está archivada localmente, y el propio registro `propers/verified.md:65` admite expresamente que la antífona exacta del salmo responsorial permanece fuera del alcance local. Afirmar «el estribillo litúrgico proviene del v. 11» introduce un dato de memoria sobre un libro litúrgico no verificado en disco.
- **Corrección concreta:** Eliminar la afirmación no verificada sobre el estribillo del v. 11 y exponer con exactitud el motivo de la salvedad estadounidense:
  > «En la liturgia posconciliar, el salmo responsorial (IGMR, n.~61) selecciona las estrofas de \emph{Sal~72 (71)} que anuncian el reinado justo del Hijo del rey, el homenaje de los monarcas lejanos y la liberación del pobre. Respecto del texto proclamado en español en los Estados Unidos, la USCCB advierte que, por razones de permisos de impresión, los salmos responsoriales publicados en sus páginas corresponden al \work{Leccionario} mexicano, por lo que una parroquia puede emplear otro texto aprobado para la celebración.»

### `B2` — Confusión entre las conclusiones/cláusulas latinas de Mame 1922 y las del *Missale Romanum* posconciliar (2002)
- **Ubicaciones:**
  - `sections/20-textos-senalados.tex:27–30`, `106–109`, `124–127`
  - `sections/30-comentario-detallado.tex:182`
  - `sections/60-interpretacion-pobreza-sacrificio-vision.tex:24`
  - `research/scope.md:11–13`
- **Texto actual:**
  - `sections/20-textos-senalados.tex:106–109`: «Lleva conclusión breve conforme a IGMR, n.~77 (testigo antiguo de la fórmula \latin{Qui vivit et regnat in saecula saeculorum} en el \work{Sacramentarium Gelasianum Vetus}, ed.~Wilson, 1894, p.~52).» — seguido inmediatamente por el bloque de Mame 1922 que termina: `\dots Jesus Christus Filius tuus Dominus noster: Qui tecum.`
  - `sections/30-comentario-detallado.tex:182` y `sections/60-interpretacion-pobreza-sacrificio-vision.tex:24`: presentan la cláusula completa de Mame 1922 (`Jesus Christus Filius tuus Dominus noster`) como la redacción vigente del Misal («la tradición posterior del Misal añadió explícitamente \latin{Jesus Christus Filius tuus Dominus noster}»; «\latin{immolatur et sumitur, Jesus Christus Filius tuus Dominus noster}»).
  - `research/scope.md:11`: «conclusión larga *Per eumdem Dominum nostrum Iesum Christum...* conforme a ... *Missale Romanum*, Ratisbona: Pustet, 1862, p. 55».
  - `sections/20-textos-senalados.tex:124–127`: cita la conclusión breve de Pustet 1862 p. 180 (`Per Christum Dominum nostrum.`) y luego imprime el bloque de Mame 1922 que termina escuetamente en `Per.` sin explicar la diferencia.
- **Evidencia en disco:** El cotejo directo contra `src/sources/calendars/postconciliar/propers.yaml` (líneas 6069, 6122, 6136) y `postconciliar-proper-latin-provenance-v1.toml` demuestra tres diferencias precisas en las conclusiones entre Mame 1922 y el *Missale Romanum* de 2002:
  1. **Colecta:** Mame 1922 cierra `Per eumdem Dominum nostrum Jesum Christum.`, mientras 2002 adopta la fórmula `Per Dominum.` (cuyo testigo de dominio público es Pustet 1862, p. 55 — *no* `Per eumdem...`).
  2. **Oración sobre las ofrendas (`Ecclesiae tuae`):** Mame 1922 concluye `...Jesus Christus Filius tuus Dominus noster: Qui tecum.`, mientras **2002 suprime `Filius tuus Dominus noster: Qui tecum.`** y lee `...Iesus Christus. Qui vivit et regnat in saecula saeculorum.` (atestiguado en el *Gelasianum*, Wilson 1894, p. 52). Citar `Filius tuus Dominus noster` como la redacción del Misal vigente contradice directamente `propers.yaml:6122`.
  3. **Oración después de la Comunión (`Caelesti lumine`):** Mame 1922 imprime la indicación abreviada `Per.`, mientras 2002 imprime `Per Christum.` (testigo en Pustet 1862, p. 180: `Per Christum Dominum nostrum.`).
- **Corrección concreta:** Mantener los tres cuerpos latinos de dominio público exactamente conformes al propietario compartido (Mame 1922), pero: (a) explicar con claridad en `20-textos-senalados.tex` la diferencia entre las indicaciones conclusivas históricas de Mame 1922 (`Per eumdem...`, `Filius tuus Dominus noster: Qui tecum.`, `Per.`) y las conclusiones actuales del *Missale Romanum* (2002) atestiguadas en Pustet 1862 y Wilson 1894; (b) en `30-comentario-detallado.tex:182` y `60-interpretacion-pobreza-sacrificio-vision.tex:24`, atribuir la ampliación `Filius tuus Dominus noster` específicamente al testigo de Mame 1922, señalando que el Misal vigente conserva el nombre explícito `Iesus Christus` seguido de `Qui vivit et regnat in saecula saeculorum`; y (c) corregir `research/scope.md:11` para que no atribuya `Per eumdem...` a Pustet 1862 p. 55.

### `B3` — Cuatro errores de fidelidad primaria en traducciones propias directas (`own-rendering`)
El cotejo palabra por palabra de las 17 traducciones propias contra sus originales latinos y griegos en `src/sources/` confirmó 13 traducciones sustancialmente fieles y reveló **4 defectos reales** en los bloques siguientes:

1. **`jerome-is-60-1` (`sections/30-comentario-detallado.tex:45`):**
   - *Latín de PL 24 (Sophia Scriptura):* `Nos autem juxta priorem sententiam, ad Ecclesiam dici universa credamus...` (remitiendo a `in fine superioris libri plenius diximus`).
   - *Texto actual:* «Nosotros, en cambio, **según el sentido primero**, creamos que todo esto se dice a la Iglesia [...]»
   - *Defecto:* Traduce `juxta priorem sententiam` («según la explicación/opinión expuesta antes», al final del libro XVI) como «según el sentido primero», lo que en español induce a leer «sentido literal/primario» —precisamente lo contrario de lo que argumenta san Jerónimo frente a los quiliastas literalistas—.
   - *Corrección:* «Nosotros, en cambio, **según lo expuesto anteriormente** [o: **según nuestra opinión anterior**], creamos que todo esto se dice a la Iglesia [...]»

2. **`augustine-ps-71-10-14` (`sections/30-comentario-detallado.tex:73`):**
   - *Latín de PL 36 (Wikisource / Corpus Corporum):* `Sed ista dona quae adducenda praedicta sunt, homines mihi videntur significare, quos in societatem Ecclesiae Christi regum adducit auctoritas.`
   - *Texto actual:* «Esos dones que se anunció que serían conducidos me parecen significar a los hombres mismos, **a quienes la autoridad conduce** a la comunión de la Iglesia de Cristo.»
   - *Defecto:* Omite silenciosamente **`regum`** («de los reyes»), mutilando el argumento de san Agustín sobre `reges Arabum et Saba dona adducent`.
   - *Corrección:* «[...] a quienes **la autoridad de los reyes** conduce a la comunión de la Iglesia de Cristo.»

3. **`gregory-hom-10-1-4` (`sections/30-comentario-detallado.tex:111` y `sections/synthesis/40-comentario.tex:22`):**
   - *Latín de Wikisource:* `Quia videlicet Judaeis, tanquam ratione utentibus, rationale animal, id est angelus, praedicare debuit; gentiles vero, quia uti ratione nesciebant, ad cognoscendum Dominum non per vocem, sed per signa perducuntur.`
   - *Texto actual:* «Porque a los judíos, que usaban de **la razón revelada**, debía predicarles una criatura racional, es decir, un ángel; en cambio, los gentiles, que no sabían servirse de **esa razón**, son conducidos al conocimiento del Señor no por voz, sino por signos.»
   - *Defecto:* Interpola los adjetivos **`revelada`** y **`esa`** ausentes del latín de san Gregorio, alterando la antítesis original (`ratione utentibus` frente a `uti ratione nesciebant`).
   - *Corrección:* «Porque a los judíos, como a quienes usaban de la razón, debía predicarles una criatura racional, es decir, un ángel; en cambio, los gentiles, porque no sabían servirse de la razón, son conducidos al conocimiento del Señor no por la voz, sino por signos.»

4. **`gregory-hom-10-6-7` (`sections/30-comentario-detallado.tex:171` y `sections/synthesis/40-comentario.tex:68`):**
   - *Latín de Wikisource:* `Thus offerimus, si cogitationes carnis per sancta orationum studia in ara cordis incendimus, ut suave aliquid Deo per coeleste desiderium redolere valeamus. Myrrham offerimus, si carnis vitia per abstinentiam mortificamus. [...] quoniam qui a paradisi gaudiis per delectamenta discessimus, ad haec per lamenta revocamur.`
   - *Texto actual:* «[...] ofrecemos incienso si encendemos los pensamientos de la carne sobre el altar del corazón mediante el santo empeño de la oración; ofrecemos mirra si mortificamos los vicios de la carne por la abstinencia. [\dots] porque quienes nos apartamos de los gozos del paraíso por los **deleites desordenados**, somos llamados de nuevo a ellos por el **llanto de la conversión**.»
   - *Defecto:* (a) Suprime silenciosamente toda la cláusula final `ut suave aliquid Deo per coeleste desiderium redolere valeamus` sin colocar `[\dots]`; (b) añade glosas interpretativas sin corchetes (`desordenados`, `de la conversión`) rompiendo la paronomasia concisa `per delectamenta ... per lamenta`.
   - *Corrección:* Restaurar la cláusula omitida (o señalarla explícitamente con `[\dots]`) y verter fielmente el final: «[...] ofrecemos incienso si encendemos los pensamientos de la carne sobre el altar del corazón mediante el santo empeño de la oración, **a fin de poder exhalar para Dios un aroma suave por el deseo celeste**; ofrecemos mirra si mortificamos los vicios de la carne por la abstinencia. [\dots] porque quienes nos apartamos de los gozos del paraíso **por los deleites**, somos llamados de nuevo a ellos **por los lamentos**.»

### `B4` — Violación categórica de etiquetas estructurales prohibidas y autonarrración metodológica repetida en las tres interpretaciones
- **Ubicaciones:**
  - `sections/40-interpretacion-estrella-profecia.tex:8, 10`
  - `sections/50-interpretacion-coherederos-naciones.tex:8, 10`
  - `sections/60-interpretacion-pobreza-sacrificio-vision.tex:8, 10`
- **Texto actual:** Las tres interpretaciones abren con el subtítulo idéntico:
  > `\subsection{Tesis rectora y frontera metodológica}`
  Seguido en las tres por un párrafo de autonarrración de cumplimiento editorial («Ningún Padre ni Doctor de la Iglesia comentó la compilación exacta de las doce piezas del misal posconciliar; por ello conviene distinguir...»; «También aquí se distingue con cuidado la exégesis directa...»; «Conforme al criterio metodológico de todo el estudio, se distingue...»).
- **Evidencia normativa:** `guidance/editorial.md` prohíbe de modo categórico rotular encabezados con etiquetas metaestructurales como *Governing thesis* / *Thesis* (`Tesis rectora` es la traducción literal de *Governing thesis*; solo escapó a `check-content-preflight --check structural-meta-labels` porque el verificador no contempla esa variante léxica exacta). Además, `workflows/fragments/proper-study/spanish-authoring-es.md` prohíbe la prosa autorreferencial sobre las reglas metodológicas del estudio repetida en cada sección.
- **Corrección concreta:** Reemplazar los tres subtítulos por encabezados teológicos sustantivos propios de cada interpretación y concentrar la frontera histórica una sola vez en `90-alcance.tex` (o integrarla en una frase discreta donde corresponda):
  - En `40-interpretacion-estrella-profecia.tex:8`: `\subsection{Cielo y Escritura en la pedagogía de la fe}`
  - En `50-interpretacion-coherederos-naciones.tex:8`: `\subsection{La catolicidad de la Iglesia desde Sión hasta las naciones}`
  - En `60-interpretacion-pobreza-sacrificio-vision.tex:8`: `\subsection{De la humildad de Belén al sacrificio del altar}`
  Suprimir en las líneas 10 de los tres archivos la coletilla repetitiva sobre el «criterio metodológico de todo el estudio».

### `B5` — Atribución CC BY-SA 4.0 incompleta para san Jerónimo *Commentarii in Malachiam* (y omisión de *University of Zurich* en san Agustín)
- **Ubicaciones:** `sections/95-referencias.tex:13`; `sections/synthesis/90-aparato.tex:23`
- **Texto actual:**
  > `\work{Commentarii in Malachiam} sobre Mal~3, 1 (PL~25; Sophia Scriptura en \sourceurl{https://sophiascriptura.com/fathers/jerome-commentarii-malachiam/}{sophiascriptura.com}, licencia \sourceurl{https://creativecommons.org/licenses/by-sa/4.0/}{CC BY-SA 4.0})`
  > `San Agustín de Hipona, \work{Enarrationes in Psalmos}, Sal~71 (72), §§1--3, 10 y 13--15 (\work{Patrologia Latina} [PL]~36, texto latino de dominio público procedente de Wikisource / Corpus Corporum).`
- **Evidencia en disco:** El archivo `src/sources/works/jerome/commentarii-in-malachiam/editions/2026-sophia-scriptura-pl25-latin/artifacts/complete-latin-json-79c52a54/artifact.toml` declara expresamente en `rights_basis`:
  > *«The digitized Latin text (University of Leipzig / Open Greek and Latin PL digital corpus, delivered through Sophia Scriptura) is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).»*
  Ambos listados de referencias omiten la acreditación obligatoria a `University of Leipzig / Open Greek and Latin` en *In Malachiam* (acreditando a Leipzig únicamente en *In Ephesios*). Asimismo, `src/sources/works/augustine/enarrationes-in-psalmos/editions/2026-12-03-latin-migne-wikisource/edition.toml` nombra expresamente a `Corpus Corporum, University of Zurich` entre los editores, omitiéndose `University of Zurich` en ambas listas de referencias.
- **Corrección concreta:** Incluir `University of Leipzig / Open Greek and Latin` junto a `Sophia Scriptura` y la URL de licencia CC BY-SA 4.0 en *Commentarii in Malachiam*, y completar `Corpus Corporum / University of Zurich` en *Enarrationes in Psalmos* tanto en `95-referencias.tex:13` como en `synthesis/90-aparato.tex:23`.

### `B6` — Obras y lugares no citados en las tres secciones `\section*{Referencias}` (enmascarados a `check-content-preflight` por megaviñetas)
- **Ubicaciones:** `sections/95-referencias.tex:11–14`; `sections/synthesis/90-aparato.tex:21–23`; `sections/homily/90-nota.tex:14, 21`; `research/renderings.toml:75`
- **Evidencia en disco:** Las tres secciones `\section*{Referencias}` agrupan todas las obras en apenas 5, 3 y 2 párrafos-viñeta gigantes (lo que hizo que `tools/check-content-preflight --check references-used` diera por usadas `5 entries`, `3 entries` y `2 entries` mientras pasaban inadvertidas múltiples obras y lugares jamás citados en el cuerpo respectivo):
  1. **Estudio amplio (`sections/95-referencias.tex`):**
     - `Directorio Homilético (2014), n. 145` (l. 12) — **nunca citado** en ninguna sección de `main.tex`.
     - `OLM (1981), Praenotanda, nn. 65--69 y 74--77` (l. 12) — **nunca citados** en `main.tex` (solo se cita `OLM, n. 20`).
     - `San Agustín ... §§1--3, 10 y 13--15` (l. 13) — **`§15` nunca citado** en `main.tex` (solo §§1, 3, 10, 13, 14).
     - `San Juan Crisóstomo, Homiliae in Epistolam ad Ephesios VI--VII` (l. 13) — **Homilía `VII` nunca citada** en `main.tex`.
     - `San León Magno, Sermones XXXI (§§1--2), XXXIII (§§2, 4 y 5) y XXXVI (§1)` (l. 13; también `research/renderings.toml:75`) — **`XXXI §2` y `XXXIII §4` nunca citados ni reproducidos** en `main.tex`.
     - `San Gregorio Magno, Homilía X, §§1--7` (l. 13) — **`§3` y `§5` nunca citados** en `main.tex` (solo §§1, 2, 4, 6, 7).
     - `San Roberto Belarmino ... explicaciones 1--18` (l. 14) — el cuerpo nunca cita números de explicación y las explicaciones 14–18 corresponden a versículos ajenos a la perícopa señalada del salmo.
     - `Beato Alfredo Ildefonso Schuster ... p. 81 y pp. 401--404` (l. 14; también `research/scope.md:27, 38`, `source-bindings.toml:694, 698`) — **`p. 81` (la entrada del papa Juan I en Constantinopla) nunca se usa** en `main.tex`, y **falta la p. 400** donde comienza realmente el capítulo de la Epifanía y su etimología.
  2. **Estudio conciso (`sections/synthesis/90-aparato.tex`):**
     - `OLM, nn. 20, 65--69 y 74--77` (l. 22) — `nn. 65--69` y `74--77` **nunca citados** en `synthesis.tex`.
     - `Missale Romanum (Ratisbona: Pustet, 1862, pp. 55 y 180)` (l. 22) — Pustet **nunca citado** en `synthesis.tex`.
     - `San Agustín ... §§1--3, 10 y 13--15` (l. 23) — `§15` **nunca citado**.
     - `San Bernardo ... En la Epifanía del Señor I--III` (l. 23) — **Sermón `III` nunca citado** en `synthesis.tex` (solo I y II).
     - `San Gregorio Magno ... Homilía X, §§1--7` (l. 23) — `§3` y `§5` **nunca citados**.
     - `Beato Schuster ... p. 81 y pp. 401--404` (l. 23) — en `synthesis.tex` solo se emplea p. 403 (`40-comentario.tex:75`, el cuadro de María en Mateo); `p. 81` y `pp. 401–402, 404` no se usan.
  3. **Homilía (`sections/homily/90-nota.tex`):**
     - `Directorio Homilético (2014), n. 145` (l. 21) — **nunca citado** en `10-homilia.tex` ni en la prosa de `90-nota.tex`.
     - `Deus, qui hodierna die` y `Mame, 1922, p. 47` (l. 21) — la colecta **nunca se menciona** en la homilía ni en `90-nota.tex` (solo `Ecclesiae tuae` y `Caelesti lumine`).
     - `IGMR, nn. 53--54, 68, 77 y 89--90` (ll. 14 y 21) — `nn. 53, 54, 68, 90` corresponden a piezas no mencionadas en la homilía (solo `nn. 77` y `89` corresponden a `Ecclesiae tuae` y `Caelesti lumine`).
- **Corrección concreta:** Purgar toda obra y todo lugar no citado en cada edición independiente (y corregir `renderings.toml:75` de `§§1-2` a `§1`, y Schuster a las páginas efectivamente usadas, añadiendo p. 400 si se cita el comienzo del capítulo), y estructurar `\section*{Referencias}` con **una entrada por obra** para que `check-content-preflight --check references-used` verifique realmente cada referencia individual.

---

## 2. Hallazgos importantes (`I1`–`I11`)

### `I1` — Páginas de artefacto PDF secundario citadas como páginas impresas del *Missale Romanum* (2002)
- **Ubicaciones:** `sections/95-referencias.tex:12`; `instance/manifest.md:56, 58`; `research/chronology-inputs.toml:76, 98`
- **Texto actual:** `\work{Missale Romanum, editio typica tertia} (2002, \work{Ordo Missae}, pp.~303--370; \latin{reimpressio emendata}, 2008).` (y `*Ordo Missae* pp. 311–366` / `p. 372` en `instance/manifest.md` y `chronology-inputs.toml`).
- **Evidencia:** Según `research/source-bindings.toml` y `source-dispositions.toml`, `303–370` y `372` son **números de página del archivo PDF digital secundario** (`artifact PDF pp. 303-370`), no páginas impresas del *Missale Romanum* (2002).
- **Corrección concreta:** En `95-referencias.tex:12`, citar por sección y numeración canónica (`\work{Ordo Missae}`, nn.~1--146, \work{Praefationes} y \work{Benedictiones sollemnes}), suprimiendo `pp.~303--370`; en `instance/manifest.md:56, 58` y `chronology-inputs.toml:76, 98`, calificar explícitamente `artefacto PDF pp. ...` o citar solo por número de sección.

### `I2` — Fuga de terminología preconciliar (`ofertorio`) en `synthesis` y registros de la hoja
- **Ubicaciones:** `sections/synthesis/90-aparato.tex:12`; `instance/manifest.md:55`; `propers/verified.md:29`
- **Texto actual:** `cantos de entrada, ofertorio y Comunión` (`synthesis/90-aparato.tex:12`); `Canto del ofertorio` (`instance/manifest.md:55`, `propers/verified.md:29`).
- **Evidencia:** En `src/sources/inventories/liturgical-terms-es-us-v1.toml`, *Ofertorio* pertenece al bloque `[[mass_parts_1962]]`; la nomenclatura posconciliar aprobada en el *Misal Romano* (EE. UU., 2018) es *presentación de las ofrendas* / *canto de las ofrendas* (como emplea correctamente `sections/80-resolucion-liturgica.tex:21`).
- **Corrección concreta:** Sustituir `ofertorio` por `de las ofrendas` (`cantos de entrada, de las ofrendas y de Comunión`) en `synthesis/90-aparato.tex:12`, y `Canto del ofertorio` por `Canto de las ofrendas` en `instance/manifest.md:55` y `propers/verified.md:29`.

### `I3` — Jerga de auditoría/maquinaria editorial y cliché prohibido en la prosa dirigida al lector
- **Ubicaciones y ejemplos exactos:**
  1. `sections/synthesis/40-comentario.tex:39`: «san Roberto Belarmino **(expuesto en prosa)**» — filtra el mecanismo interno de manejo documental directamente en el comentario para lectores.
  2. `sections/synthesis/40-comentario.tex:9`: «**Las doce unidades** de la Epifanía del Señor plantean cuatro cuestiones [...] donde las tres interpretaciones [...] **se entrelazan** y se esclarecen mutuamente. Las citas patrísticas y doctrinales que siguen proceden de traducciones propias directas... en todo momento se distingue...» — emplea el cliché vetado *entrelazan*, la cuenta metaestructural *Las doce unidades* y un párrafo de autonarrración editorial al abrir el comentario.
  3. `sections/70-comparacion.tex:26`: encabezado de fila **`Testigos principales`** (explícitamente vetado como jerga de auditoría en `workflows/fragments/proper-study/spanish-authoring-es.md`).
  4. `sections/20-textos-senalados.tex:62, 75` y `sections/synthesis/40-comentario.tex:39, 41`: **`glosa explicativa`** / **`seis glosas aclaratorias`** / **`seis glosas explicativas`** (término *glosa* señalado en `spanish-authoring-es.md`).
  5. `sections/95-referencias.tex:14` y `sections/synthesis/90-aparato.tex:23`: **`expuesto solo mediante resumen`** (4 veces) y **`testigo latino de Wikisource`** en rótulos de citas (`30-comentario-detallado.tex:110, 170`; `synthesis/40-comentario.tex:21, 67`).
- **Corrección concreta (propuestas en español llano):**
  - `synthesis/40-comentario.tex:39`: «en la misma línea, san Roberto Belarmino observa que ese dominio...» (eliminar `(expuesto en prosa)`).
  - `synthesis/40-comentario.tex:9`: «La Misa del día de la Epifanía reúne cuatro cuestiones exegéticas y litúrgicas en las que convergen y se iluminan mutuamente las tres interpretaciones anteriores.» (trasladando cualquier nota de método a `90-aparato.tex`).
  - `70-comparacion.tex:26`: cambiar `Testigos principales` por `Padres y Doctores principales`.
  - `20-textos-senalados.tex:62, 75` y `synthesis/40-comentario.tex:39, 41`: sustituir `glosa(s)` por `aclaración añadida` / `seis añadidos aclaratorios`.
  - Rótulos de Gregorio Magno (`30-comentario-detallado.tex:110, 170`; `synthesis/40-comentario.tex:21, 67`): `edición latina de Wikisource; trad. propia del latín`; en `Referencias`, omitir la coletilla repetida `expuesto solo mediante resumen` (ya explicada en `90-alcance.tex` y `90-aparato.tex`).

### `I4` — Salmo con numeración simple dentro de cita patrística (`Sal 11, 4`)
- **Ubicaciones:** `sections/30-comentario-detallado.tex:139`; `sections/synthesis/40-comentario.tex:62`
- **Texto actual:** En `bernard-epiph-1-2` (Sabbatismus): `el Señor tiene en el cielo su trono (Sal~11, 4)`.
- **Evidencia:** La cita corresponde al Salmo 11, 4 hebreo = **Salmo 10, 5** en la Vulgata (numeración empleada por san Bernardo en latín). Dejar `(Sal~11, 4)` sin su equivalente de la Vulgata incumple la regla de doble numeración sálmica en toda cita patrística.
- **Corrección concreta:** Sin alterar silenciosamente el texto de la traducción publicada, añadir el equivalente entre corchetes editoriales: `(Sal 11,4 [Vg. Sal 10, 5])` (o aclararlo inmediatamente tras la cita).

### `I5` — Siglas `PL` y `PG` usadas sin desplegar en su primera aparición en `main.tex`
- **Ubicaciones:** `sections/30-comentario-detallado.tex:14` (`PL 25`) y `sections/30-comentario-detallado.tex:20` (`PG 72`)
- **Evidencia:** En `main.tex`, `PL` y `PG` aparecen por primera vez sin desplegar en el comentario detallado y solo se despliegan al final del documento en `sections/95-referencias.tex:13`.
- **Corrección concreta:** Desplegar `\work{Patrologia Latina} [PL]~25` en `30-comentario-detallado.tex:14` y `\work{Patrologia Graeca} [PG]~72` en `30-comentario-detallado.tex:20` (o en la frase introductoria de `30-comentario-detallado.tex:8`).

### `I6` — Declaración incompleta del carácter no verificado (pista sin colación) de la Antífona de la Comunión
- **Ubicaciones:** `sections/20-textos-senalados.tex:118`; `sections/90-alcance.tex:12`; `sections/synthesis/90-aparato.tex:13`
- **Texto actual:** Mientras `20-textos-senalados.tex:12` declara honestamente respecto de la Antífona de entrada «al no haberse verificado directamente la redacción típica de esta antífona en el presente trabajo», `20-textos-senalados.tex:118` dice sobre la Antífona de la Comunión solo «el texto litúrgico oficial pertenece al \work{Misal Romano} (2018) y no ha sido reproducido aquí», y `90-alcance.tex:12` + `synthesis/90-aparato.tex:13` no indican que ninguna de las dos antífonas fue leída directamente en el Misal.
- **Corrección concreta:** Añadir en `20-textos-senalados.tex:118`, `90-alcance.tex:12` y `synthesis/90-aparato.tex:13` que tampoco el texto típico de `Vidimus stellam` (al igual que el de `Ecce advenit`) fue verificado directamente en un ejemplar del Misal.

### `I7` — Omisiones menores en la traducción y el registro de santo Tomás de Aquino (`ST III, q. 36`)
- **Ubicaciones:** `sections/30-comentario-detallado.tex:123, 126`; `sections/synthesis/40-comentario.tex:28`; `research/source-bindings.toml:670`
- **Evidencia en disco:**
  1. En `aquinas-st-3-36-7-8` (`30-comentario-detallado.tex:123` y `synthesis/40-comentario.tex:28`), el latín `tamen, solius stellae testimonio contenti, adoraverunt` se vierte «sin embargo, satisfechos con el testimonio de la estrella, lo adoraron», omitiendo **`solius`** («con el solo testimonio»).
  2. La última oración del bloque (`Puesto que buscaban a un Rey celeste...`) pertenece a `a. 8, ad 4`, donde santo Tomás introduce explícitamente `sicut Chrysostomus dicit, super Matth.` (Opus Imperfectum); al empalmarla tras `[\dots]` sin advertir la cita, se presenta como formulación exclusiva de Tomás.
  3. En `30-comentario-detallado.tex:126` se parafrasea `ST III, q. 36, a. 3, ad 2` («sin que ningún grande pueda ensoberbecerse ni ningún débil desesperar» = `ut nullus magnus superbiret, nullus infirmus desperaret`), pero `research/source-bindings.toml:670` solo enlaza `III.36.3.corpus` y omite `III.36.3.reply-2`.
- **Corrección concreta:** Restituir «con el solo testimonio de la estrella», señalar en la frase introductoria que `a. 8, ad 4` recoge el parecer atribuido a Crisóstomo, y añadir `"III.36.3.reply-2"` en `research/source-bindings.toml:670` (y `source-dispositions.toml:891`).

### `I8` — Afirmación crítica sin fuente enlazada sobre «los testigos griegos más antiguos» en `Mt 2, 11`
- **Ubicaciones:** `sections/20-textos-senalados.tex:102`; `research/scope.md:46`; `propers/verified.md:57`
- **Texto actual:** `leen \emph{eidon} («vieron al niño con María su madre»), en coincidencia con los testigos griegos más antiguos` (`20-textos-senalados.tex:102`).
- **Evidencia:** En `research/source-bindings.toml` solo están enlazados el texto griego bizantino de Robinson–Pierpont (`MAT.csv`) y el lema griego de san Juan Crisóstomo (Field 1839); no está enlazada ni inspeccionada ninguna edición crítica alejandrina (`SBLGNT`, `NA28`) que sustente la afirmación sobre «los testigos griegos más antiguos».
- **Corrección concreta:** O bien suprimir la cláusula no documentada «en coincidencia con los testigos griegos más antiguos» y ceñirse estrictamente a Robinson–Pierpont y al lema de Crisóstomo, o bien enlazar e inspeccionar `SBLGNT` (`Michael W. Holmes`, CC BY 4.0) con su crédito completo en referencias.

### `I9` — Cita bíblica entre comillas `«...»` que no coincide con Torres Amat (`Ef 3, 5`)
- **Ubicación:** `sections/70-comparacion.tex:19`
- **Texto actual:** `\item \textbf{El misterio «no conocido en otras generaciones» (\emph{Ef~3, 5}).}`
- **Evidencia:** En `20-textos-senalados.tex:72`, Torres Amat lee literalmente «en otras **edades** no fué conocido» (no «en otras generaciones»). A diferencia de `30-comentario-detallado.tex:12, 82` y `50-interpretacion-coherederos-naciones.tex:14` (donde los giros entre comillas traducen explícitamente una expresión latina o griega citada al lado), aquí no figura el latín `aliis generationibus` ni el griego `ἑτέραις γενεαῖς`.
- **Corrección concreta:** Citar literalmente a Torres Amat («en otras edades no fué conocido») o acompañar «no conocido en otras generaciones» con el original `\latin{aliis generationibus}`.

### `I10` — Omisión de las fuentes de cronología bíblica en `sections/synthesis/90-aparato.tex`
- **Ubicación:** `sections/synthesis/90-aparato.tex:21–23`
- **Evidencia:** `synthesis.tex` incluye en su página 2 la sección generada `generated/scriptural-date-location-page.tex` (`Fecha y lugar de los textos bíblicos`), cuyos datos proceden de *The Catholic Encyclopedia* (1908–1912), *Douay-Rheims* y las introducciones de la *New American Bible, Revised Edition* (USCCB). Mientras `sections/95-referencias.tex:15` acredita expresamente esas fuentes en el estudio amplio, `synthesis/90-aparato.tex` las omite por completo en el estudio conciso independiente.
- **Corrección concreta:** Añadir en `sections/synthesis/90-aparato.tex` la mención concisa de las fuentes que respaldan la tabla cronológica de la página 2 (con remisión al desarrollo completo en el estudio amplio, en coherencia con el pie de página de `scriptural-date-location-page.tex`).

### `I11` — `generation-metadata.tex` desactualizado (`unknown`) contradice `instance/manifest.md` y desactiva el preflight `section-references`
- **Ubicaciones:** `generation-metadata.tex:1` frente a `instance/manifest.md:5`
- **Evidencia:** `instance/manifest.md:5` declara producción «bajo el contrato de tres documentos `proper-study` v22», pero `generation-metadata.tex:1` contiene `\AIGenerationProvenance{unknown}{unknown}{unknown}{unknown}{unknown}{unknown}`. Como resultado directo, al ejecutar `tools/check-content-preflight` en las cuatro ediciones, la comprobación `section-references` quedó omitida (`not in scope: the leaf does not state proper-study v21 or later`).
- **Corrección concreta:** Registrar los metadatos de generación reales (o al menos la versión vigente del contrato según el flujo de producción correspondiente) para que `section-references` se ejecute efectivamente.

---

## 3. Hallazgos menores y pulido (`P1`–`P8`)

- **`P1` — Tipografía inconsistente de la raya (`—`) entre `main` y `synthesis`:** En `sections/30-comentario-detallado.tex` se usa la raya Unicode `—` pegada a la frase incidental según la norma española de la RAE, mientras `sections/synthesis/30-temas.tex:9, 13, 38` y `sections/synthesis/40-comentario.tex:9, 16, 25, 44, 65` emplean `---` con espacios internos (`---Isaías, los Magos...---`). Conviene unificar al uso español clásico (`—...—` sin espacio interior).
- **`P2` — Macro incorrecta para título de obra (`sections/30-comentario-detallado.tex:28`):** Escribe `\latin{Missale Romanum}` en lugar de `\work{Missale Romanum}`.
- **`P3` — Paréntesis anidados en `sections/10-apertura.tex:10`:** `\emph{Sal~72 (71) (numeración hebrea seguida de la de la Vulgata [Vg.])}` produce dos paréntesis consecutivos dentro de `\emph{...}`. Mejor: `\emph{Sal~72 (71)} (numeración hebrea seguida de la de la Vulgata [Vg.])`.
- **`P4` — Pequeños retoques de espaciado dentro de traducciones publicadas de Sabbatismus:** En `sections/30-comentario-detallado.tex:139, 177` y `sections/synthesis/40-comentario.tex:62`, el bloque introduce un espacio tras la coma (`Sal~11, 4` y `Rom~8, 10`) donde el EPUB de Sabbatismus imprime `(Sal 11,4)` y `(Rom 8,10)`. Conviene respetar la puntuación literal del testigo publicado (añadiendo `[Vg. Sal 10, 5]` fuera o entre corchetes editoriales según `I4`).
- **`P5` — Nota omitida sobre `Is 60, 5` en Torres Amat y sigla `TEI` sin desplegar:** `propers/verified.md:54` documenta acertadamente la expansión de Torres Amat «de naciones de la otra parte» en `Is 60, 5`, pero `sections/20-textos-senalados.tex:45` no la menciona en su nota textual. Además, la sigla `TEI` aparece sin desplegar en `sections/95-referencias.tex:11` y `sections/synthesis/90-aparato.tex:21` (*Text Encoding Initiative* [TEI]).
- **`P6` — Rigidez leve de tono administrativo sobre `IGMR, n. 346`:** La frase «queda fuera de las normas verificadas para esta edición» (`sections/80-resolucion-liturgica.tex:8`, `90-alcance.tex:12`, `synthesis/90-aparato.tex:11`) suena levemente a informe técnico; resulta más natural decir «no se consigna aquí el color de las vestiduras al no haberse consultado el texto íntegro de IGMR, n.~346».
- **`P7` — Pulido pastoral mínimo en `sections/homily/10-homilia.tex`:** La homilía está muy bien lograda en su conjunto; tres retoques suaves mejorarían aún más su cadencia oral: (a) en la línea 8, «Hermanos y hermanas, queridos amigos en el Señor:» puede simplificarse a un saludo más clásico («Queridos hermanos y hermanas:»); (b) en la línea 12, «una estampa invernal» resulta levemente efectista frente al tono sobrio del resto; (c) en la línea 22, «todos los reyes de la tierra se postrarán ante Él y todas las naciones le servirán» es lícito en estilo indirecto sin comillas, pero emplear «le rendirán homenaje» aleja todavía más la cadencia del salterio moderno protegido.
- **`P8` — Higiene menor en registros internos:** `research/production-review.md:13` indica `todo párrafo ≤ 106 palabras` en `synthesis/30-temas.tex`, cuando el párrafo más largo tiene **108 palabras** (sigue holgadamente bajo el tope de 120 palabras). Asimismo, conviene anotar en `instance/manifest.md:20` que, si bien el nombre oficial es *Conferencia del Episcopado Mexicano* (CEM), el aviso literal de derechos de autor publicado por la USCCB (`liturgical-spanish-us-rights-v1.toml:77, 168`) imprime *Conferencia Episcopal Mexicana*.

---

## 4. Matriz de verificación por eje de auditoría

| Eje de auditoría | Resultado | Aspectos verificados y limpios | Hallazgos abiertos |
| :--- | :---: | :--- | :--- |
| **1. Derechos, latín Mame 1922 y textos retenidos** | Parcial | Cuerpos latinos de las 3 oraciones idénticos a Mame 1922 y al propietario compartido; cero ecos del *Misal Romano* (2018), *Leccionario*, ICEL, CCD o Credo; cero traducciones de oraciones entre `«...»`; Wilson 1915/1894 verificados; rango NUALC Parte I n. 2, `IGMR` (cero `Ordenación`), `IGMR 346` retenido, JSON de `calendar-days` literal, `lectionary-20-955a7bb3` real, 12/12 IDs de variantes 1:1. | `B1`, `B2`, `I1`, `I6` |
| **2. Fidelidad a fuentes primarias y traducción directa** | Parcial | 7/7 bloques de Torres Amat literales; 6/6 de Sabbatismus fieles; cero mediación inglesa en citas; cero OCR DjVuTXT citado como testigo; cero estados `verified` inflados; cero fechas bíblicas redactadas fuera de `chronology.toml`; cero alucinaciones patrísticas (Jerónimo `Mal 3, 1`, Cirilo `Mal 3, 1`, León, Crisóstomo `PG 57`, Jerónimo `Is 60`/`Ef 3`, Tomás `a. 8 ad 3`, Gregorio Wikisource, Schuster, `Mt 2, 11` `εἶδον`). | `B3`, `I7`, `I8`, `I9`, `P4`, `P5` |
| **3. Licencias, atribuciones y aparato de referencias** | Insuficiente | `Sabbatismus` (URLs verificadas y CC BY-SA 4.0), `Swete First1KGreek` (`ed91552c`, Harvard/Leipzig/DDD), `Jerome In Eph.` (`and project staff`), `Wikisource Mizardellorsa` (CC BY-SA 3.0) y `CC0 1.0` presentes; `\section*{Referencias}` sin numerar en las 3 ediciones. | `B5`, `B6`, `I10`, `I11` |
| **4. Español posconciliar `es-US` y voz editorial** | Parcial | Cero *vosotros*/*vuestro*/*os* en prosa propia y traducciones propias; cero `poscomunión`/`secreta`/`introito`/`epístola` en prosa `.tex`; cero rutas de sistema, `carril`, `hoja`, `pórtico`, `teje`, `nudo`, `itinerario`, `clave`, `horizonte`, `espejo`. | `B4`, `I2`, `I3`, `I4`, `I5`, `P1`, `P2`, `P3`, `P6` |
| **5. Artesanía del estudio conciso y de la homilía** | Sólido | `synthesis`: p. 1 inventario/4 sentidos, p. 2 cronología, pp. 3–4 temas (máx. 108 pal./párrafo, ≤ 2 párrafos seguidos, sigue el movimiento de la Misa), p. 5+ comentario genuinamente entretejido por 4 preguntas (10 pp.). `homily`: 1,575 palabras exactas, trato cálido en *ustedes* (5 veces), 4 santos nombrados en voz alta, cero imperativos de ambón, cero preguntas-respuesta retóricas, cero listas demográficas, cero presuposición de Comunión en la mano, cero citas modernas entre `«...»`. | `I3`, `P7`, `P8` |
