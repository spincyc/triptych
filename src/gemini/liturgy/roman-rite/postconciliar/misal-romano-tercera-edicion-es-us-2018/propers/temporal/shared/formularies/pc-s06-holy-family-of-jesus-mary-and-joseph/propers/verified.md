# Propietario verificado del formulario del Misal — La Sagrada Familia de Jesús, María y José (`PC-S06`)

- **Identificador del formulario compartido:** `pc-s06-holy-family-of-jesus-mary-and-joseph` (`PC-S06`, clave del calendario `holy-family`, registro `pc-s06`)
- **Rito y familia de edición:** Rito romano, forma posconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; *Misal Romano, tercera edición* para EE. UU., español [`roman-missal-es-us-2018`])
- **Título litúrgico:** *Sanctae Familiae Iesu, Mariae et Ioseph* / **La Sagrada Familia de Jesús, María y José**
- **Grado litúrgico:** Fiesta del Señor — Tabla de los días litúrgicos, Parte II, n. 5 (NUALC nn. 35 a, 59). Se celebra el domingo dentro de la Octava de Navidad (26–31 de diciembre) o el 30 de diciembre si no cae domingo en ese lapso. Como Fiesta del Señor (n. 5), prevalece sobre las fiestas de santos (n. 7) que concurran entre el 26 y el 28 de diciembre.
- **Color litúrgico:** Sin verificación local extraída en `src/sources/` (IGMR 346 no extraído).
- **Uso compartido por ciclos:** Formulario único del Misal compartido en los años A, B y C (y en la ocurrencia ferial del 30 de diciembre). Las lecturas de cada ciclo, la verificación de fechas concretas y las consultas del Leccionario pertenecen exclusivamente a cada hoja fechada consumidora (`propers/temporal/pc-s06-holy-family-of-jesus-mary-and-joseph-year-{a,b,c}`).
- **Integridad del texto señalado:** `rights-limited`
- **Fecha de colación:** 2026-12-20.

---

## 1. Elementos propios del Misal, íncipits y régimen de derechos

- **Antífona de entrada — íncipit indicativo *Venerunt pastores festinantes* (`Lc 2, 16`):** Registrada en `propers.yaml` e indexada en el Antifonario ICEL 2010 (p. 21), pero **advertida expresamente en `propers.yaml` y `postconciliar-seasonal-collation-v1.toml` como no leída directamente sobre el Misal (pista generada aún sin colación)**; el texto del Misal permanece retenido; estudio bíblico en Torres Amat con aviso.
- **Acto penitencial / Aspersión:** Formas A/B/C o rito dominical de aspersión (IGMR 51, aplicable en las celebraciones dominicales).
- **Gloria:** **Obligatorio** (fiesta; IGMR 53).
- **Oración colecta (*Deus, qui praeclara nobis*, IGMR 54), Oración sobre las ofrendas (*Hostiam tibi placationis offerimus*, IGMR 77), Oración después de la Comunión (*Quos caelestibus reficis sacramentis*, IGMR 89):** Los tres íncipits constan en `propers.yaml`, y las tres oraciones figuran con `body_status = "removed"` en `postconciliar-proper-latin-provenance-v1.toml` (sin cuerpo latino colacionado de dominio público admitido); ningún texto del *Misal Romano* español se posee ni reproduce. No reconstruir ni importar las oraciones de la Misa de 1962.
- **Secuencia:** No aplicable (IGMR 64).
- **Profesión de fe (Credo):** **Obligatorio** cuando se celebra en domingo (IGMR 68; se omite en la ocurrencia ferial del 30 de diciembre).
- **Prefacio:** Prefacios de la Natividad del Señor I–III (`postconciliar:preface:nativity-1..3`, artefacto pp. 311–346); texto exacto retenido.
- **Plegaria Eucarística:** Plegaria I (Canon Romano con *Communicantes* de la Octava de Navidad), II o III; Plegaria IV excluida (IGMR 365 d).
- **Antífona de la Comunión — íncipit indicativo *Deus noster in terris visus est* (`Bar 3, 38`):** Registrada en `propers.yaml` e indexada en el Antifonario ICEL 2010 (p. 21), pero **advertida expresamente en `propers.yaml` y `postconciliar-seasonal-collation-v1.toml` como no leída directamente sobre el Misal (pista generada aún sin colación)**; texto del Misal retenido; estudio bíblico en Torres Amat con aviso.
- **Bendición final:** Bendición ordinaria o Bendición solemne facultativa de Navidad (`postconciliar:2002:solemn-blessings:2`, p. 371; IGMR 90); texto exacto retenido.

---

## 2. Límites abiertos de colación

1. Sin ejemplar local del *Misal Romano* español (2018) ni del impreso latino de 2008; ninguna de las tres oraciones propias cuenta con testigo latino colacionado de dominio público en `postconciliar-proper-latin-provenance-v1.toml`.
2. Conforme a `propers.yaml` y `postconciliar-seasonal-collation-v1.toml`, las antífonas de entrada (*Venerunt pastores festinantes*) y de la Comunión (*Deus noster in terris visus est*) no han sido colacionadas directamente sobre las páginas del Misal y conservan su estatus de pistas sin colación.
3. IGMR 66, 305, 313, 346 (color litúrgico) y los textos íntegros de los Prefacios, *Communicantes* y Bendición solemne n. 2 permanecen sin extracción local.
