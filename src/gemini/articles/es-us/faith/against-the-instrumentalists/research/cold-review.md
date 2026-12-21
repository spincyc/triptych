# Revisión en frío (*cold review*): Contra los instrumentalistas

- **Publicación:** `gemini/articles/es-us/faith/against-the-instrumentalists`
- **Fecha:** `2026-12-21`
- **Postura de revisión:** Auditoría independiente de lector en frío en modo de solo lectura sobre prosa católica nativa (`es-US`), ausencia de jerga artificial y voz externa, paridad sustantiva y doctrinal con la edición inglesa, coherencia con la serie *La criatura ante Dios*, verificación directa de fuentes primarias y seguridad técnica (`pdflatex` y Pandoc).
- **Dictamen inicial:** **Aprobado con correcciones menores (`PASS WITH MINOR FIXES`)** — `0` bloqueantes, `0` mayores, `10` menores (`m1`–`m10`).
- **Estado tras subsanación (`2026-12-21`):** `SUBSANADO Y VERIFICADO`

## Resumen ejecutivo

La redacción en español católico de los Estados Unidos (`es-US`) alcanza un registro sobrio, claro y arraigado en la tradición de la Iglesia, con empleo constante de *ustedes* en la prosa propia y en las siete traducciones propias del latín, comillas angulares `«...»`, citas bíblicas en formato español y plena paridad argumentativa y doctrinal con `gemini/articles/faith/against-the-instrumentalists`. No se detectó ninguna palabra de jerga artificial prohibida, ninguna voz de observador externo, ninguna cita de autores latinos mediada por el inglés ni reproducción literal alguna de documentos modernos con derechos reservados (*Gaudium et spes*, *Catecismo de la Iglesia Católica* y *Fides et ratio*). Los títulos fijados del ciclo *La criatura ante Dios* (*Vértigo ontológico*, *El retorno debido*, *Al término de todo porqué*, *Contra los instrumentalistas* y *En defensa de lo particular*) son exactos.

## Cotejo directo de fuentes primarias

Se verificaron directamente siete testigos primarios locales sin ninguna discrepancia textual no declarada:

1. **Biblia de Félix Torres Amat (1883–1884)** (`25-sabiduria.tsv`, `52-romanos.tsv` y ausencia de renumeración en `projection.tsv`): coincidencia exacta carácter por carácter en los 11 pasajes citados de Sab 11, 21; Sab 13, 1. 5–9 y Rom 1, 18–20. 25, respetando la ortografía histórica y marcando la omisión de Sab 13, 2–4 con `[\dots]`.
2. **Vulgata Clementina** (`25-wisdom.tsv`, `52-romans.tsv`): coincidencia exacta en los 4 controles latinos (con la normalización declarada de ligaduras `æ` → `ae`).
3. **Concilio Vaticano I, *Dei Filius* (1870)** (`source.txt`): exactitud íntegra en los 8 pasajes latinos de notas y en las traducciones propias directas del latín de los caps. 1, 2 y 4 y los cánones I, 2 y II, 1.
4. **Papa León XIII, *Aeterni Patris* (1879)** (`text.txt`): exactitud íntegra en los 3 pasajes latinos de notas y en ambas citas en bloque traducidas directamente del latín (con resolución declarada de la errata `Scholastica` → «los escolásticos» en `research/source-audit.md`).
5. **Papa san Pío X, *Pascendi Dominici Gregis* (1907)** (`text.txt`): exactitud íntegra en los 3 pasajes latinos (separando la unión tipográfica `quiest` → `qui est`, declarada en `research/source-audit.md`) y fidelidad de las traducciones propias directas del latín.
6. **San John Henry Newman, *Parochial and Plain Sermons*, vol. 1 (1869)** (`source.txt`, Sermones XV y XVII): traducción fiel directa del original inglés en dominio público, con constancia explícita de la etapa anglicana (1825–1843) y del prefacio de W. J. Copeland (1868/1869).
7. **G. K. Chesterton, *Orthodoxy* (1908)** (`orthodoxy.txt`, caps. 2 y 3): traducción fiel directa del original inglés en dominio público y aclaración exacta del título real del ensayo de H. G. Wells (*Scepticism of the Instrument*).

## Hallazgos menores (`m1`–`m10`) y subsanación

- **Bloqueantes:** Ninguno.
- **Mayores:** Ninguno.

| ID | Archivo y línea | Hallazgo | Disposición (`2026-12-21`) |
| :--- | :--- | :--- | :--- |
| `m1` | `sections/05:76` | «desliza sin ruido» sin pronombre reflexivo | **Subsanado:** «se desliza sin ruido». |
| `m2` | `sections/05:86` | «Reafirmando a \emph{Dei Filius}» | **Subsanado:** «Reafirmando \emph{Dei Filius}». |
| `m3` | `sections/90:17` | Fórmula de inventario local «en esta copia» | **Subsanado:** redactado en prosa limpia de lector sin referencia de repositorio. |
| `m4` | `sections/02:37` | Colocación de «en traducción propia» y falso amigo «simplicidad insana» | **Subsanado:** «simplicidad demente» con `(traducción propia del original inglés)` al cierre. |
| `m5` | `sections/03:21` | Cacofonía «se vino abajo bajo» | **Subsanado:** «se derrumbó ante». |
| `m6` | `sections/06:15` | Discordancia «Llevado hasta su desenlace, se cumple la advertencia» | **Subsanado:** «Llevado hasta sus últimas consecuencias, el cientificismo cumple la advertencia». |
| `m7` | `sections/03:13` | Concordancia temporal «podía ... quedará» | **Subsanado:** «qué quedaría vedado». |
| `m8` | `sections/03:23`, `:7` | Pleonasmo «salidas de escape» y adjetivo de auditoría «conceptualmente» en nota | **Subsanado:** «vías de escape» y «examinadas en esta sección». |
| `m9` | `sections/04:23`, `85:12`, `06:7`, `02:41`, `06:15` | «remonta» no pronominal, «hechos duros», «división larga» | **Subsanado:** «se remonta», «hechos sólidos» y «división de varias cifras». |
| `m10` | `sections/05:78` | Citas incidentales de *Pascendi* sin rótulo de traducción propia | **Subsanado:** añadido `(traducción propia del latín)`. |
