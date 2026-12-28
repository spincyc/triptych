# Revisión de producción — II Domingo del Tiempo Ordinario (Año B) (`PC-S28-B`)

- **Documento:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s28-second-sunday-in-ordinary-time-year-b` (`es-US`, Google Gemini)
- **Ocurrencia fechada:** Domingo **17 de enero de 2027** (Año litúrgico 2026–2027, Ciclo dominical B / Ciclo ferial I; Domingo del Tiempo Ordinario, Tabla de los días litúrgicos, Parte II, n. 6; NUALC nn. 4, 43–44 y 59; se omite sin conmemoración la memoria obligatoria de san Antonio, abad, 17 de enero; OLM 1981 n. 65; Leccionario n. 65)
- **Propietario compartido del Misal:** [`../shared/ordinary-time/weeks/02/propers/verified.md`](../shared/ordinary-time/weeks/02/propers/verified.md)
- **Fecha de verificación (posremediación de revisión ciega independiente):** `2026-12-28`

---

## 1. Métricas finales verificadas (PDF y web, con historial de iteraciones)

Compilación mediante `tools/print-document build` (`TEXMFVAR=/tmp/texmf-var`, `TEXMFCONFIG=/tmp/texmf-config`) y auditoría web mediante `tools/web-edition` con `Markdown 3.11.4` fijado:

| Edición | Punto de entrada | Páginas PDF | Errores / refs sin definir / desbordes | Palabras renderizadas web (pre → posremediación) | Enlaces internos / macros crudas / `<th>` vacíos | SHA-256 Markdown final |
| :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| **Estudio amplio** | `main.tex` | **38** (rango 20–50) | 0 / 0 / 0 | 22 160 → **22 242** | 53 de 53 / 0 / 0 | `b318c6e807a38ecc989245c1aff4c7f71b1c30128789799f4aad8f8278c26a8f` |
| **Estudio conciso** | `synthesis.tex` | **11** (rango 10–12) | 0 / 0 / 0 | 6 877 → **6 785** | 0 de 0 / 0 / 0 | `a98b5f97b761b66189613690321e109bdbc537821eb528bb68b63bad6a005113` |
| **Homilía parroquial** | `homily.tex` | **4** (rango 4–5) | 0 / 0 / 0 | 2 441 (**1 468** habladas) → **2 435** (**1 462** habladas; rango 1 300–1 700) | 0 de 0 / 0 / 0 | `600033be6c2ffc3aa1dcd85f1588543f7fc50e810038a74d048455d3ee7fcdb1` |

### Auditoría física y visual de paginación (`interpretive-pagination-v1`)
- **`synthesis.pdf` (11 páginas; todas las 11 páginas inspeccionadas visualmente en PNG):**
  - `triptych:concise:inventory:start..end`: **p. 1** (`\abspage{1}`) — los 12 elementos del propio con nombres posconciliares completos y gramaticales (`liturgical-terms-es-us-v1.toml`) caben limpiamente en la mitad superior de la p. 1.
  - `triptych:concise:overview:start..end` y los cuatro sentidos (`literal`, `allegorical`, `moral`, `anagogical`): **p. 1** (`\abspage{1}`).
  - `triptych:concise:chronology:start..end`: **p. 2 exclusivamente** (`\abspage{2}`–`\abspage{2}`; 17 filas generadas de orientación en una sola página).
  - `triptych:concise:themes:start..end`: **pp. 3–4** (`\abspage{3}`–`\abspage{4}`; ritmo variado sin plantilla repetida; todos los párrafos ≤ 110 palabras y ≤ 2 párrafos consecutivos).
  - `triptych:concise:commentary:start`: **p. 5** (`\abspage{5}`, cerrando al pie de la p. 9 con cabecera `Comentario integrado`).
  - `Alcance, resolución litúrgica y referencias` + `Fuentes de la cronología bíblica` + colofón de derechos: **pp. 10–11** (cabecera uniforme `Alcance y referencias` en ambas páginas; p. 11 llena al ~90 %, **0 páginas de colofón huérfano**).
- **`homily.pdf` (4 páginas; todas las 4 páginas inspeccionadas visualmente en PNG):**
  - Texto hablado (**1 462 palabras**, ~10 min, unificado en torno a un solo hilo predicativo con diálogo bíblico directo y una única respuesta concreta de cierre): **pp. 1–2** (cierra limpiamente al pie de la columna 2 de la p. 2, **0 colas huérfanas**).
  - `Nota sobre las fuentes y la predicación` + `Referencias` + colofón: **pp. 3–4** equilibradas.
- **`main.pdf` (38 páginas; portada, apertura y páginas finales inspeccionadas visualmente en PNG):**
  - Índice completo con `Referencias` incluidas, título oficial `II Domingo del Tiempo Ordinario`, cabecera de una sola línea, **0 errores**, **0 referencias sin definir**, **0 desbordes**, p. 38 equilibrada con `Fuentes de la cronología bíblica` y colofón.

---

## 2. Resumen de remediación frente a `research/cold-review.md`

Se atendieron íntegramente los **8 hallazgos bloqueantes (`B1`–`B8`)** y los **6 hallazgos consultivos (`A1`–`A6`)** registrados en [`research/cold-review.md`](cold-review.md): título litúrgico oficial `II Domingo del Tiempo Ordinario` (`B1`); fidelidad integral sin omisiones ni suavizados silenciosos en todas las citas `own-rendering` (`B2`); corrección de santo Tomás *Super Ioannem* c. 1, lect. 9 (`Jn 1, 15`), san Beda sobre `1 Jn 4, 16`, san Agustín *Tractatus VII* (`petra = Ecclesia`), críticas textuales de `1 Sam 3, 10` y `Sal 40 (39)` en `propers/verified.md`, san Ambrosio *De Abraham* I, 25 (`1 Cor 6, 16`) y santo Tomás `ST III, q. 14, a. 3, ad 1` (`B3`); divulgación de límites de la reimpresión 2008 y de las antífonas *Vel* sin colación y limpieza del catálogo inglés en `90-alcance.tex` y `synthesis/90-aparato.tex` (`B4`); purga de jerga de esquema y autonarración editorial (`B5`); despliegue de todas las siglas en su primer uso y nombres posconciliares completos en la p. 1 de `synthesis` (`B6`); atribución local `Inversiones San Juan Diego / Sabbatismus, CC BY-SA 4.0` en las citas de Sabbatismus (`B7`); reescritura de la homilía con diálogo bíblico directo, foco unificado y cierre sin fórmula estereotipada ni lista triple (`B8`, `A5`); y refinamientos consultivos (`A1`–`A4`, `A6`: cabecera en p. 10, `san Rábano Mauro`, notas multipasaje y afinaciones de traducción, transparencia de cursivas aplanadas de Torres Amat y ritmo de `synthesis/30` y `40`).

---

## 3. Enlaces de fuentes y controles de calidad

- **Delegación estricta al propietario compartido (`weeks/02`):** `publication.toml`, `research/review-dependencies.toml`, `instance/manifest.md`, `propers/verified.md` y `research/context.md` delegan la colación histórica del Misal y el régimen de derechos a `../shared/ordinary-time/weeks/02/propers/verified.md` y `../registry/*`.
- **Enlaces y disposiciones (`109` enlaces / `109` disposiciones 1 a 1):** `43` controles no exegéticos (`not-commentary`), `6` registros catalogados restringidos (`lead`), `54` pasajes patrísticos admitidos con aristas Catena verificadas (`admitted`, incluidos los 2 pasajes publicados en español de Sabbatismus; santo Tomás `1.9-witness` reclasificado a `doctrinal-illumination`) y `6` registros diferidos con criterios faltantes y alcances canónicos Vulgata (`deferred`, con `III.14.3.reply-1` añadido a `sth4002`).
- **Renderizaciones registradas (`research/renderings.toml`):** `39` claves (`8` Torres Amat `scripture-study-text`, `2` Sabbatismus CC BY-SA 4.0 `published-translation`, `29` directas del latín y griego `own-rendering`); `47` bloques `spanishwitness` verificados entre el estudio amplio (`39`) y el estudio conciso (`8`), **0** mediaciones inglesas y **0** formas de *vosotros* en la prosa o en las traducciones propias.
- **Referencias verificadas:** `58` entradas en `Referencias` entre las tres ediciones (`100 %` usadas en el cuerpo correspondiente).
