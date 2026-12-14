# Alcance de Los siete sacramentos (edición en español para Estados Unidos)

La edición en español para Estados Unidos (*es-US*) ofrece una síntesis católica de referencia sobre los siete sacramentos de la Nueva Ley dirigida a lectores católicos, catequistas, seminaristas y estudiantes de teología de lengua española. Conserva la voz teológica independiente y la organización de la edición de GPT en inglés ([`theology/sacraments`](../../../sacraments/main.tex)), redactada enteramente en prosa española natural y apoyada directamente en testigos primarios en español, latín y griego sin mediación de traducciones inglesas.

## Estructura editorial y piezas compartidas

1. **Tratado canónico (`theology/es-us/sacraments`):** once capítulos organizados según las tres tríadas clásicas —Iniciación (caps. 1–4), Curación (caps. 5–7) y Servicio de la comunión y la misión (caps. 8–10)— más una síntesis de conjunto (cap. 11), seguidos de las `Referencias` y los apéndices finales:
   - Apéndice A: Alcance, corpus, jerarquía de fuentes, estatuto póstumo del *Suplemento* y límites globales (`sections/91-scope-terms-qualifications.tex`).
   - Apéndice B: Matriz comparativa apaisada de nueve columnas (`fragments/full-matrix.tex`) y léxico metafísico y sacramental apaisado con clave de abreviaturas (`fragments/lexicon.tex`).
   - Apéndice C: Tabla apaisada de cinco columnas de las veinticuatro Iglesias católicas *sui iuris* y el orden de la iniciación cristiana (`sections/14-churches-initiation.tex`).
   - Apéndices D–J: Siete fichas sacramentales uniformes de una sola página (`summaries/*.tex`) construidas con la arquitectura compartida de cuatro cuadros (`summary-preamble.tex`).
2. **Síntesis de consulta (`theology/es-us/sacraments-at-a-glance`):** volumen independiente de diez páginas estrictas que importa únicamente la matriz comparativa, el léxico, las siete fichas de una página y la tabla de las veinticuatro Iglesias del tratado canónico, sin prosa teológica independiente. Toda corrección doctrinal o editorial de esas diez piezas compartidas se efectúa en `theology/es-us/sacraments`.

## Ejes doctrinales y metodológicos

- **Jerarquía de autoridad:** la Sagrada Escritura leída en la Tradición viva, los concilios ecuménicos (Letrán IV, Florencia, Trento y Vaticano II), el Magisterio pontificio y el *Catecismo de la Iglesia Católica* gobiernan la exposición. Las explicaciones patrísticas, las síntesis escolásticas de santo Tomás de Aquino (distinguiendo siempre la *Tercera Parte* auténtica del *Suplemento* póstumo) y el aparato filosófico aristotélico-tomista sirven como instrumentos racionales subordinados a la fe revelada.
- **Categorías sistemáticas:** cada sacramento examina explícitamente su fundamento bíblico, institución, estructura triple (*sacramentum tantum*, *res et sacramentum*, *res tantum*), materia, forma, ministro, sujeto, disposiciones, **clase de cambio ontológico** (formal accidental sobrenatural, carácter indeleble, vínculo relacional real o transubstanciación sustancial única en la Eucaristía), **jerarquía cuádruple de fines** (primario propio, secundarios intrínsecos, contingentes y fin último en la gloria) y comunión eclesial.
- **Marco canónico y litúrgico:** abarca el *Código de Derecho Canónico* de 1983, el *Código de Cánones de las Iglesias Orientales* de 1990 y las reformas hasta 2024 (*Omnium in mentem* 2009, *Pontificia Praecepta* 2014, *Mitis Iudex Dominus Iesus* y *Mitis et Misericors Iesus* 2015, *De concordia inter Codices* 2016, *Spiritus Domini* 2021, *Pascite gregem Dei* 2021 y *Gestis verbisque* 2024), respetando tanto el rito romano vigente como el de 1962 y la igual dignidad de las veintitrés Iglesias católicas orientales.

## Régimen de textos y límites

- **Sagrada Escritura:** las citas bíblicas literales en bloque proceden del texto histórico de estudio de Félix Torres Amat (*La Sagrada Biblia*, Barcelona: Montaner y Simón, 1883–1884; dominio público), siempre rotulado como texto de estudio y distinguido del *Leccionario* litúrgico vigente en Estados Unidos.
- **Testigos patrísticos, conciliares y escolásticos:** las citas textuales en bloque proceden de traducciones propias directas del latín o del griego registradas en [`research/renderings.toml`](renderings.toml), verificadas contra los artefactos rastreados del proyecto sin intermediación inglesa y respetando las licencias CC BY-SA 4.0 aplicables.
- **Textos litúrgicos modernos:** no se reproducen textos vernáculos protegidos por derechos de autor del *Misal Romano* o del *Leccionario* para Estados Unidos; las fórmulas litúrgicas esenciales se presentan en su texto típico latino o mediante descripción doctrinal fiel.
- **Límite de uso:** obra de estudio teológico; no posee aprobación eclesiástica ni sustituye un catecismo oficial, un dictamen canónico ni los libros litúrgicos aprobados.
