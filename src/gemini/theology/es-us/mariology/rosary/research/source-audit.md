# Auditoría de fuentes y derechos — El Santo Rosario (`gemini/theology/es-us/mariology/rosary`)

- **Auditado el:** `2026-12-14`
- **Registro vinculante de fuentes:** `research/source-bindings.toml` (esquema 2)
- **Registro de traducciones y citas textuales:** `research/renderings.toml` (esquema 1, `language = "es-US"`)
- **Colación de oraciones vocales recibidas:** `research/prayer-text-audit.md`
- **Auditoría de láminas y rótulos TikZ:** `research/artwork-audit.md`

## Jerarquía de fuentes aplicada

1. **Sagrada Escritura (español y control latino):**
   - **La Sagrada Biblia, traducción de Félix Torres Amat** (Barcelona: Montaner y Simón, 1883–1884; dominio público), inspeccionada en diecinueve libros verificados en `src/sources/works/felix-torres-amat/sagrada-biblia/` (Gn, Ex, Lv, 2 Sam, 1 Re, Sal, Is, Miq, Mt, Mc, Lc, Jn, Hch, Rom, 1 Cor, Flp, 1 Tim, Heb, Ap), vinculada además al par de colación fotográfica del 14 de diciembre de 2026 (`scan-collation-f5fb50f1` y `scan-corrections-26102476`, que confirma la concordancia literal de Mc 1, 14–15 y Sal 15 [16], 9 con las páginas impresas de 1884). Se conserva su ortografía original de 1884 en los veintidós bloques `spanishwitness` de voz `scripture-study-text`, y se indica siempre su carácter de texto bíblico de estudio en dominio público.
   - **Vulgata Clementina** (`edition.catholic-church.vulgata-clementina.ebible-latvuc`; dominio público), empleada como control latino para Lc 1–2 (*gratia plena*, *obumbrabit tibi*, *cum festinatione*, *benedicta tu inter mulieres*, *reclinavit eum in praesepio*), Mt 6, 9–13 y la numeración latina/hebrea de los salmos.
2. **Oraciones vocales recibidas y libros litúrgicos (latín verificado):**
   - **Breviarium Romanum, Pars Hiemalis** (Ratisbona: Friedrich Pustet, 1888; dominio público, `ia-djvu-text-3a2a496d`), pp. 1–2, para el texto latino de *Pater noster*, *Ave Maria*, *Symbolum Apostolorum*, *Domine, labia mea aperies / Deus in adjutorium* y *Gloria Patri*.
   - **Manual of Prayers for the Use of the Catholic Laity** (Tercer Concilio Plenario de Baltimore, Nueva York, 1889; dominio público, `ia-djvu-text-eada18d4`), **columna latina únicamente**, para *Signum Crucis* (p. 33), *Salve Regina* y el versículo *Ora pro nobis, sancta Dei Genitrix* (pp. 79–80), la conclusión larga latina *Per eundem Dominum nostrum...* (p. 386), el calendario dominical de quince decenas (p. 372) y la corroboración de las demás oraciones latinas.
   - **Missale Romanum** (edición típica de 1962, fiesta del Santísimo Rosario, 7 de octubre, p. 677, n. 3788, colacionada con Tours: Mame, 1922, p. 731, en `gap-marian-orations-94a91c93`, líneas 107–108 y 115–118), para la colecta latina *Deus, cujus Unigenitus* y su conclusión larga romana.
   - **The Raccolta** (Londres, 1910, trad. Ambrose St. John; dominio público, solo en prosa histórica, nunca citado en `spanishwitness`), para documentar las tarifas numéricas anteriores a 1967 (nn. 260–261, pp. 238–239).
3. **Padres de la Iglesia, Doctores y Escolásticos (testigos originales en latín y griego — cero citas mediadas por traducciones inglesas):**
   - **Testigos originales citados en `spanishwitness` (`voice = "own-rendering"`, traducción propia directa del latín o del griego):**
     - **San Ambrosio de Milán**, *Expositio Evangelii secundum Lucam* II, 19 y II, 26 (CSEL 32/4, ed. Schenkl, 1902; dominio público, latín).
     - **San Juan Crisóstomo**, *Homiliae in Matthaeum* Hom. 82 (ed. Field, texto griego digital de Sophia Scriptura bajo **CC0 1.0**) y *Homiliae in Acta Apostolorum* Hom. 4 (PG 60, texto griego digital de Sophia Scriptura bajo **CC0 1.0**).
     - **San Agustín de Hipona**, *In Iohannis evangelium tractatus* 8 y 119 (PL 35, texto latino digital de Sophia Scriptura bajo **CC BY-SA 4.0**).
     - **San Cirilo de Alejandría**, *Commentarius in Lucam* sobre Lc 2, 7 y Lc 2, 34–35 (PG 72, texto griego digital de Sophia Scriptura bajo **CC0 1.0**).
     - **San León Magno**, *Sermo 1 de Nativitate Domini* (= Sermón 21), Lectio VI en *Breviarium Romanum, Pars Hiemalis* (Pustet, 1888, p. 184; dominio público, latín verificado).
     - **San Gregorio Magno**, *Homiliae in Evangelia* VIII, 1 (Migne PL 76, 1878, col. 1104; dominio público, latín verificado).
     - **San Bernardo de Claraval**, *Homiliae super Missus est* IV, 8 (Migne PL 183, 1854, lectura latina verificada `f7f676ce`; dominio público).
     - **Santo Tomás de Aquino**, *Summa theologiae* III, q. 30, a. 1 y III, q. 39, a. 1 (texto leonino en Corpus Thomisticum, `sth4027-text-9c530903`; dominio público, latín).
   - **Testigos primarios y auxiliares expuestos únicamente en prosa (nunca en `spanishwitness`):**
     - **San Beda el Venerable**, *Explanatio Apocalypsis*, libro II sobre Ap 11, 19–12, 1 (Migne PL 93, 1862, cols. 165–166; segmento verificado `complete-pl93`).
     - **Santo Tomás de Aquino**, *Summa theologiae* II-II, q. 83, aa. 12–13 y III, qq. 26, 45, 46, 53, 57 y 73 (ediciones latinas de Corpus Thomisticum catalogadas para III, qq. 53–59 y 73–80, y respaldo consultivo de las ediciones inglesas de los Dominicos).
     - **Testigos registrados en inglés o catalogados sin texto propio de cita** (expuestos con fidelidad exclusivamente en prosa propia, jamás citados textualmente): san Ireneo de Lyon (*Adversus haereses* III, 22, 4 y V, 19, 1; edición española `bibliaclerus-es` catalogada para el libro III), san Cipriano de Cartago (*De Dominica Oratione* 3), san León Magno (*Sermones* 51, 74 y 77), san Juan Damasceno (*De fide orthodoxa* IV, 14) y el *Catecismo Romano* (Parte I, art. V).
4. **Concilios, Papas y Magisterio:**
   - **Concilio de Trento** (Sesiones XIII y XXII, *Canones et Decreta*, ed. latina Tauchnitz 1887; pasajes verificados `sessio-13-decretum-1-5` y `sessio-22-decretum-2`, expuestos fielmente en prosa).
   - **San Pío V**, *Consueverunt Romani Pontifices* (17 de septiembre de 1569; *Bullarium Romanum* vol. 7, Turín, 1862, n. CXXXIX, líneas 95872–96130; dominio público, latín, citado en `spanishwitness` con traducción propia del latín).
   - **León XIII**, *Supremi apostolatus officio* (1 de septiembre de 1883; edición española de la Santa Sede catalogada) y encíclicas marianas en texto oficial latino de la Santa Sede (`2026-10-26-vatican-la`, dominio público): *Octobri mense* (1891), *Magnae Dei Matris* (1892), *Laetitiae sanctae* (1893), *Fidentem piumque animum* (1896), *Augustissimae Virginis Mariae* (1897) y *Diuturni temporis* (1898), con tres bloques citados en `spanishwitness` en traducción propia directa del latín.
   - **Magisterio moderno (ediciones oficiales en español o latín de la Santa Sede catalogadas y expuestas sin reproducción textual extensa; actos solo disponibles en inglés expuestos igualmente en prosa):**
     - Diócesis de Leiria, *Carta Pastoral* (*A Divina Providência*, 13 de octubre de 1930, *DCF Seleção* 2013, doc. 133, portugués).
     - Pío XII, *Munificentissimus Deus* (1 de noviembre de 1950, latín de la Santa Sede, § 44) e *Ingruentium malorum* (15 de septiembre de 1951, español de la Santa Sede).
     - Concilio Vaticano II, *Sacrosanctum Concilium* (1963, § 13), *Lumen gentium* (1964, §§ 52–69, esp. 59–62) y *Dei Verbum* (1965, §§ 4, 11–12), ediciones latinas de la Santa Sede.
     - San Pablo VI, *Indulgentiarum doctrina* (1 de enero de 1967, español de la Santa Sede) y *Marialis cultus* (2 de febrero de 1974, §§ 42–55, español de la Santa Sede).
     - *Catecismo de la Iglesia Católica* (1992/1997, §§ 65–67 y 970, edición española `2026-12-12-spanish-vatican-web`).
     - Penitenciaría Apostólica, *Enchiridion Indulgentiarum*, 4.ª ed. típica (16 de julio de 1999, edición latina `latin-vatican-web-2026-12-09`, concesión 17 § 1 y normas 20 y 22).
     - San Juan Pablo II, *Rosarium Virginis Mariae* (16 de octubre de 2002, §§ 19–21, 29–35 y 38; edición inglesa catalogada, expuesta en prosa sin cita textual).
     - Dicasterio para la Doctrina de la Fe, *Mater Populi Fidelis* (aprobada por el papa León XIV el 7 de octubre de 2025 y publicada el 4 de noviembre de 2025; edición inglesa catalogada, expuesta en prosa sin cita textual).

## Resultados negativos y límites documentados

1. **Ausencia de devocionario español de dominio público en `src/sources/works/`:** Ningún catecismo o manual español histórico (Ripalda, Astete o ediciones equivalentes en dominio público) está registrado en la biblioteca de fuentes. Conforme a `guidance/editorial.md` (§ Rights, quotation, and received prayer) y al precedente de `1962/es-us/seasons/advent/sections/92-oraciones-recibidas.tex`, la sección 1 imprime únicamente el texto latino verificado de las siete oraciones vocales del Rosario, acompañado de guía doctrinal en español y de las raíces bíblicas estrictas en Félix Torres Amat (1884).
2. **Jaculatoria de Fátima:** Originada en la aparición relatada del 13 de julio de 1917 y fijada por escrito en portugués en las *Memorias* tercera y cuarta de sor Lucía (1941) tras el juicio diocesano del 13 de octubre de 1930; no cuenta con un texto típico latino único promulgado por la Santa Sede ni figura en testigos en dominio público anteriores a 1928 en la biblioteca de fuentes, por lo que se expone únicamente en prosa en la sección 1.
3. **Documentos contemporáneos de santo Domingo (m. 1221):** Ninguna crónica ni proceso de canonización del siglo XIII atribuye a santo Domingo la forma completa de quince decenas meditadas; este hecho histórico documentado se presenta junto con la tradición devocional y pontificia (*ut pie creditur*, san Pío V, 1569).
4. **Atribuciones de licencias abiertas:** Las digitalizaciones de Sophia Scriptura empleadas en lengua original llevan atribuciones explícitas en `sections/99-referencias.tex` y en `research/renderings.toml`: **CC BY-SA 4.0** para san Agustín (*In Iohannis evangelium tractatus*, PL 35) y **CC0 1.0** para san Cirilo de Alejandría (*Commentarius in Lucam*, PG 72) y san Juan Crisóstomo (*Homiliae in Matthaeum*, ed. Field; *Homiliae in Acta*, PG 60).
5. **Control de vigencia (`2026-12-14`):** Verificado que la 4.ª edición del *Enchiridion Indulgentiarum* (16 de julio de 1999, concesión 17 § 1 y normas 20 y 22) sigue rigiendo la disciplina universal de indulgencias del Rosario y que *Mater Populi Fidelis* (octubre–noviembre de 2025) fija las cautelas terminológicas vigentes sobre la cooperación mariana.
