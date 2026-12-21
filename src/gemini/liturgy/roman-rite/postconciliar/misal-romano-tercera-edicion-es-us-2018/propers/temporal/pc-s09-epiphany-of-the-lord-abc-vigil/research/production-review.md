# Revisión de producción — La Epifanía del Señor: Misa de la Vigilia (`PC-S09-ABC-VIGIL`)

- **Hoja:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s09-epiphany-of-the-lord-abc-vigil`
- **Ocurrencia fechada:** Tarde del sábado 2 de enero de 2027 (`2027-01-02`, antes o después de las Primeras Vísperas, anticipando el traslado dominical estadounidense del 3 de enero de 2027; Año litúrgico 2026–2027, Año dominical B, Ciclo ferial I; Leccionario n. 20, lecturas anuales invariables A, B y C)
- **Propietario compartido del formulario:** `src/gemini/liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/shared/formularies/pc-s09-epiphany-of-the-lord/propers/verified.md`
- **Fecha de verificación y remediación tras revisión fría (`research/cold-review.md`):** `2026-12-21`

## 1. Compilación de PDF sellados (`tools/print-document build`) y paginación física

| Edición | Archivo fuente | Páginas | `ModDate` / sello | `Overfull \hbox` | Anclas / presupuesto |
| :--- | :--- | :-: | :-: | :-: | :--- |
| Estudio amplio | `main.tex` | 36 | Sellado (`UTC` válido) | 0 | Rango 20–50 pp.; 12 elementos propios anclados; 30 entradas en `Referencias` usadas en el cuerpo |
| Estudio conciso | `synthesis.tex` | 10 | Sellado (`UTC` válido) | 0 | Rango 10–12 pp.; `interpretive-pagination-v1` exacto: inventario (12 filas) y panorama (4 sentidos) p. 1, cronología p. 2, `Temas y movimiento de la Misa` pp. 3–4 (todo párrafo ≤ 105 palabras), comentario integrado p. 5–10; 8 entradas en `Referencias` |
| Homilía parroquial | `homily.tex` | 3 | Sellado (`UTC` válido) | 0 | **1,461 palabras habladas** exactas (rango 1,300–1,700; cálculo estimado 10–11 min), trato consistente en *ustedes*, 6 entradas en `Referencias`, sello de revisión separado en párrafo propio |

## 2. Auditoría de edición web (`tools/web-edition` + renderizador HTML del sitio)

Verificadas las salidas Markdown y HTML de las tres ediciones contra las fuentes TeX y los PDF sellados (sin captura visual en navegador Chromium sin cabeza):

| Edición web | Palabras renderizadas | Enlaces de fragmento | Macros TeX crudas | Encabezados vacíos / MathML / `--` crudos | SHA-256 de Markdown |
| :--- | :-: | :-: | :-: | :-: | :--- |
| `pc-s09-epiphany-of-the-lord-abc-vigil` | 22,412 | 13 / 13 resueltos | 0 | 0 / 0 / 0 | `0d37da8064a446d525c909892f513d19c18d57fa11222e09bef28b5822ffba68` |
| `pc-s09-epiphany-of-the-lord-abc-vigil-synthesis` | 5,937 | 0 / 0 resueltos | 0 | 0 / 0 / 0 | `07d4f5d02572c4f250bd7c3bc881e793eb2e64f4dc6e0b5dbff492e7f6b10c16` |
| `pc-s09-epiphany-of-the-lord-abc-vigil-homily` | 2,116 | 0 / 0 resueltos | 0 | 0 / 0 / 0 | `3af5f1051d90e1ac2bbc048cf140da40ed43e67f2670309c2d35ed1acb4b4081` |

## 3. Compuertas de validación y citas

- **`research/renderings.toml`:** 38 traducciones registradas (`9` `scripture-study-text` Torres Amat, `13` `published-translation` Sabbatismus / Díaz de Beyral, `16` `own-rendering` directas desde latín y griego) respaldando 47 bloques `\begin{spanishwitness}` sin ninguna cita traducida desde el inglés.
- **`research/source-bindings.toml` y `research/source-dispositions.toml`:** 105 enlaces registrados y verificados con huellas exactas y 105 disposiciones reconciliadas 1:1 (37 fuentes restringidas, ninguna reproducida).
- **Compuertas ejecutadas tras la remediación final (todas con código de salida `0`):**
  - `tools/check-proper-components --phase scope`, `--phase content` y `--phase artifacts`
  - `tools/check-content-preflight` (batería completa y verificación por edición `research`, `synthesis`, `homily`)
  - `tools/check-generation-metadata`
  - `tools/document-schema check`
  - `tools/check-web-edition`
  - `scripts/_proper_study.py source-dispositions --mode source`
  - `tools/print-document build` (`main`, `synthesis`, `homily`)
  - Control de higiene: 0 `Overfull \hbox`, 0 guiones dobles `--` crudos, 0 etiquetas MathML y 0 rutas absolutas de anfitrión en los archivos de la hoja.
