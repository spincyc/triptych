# Auditoría de fuentes: En defensa de lo particular

- **Publicación:** `gemini/articles/es-us/faith/in-defense-of-the-particular`
- **Fecha de auditoría:** 2026-12-21
- **Criterio de verificación:** Ninguna cita primaria fue traducida desde el inglés. Toda cita literal española en el cuerpo, en bloques `spanishwitness` y en notas finales fue inspeccionada directamente en un artefacto español o en lengua original (latín o griego) rastreado bajo `src/sources/works/`, vinculado en `research/source-bindings.toml` con su `source_fingerprint` canónico y respaldado en `research/renderings.toml` para toda cita en bloque. Las obras cuyo texto en lengua original o en español libre de derechos no está rastreado localmente se exponen en prosa teológica fiel sin reproducción literal indirecta.

## 1. Testigos primarios inspeccionados directamente en disco

### Sagrada Escritura: Félix Torres Amat (Barcelona, 1883-1884)
Inspeccionados directamente los 18 archivos por libro (`verse-text-*`) de `edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon` (dominio público; transcripción Emendatio CC0 1.0) en estado honesto `inspected` (sin reclamar colación fotográfica propia de escaneos):
- `Gn 12, 1-3` (`01-genesis`), `Dt 7, 6-8` y `10, 14-15. 17-19` (`05-deuteronomio`), `Sal 8, 4-6` (`21-salmos`, numeración de la Vulgata; hebr. 8, 3-5), `Sab 11, 21. 25. 27` (`25-sabiduria`), `Is 2, 2-3` y `49, 6` (`27-isaias`), `Am 9, 7` (`35-amos`), `Mt 1, 1. 16-17`, `13, 55-57`, `16, 15` y `25, 35-36. 40` (`47-mateo`), `Mc 6, 3-5` (`48-marcos`), `Lc 2, 1-2` y `3, 1-2. 23. 38` (`49-lucas`), `Jn 1, 14. 45-46`, `4, 24`, `14, 6`, `20, 27-28` y `21, 9. 12-13. 15-17` (`50-juan`), `Hch 4, 12` y `17, 27-28` (`51-hechos-de-los-apostoles`), `Rom 9, 4-5` y `11, 17-18. 28-29. 33` (`52-romanos`), `1 Cor 1, 23` (`53-1-corintios`), `Gál 4, 4-5` (`55-galatas`), `1 Tim 2, 4-5` (`61-1-timoteo`), `Heb 1, 1-2` y `2, 16` (`65-hebreos`), `1 Jn 4, 19-21` (`69-1-juan`), `Ap 2, 17` y `5, 9` (`73-apocalipsis`).

### Controles bíblicos en latín y griego
- **Vulgata Clementina (`ebible-latvuc`, dominio público):** inspeccionados `21-psalms`, `25-wisdom`, `47-matthew`, `48-mark`, `55-galatians` y `73-apocalypse` (incluyendo `calculum candidum` en Ap 2, 17 y `Et scandalizabantur in eo` en Mt 13, 57).
- **Texto griego bizantino (Robinson–Pierpont 2018, dominio público):** inspeccionados `MAT.csv` (Mt 13, 57: *eskandalízonto*) y `REV.csv` (Ap 2, 17: *psêphon leukén*).

### Fuentes patrísticas y escolásticas inspeccionadas en latín, griego o español abierto
- **Santo Tomás de Aquino, *De ente et essentia* (caps. 3 y 5):** inspeccionado en el texto latino Baur–Koch (1933) `artifact.thomas-aquinas.de-ente-et-essentia.1933-latin-corpus-thomisticum-2026-09-29.oee-historical-latin-aa6b1de0`; vertido directamente en prosa y citado en latín en las notas finales.
- **San Agustín, *La ciudad de Dios* (*De civitate Dei* X, 5-6, 28-29 y 32):** inspeccionado en el texto crítico latino `artifact.augustine.de-civitate-dei.hoffmann-csel40-1899-1900.csel40-1-tei` (CSEL 40/1, OpenGreekAndLatin, CC BY-SA 4.0); traducido directamente del latín al español (`traducción propia del latín`, trato de *ustedes* en X, 29), conservando la atribución CC BY-SA 4.0 exigida.
- **Volusiano y san Agustín, *Epístolas* (Carta 135, 2; Carta 137, 4 y 7-8):** inspeccionadas en `artifact.augustine.epistulae.2026-sabbatismus-es.spanish-text-76f7f376` (Inversiones San Juan Diego / Sabbatismus, CC BY-SA 4.0). Se comprobó en el texto que la sección 7 de la Carta 137 contiene una frase sin traducir al inglés en la fuente digital (`But it comes...`), por lo que solo se citan literalmente líneas limpias en español de la Carta 135, 2 y de la Carta 137, 4 y 8, resumiendo en prosa propia la analogía de la palabra sonora del § 7.
- **San Agustín, *Tratados sobre el Evangelio de san Juan* (LXXX, 3 y CXXIII, 2 y 5):** inspeccionados en el texto latino `artifact.augustine.in-iohannis-evangelium-tractatus.2026-sophia-scriptura-pl35-latin.complete-normalized-7305191e` (PL 35, Sophia Scriptura, CC BY-SA 4.0); traducidos directamente del latín (`traducción propia del latín`), preservando la atribución CC BY-SA 4.0.
- **San Ireneo de Lyon, *Contra las herejías* (III, 18, 1 y 7; III, 22, 1-2 y 4; IV, 22, 2; V, Prefacio):** inspeccionado en `artifact.irenaeus.adversus-haereses.sabbatismus-es-2026-11-14.spanish-6d4d4642` (Sabbatismus, CC BY-SA 4.0); citado fielmente en español con atribución CC BY-SA 4.0.
- **San León Magno, *Sermones* (21, 1-2; 54, 4; 74, 2):** inspeccionados en `artifact.leo-the-great.sermones.2026-sabbatismus-spanish.spanish-paragraphs-b065e794` (Sabbatismus, CC BY-SA 4.0). La *Carta 28* (*Tomo a Flaviano*, 3-4, PL 54 cols. 765 y 767) se expone en prosa doctrinal sin citar literalmente el OCR DjVu sin colación de imagen de página (`edition.jacques-paul-migne.patrologia-latina-volume-54.1881-paris-garnier`, `states = ["cataloged"]`).
- **San Juan Crisóstomo, *Homilías sobre el Evangelio de san Mateo* (Homilía 50, 3-4 [PG 58: 50, 3-5]):** inspeccionada en el texto griego de Frederick Field (1839), `artifact.john-chrysostom.homiliae-in-matthaeum.2026-sophia-scriptura-field-greek.complete-normalized-582e48e9` (Sophia Scriptura, CC0 1.0); traducida directamente del griego (`traducción propia del griego`, con *ustedes* en 50, 3 y conservando el singular del original en 50, 4), con pasaje principal distinto (copas de oro y vaso de agua fresca) al citado en *El retorno debido* y *Ese grande y terrible comercio*.

## 2. Obras clásicas sin texto local en lengua original o español abierto (exposición en prosa teológica)

Para las tres obras siguientes, el archivo de fuentes local no dispone de texto rastreado en latín, griego ni español libre de derechos para los lugares citados (solo existen traducciones inglesas o registros bibliográficos/restringidos). En estricta observancia de `guidance/editorial.md`, se prohíbe toda retraducción desde el inglés; sus argumentos completos se exponen fielmente en prosa teológica propia y sus obras se vinculan como `role = "bibliographic"`, `states = ["cataloged"]`:
- **Santo Tomás de Aquino, *Suma de teología*** (`work.thomas-aquinas.summa-theologiae`): *Prima Pars* (q. 3, a. 5; q. 8, a. 1; q. 14, a. 11; q. 22, aa. 2-4; q. 29, aa. 1 y 3 [Boecio]; q. 44, a. 1; q. 85, a. 1; q. 86, a. 1; q. 104, a. 1) y *Tertia Pars* (q. 1, a. 1; q. 2, aa. 1-2 [Calcedonia]; q. 4, aa. 4-5 [san Juan Damasceno]; q. 60, a. 4; q. 61, a. 1; q. 64, a. 7; q. 75, a. 1; q. 76, a. 3).
- **San Atanasio de Alejandría, *Sobre la Encarnación del Verbo*** (`work.athanasius-of-alexandria.de-incarnatione-verbi`): §§ 8, 1; 9, 3; 41, 5; 42, 7; 43, 1. 3-4; 44, 2. 5-8; 54, 2-3.
- **San Gregorio Nacianceno, *Discurso 38*** (`work.gregory-of-nazianzus.oration-38`): §§ 11 y 13-14.

## 3. Documentos conciliares y magisteriales recientes (derechos reservados; solo paráfrasis doctrinal)

Vinculados como `role = "bibliographic"`, `states = ["cataloged"]` y expuestos estrictamente en paráfrasis doctrinal independiente sin reproducción textual alguna:
- Concilio Vaticano II: *Lumen gentium* (n. 16), *Nostra aetate* (nn. 2 y 4), *Dei Verbum* (nn. 2-4 y 14-16), *Gaudium et spes* (n. 22, conservando *quodammodo*).
- *Catecismo de la Iglesia Católica* (1997, *editio typica*): nn. 1084-1085 y 1145-1152.
- San Juan Pablo II: *Redemptoris missio* (nn. 5-6 y 28) y *Fides et ratio* (nn. 7 y 11-12).
- Congregación para la Doctrina de la Fe: *Dominus Iesus* (nn. 6 y 13-15).
