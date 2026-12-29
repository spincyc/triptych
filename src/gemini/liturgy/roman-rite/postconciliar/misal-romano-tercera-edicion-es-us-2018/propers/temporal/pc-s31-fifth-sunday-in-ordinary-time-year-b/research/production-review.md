# Revisión de producción — V Domingo del Tiempo Ordinario (Año B) (`PC-S31-B`)

- **Documento:** `liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/propers/temporal/pc-s31-fifth-sunday-in-ordinary-time-year-b` (`es-US`, Google Gemini)
- **Ocurrencia fechada:** Domingo **7 de febrero de 2027** (Año litúrgico 2027, Ciclo dominical B / Ciclo ferial I; Domingo del Tiempo Ordinario, Tabla de los días litúrgicos, Parte II, n. 6; NUALC nn. 4, 43–44 y 59; sin memoria coincidente el 7 de febrero; último domingo del Tiempo Ordinario antes del Miércoles de Ceniza, 10 de febrero de 2027; OLM 1981 n. 74; Leccionario n. 74)
- **Propietario compartido del Misal:** [`../shared/ordinary-time/weeks/05/propers/verified.md`](../shared/ordinary-time/weeks/05/propers/verified.md)
- **Fecha de verificación:** `2026-12-29`

---

## 1. Métricas finales verificadas (PDF y web)

Compilación mediante `tools/print-document build` (`TEXMFVAR=/tmp/texmf-var`, `TEXMFCONFIG=/tmp/texmf-config`) y auditoría web mediante `tools/web-edition` con `Markdown 3.11.4` fijado:

| Edición | Punto de entrada | Páginas PDF | Errores / refs sin definir / desbordes | Palabras renderizadas web | Enlaces internos / macros crudas / `<th>` vacíos | SHA-256 Markdown final |
| :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| **Estudio amplio** | `main.tex` | **38** (rango 34–42) | 0 / 0 / 0 | **22 747** | 56 de 56 / 0 / 0 | `3b8f9f3114419f540692ae4f55a07c69b2049b781476c8c6d3adba59c4850cc7` |
| **Estudio conciso** | `synthesis.tex` | **11** (rango 10–12) | 0 / 0 / 0 | **6 543** | 0 de 0 / 0 / 0 | `e8b3cac37b5324eefdeda36bec5bd1a1e3d48eb88978b758cf6ff2007edef24b` |
| **Homilía parroquial** | `homily.tex` | **4** (rango 3–4) | 0 / 0 / 0 | **2 463** (**1 430** habladas; rango 1 300–1 700) | 0 de 0 / 0 / 0 | `a5f5790a53acc43ae5687f62f5b38dec571e93dbbda3cc91f80733b309b9e0ac` |

### Auditoría física y visual de paginación (`interpretive-pagination-v1`)
- **`synthesis.pdf` (11 páginas; todas las 11 páginas inspeccionadas visualmente en PNG):**
  - `triptych:concise:inventory:start..end`: **p. 1** (`\abspage{1}`) — los 12 elementos del propio y la convención explícita de numeración de salmos caben limpiamente en la mitad superior de la p. 1.
  - `triptych:concise:overview:start..end` y los cuatro sentidos (`literal`, `allegorical`, `moral`, `anagogical`): **p. 1** (`\abspage{1}`).
  - `triptych:concise:chronology:start..end`: **p. 2 exclusivamente** (`\abspage{2}`–`\abspage{2}`; 13 filas generadas de orientación en una sola página).
  - `triptych:concise:themes:start..end`: **pp. 3–4** (`\abspage{3}`–`\abspage{4}`, cerrando con párrafo conclusivo equilibrado en la p. 4).
  - `triptych:concise:commentary:start`: **p. 5** (`\abspage{5}`, cerrando a mitad de la p. 9 sin líneas huérfanas).
  - `Alcance, resolución litúrgica y referencias` + `Fuentes de la cronología bíblica` + colofón de derechos: **pp. 10–11** (p. 11 equilibrada con colofón integrado, **0 páginas de colofón huérfano**).
- **`homily.pdf` (4 páginas; todas las 4 páginas inspeccionadas visualmente en PNG tras remediación):**
  - Texto hablado (**1 430 palabras**, ~10 min a 135–145 ppm, trato pastoral estadounidense *ustedes* + *nosotros* inclusivo): **pp. 1–2** a dos columnas perfectamente equilibradas al mismo nivel inferior en ambas páginas (**0 colas huérfanas**; eliminada la palabra suelta *salido.*).
  - `Nota sobre las fuentes y la predicación` + `Referencias` + colofón: **pp. 3–4** equilibradas (**0 páginas de colofón huérfano**).
- **`main.pdf` (38 páginas; últimas 3 páginas inspeccionadas visualmente en PNG tras remediación):**
  - Cabeceras exactas (`Alcance y límites` en p. 36 tras insertar `\clearpage` antes de `\runninghead{Referencias}`, y `Referencias` en pp. 37–38), **38 páginas** exactas con **0 desbordes** y el colofón integrado limpiamente en la p. 38.
  - Revisión ciega independiente (`B1`–`B7` y `A1`–`A6`) remediada íntegramente y documentada en [`research/cold-review.md`](cold-review.md).

---

## 2. Disciplina de fuentes, derechos y verificaciones automáticas

- **Delegación estricta al propietario compartido (`weeks/05`):** La colación histórica del Misal y el régimen de derechos se delegan a `../shared/ordinary-time/weeks/05/propers/verified.md`. En las tres ediciones se respetan rigurosamente los límites: Antífona de entrada (*Venite, adoremus Deum*, `Sal 95 [94], 6-7`) señalada sin colación textual; Oración sobre las ofrendas (`ot-5-complete-la`) rotulada expresamente como reconstrucción latina de estudio no oficial (tradición gelasiana, Wilson 1894); Oración después de la Comunión (*Deus, qui nos de uno pane*, `body_status = "removed"`, `rights-withheld`) citada estrictamente por su íncipit latino de seis palabras, con cero reproducción ni extrapolación; aviso oficial de la USCCB sobre el *Leccionario* mexicano para los salmos responsoriales (`https://bible.usccb.org/es/bible/lecturas/020727.cfm`).
- **Enlaces y disposiciones (`74` enlaces / `74` disposiciones 1 a 1):** `30` controles no exegéticos (`not-commentary`), `6` registros catalogados restringidos o remotos (`lead`), `10` pasajes patrísticos/escolásticos admitidos con aristas Catena verificadas (`admitted`) y `28` artefactos patrísticos/escolásticos locales diferidos (`deferred`) con criterios faltantes y alcances canónicos Vulgata. **0 mediaciones inglesas.**
- **Renderizaciones registradas (`research/renderings.toml`):** `44` claves (`8` Torres Amat `scripture-study-text`, `10` Sabbatismus CC BY-SA 4.0 `published-translation` con atribución explícita a Inversiones San Juan Diego, `26` directas del latín y griego `own-rendering`); `44` bloques `spanishwitness` en el estudio amplio y `9` en el estudio conciso; **0** formas de *vosotros* en la prosa o en las 26 traducciones propias.
- **Precisiones patrísticas verificadas:** Atribución de la espera del ocaso sabático en `Mc 1, 32` estrictamente a Teofilacto de Ocrida (*Catena Aurea in Marcum*); tríada exacta de `ST III, q. 40, a. 1, ad 3` (descanso corporal `Mc 6, 31`, oración `Lc 6, 12`, evitar el favor humano `Mt 5, 1`); san Roberto Belarmino sobre `Sal 94 (95), exp. 8` (*hodie*); salvedad histórica de Constantinopla II (553, *Tres Capítulos*) para Teodoreto de Ciro en las ediciones autónomas donde se cita.
