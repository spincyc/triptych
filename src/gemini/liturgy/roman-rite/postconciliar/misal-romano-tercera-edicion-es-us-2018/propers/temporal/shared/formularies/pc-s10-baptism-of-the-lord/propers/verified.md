# Propietario verificado del formulario del Misal — El Bautismo del Señor (`PC-S10`)

- **Identificador del formulario compartido:** `pc-s10-baptism-of-the-lord` (`PC-S10`, clave del calendario `baptism-of-the-lord`, registro `pc-s10`)
- **Rito y familia de edición:** Rito romano, forma posconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; *Misal Romano, tercera edición* para EE. UU., español [`roman-missal-es-us-2018`])
- **Título litúrgico:** *In Baptismate Domini* / **El Bautismo del Señor**
- **Grado litúrgico:** Fiesta del Señor — Tabla de los días litúrgicos, Parte II, n. 5 (NUALC nn. 33, 38, 59). Cierra el Tiempo de Navidad; se celebra el domingo después del 6 de enero, o el lunes siguiente cuando la Epifanía trasladada al domingo cae el 7 o el 8 de enero (NUALC n. 38).
- **Color litúrgico:** Sin verificación local extraída en `src/sources/` (IGMR 346 no extraído).
- **Uso compartido por ciclos:** Formulario único del Misal compartido en los años A, B y C (y en el traslado al lunes cuando corresponde). Las lecturas de cada ciclo, la verificación de fechas concretas y las consultas del Leccionario pertenecen exclusivamente a cada hoja fechada consumidora (`propers/temporal/pc-s10-baptism-of-the-lord-year-{a,b,c}`).
- **Integridad del texto señalado:** `rights-limited`
- **Fecha de colación:** 2026-12-20.

---

## 1. Elementos propios del Misal, íncipits y régimen de derechos

- **Antífona de entrada — íncipit indicativo *Baptizato Domino* (`Mt 3, 16–17`):** Registrada en `propers.yaml` e indexada en el Antifonario ICEL 2010 (p. 26), pero **advertida expresamente en `propers.yaml` y `postconciliar-seasonal-collation-v1.toml` como no leída directamente sobre el Misal (pista aún sin colación)**; texto del Misal retenido; estudio en Torres Amat con aviso.
- **Acto penitencial / Aspersión:** Formas A/B/C o rito dominical de bendición y aspersión del agua (IGMR 51, aplicable en las celebraciones dominicales).
- **Gloria:** **Obligatorio** (fiesta; IGMR 53).
- **Oración colecta principal (`occurrence = 1`) — íncipit *Omnipotens sempiterne Deus, qui Christum*:** Retenida (`body_status = "removed"`; IGMR 54). No reconstruir ni parafrasear el Misal español.
- **Oración colecta alternativa (`occurrence = 2`) — íncipit *Deus, cuius Unigenitus in substantia nostrae carnis apparuit* (cuerpo latino colacionado de dominio público, Mame 1922 p. 51 / artefacto p. 165):**
  `Deus, cujus Unigenitus in substantia nostrae carnis apparuit: praesta, quaesumus; ut per eum, quem similem nobis foris agnovimus, intus reformari mereamur: Qui tecum.`
  *(Conclusión larga regida por IGMR 54; se presenta el latín con descripción española original, sin traducir para la oración vocal ni parafrasear el Misal español.)*
- **Profesión de fe (Credo):** **Obligatorio** cuando se celebra en domingo (IGMR 68; se omite si se traslada al lunes). **Secuencia:** No aplicable (IGMR 64).
- **Oración sobre las ofrendas — íncipit *Suscipe munera, Domine*:** Retenida (`body_status = "removed"`; conclusión breve, IGMR 77).
- **Prefacio propio:** Prefacio propio del Bautismo del Señor (`postconciliar:2002:preface-index:b-3`, `Index praefationum B-3`, cuerpo impreso p. 191, artefacto p. 121); texto exacto retenido.
- **Plegaria Eucarística:** Plegaria I (Canon Romano, sin *Communicantes* propio), II o III; Plegaria IV excluida por existir prefacio propio (IGMR 365 d).
- **Antífona de la Comunión — íncipit indicativo *Ecce de quo dicebat Ioannes* (`Jn 1, 32. 34`):** Registrada en `propers.yaml` e indexada en el Antifonario ICEL 2010 (p. 26), pero **advertida expresamente en `propers.yaml` y `postconciliar-seasonal-collation-v1.toml` como no leída directamente sobre el Misal (pista aún sin colación)**; texto del Misal retenido; estudio en Torres Amat con aviso.
- **Oración después de la Comunión — íncipit *Sacro munere satiati*:** Retenida (`body_status = "removed"`; conclusión breve, IGMR 89).
- **Bendición final:** Bendición ordinaria (IGMR 90).

---

## 2. Límites abiertos de colación

1. Sin ejemplar local del *Misal Romano* español (2018) ni del impreso latino de 2008.
2. Conforme a `propers.yaml` y `postconciliar-seasonal-collation-v1.toml`, las antífonas de entrada (*Baptizato Domino*) y de la Comunión (*Ecce de quo dicebat Ioannes*) no han sido colacionadas directamente sobre el Misal y conservan su estatus de pistas sin colación.
3. Permanecen retenidos la Oración colecta principal, la Oración sobre las ofrendas, la Oración después de la Comunión, el Prefacio propio e IGMR 66, 305, 313 y 346.
