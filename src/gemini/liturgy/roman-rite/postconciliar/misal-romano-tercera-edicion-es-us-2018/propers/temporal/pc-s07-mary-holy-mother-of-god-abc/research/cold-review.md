# Registro de revisión independiente en frío — Solemnidad de Santa María, Madre de Dios (`PC-S07-ABC`, `es-US`)

- **Documento auditado:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s07-mary-holy-mother-of-god-abc` (viernes 1 de enero de 2027, Año litúrgico 2026–2027, Año B, Ciclo ferial I, lecturas invariables `ABC`, Leccionario n. 18)
- **Fecha de revisión y corrección:** 2026-12-21
- **Alcance de la revisión:** Revisión ciega independiente en español estadounidense (`es-US`) con verificación directa de 26 testigos primarios en `src/sources/works/` (8 pasajes de Félix Torres Amat, 9 traducciones publicadas de Sabbatismus, 16 traducciones propias sobre 12 obras griegas y latinas, Swete LXX, Robinson–Pierpont, Mame 1922, Pustet 1862, *Hadrianum* y 6 testigos consultados en inglés) y del propietario canónico compartido del formulario del Misal.
- **Dictamen inicial:** `REVISE` (**8 hallazgos bloqueantes** y **8 hallazgos de mejora / menores**).
- **Estado final tras remediación:** Todos los 8 hallazgos bloqueantes y los 8 hallazgos menores fueron resueltos íntegramente y verificados de nuevo contra las fuentes, los PDF compilados, los archivos Markdown y todas las compuertas del repositorio.

---

## 1. Resolución de los 8 hallazgos bloqueantes

1. **Numeración de homilías y sermones de san Bernardo de Claraval (en los tres documentos y archivos de investigación):**
   - Corregido en `sections/30-comentario-detallado.tex`, `sections/50-interpretacion-legislador-bajo-la-ley-adopcion.tex`, `sections/95-referencias.tex`, `sections/synthesis/40-comentario.tex`, `sections/synthesis/90-aparato.tex`, `sections/homily/90-nota.tex`, `research/renderings.toml`, `research/source-bindings.toml`, `research/source-dispositions.toml`, `research/scope.md` y `research/interpretations.md`:
     - *Missus est* (`bernard-missus-4-2-kingdom`): **Homilía IV, §2 (`4.2`)** (antes Homilía II).
     - *En la Circuncisión del Señor* (*Óleo derramado*, `bernard-circ-2-name`): **Sermón II** (`PL 183, cols. 135–138`; antes Sermón I).
     - *En la Circuncisión del Señor* (*cauterio a la Cabeza*, `bernard-circ-3-head`): **Sermón III** (`PL 183, cols. 139–142`; antes Sermón II).

2. **Fidelidad literal de Sabbatismus en `jerome-is-9-6`:**
   - Restaurada la redacción española exacta de Sabbatismus en `sections/30-comentario-detallado.tex` (`«sino que en lugar de estos seis nombres pusieron lo que no se tiene en el hebreo: “Ángel del gran consejo, y traeré paz sobre los príncipes, y su salud”.»`), armonizando también la glosa en `sections/20-textos-senalados.tex` y `sections/30-comentario-detallado.tex` y actualizando `research/renderings.toml`.

3. **Segunda persona singular en `lapide-num-6-25-26` y omisiones explícitas `[\dots]` en traducciones propias:**
   - Restaurado el singular bíblico y latino (`super te / tibi / actus tuos` -> `sobre ti / contigo / para ti / todos tus pasos`) en `lapide-num-6-25-26` (`sections/30-comentario-detallado.tex`, `sections/synthesis/40-comentario.tex` y `research/renderings.toml`), conservando el plural únicamente para la bendición cristiana final (`Benedicat vos`).
   - Restituidas las cláusulas íntegras de `Is 11, 1` (*Nazareo*) y `Miq 5, 1` (*días de la eternidad*) en `bede-hom-1-7-mary` (`sections/30-comentario-detallado.tex`).
   - Insertados los marcadores explícitos `[\dots]` en cada corte omitido de `bede-hom-1-11-circ` (`sections/50-interpretacion-legislador-bajo-la-ley-adopcion.tex`) y `aug-ps-66-5-6` (`sections/60-interpretacion-rostro-contemplacion-paz.tex` y `sections/synthesis/40-comentario.tex`).

4. **Eliminación de voz de proceso, jerga de colación/derechos y menciones defensivas al rito de 1962 en la prosa del cuerpo:**
   - Purgados `en este estudio`, `Autores portadores` (sustituido por `Testigos principales` en `sections/70-comparacion.tex` y `sections/90-alcance.tex`), `Como observó la colación textual`, `cuerpo reservado`, `pista no colacionada`, `sin colación` y las menciones defensivas a `1962` dentro de `sections/10-apertura.tex`, `sections/20-textos-senalados.tex`, `sections/30-comentario-detallado.tex`, `sections/70-comparacion.tex`, `sections/synthesis/10-inventario.tex`, `sections/synthesis/30-temas.tex` y `sections/synthesis/40-comentario.tex`. Las precisiones editoriales de derechos y colación se conservan exclusivamente en la nota inicial de `20-textos-senalados.tex`, `90-alcance.tex` y `synthesis/90-aparato.tex`.

5. **Atribución exacta de Padres de pasaje único en las aperturas de las interpretaciones:**
   - Reescritas las aperturas de `sections/50-interpretacion-legislador-bajo-la-ley-adopcion.tex` y `sections/60-interpretacion-rostro-contemplacion-paz.tex` para acreditar a cada Padre y Doctor únicamente el pasaje bíblico o doctrina que comentó, atribuyendo la convergencia del 1 de enero a la liturgia que reúne dichas lecturas.

6. **Procedencia exacta de *Marialis cultus* n. 5 y eliminación de la afirmación no vinculada sobre Orígenes:**
   - Actualizada la referencia de san Pablo VI en `sections/95-referencias.tex` y `sections/synthesis/90-aparato.tex` al enlace oficial en inglés de la Santa Sede efectivamente consultado (`.../paul-vi/en/.../hf_p-vi_exh_19740202_marialis-cultus.html`), e incluido *Marialis cultus* n. 5 en la enumeración de testigos consultados en inglés de `sections/synthesis/90-aparato.tex`.
   - Eliminada la narración de búsqueda negativa sobre Orígenes (no vinculado ni citado) y san Agustín (*Quaestiones in Numeros*) de la prosa de `sections/30-comentario-detallado.tex` y `sections/synthesis/40-comentario.tex` (y retirada *Quaestiones in Heptateuchum* de las listas de Referencias para mantener correspondencia estricta entre cuerpo y bibliografía), conservando el control negativo acotado únicamente en `research/scope.md`.

7. **Expansión de abreviaturas en primera aparición, títulos completos y ajuste exacto de Referencias:**
   - Expandidas en primera aparición `Vulgata (Vg.)`, `Patrologia Graeca (PG)`, `Patrologia Latina (PL)`, `Corpus Scriptorum Ecclesiasticorum Latinorum (CSEL)` y `Nicene and Post-Nicene Fathers (NPNF)` en `main`, y expandidos `Vulgata`, `\work{Carmen Paschale}` y `\work{Enarrationes in Psalmos}` en `synthesis`.
   - Retirada la entrada no citada de Robinson–Pierpont en `sections/synthesis/90-aparato.tex`; ajustados los cuatro lugares sobredimensionados en `sections/95-referencias.tex` (`OLM n. 18`, `Sal 66 (67), §§1--8`, `Commentarius in Isaiam I, 5, secc. 21` y `Commentarius in Numeros, cap. 6, vv. 25--27`); y añadidos san Ireneo de Lyon, santo Tomás de Aquino y san Juan Crisóstomo en `sections/homily/90-nota.tex`.

8. **Higiene de propiedad compartida en los registros de la hoja:**
   - Recortados `propers/verified.md`, `instance/manifest.md` y `research/scope.md` para remitir una sola vez con claridad al propietario canónico compartido (`../../shared/formularies/pc-s07-mary-holy-mother-of-god/propers/verified.md`) sin duplicar localizadores ni colaciones del Misal.

---

## 2. Resolución de los 8 hallazgos menores / de mejora

1. **Homilía (`sections/homily/10-homilia.tex` y `homily.pdf`):** Eliminada la lista genérica de preocupaciones cotidianas en la apertura, pulidas las tres transiciones ensayísticas hacia un ritmo oral parroquial directo y ajustada la extensión a **1\,436 palabras habladas** (~9,5–10 minutos), eliminando la página huérfana de 88 palabras y logrando 4 páginas equilibradas en `homily.pdf` (pp. 1–2 homilía completa hasta «Amén.», pp. 3–4 nota sobre las fuentes y referencias sin página derramada de derechos).
2. **Cláusulas finales truncadas en citas de Sabbatismus:** Sustituido el punto final por `[\dots]` al cierre de `leo-serm-22-2` y `bernard-circ-2-name` en `main` y `synthesis`.
3. **Fidelidad gramatical en traducciones propias:** Restaurada la segunda persona singular (`tú`) en `ambrose-lk-2-16-21` y en el §5 de `aug-ps-66-5-6` (pasando al plural `ustedes` en el §6 conforme al latín de san Agustín); vertido `pluribus de causis` como `por varias razones` en `aquinas-st-3-37-1`; y aligerado `por el hecho de que` -> `porque` en `aug-gal-30-31`.
4. **Nombres canónicos de partes de la Misa en `sections/synthesis/10-inventario.tex`:** Restituidas las denominaciones completas (`Aclamación antes del Evangelio`, `Oración sobre las ofrendas`, `Prefacio y Plegaria Eucarística`, `Antífona de la Comunión`, `Oración después de la Comunión`) preservando el encaje íntegro en la página 1.
5. **Nota textual de `Gál 4, 6` (`sections/20-textos-senalados.tex`):** Ajustada la glosa propia a `«sus corazones» (Torres Amat: «vuestros corazones»; hymon / in corda vestra)`.
6. **Títulos en prosa española del aparato:** Sustituido `Liturgical Calendar` en prosa corrida por `Calendario litúrgico 2027` (conservando el título oficial en inglés en `Referencias`) y aclarado `en la edición inglesa de El Sacramentario` en `sections/90-alcance.tex`.
7. **Fórmula interna `en prosa propia`:** Reemplazada por expresiones naturales (`en resumen`, `sin citas textuales`) en `sections/90-alcance.tex`, `sections/95-referencias.tex` y `sections/synthesis/90-aparato.tex`.
8. **Fraseología defensiva leve:** Eliminados giros defensivos en `sections/10-apertura.tex`, `sections/30-comentario-detallado.tex`, `sections/50-interpretacion-legislador-bajo-la-ley-adopcion.tex` y `sections/60-interpretacion-rostro-contemplacion-paz.tex` para afirmar los textos litúrgicos en tono positivo.
