# Revisión fría independiente — La Natividad del Señor: Misa de la aurora (`PC-S05-ABC-DAWN`)

- **Hoja auditada:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s05-nativity-of-the-lord-abc-dawn`
- **Alcance inspeccionado en disco:** las tres ediciones completas (`main.tex` y `sections/10–95`, `synthesis.tex` y `sections/synthesis/10–90`, `homily.tex` y `sections/homily/10–90`), `publication.toml`, `proper-components.toml`, `web-edition.toml`, `generation-metadata.tex`, `instance/manifest.md`, `propers/verified.md`, `research/{context,scope,interpretations,production-review}.md`, `research/{source-bindings,source-dispositions,renderings,review-dependencies,chronology-inputs}.toml`, el propietario compartido (`propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md`), `tools/tpt calendar-days`, `tools/check-proper-components --phase content`, y verificación directa en `src/sources/` de Torres Amat, *Lux fulgebit* (Pustet 1862), todos los pasajes patrísticos/doctorales en griego, latín y español, y los metadatos de licencia de los 86 enlaces.
- **Límite explícito de esta revisión:** no se recompilaron PDF ni se inspeccionaron capturas visuales de páginas ni el HTML renderizado; la paginación física de `synthesis` se verificó a partir del código TeX y de los marcadores `zref` registrados en `research/production-review.md`. Tampoco se modificó ningún archivo fuente.
- **Veredicto:** **RECHAZADO PARA PUBLICACIÓN HASTA CORREGIR BLOQUEANTES** (**7 bloqueantes [`B1`–`B7`]**, **6 importantes [`I1`–`I6`]**, **6 menores/pulido [`P1`–`P6`]**).

---

## Resumen de áreas verificadas y aprobadas

Antes de detallar los hallazgos, constan como **verificados y conformes** en disco los siguientes controles sustantivos:

1. **Derechos litúrgicos y textos retenidos:** únicamente la antífona de entrada (*Lux fulgebit hodie super nos*, Pustet 1862, pp. 17–18, SHA-256 `255f1c4d...7ce5`) imprime un cuerpo latino propio, coincidiendo exactamente con el TSV verificado en `src/sources/calendars/postconciliar/propers.yaml`. Hay **cero reconstrucción, paráfrasis o eco** del *Misal Romano* (2018), de ICEL, del *Leccionario* mexicano o de Wilson (1915/1894) en la Colecta (*Da, quaesumus, omnipotens Deus*), Ofrendas (*Munera nostra, quaesumus, Domine*), Prefacios I–III, *Communicantes* propio, Antífona abreviada de la Comunión (*Exsulta, filia Sion*, nítidamente distinguida de `Zac 9, 9`), Oración después de la Comunión (*Da nobis, Domine, Filii tui nativitatem*) y Bendición solemne n. 2.
2. **Calendario, salvedad del salmo y frontera fuera de línea:** la salida JSON de `tools/tpt calendar-days day --calendar postconciliar --date 2026-12-25 --format json` (`ranked = false`, `appointed = null`, `year = 2027`, `lectionary.sunday = "B"`, `lectionary.weekday = "I"`, `candidates = ["nativity", "nativity-lord"]`) coincide con `instance/manifest.md`; las tres ediciones incluyen la salvedad sobre los salmos del *Leccionario* mexicano, el enlace en español `https://bible.usccb.org/es/bible/lecturas/122526.cfm` y el límite de verificación directa. `tools/check-proper-components --phase content` devuelve salida `0`.
3. **Bloques bíblicos de Torres Amat y ausencia de mediación inglesa:** los 8 bloques `spanishwitness` (21 versículos) de `sections/20-textos-senalados.tex` coinciden **al pie de la letra** con los TSV en `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/`. Ningún Padre ni Doctor fue traducido desde el inglés (se excluye Payne Smith para Cirilo sobre Lucas y se utilizan los fragmentos griegos de PG 72). Las citas en bloque de san León Magno (*Sermón XXVI*) y san Bernardo (*Sermón I en la Natividad*) coinciden literalmente con los textos españoles de Sabbatismus.
4. **Lengua posconciliar (`es-US`), siglas y numeración de salmos:** cero formas de *vosotros/vuestro/os* en prosa redactada y traducciones propias (solo el imperativo bíblico histórico *«Alegraos»* dentro del bloque de Torres Amat `Sal 96, 12`); cero léxico de 1962 (`poscomunión`, `secreta`, `introito`, `epístola` por Segunda lectura); numeración doble en todas las citas de salmos (`Sal 96 (97)`, `Sal 92 (93)`, `Sal 98 (99)`); desarrollo en primera mención de todas las siglas principales (`USCCB`, `CEM`, `CEPL`, `IGMR`, `OLM`, `NUALC`, `PL`, `PG`, `CSEL`, `ST`, `SBLGNT`, `LXX`) de manera independiente en `main`, `synthesis` y `homily`.
5. **Estructura de `synthesis` y base estructural de `homily`:** `synthesis/30-temas.tex` mantiene todos los párrafos de prosa en 57–84 palabras (≤ 120) con un máximo de 2 párrafos consecutivos; `synthesis/40-comentario.tex` intercala genuinamente las tres interpretaciones en cuatro cuestiones compartidas; `homily/10-homilia.tex` cuenta exactamente **1,579 palabras habladas** (idéntico a `homily/90-nota.tex`), sin imperativos de atril (`Escuchen`, `Miren`, `Fíjense`, `Piensen`), sin esquema numerado (`Primero... Segundo...`) y sin citas bíblicas modernas en `«...»`. Las salvaguardas sobre Teodoreto de Ciro (553), Ambrosiáster y Ruperto de Deutz (sin transferir `Is 61` ni la estación de santa Anastasia) constan correctamente.

---

## Hallazgos bloqueantes (`B1`–`B7`)

### `B1` — Exégesis inexistente atribuida a san Cirilo de Alejandría sobre los títulos de `Is 9, 6`

- **Ubicaciones:**
  - `sections/30-comentario-detallado.tex:12`
  - `research/scope.md:15`
  - `research/source-bindings.toml:194-201`
  - `research/source-dispositions.toml:245-250`
- **Cita del estudio (`sections/30-comentario-detallado.tex:12`):**
  > «San Cirilo de Alejandría, en el libro I, tomo 5 de su *Commentarius in Isaiam* (PG 70) [...] y al exponer los títulos de *Is 9, 6*, enseña que solo el Verbo encarnado reúne en una sola persona la pequeñez del Niño nacido para nosotros y la majestad del Dios fuerte y Príncipe de la paz.»
- **Verificación directa en disco (`passage.cyril-of-alexandria.commentarius-in-isaiam.2026-sophia-scriptura-pg70-greek.1-5-21`):**
  El pasaje griego enlazado expone **únicamente** `Ὅτι παιδίον ἐγεννήθη ἡμῖν, υἱὸς καὶ ἐδόθη ἡμῖν` (contra el docetismo maniqueo, afirmando el nacimiento real en la carne del Hijo dado por el Padre) y `τὴν ἀρχὴν αὐτοῦ ἐπὶ τοῦ ὤμου αὐτοῦ` (interpretada como la cruz llevada sobre el hombro y como el brazo del Padre). Más aún, Cirilo comenta la **Septuaginta** (`Μεγάλης βουλῆς ἄγγελος`, tratada en la unidad siguiente `1-5-22`, que ni siquiera está enlazada), cuyo texto griego **no contiene** los títulos hebreos/Vulgata «Dios fuerte» ni «Príncipe de la paz». La afirmación atribuida a Cirilo en `30-comentario-detallado.tex:12` está fabricada.
- **Corrección concreta:**
  Reescribir la cláusula sobre `Is 9, 6` en `sections/30-comentario-detallado.tex:12`, `research/scope.md:15`, `research/source-bindings.toml:201` y `research/source-dispositions.toml:250` para reflejar lo que Cirilo dice efectivamente en `1-5-21`: que el Hijo coeterno del Padre nació verdaderamente como Niño en la carne (refutando la ilusión doceta) y recibió «el principado sobre su hombro», signo de la cruz con que destruye la muerte y reina con la fuerza del Padre. (Si se desea citar además `Μεγάλης βουλῆς ἄγγελος`, enlazar e inspeccionar `1-5-22` antes de mencionarlo.)

### `B2` — Contradicción interna del texto latino impreso de *Lux fulgebit* (atribución falsa de «Dios fuerte»)

- **Ubicaciones:**
  - `sections/10-apertura.tex:15`
  - `sections/40-interpretacion-luz-rey-manso.tex:8`
  - `sections/synthesis/40-comentario.tex:9`
- **Citas en conflicto:**
  - `sections/20-textos-senalados.tex:11,14` advierte con exactitud que la antífona omite «Consejero» y «Fuerte» e imprime el latín verificado:
    `Lux fulgebit hodie super nos, quia natus est nobis Dominus; et vocabitur admirabilis, Deus, Princeps pacis, Pater futuri saeculi: cuius regni non erit finis.` (NO contiene `Fortis`.)
  - Sin embargo, tres pasajes afirman lo contrario:
    - `sections/10-apertura.tex:15`: «Proclama la luz que resplandece hoy sobre nosotros porque nos ha nacido el Señor, **Dios fuerte** y Príncipe de la paz cuyo reino no tendrá fin».
    - `sections/40-interpretacion-luz-rey-manso.tex:8`: «la liturgia identifica al recién nacido con el **«Dios fuerte»** y «Príncipe de la paz»».
    - `sections/synthesis/40-comentario.tex:9`: «La antífona de entrada (*Lux fulgebit hodie super nos*...) saluda al **«Dios fuerte»** cuyo reino no tendrá fin».
- **Corrección concreta:**
  Sustituir «Dios fuerte» por los títulos realmente presentes en *Lux fulgebit* («Admirable, Dios, Príncipe de la paz, Padre del siglo venidero»):
  - En `sections/10-apertura.tex:15`: «...porque nos ha nacido el Señor, llamado Admirable, Dios, Príncipe de la paz y Padre del siglo venidero, cuyo reino no tendrá fin».
  - En `sections/40-interpretacion-luz-rey-manso.tex:8`: «...la antífona saluda al recién nacido como Admirable, Dios, Príncipe de la paz y Padre del siglo venidero (mientras el texto completo de *Is 9, 6* en la *Vulgata* añade también los títulos de Consejero y Fuerte)».
  - En `sections/synthesis/40-comentario.tex:9`: «...saluda al Señor recién nacido como Admirable, Dios y Príncipe de la paz cuyo reino no tendrá fin».

### `B3` — Omisión de licencia obligatoria CC BY-SA 4.0 y atribuciones incompletas en las tres listas de referencias

- **Ubicaciones:**
  - `sections/95-referencias.tex:7,9,11`
  - `sections/synthesis/90-aparato.tex:11-12`
  - `sections/homily/90-nota.tex:15-16`
  - `research/scope.md:36-38`
- **Evidencia en disco:**
  1. **Swete / Septuaginta (`First1KGreek`, CC BY-SA 4.0 — omisión total):** los tres artefactos enlazados (`artifact.swete.old-testament-in-greek.first1kgreek-tei-ed91552c.verse-text-tlg0527.{tlg048,tlg027,tlg046}`) tienen `rights_status = "licensed"` y **`license = "CC-BY-SA-4.0"`** (*Open Greek and Latin / First Thousand Years of Greek*, commit `ed91552c`, captura de Digital Divide Data financiada por Harvard College Library y la Universidad de Leipzig; confirmado en `THIRD_PARTY.md:46-56`). Ninguna de las tres listas de referencias (`95-referencias.tex:7`, `synthesis/90-aparato.tex:11`, `homily/90-nota.tex:15`) ni `research/scope.md:36-38` menciona First1KGreek, Open Greek and Latin, la URL del repositorio ni la licencia **CC BY-SA 4.0**.
  2. **SBLGNT v1.2 (CC BY 4.0 — falta el editor):** las tres listas (`95-referencias.tex:7`, `synthesis/90-aparato.tex:11`, `homily/90-nota.tex:15`) omiten el crédito del editor **Michael W. Holmes** exigido por la atribución estándar de SBLGNT (`THIRD_PARTY.md`).
  3. **San Jerónimo, *Commentarii in Zachariam* (PL 25, CC BY-SA 4.0 — falta crédito de corpus base):** `artifact.jerome.commentarii-in-zachariam.2026-sophia-scriptura-pl25-latin.complete-normalized-37233f2a` declara atribución ascendente `University of Leipzig / Open Greek and Latin PL digital corpus, delivered through Sophia Scriptura`, ausente en las tres listas.
  4. **URLs omitidas en notas de edición:** `sections/homily/90-nota.tex:16` omite las URLs de `sophiascriptura.com` para san Jerónimo (*In Isaiam*, *In Zachariam*), Ambrosiáster, san Atanasio, san Cirilo, san Gregorio de Nisa y Teodoreto de Ciro; `sections/synthesis/90-aparato.tex:12` omite la URL de `sophiascriptura.com` para Teodoreto (`PG 80`).
- **Corrección concreta:**
  - Añadir en `95-referencias.tex:7`, `synthesis/90-aparato.tex:11`, `homily/90-nota.tex:15` y `research/scope.md:36` la atribución completa de Swete: `Henry Barclay Swete (ed.), The Old Testament in Greek according to the Septuagint (edición digital TEI de Open Greek and Latin / First Thousand Years of Greek, Digital Divide Data para Harvard College Library y la Universidad de Leipzig, revisión ed91552c en https://github.com/OpenGreekAndLatin/First1KGreek, licencia CC BY-SA 4.0)`.
  - Incluir `ed. Michael W. Holmes` en la cita de `SBLGNT v1.2` en las tres listas.
  - Añadir `corpus digital PL de Open Greek and Latin / Universidad de Leipzig vía Sophia Scriptura` en la entrada de san Jerónimo *In Zachariam* (PL 25) en las tres listas.
  - Restituir las URLs faltantes de `sophiascriptura.com` en `sections/homily/90-nota.tex:16` y `sections/synthesis/90-aparato.tex:12`.

### `B4` — Afirmación fabricada de colación facsímil verificada para Torres Amat

- **Ubicaciones:**
  - `research/source-bindings.toml:50-66`
  - `research/source-dispositions.toml:55-76`
  - `propers/verified.md:62`
- **Citas en los registros de auditoría:**
  - `research/source-bindings.toml:52,57`: enlaza `scan-collation-f5fb50f1` a `["Is.9.2", "Is.9.6", "Is.62.11-12", "Ps.96.1-12", "Tit.3.4-7", "Luke.2.14-20", "Zach.9.9"]` y afirma: *«confirma el achatamiento de cursivas explicativas en la transcripción plana y **ausencia de discrepancias en las perícopas de la Misa de la aurora**»*.
  - `research/source-bindings.toml:61,66`: enlaza `scan-corrections-26102476` a los mismos siete lugares y afirma: *«**cero erratas registradas en Is 9 y 62, Sal 96, Tit 3, Lc 1-2 y Zac 9**»*.
- **Verificación directa en disco:**
  Los archivos `scan-collation.tsv` y `scan-corrections.tsv` en `src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon/artifacts/` contienen **cero filas** para cualquiera de las siete perícopas de la Misa de la aurora (solo cubren 191 versículos de Adviento I–II Año B y 5 capítulos de fronteras de versificación). Presentar la ausencia de cobertura como colación facsímil aprobada viola la disciplina de evidencia de `guidance/editorial.md`.
- **Corrección concreta:**
  Retirar de `source-bindings.toml`, `source-dispositions.toml` y `propers/verified.md` los loci falsos y la afirmación de «ausencia de discrepancias» / «cero erratas verificadas» en estas perícopas. Registrar honestamente que los siete pasajes se tomaron de los TSV de transcripción digital CC0 de Emendatio (con verificación de sentido contra la *Vulgata* y los textos griegos), y que no han sido todavía colacionados contra los facsímiles de 1883–1884 (o bien ejecutar una colación facsímil real contra los escaneos antes de declararla verificada).

### `B5` — Cuatro errores verificables de sermón, volumen, sección o columna en fuentes primarias

1. **San Bernardo de Claraval — sermón equivocado y cita inexacta (`sections/50-interpretacion-bondad-bautismo.tex:14`):**
   - El texto afirma: *«Cuanto más pequeño se hizo Cristo en la carne, dice Bernardo **en el mismo sermón** [Sermón I en la Natividad del Señor], tanto más grande se mostró en su bondad.»*
   - En disco (`bernard-of-clairvaux/sermones-de-tempore/editions/2026-sabbatismus-es/artifacts/spanish-3f8a92f0/source.txt`), el *Sermón I en la Natividad del Señor* ocupa las líneas 94–98. La frase citada aparece en la **línea 147**, perteneciente al ***Sermón I en la Epifanía del Señor*, §2** (cuyo inicio en la línea 146 comenta `Tit 3, 4` y cuya línea 150 identifica expresamente la fiesta: *«Pues hoy vinieron los Magos de Oriente...»*), y el español literal dice ***«en la humanidad»***, no *«en la carne»* (*«Pues cuanto más pequeño se hizo en la humanidad, tanto más grande se mostró en la bondad»*). Además, el *Sermón I en la Epifanía* ni siquiera está enlazado ni listado en `95-referencias.tex` ni en `source-bindings.toml`.
   - **Corrección:** corregir la atribución a *Sermón I en la Epifanía del Señor* (§2) y sustituir «en la carne» por «en la humanidad» (añadiendo su locus en `source-bindings.toml` y `95-referencias.tex`), o bien sustituir la oración por una frase tomada efectivamente de *Sermón I en la Natividad*, §§1–2 (líneas 94–95).
2. **San Cirilo de Alejandría, *In XII Prophetas Minores* sobre `Zac 9, 9` — volumen `PG 71` erróneo (`sections/30-comentario-detallado.tex:220,222`, `sections/95-referencias.tex:9`, `sections/synthesis/40-comentario.tex:77`, `sections/synthesis/90-aparato.tex:12`, `research/renderings.toml:146-147`, `research/scope.md:21,37`):**
   - Todas esas ubicaciones citan `PG 71`.
   - En disco (`passage.cyril-of-alexandria.commentarius-in-xii-prophetas-minores.2026-sophia-scriptura-pg71-72-greek.11-9-9.toml`), el comentario sobre Zacarías está en **`PG 72, col. 143`** (`PG 71` termina en Habacuc).
   - **Corrección:** cambiar `PG 71` por **`PG 72`** (o `PG 72, col. 143`) en las seis ubicaciones.
3. **San León Magno, *Sermón XXIV* — sección `§1` errónea (`sections/50-interpretacion-bondad-bautismo.tex:8`, `sections/95-referencias.tex:9`, `research/source-bindings.toml:421`, `research/source-dispositions.toml:555`):**
   - Atribuye *«Cristo se hizo carne nuestra naciendo para que nosotros nos hiciéramos cuerpo suyo renaciendo»* al `Sermón XXIV (§1)` / `24.1`.
   - En disco (`leo-the-great/sermones/editions/2026-sabbatismus-spanish/artifacts/spanish-paragraphs-b065e794/source.txt`, línea 91), esa enseñanza se encuentra en **`Sermón XXIV, §5`** (`24.5`), no en el §1.
   - **Corrección:** cambiar `§1` / `24.1` por **`§5`** / `24.5` en los cuatro archivos.
4. **Ruperto de Deutz, *De divinis officiis* III, 21 — columna `PL 170, col. 82` errónea (`sections/30-comentario-detallado.tex:226,228`, `sections/95-referencias.tex:11`, `research/renderings.toml:336`, `research/scope.md:15`, `research/source-bindings.toml:466`, `research/source-dispositions.toml:631`):**
   - Cita el bloque de *Exsulta, filia Sion* en `PL 170, col. 82` y el capítulo en `cols. 80--82` / `81--82`.
   - En disco (`artifact.rupert-of-deutz.de-divinis-officiis.latin-migne-pl-170.ia-djvu-ocr-2e2ca850`), `CAPUT XXI` abarca **`cols. 80--81`** y el pasaje `Et quia primus paries...` se encuentra en **`col. 81`** (`col. 82` pertenece ya a `CAPUT XXII`).
   - **Corrección:** corregir a `PL 170, col. 81` en `30-comentario-detallado.tex:228` y a `cols. 80--81` en las demás referencias.

### `B6` — Errores sustantivos de traducción directa en citas en bloque (`spanishwitness`) y citas inexactas de Torres Amat

1. **San Cirilo de Alejandría (`cyril-is-62-11-12`, `sections/30-comentario-detallado.tex:37`):**
   - El bloque imprime: *«Mas el Salvador del universo, por ser Dios, **viene trayendo consigo su propio galardón**.»*
   - El griego de `5-5-16.toml` lee en ese punto: `Ὁ δὲ τῶν ὅλων Σωτὴρ, ἅτε δὴ Θεὸς ὢν, ἔχει τὸ δύνασθαι διδόναι μισθοὺς` («tiene el poder de dar recompensas»). La cláusula *«viene trayendo consigo su propio galardón»* corresponde al lema bíblico citado dos frases más adelante (`Ἤξει τοίνυν, φησίν, ἔχων τὸν ἑαυτοῦ μισθόν`).
   - **Corrección:** traducir literalmente `«Mas el Salvador del universo, por ser Dios, tiene el poder de otorgar recompensas»` (y, si se desea incluir la frase posterior, unirla con `[\dots]`).
2. **San Jerónimo (`jerome-is-62-11-12`, `sections/30-comentario-detallado.tex:31`):**
   - El bloque imprime: *«como había sido llamada antes, sea entre los judíos o entre los gentiles a causa de la idolatría»*.
   - El latín de `17-62-10.toml` distingue dos causas distintas: `vel in Judaeis, propter negationem [OCR: negotia ionem], vel in gentibus, propter idololatriam` (entre los judíos por su negación/rechazo; entre los gentiles por la idolatría). Al omitir `propter negationem`, la traducción atribuye incorrectamente la idolatría a ambos.
   - **Corrección:** restituir ambas causas: *«sea entre los judíos por su negación, sea entre los gentiles a causa de la idolatría»* (o señalar en nota la ligera corrupción OCR del testigo latino de PL 24).
3. **San Beda el Venerable (`bede-hom-6-aurora`, `sections/30-comentario-detallado.tex:167` y `sections/synthesis/40-comentario.tex:80`):**
   - Ambos bloques traducen `sollicita cordis et corporis castigatione` (`PL 94, col. 36`) como *«con solícita **pureza** de corazón y de cuerpo»*, confundiendo *castigatio* («disciplina», «mortificación», «corrección ascética») con *castitas*.
   - **Corrección:** traducir *«con solícita disciplina [o mortificación] de corazón y de cuerpo»*.
4. **San Juan Crisóstomo (`chrysostom-tit-5`, `sections/30-comentario-detallado.tex:99`, `sections/50-interpretacion-bondad-bautismo.tex:12`, `sections/synthesis/30-temas.tex:25`, `sections/synthesis/40-comentario.tex:38`, `sections/homily/10-homilia.tex:22`):**
   - Las cinco ubicaciones traducen `ἄνωθεν ἀνίστησι ... ἄνωθεν κατεσκεύασε ... ἄνωθεν ἐποίησε καινούς` (`PG 62`) como *«la levanta y la renueva **desde lo alto** ... nos construyó de nuevo **desde arriba** ... nos hizo nuevos **desde arriba**»*. En el símil arquitectónico de la casa derribada hasta los cimientos (`ἐκ βάθρων ἀνασπάσας`), el adverbio `ἄνωθεν` significa aquí **«de nuevo / desde el principio»** (sentido iterativo y de origen, paralelo a `πάλιν` y `παλιγγενεσία`), no una construcción espacial *desde el techo hacia abajo* (imagen físicamente absurda en español).
   - **Corrección:** traducir `ἄνωθεν` como *«desde el principio»* / *«enteramente de nuevo»* (p. ej., *«derribándola hasta los cimientos, la levanta y la renueva desde el principio, así obró Él también: no nos reparó, sino que nos rehízo por completo de nuevo. Eso significa "y renovación del Espíritu Santo": nos hizo nuevos desde el principio»*) en los cinco pasajes.
5. **San Gregorio Magno (`gregory-hom-8-1-manger`, `sections/30-comentario-detallado.tex:177` y `sections/synthesis/40-comentario.tex:74`):**
   - Traduce `aeternae intelligentiae` (`PL 76`) como *«la **sabiduría** eterna»* en lugar de *«la inteligencia eterna»* / *«el entendimiento eterno»*.
   - **Corrección:** usar *«del alimento de la inteligencia eterna»* (o emplear la traducción española publicada ya registrada en `src/sources/`, véase `I4`).
6. **Citas en línea inexactas de Félix Torres Amat (`sections/30-comentario-detallado.tex:10,26`):**
   - Línea 10 cita entre comillas `«tiene sobre sus hombros el principado, ó la divisa del rey»`; el TSV de Torres Amat (`Is 9, 6`, correctamente impreso en `20-textos-senalados.tex:18`) lee **`lleva`**, no `tiene`.
   - Línea 26 cita `«su galardón para sus siervos»`; el texto de Torres Amat (`Is 62, 11`) lee `trae consigo su galardon, y tiene delante de sí la recompensa para sus siervos` (la aclaración «para sus siervos» modifica «la recompensa», no «su galardón»).
   - **Corrección:** cambiar `tiene` por `lleva` en la línea 10, y `«su galardón para sus siervos»` por `«la recompensa para sus siervos»` en la línea 26.

### `B7` — Suposición de Comunión en la mano y error numérico factual en la homilía hablada

- **Ubicaciones:**
  - `sections/homily/10-homilia.tex:32`
  - `sections/homily/10-homilia.tex:14`
- **Citas:**
  1. **Línea 32 (Comunión en la mano):**
     > «El mismo Señor que los pastores contemplaron envuelto en pañales viene hoy manso y humilde **a nuestras manos** y a nuestro corazón, sin armas ni reproches...»
     La homilía parroquial no debe dar por sentada la Comunión en la mano, pues los fieles pueden recibir legítimamente la Sagrada Comunión en la boca o en la mano.
  2. **Línea 14 (error factual de conteo en voz alta):**
     > «San Agustín de Hipona responde a esa inquietud con **cinco palabras** que bastarían para iluminar toda nuestra Navidad. Al comentar el salmo de hoy, se pregunta si alguien despreciará al Rey de reyes por haber aparecido tan humilde y pequeño, y contesta de inmediato: **es misericordia, no impotencia**.»
     Tanto la frase española pronunciada (*es misericordia, no impotencia*) como el original latino de san Agustín (*Misericordia est, non impotentia*, *Enarr. in Ps.* 96, §4) tienen **cuatro palabras**, no cinco.
- **Corrección concreta:**
  - En `sections/homily/10-homilia.tex:32`, sustituir *«a nuestras manos y a nuestro corazón»* por una formulación litúrgicamente neutral: *«viene hoy manso y humilde a nuestro encuentro y a nuestro corazón»* (o *«viene hoy manso y humilde para entregarse a nosotros en el Sacramento»*).
  - En `sections/homily/10-homilia.tex:14`, cambiar *«con cinco palabras»* por ***«con cuatro palabras»*** (o *«con una frase breve»*).

---

## Hallazgos importantes (`I1`–`I6`)

### `I1` — Autonarración del proceso editorial, etiquetas internas de rango y maquinaria de derechos en la prosa lectora

- **Ubicaciones:**
  - Autodescargo de «síntesis editorial»: `sections/40-interpretacion-luz-rey-manso.tex:6`, `sections/50-interpretacion-bondad-bautismo.tex:6`, `sections/60-interpretacion-pastores-maria.tex:6`.
  - Etiquetas internas de rango en prosa y referencias: `sections/30-comentario-detallado.tex:78,108,120,226`, `sections/40-interpretacion-luz-rey-manso.tex:16`, `sections/50-interpretacion-bondad-bautismo.tex:14,16`, `sections/60-interpretacion-pastores-maria.tex:16`, `sections/synthesis/40-comentario.tex:25`, `sections/synthesis/90-aparato.tex:6`, `sections/95-referencias.tex:11`.
  - Jerga interna de repositorio y recitaciones repetitivas de derechos en prosa interpretativa: `sections/90-alcance.tex:25` (*«el propietario compartido del Misal»*), `sections/30-comentario-detallado.tex:8`, `sections/synthesis/40-comentario.tex:9,69` (*«pista bíblica»*, *«respetando estrictamente que las redacciones modernas... permanecen retenidas por derechos de autor»*), `sections/60-interpretacion-pastores-maria.tex:20,22` (repetición mecánica de «retenida/retenidos» en cada oración mencionada).
- **Problema:**
  `guidance/editorial.md` (§ «State the finding, not the process that produced it») y `guidance/liturgy/propers-three-documents.md` (§ «The formulary is a compilation») prohíben expresamente rotular «la síntesis del editor» o insertar descargos de compilación en la prosa dirigida al lector («la distinción vive en los registros», no en párrafos metadiscursivos al comienzo de cada vía), así como exponer en el cuerpo del texto etiquetas internas del flujo (`testigo secundario no portador`, `apoyo secundario no portador`, `propietario compartido`).
- **Corrección concreta:**
  - Eliminar los párrafos de autodescargo editorial de `40-interpretacion:6`, `50-interpretacion:6` y `60-interpretacion:6`; dejar que la prosa distinga con naturalidad lo que afirma cada Padre en su comentario sin anunciar «es obra de síntesis editorial» ni enumerar «las doce piezas del propio posconciliar».
  - Retirar las etiquetas `testigo secundario [no portador]` / `apoyo secundario no portador` / `testigos complementarios no portadores` de la prosa de `30`, `40`, `50`, `60`, `95` y `synthesis/40,90`; presentar a Ambrosiáster, Cornelio a Lápide, Ruperto de Deutz y Teodoreto con sus descripciones históricas naturales (conservando la salvedad doctrinal concisa de Teodoreto en `30`, `90-alcance` y `synthesis/90`).
  - Reemplazar `propietario compartido del Misal` (`90-alcance.tex:25`) y `registro compartido del Misal` por redacción natural para el lector (p. ej., «el estudio común de las cuatro Misas de la Natividad»), y concentrar los avisos de textos retenidos en `20-textos-senalados.tex`, `90-alcance.tex` y `synthesis/90-aparato.tex` en lugar de repetir «retenida/retenidos por derechos de autor» dentro de `60-interpretacion` y `synthesis/40-comentario:69`.

### `I2` — Clichés prohibidos de IA y metáforas sintéticas en español (`guidance/editorial.md`, `review-es.md`)

- **Ubicaciones y citas exactas:**
  - `sections/50-interpretacion-bondad-bautismo.tex:14`: `en una distinción luminosa` (**explícitamente prohibida al pie de la letra** en `workflows/fragments/proper-study/review-es.md`).
  - `sections/30-comentario-detallado.tex:18`: `concluye el pórtico de la celebración` (**cliché `pórtico` explícitamente prohibido**).
  - `sections/10-apertura.tex:6` y `sections/synthesis/40-comentario.tex:51`: `entrelazando` / `cómo se entrelazan` (**cliché `entrelazar` prohibido**).
  - Metáforas y giros sintéticos adicionales: `Desde el primer compás` (`sections/40-interpretacion-luz-rey-manso.tex:8`), `sitúa el centro de gravedad` y `desconcierta a menudo al oyente desprevenido` (`sections/50-interpretacion-bondad-bautismo.tex:4`), `ilumina orgánicamente` (`sections/60-interpretacion-pastores-maria.tex:20`), `recoge todo el itinerario` (`sections/60-interpretacion-pastores-maria.tex:22`).
- **Corrección concreta:**
  Reescribir con prosa teológica sobria y concreta: p. ej., «San Bernardo distingue con claridad...» (`50:14`); «concluye los ritos iniciales» (`30:18`); «une la luz...» / «cómo se unen la acción misionera y la vida contemplativa» (`10:6`, `synthesis/40:51`); «Desde el primer canto» (`40:8`); «toma como punto de partida la segunda lectura (*Tit 3, 4-7*) y responde a una pregunta que sorprende con frecuencia» (`50:4`); «ilumina las demás partes de la Misa de la aurora» (`60:20`); «resume el camino de los fieles» (`60:22`).

### `I3` — Filtración de evidencia del propietario compartido del Misal hacia la hoja

- **Ubicaciones:**
  - `sections/20-textos-senalados.tex:9`
  - `sections/30-comentario-detallado.tex:8`
  - `sections/90-alcance.tex:8,25`
  - `sections/synthesis/40-comentario.tex:9`
  - `sections/synthesis/90-aparato.tex:6,11`
  - `sections/homily/90-nota.tex:15`
  - `propers/verified.md:50,56`
- **Problema:**
  Según `guidance/liturgy/postconciliar-propers.md`, la hoja no debe repetir la evidencia de edición, los localizadores de colación ni la auditoría de variantes que pertenecen al propietario compartido del Misal. Aunque acertadamente no duplica la tabla de colación, la hoja repite de manera reiterada los localizadores del propietario compartido (`Notitiae 44 [2008], p. 370`, `Pustet, 1862, pp. 17--18` y la variante `veniet/venit`).
- **Corrección concreta:**
  Conservar la cita bibliográfica de Pustet (1862) únicamente donde la exige la atribución de referencia, remitir al propietario compartido para la evidencia de colación y variantes, y retirar la repetición de `Notitiae 44 [2008], p. 370` y de la auditoría `veniet/venit` en la prosa de `20-textos-senalados`, `30-comentario`, `90-alcance:25`, `synthesis/40-comentario:9` y `propers/verified.md`.

### `I4` — Cinco traducciones españolas publicadas y ya rastreadas en `src/sources/works/` omitidas en favor de traducciones propias

- **Ubicaciones:** `research/source-bindings.toml`, `research/renderings.toml`, `sections/30-comentario-detallado.tex`, `sections/synthesis/40-comentario.tex`
- **Evidencia en disco:**
  `guidance/editorial.md` y `guidance/liturgy/postconciliar-propers.md` establecen buscar primero una traducción española publicada ya registrada antes de acudir a traducción propia. Aunque el estudio aprovechó con acierto las traducciones españolas de Sabbatismus para san León Magno y san Bernardo, pasó por alto cinco traducciones españolas **ya rastreadas en `src/sources/works/`** (cuatro de la misma editorial Sabbatismus bajo CC BY-SA 4.0 y una de dominio público):
  1. `gregory-the-great/homiliae-in-evangelia/editions/2026-sabbatismus-spanish` (CC BY-SA 4.0; incluye `8.1-bethlehem` y `8.1-manger`).
  2. `jerome/commentarii-in-isaiam/editions/2026-sabbatismus-spanish` (CC BY-SA 4.0).
  3. `jerome/commentarii-in-zachariam/editions/2026-sabbatismus-spanish` (CC BY-SA 4.0).
  4. `jerome/commentariorum-in-epistolam-ad-titum/editions/2026-sabbatismus-spanish` (CC BY-SA 4.0 — el estudio enlazó en cambio la edición *latina* de Sabbatismus).
  5. `augustine/de-civitate-dei/editions/2026-12-16-diaz-de-beyral-spanish-wikisource` (dominio público, `book-18-text-d805dad0`; también existe `2026-sabbatismus-es`).
- **Corrección concreta:**
  Inspeccionar estos cinco testigos españoles ya presentes en `src/sources/works/` y, donde cubran fielmente los pasajes citados, adoptarlos como `published-translation` (con su atribución correspondiente) o documentar brevemente en `research/scope.md` por qué se prefirió traducción propia del latín.

### `I5` — Oficio homilético: tres pares de pregunta-respuesta inmediata, datación histórica en púlpito y rigidez léxica

- **Ubicación:** `sections/homily/10-homilia.tex:8,10,16,18,20,34`
- **Citas exactas:**
  1. **Preguntas retóricas respondidas en el aliento siguiente** (`guidance/editorial.md`: *«no question answered in the next breath»*):
     - Línea 10: `Ahora bien, ¿qué encuentran cuando llegan corriendo a Belén? No hallan una corte real, ni tropas, ni un trono de mármol.`
     - Línea 16: `¿Y quién puede verla? Quien tiene un corazón recto...`
     - Línea 20: `¿Por qué nos habla la Iglesia del bautismo precisamente al amanecer de Navidad? San León Magno... da la respuesta más clara:`
  2. **Credenciales/fechas históricas en prosa hablada** (`propers-three-documents.md`: fechas y credenciales pertenecen a la nota):
     - Línea 8: `meditando este pasaje hace más de dieciséis siglos`
     - Línea 34: `predicando hace trece siglos en una Misa de la aurora como esta`
  3. **Giro escolástico y calco menor (línea 18):**
     - `Quizá a más de alguno de ustedes le haya sorprendido el giro de la segunda lectura` («a más de uno de ustedes» es más idiomático, y comentar «el giro de la segunda lectura» suena a clase de exégesis).
     - `obras de justicia que nosotros hubiéramos realizado primero` («hubiéramos hecho» es más clásico y fiel a la Escritura que `realizado`).
- **Corrección concreta:**
  Convertir las tres preguntas de las líneas 10, 16 y 20 en transiciones declarativas fluidas (conservando solo la pregunta genuina de la línea 12 que abre el desarrollo de san Agustín); suprimir «hace más de dieciséis siglos» (L8) y «hace trece siglos» (L34); y pulir la línea 18 (p. ej., *«Tal vez sorprenda escuchar en la mañana de Navidad las palabras de san Pablo sobre el bautismo: Dios nuestro Salvador no nos salvó por obras de justicia que nosotros hubiéramos hecho, sino por su pura misericordia...»*).

### `I6` — Errata léxica en el estudio conciso (`apunta` por `apuntala`)

- **Ubicación:** `sections/synthesis/30-temas.tex:25`
- **Cita exacta:**
  > «como nadie **apunta** con maderos una casa ruinosa sino que la derriba hasta los cimientos para levantarla nueva desde arriba»
- **Problema:**
  *Apuntar* significa señalar o anotar; el verbo correcto para sostener un edificio con puntales o maderos es **`apuntalar`**.
- **Corrección concreta:**
  Reescribir combinando la corrección de `B6.4`: *«como nadie apuntala con maderos una casa ruinosa, sino que la derriba hasta los cimientos para levantarla enteramente nueva...»*.

---

## Hallazgos menores y pulido (`P1`–`P6`)

### `P1` — Desajustes menores de locus y notas en `research/renderings.toml`

- `leo-serm-26-1-2` (`research/renderings.toml:83,85`): el campo `locus` indica `Sermón XXVI, §§1-2` y `notes` menciona «la nueva luz del alba, los pastores», pero el bloque `spanishwitness` en `30-comentario-detallado.tex:93` y `synthesis/40-comentario.tex:31-33` imprime **solo el §2** (el §1 aparece citado brevemente en prosa en `30-comentario-detallado.tex:14`). Alinear `locus` y `notes` a `Sermón XXVI, §2` (y ajustar si conviene la clave o documentar que §1 se cita en línea).
- `athanasius-ps-96` (`research/renderings.toml:153,157`): `locus` dice `sobre Sal 96 (97), 1-4`, pero el bloque impreso en `30-comentario-detallado.tex:56-57` incluye también el **v. 11** (`Sal 96 (97), 1-4 y 11`). Actualizar `locus` y `notes`.
- `jerome-is-62-11-12` (`research/renderings.toml:117`): `notes` menciona «sobre los centinelas de Jerusalén», tema que no aparece en el bloque impreso (`30-comentario-detallado.tex:31`). Eliminar esa mención de `notes`.

### `P2` — Fuga de sigla inglesa (`GIRM`) en el propietario compartido español

- **Ubicación:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s05-nativity-of-the-lord/propers/verified.md:51,53-54`
- **Problema:** mezcla `IGMR` con el acrónimo inglés **`GIRM`** (`GIRM 64`, `GIRM 365(d)`, `GIRM 90`) en un archivo español (fuera de esta hoja, pero en el propietario compartido que la respalda).
- **Corrección:** sustituir `GIRM` por `IGMR` en las tres líneas cuando se edite el propietario compartido.

### `P3` — Coherencia menor en citas bíblicas y siglas repetidas

- `sections/30-comentario-detallado.tex:78`: cita `Mal 4, 2` para el «Sol de justicia» sin indicar la numeración de la *Vulgata* y Torres Amat (`Mal 3, 20`), cuando en el resto del estudio se cuidan las equivalencias de capítulos y versículos. Conviene escribir `Mal 3, 20 (4, 2)`.
- `sections/synthesis/90-aparato.tex:6,12`: vuelve a desarrollar `Ordo Lectionum Missae [OLM]` (ya desarrollado en `synthesis/30-temas.tex:5`) y `Summa Theologiae [ST]` con corchetes (ya desarrollado en `synthesis/30-temas.tex:30`). Usar directamente `\work{OLM}` y `\work{ST}` en `90-aparato.tex`.

### `P4` — Pulido de registro en `homily/10-homilia.tex` y `synthesis/30-temas.tex`

- `sections/homily/10-homilia.tex:26`: `los pastores se regresaron glorificando y alabando a Dios` — el pronominal coloquial `se regresaron` desentona levemente junto al clásico `Volvieron al mismo campo` de dos frases después; conviene preferir `los pastores regresaron` o `volvieron`.
- `sections/synthesis/30-temas.tex:30`: `las buenas obras pintadas por el Espíritu en el alma` comprime en exceso la imagen de Ambrosiáster (el Espíritu pinta rasgos espirituales de belleza en el alma para sostener las buenas obras); conviene redactar `la belleza espiritual que el Espíritu graba en el alma y sostiene las buenas obras`.

### `P5` — Actualización posterior de `research/production-review.md`

- Una vez resueltos `B1`–`B7` e `I1`–`I6`, `research/production-review.md` deberá actualizarse (especialmente §2 sobre atribuciones, cero jerga de auditoría y conteo final de palabras habladas de `homily/10-homilia.tex` tras editar L8, L10, L14, L16, L18, L20, L22, L32 y L34, junto con la recompilación PDF/web y nuevos SHA-256 en `web-edition.toml`).

### `P6` — Nota documental sobre enlaces de la IGMR en `source-bindings.toml`

- `research/source-bindings.toml` enlaza los números `51–365(d)` de la IGMR sobre la edición estadounidense inglesa de 2011 (`es-lit-012` a `es-lit-023`) junto con la edición típica latina de 2002, lo cual es aceptable dado que `liturgical-terms-es-us-v1.toml` documenta que no existe texto íntegro español de la IGMR rastreado en `src/sources/` y la hoja cita toda la terminología rubrical en español canónico. Conviene dejar una línea breve en `research/context.md` aclarando que la consulta rubrical en inglés fue únicamente normativa y sin reproducción textual.
