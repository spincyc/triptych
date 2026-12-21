# Registro de revisión de producción y compilación — Solemnidad de Santa María, Madre de Dios (`PC-S07-ABC`, `es-US`)

- **Documento:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s07-mary-holy-mother-of-god-abc`
- **Fecha de verificación:** 2026-12-21
- **Estado:** Aprobado tras remediación completa de la revisión en frío (`research/cold-review.md`).

---

## 1. Compilación oficial en PDF (`tools/print-document build`)

Los tres documentos fueron compilados con `tools/print-document build --output-format pdf` desde sus fuentes canónicas tras la remediación final:

| Edición | Páginas | `Overfull \hbox` | Sello `Última revisión` (UTC) | `ModDate` del PDF | Comprobaciones de maquetación |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Estudio amplio (`main`)** | **35** | **0** | `2026-12-21T19:49:09Z` | `Mon Dec 21 13:49:09 2026 CST` | Dentro del rango 20–50 pp.; sin desbordamientos ni referencias indefinidas. |
| **Estudio conciso (`synthesis`)** | **12** | **0** | `2026-12-21T20:04:39Z` | `Mon Dec 21 14:04:39 2026 CST` | Dentro del rango 10–12 pp.; cumple exactamente `interpretive-pagination-v1`: p. 1 inventario + panorama de los 4 sentidos (`literal`, `allegorical`, `moral`, `anagogical`), p. 2 tabla cronológica, pp. 3–4 temas y movimiento, p. 5+ comentario integrado y aparato. |
| **Homilía (`homily`)** | **4** | **0** | `2026-12-21T20:05:23Z` | `Mon Dec 21 14:05:23 2026 CST` | Distribución equilibrada: pp. 1–2 homilía hablada íntegra (**1\,436 palabras habladas** terminando en «Amén.» en p. 2), pp. 3–4 nota sobre las fuentes, referencias y pie de derechos (sin página huérfana ni derrame de solo derechos). |

---

## 2. Edición web (Markdown y renderizador HTML del sitio)

Las tres salidas Markdown fueron generadas con el convertidor del repositorio (`tools/web-edition` vía `publication_output` + `product_record`) y auditadas contra el renderizador Python-Markdown del sitio (`scripts/_markdown_render.py`, sin captura de navegador Chromium sin cabeza), registrándose en `web-edition.toml`:

| Edición | Palabras renderizadas | Enlaces de fragmento | Macros TeX / `<th>` vacíos / MathML | SHA-256 de Markdown |
| :--- | :---: | :---: | :---: | :--- |
| `main` | **21\,896** | 12 / 12 resueltos | 0 / 0 / 0 | `3d1b77ba6d6663300dd83a004646d3545404a27f18a06bd533d1ba603d229f23` |
| `synthesis` | **6\,905** | 0 / 0 resueltos | 0 / 0 / 0 | `87927b9a0387bd9d1b113bffeea533f02949cc2ae92910b6a453b5d3a9ab5147` |
| `homily` | **2\,451** (1\,436 habladas) | 0 / 0 resueltos | 0 / 0 / 0 | `2a190ab81d4c33c290361de82ade7d005b3d7af9512c1989f58e605b0933a14c` |

---

## 3. Compuertas mecánicas y de fuentes

Todas las compuertas del repositorio se ejecutaron sobre la versión final remediada con código de salida `0`:

- `tools/print-document build` (`main`, `synthesis`, `homily`): `exit 0`
- `tools/check-proper-components --phase scope`: `exit 0`
- `tools/check-proper-components --phase content`: `exit 0`
- `tools/check-proper-components --phase artifacts`: `exit 0`
- `tools/check-content-preflight` (`--edition research`, `--edition synthesis`, `--edition homily` y `--edition leaf`): `exit 0`
- `tools/check-generation-metadata`: `exit 0`
- `tools/document-schema check`: `exit 0`
- `tools/check-web-edition`: `exit 0`
- `python3 scripts/_proper_study.py --mode source ... source-dispositions`: `exit 0` (99 vinculaciones y disposiciones)
