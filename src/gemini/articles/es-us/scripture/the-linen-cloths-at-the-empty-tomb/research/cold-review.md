# Revisión editorial en frío — Los lienzos en el sepulcro vacío (es-US)

- **Fecha:** `2026-12-21`
- **Alcance revisado:** `publication.toml`, `main.tex`, `format.tex`, `web-edition.toml`, `generation-metadata.tex`, las diez secciones (`01` a `95`) y los registros de investigación (`scope.md`, `source-audit.md`, `source-bindings.toml`, `renderings.toml`).
- **Contraparte verificada para paridad:** `src/gemini/articles/scripture/the-linen-cloths-at-the-empty-tomb/`.
- **Aislamiento de proveedores:** Ninguna lectura de `src/claude/` ni `src/gpt/`.
- **Veredicto inicial:** `NEEDS REMEDIATION` (1 bloqueante, 6 mayores y 9 menores).
- **Estado tras subsanación (`2026-12-21`):** `SUBSANADO Y VERIFICADO`

## Hallazgos y disposición (`2026-12-21`)

### Bloqueante
- `sections/05:103` — Imperativo de *vosotros* `«Decid a sus discípulos y a Pedro»` en el bloque `own-rendering` `lapide-in-io-20-8-10`. **Subsanado:** «Digan a sus discípulos y a Pedro».

### Mayores
1. `sections/95:23`, `90:23`, `research/source-audit.md:19` — Atribución obligatoria `CC BY-SA 3.0` (`Mizardellorsa`, URL de Wikisource) y separación respecto de Migne PL 76 para san Gregorio Magno. **Subsanado.**
2. `sections/01:4` — Preposición `á` ajena dentro de las comillas de Torres Amat Jn 20, 2. **Subsanado:** `y a «aquel otro discípulo amado de Jesus»`.
3. `sections/05:20`, `research/source-audit.md:15` — Glosa `la prueba de` procedente del inglés de Marriott dentro de la cita directa del griego de Crisóstomo Hom. 87. **Subsanado:** «a partir de los sudarios acogieron de inmediato...».
4. `sections/06:4`, `07:21` — Fórmulas `consultado en la edición inglesa` en notas del cuerpo. **Subsanado:** `traducción inglesa de J.~Donovan`.
5. `sections/03:46`, `05:68` — Jerga de OCR y colación en notas del cuerpo. **Subsanado** remitiendo concisamente al Apéndice de alcance.
6. `sections/90:16` — Autorreferencia `cuya lengua en biblioteca es el inglés`. **Subsanado:** `ediciones históricas en lengua inglesa`.

### Menores
- `03:12` (eliminado `el hecho de que`), `01:6` (retirado `en dominio público` de la prosa de apertura), `01:34` (`irá delante de ustedes a Galilea`), `02:10` (`cómo se relaciona`), `05:95` (`algunos` por `aliqui`), `06:22` (`ningún paño desgarrado ni disperso`), `07:21` (integración sintáctica limpia de Rom 6, 9), `90:25` (`digitalización`), `95:22, 26, 33, 42, 44` (URL de origen CC BY-SA 4.0 de Sophia Scriptura para *De Consensu* y redacción bibliográfica limpia). **Todos subsanados.**
