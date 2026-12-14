# Revisión en frío independiente y remediaciones — I Domingo de Adviento, Año A (`PC-S01-A`)

- **Hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s01-first-sunday-of-advent-year-a`
- **Fecha de la revisión en frío y remediación:** 2026-12-14
- **Revisor independiente (lectura en frío a ciegas):** `2cd3a802`
- **Dictamen inicial:** `BLOCKING REMEDIATIONS REQUIRED` (7 hallazgos bloqueantes B1–B7 y 4 mejoras no bloqueantes NB1–NB4)
- **Estado tras la remediación:** Todas las remediaciones B1–B7 y NB1–NB4 aplicadas y re-verificadas frente a las 7 compuertas + `--phase artifacts` (`interpretive-pagination-v1`).

---

## 1. Remediaciones bloqueantes (B1–B7)

### B1 — Eliminación de lenguaje de auditoría, colación, flujo sin conexión y salvaguardas en el cuerpo y la síntesis
- **`sections/20-textos-asignados.tex` (L5, L19, L33, L82, L85, L102, L107):**
  - Se redujo el aviso inicial (L5) a tres frases directas para el lector (Torres Amat como texto de estudio de dominio público distinto del *Leccionario*, enlace a USCCB, aclaración de añadiduras del traductor de 1884, y reserva de oraciones protegidas bajo su íncipit latino), trasladando los pormenores de caché sin conexión y verificación únicamente a `sections/90-alcance.tex`.
  - Se eliminaron todas las fórmulas de colación, inspección y salvaguarda interna (`sin colación directa`, `sin afirmar identidad palabra por palabra`, `Al no consultarse en línea`, `no han sido inspeccionados... sin reconstrucción ni paráfrasis`). En L85 se sustituyó `Texto latino histórico verificado` por `Texto latino de dominio público`.
- **`sections/30-comentario-detallado.tex` (L5, L27, L77, L184, L209, L215, L243):**
  - Se sustituyó `los doce elementos del formulario` por `los cantos, las oraciones y las lecturas de la Misa`.
  - Se trasladó la nota sobre la laguna OCR del *Gelasianum Vetus* únicamente a `sections/90-alcance.tex` (dejando `esa antigua oración` en L27).
  - Se reemplazó `glosa(s)` en L77 y L184 por `aclaración explicativa del traductor` / `añadiduras explicativas del traductor` (conservando el título propio `la Glosa ordinaria` en santo Tomás, L68/L71).
  - Se eliminaron descargos de derechos y diario de búsqueda en L209, L215 y L243, describiendo directamente la función de *Prosint nobis* según IGMR n. 89 y manteniendo el límite de sacramentarios exclusivamente en `sections/90-alcance.tex`.
- **`sections/40-via-subida-sion-paz.tex` (L5), `sections/50-via-despertar-armas-luz.tex` (L5), `sections/70-comparacion.tex` (L5, L14), `sections/sintesis/30-temas-y-movimiento.tex` (L5, L13), `sections/sintesis/40-comentario-integrado.tex` (L5), `sections/90-alcance.tex` (L11), `sections/sintesis/90-aparato.tex` (L7):**
  - Se sustituyeron `los doce elementos` / `formulario` en prosa lectora por `las lecturas, los cantos y las oraciones de la Misa` / `la Misa` / `las demás partes de la Misa`.
  - En `sections/70-comparacion.tex` L14 se cambió `Puentes patrísticos verificados` por `Puentes patrísticos directos`.
  - En `sections/sintesis/30-temas-y-movimiento.tex` L13 se eliminó la cláusula de verificación sin conexión (reservada a `sections/sintesis/90-aparato.tex`).
  - Se reemplazó `glosas explicativas` por `añadiduras explicativas` en los apéndices y en `research/scope.md`.

### B2 — Reescritura pastoral de la homilía y retirada de `vestimos de morado` no verificado
- **`sections/homilia/10-homilia.tex`:**
  - L1: se retiró `vestimos de morado` (marcado sin verificación local en `instance/manifest.md`) y se redactó `aquí callamos el Gloria y la Palabra nos presenta tres imágenes concretas`.
  - L7–L25: se reescribió por completo en una sola voz pastoral cálida hispana en los Estados Unidos con tratamiento de *ustedes* (**1 488 palabras habladas**). Se conservaron las intuiciones patrísticas centrales (la golondrina antes del alba, el arado interior de la paz, la trampa silenciosa de «un año más», la súplica por la lluvia de la gracia en el hogar y el trabajo), nombrando de modo natural únicamente a dos Padres (**san Juan Crisóstomo** y **san Agustín**), sin fechas ni credenciales (`Hace casi ochocientos años`), sin explicaciones filológicas en el púlpito, sin acumulación de autoridades por párrafo, sin mención académica a Cornelio a Lápide, sin imperativos magistrales repetidos (`Escuchen / Miren / Observen / Noten`) y sin esquema enumerado `Primero... Segundo... Tercero...`.
- **`sections/homilia/90-nota.tex`:** se actualizó el recuento exacto a **1 488 palabras** y se mantuvieron todos los loci patrísticos que nutren la predicación.

### B3 — Atribuciones completas de licencias CC BY-SA 4.0, CC BY-SA 3.0 y CC0 1.0
- **`research/scope.md`, `sections/90-alcance.tex`, `sections/95-referencias.tex`, `sections/sintesis/90-aparato.tex`, `sections/homilia/90-nota.tex`:**
  - San Agustín (*Enarrationes in Psalmos*, `Sal 24 [25]`): acreditado a **Corpus Corporum (Universidad de Zúrich)** y **colaboradores de Wikisource en latín**, con enlace a `https://la.wikisource.org/wiki/Enarrationes_in_Psalmos_(ed._Migne)/3` y `https://creativecommons.org/licenses/by-sa/4.0/` (y crédito paralelo en `Sal 84 [85]`).
  - San Gregorio Magno (*Homiliae in Evangelia*, hom. 13): acreditado a **Mizardellorsa** y **colaboradores de Wikisource en latín**, con enlace a `https://la.wikisource.org/wiki/Homiliarum_in_Evangelia` y `https://creativecommons.org/licenses/by-sa/3.0/`.
  - Obras latinas normalizadas de **Sophia Scriptura** (CC BY-SA 4.0): enlace a `https://sophiascriptura.com/` y `https://creativecommons.org/licenses/by-sa/4.0/`.
  - Obras bajo **CC0 1.0** (Sophia Scriptura griego, Lapide.org, Emendatio Torres Amat): enlace explícito a `https://creativecommons.org/publicdomain/zero/1.0/`.

### B4 — Prefacio de Adviento, distinciones de IGMR n. 365a–d y citas latinas exactas de sacramentarios
- **`sections/10-apertura.tex` (L21), `sections/20-textos-asignados.tex` (L82), `sections/30-comentario-detallado.tex` (L213), `sections/sintesis/10-inventario.tex` (L14), `sections/sintesis/30-temas-y-movimiento.tex` (L33), `sections/sintesis/40-comentario-integrado.tex` (L61):** se sustituyó `uno de los dos prefacios propios de Adviento` por `el Prefacio propio de Adviento`, conservando la nota de inventario de dos prefacios en `sections/90-alcance.tex`.
- **`sections/80-resolucion-liturgica.tex` (L25) y referencias paralelas:** se restablecieron las cuatro distinciones de IGMR n. 365a–d (Plegaria Eucarística III preferida en domingos con prefacio propio [365c]; Plegaria I adecuada en domingos sin insertos propios de Adviento [365a]; Plegaria II especialmente apta para ferias pero permitida con prefacio propio [365b]; Plegaria IV excluida por prefacio invariable [365d]).
- **`sections/30-comentario-detallado.tex` (L27 y L209):** se corrigieron los términos latinos exactos según los testigos verificados: `\latin{in operibus iustis}` (Wilson, 1894, p. 218, en lugar de `iustis operibus`), y `\latin{munera quae de tuis offerimus collata beneficiis}` junto con `\latin{nostrae devotioni concedis effici temporalis}` (2002: `\latin{temporali}`) en L209 (retirando las formas inexistentes `de tuis muneribus` y `temporali devotione`).

### B5 — Eliminación de las 7 colisiones interpretativas de `*lectura*`
- **`sections/30-comentario-detallado.tex` (L184, L193, L235), `sections/40-via-subida-sion-paz.tex` (L13, L21), `sections/sintesis/40-comentario-integrado.tex` (L13, L41):** se sustituyeron todos los usos interpretativos de `lectura`/`lecturas` por `interpretación`, `interpretaciones` o `comentario`.

### B6 — Desarrollo de toda abreviatura en su primera aparición dentro de cada edición independiente
- **`main.tex`:** `IGMR` en `10-apertura.tex`, `CEM` y `USCCB` en `20-textos-asignados.tex` L5, `OLM` en `20-textos-asignados.tex` L31, `PL`, `PG` y `CSEL` en su primera aparición en `30-comentario-detallado.tex`, y `NUALC` en `80-resolucion-liturgica.tex` L7.
- **`synthesis.tex`:** `IGMR` en `sintesis/10-inventario.tex`, `NUALC` y `USCCB` en `sintesis/30-temas-y-movimiento.tex`, `CEM`, `OLM`, `PL`, `CSEL` y `PG` en `sintesis/90-aparato.tex` (retirando siglas bibliográficas sin desarrollar de `sintesis/30` y `sintesis/40`).
- **`homily.tex`:** `USCCB`, `CEM`, `IGMR`, `PL`, `CSEL` y `PG` desarrollados en su primera aparición en `homilia/90-nota.tex`.

### B7 — Corrección de `el hecho de que`, `introduce` y concordancia pronominal
- **`sections/30-comentario-detallado.tex` (L71) y `sections/sintesis/40-comentario-integrado.tex` (L16, `tomas-is-2-4`):** sustituido `Pero en contra está el hecho de que después hubo muchas guerras.` por `Pero en contra se opone que después hubo muchas guerras.`
- **`sections/30-comentario-detallado.tex` (L101):** sustituido `introduce` por `señala`.
- **`sections/30-comentario-detallado.tex` (L127, `crisostomo-rm-13-11-12`):** unificado el número gramatical con *ustedes*: `que los hacen resplandecer más que un rayo de sol y los colocan en completa seguridad`.

---

## 2. Mejoras no bloqueantes (NB1–NB4)

1. **NB1 — Estilo español limpio:** retiradas las aperturas `Lejos de...` en `10-apertura.tex` L4, `50-via-despertar-armas-luz.tex` L13 y `sintesis/40-comentario-integrado.tex` L33; `el desacuerdo productivo` → `el desacuerdo real` (`40-:11`); `asume como eje` → `se centra en` (`70-:23`); suprimido el cierre autorreferencial en `40-:21`; sustituido `realizan`/`realizada` por `hacen` / `la paz obrada por Cristo` en `60-:5, 15`, `30-:71` y `sintesis/40-:16`.
2. **NB2 — Remisión exacta al apéndice cronológico:** reemplazadas las cuatro menciones de `apéndice cronológico` en `30-comentario-detallado.tex` (L31, L85, L121, L157) por `\hyperref[sec:date-location]{Fecha y lugar de los textos bíblicos}`.
3. **NB3 — Precaución oficial sobre el salterio USCCB y añadiduras de Torres Amat:** incorporada la precisión exacta sobre permisos de publicación del salterio mexicano y uso parroquial de otras traducciones aprobadas (IGMR n. 61) en `80-resolucion-liturgica.tex`, `90-alcance.tex`, `sintesis/90-aparato.tex`, `homilia/90-nota.tex` y `research/scope.md`; completada en `90-alcance.tex`, `sintesis/90-aparato.tex` y `research/scope.md` la lista de añadiduras explicativas de Torres Amat con `Sal 121 (122), 3, 6 y 7` y `Rm 13, 11`.
4. **NB4 — IGMR española USCCB (© 2019) y limpieza de `web-edition.toml`:** consignada la edición española estadounidense de la IGMR (USCCB, © 2019, texto protegido no reproducido) junto al texto latino de 2002 en `95-referencias.tex`, `sintesis/90-aparato.tex` y `homilia/90-nota.tex`, documentando en `research/scope.md` la consulta local de registros normativos estadounidenses por figurar la IGMR española como `storage = "restricted"`. Se depuró `web-edition.toml` conservando únicamente `eligibility = "eligible"`, `blocking_constructs = []` y `reviewed = "2026-12-14"` para la auditoría y sellado coordinados de la edición web.
