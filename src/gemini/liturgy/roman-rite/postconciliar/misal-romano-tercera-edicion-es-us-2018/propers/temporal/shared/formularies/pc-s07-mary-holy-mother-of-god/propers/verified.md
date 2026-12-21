# Propietario verificado del formulario del Misal — Solemnidad de Santa María, Madre de Dios (`PC-S07`)

- **Identificador del formulario compartido:** `pc-s07-mary-holy-mother-of-god` (`PC-S07`, clave del calendario `mary-mother-of-god`, registro `pc-s07`)
- **Rito y familia de edición:** Rito romano, forma posconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; *Misal Romano, tercera edición* para EE. UU., español [`roman-missal-es-us-2018`])
- **Título litúrgico:** *In Octava Nativitatis Domini — Sollemnitas Sanctae Dei Genetricis Mariae* / **Solemnidad de Santa María, Madre de Dios** (1 de enero)
- **Grado litúrgico:** Solemnidad — Tabla de los días litúrgicos, Parte I, n. 3 (NUALC nn. 35 f, 59). Fija el 1 de enero, Octava de la Natividad del Señor, caiga en domingo o en feria; día de precepto en las diócesis de los Estados Unidos (salvo cuando cae en sábado o lunes conforme a la norma complementaria de la USCCB de 1991 al c. 1246 §2; el viernes 1 de enero de 2027 conserva la obligación).
- **Color litúrgico:** Sin verificación local extraída en `src/sources/` (IGMR 346 no extraído).
- **Uso compartido por ciclos:** Formulario único del Misal con lecturas anuales invariables en los años A, B y C (`PC-S07-ABC`, Leccionario n. 18). La verificación de fechas concretas y lecturas del Leccionario pertenece exclusivamente a la hoja consumidora (`propers/temporal/pc-s07-mary-holy-mother-of-god-abc`).
- **Integridad del texto señalado:** `rights-limited`
- **Fecha de colación:** 2026-12-21.

---

## 1. Elementos propios del Misal (`PC-S07-ABC`)

Conforme a `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` y `postconciliar-proper-latin-provenance-v1.toml`, **ambas antífonas de entrada y la oración colecta** cuentan con cuerpos latinos colacionados de dominio público admitidos (Tours Mame 1922 pp. 49* y 21; Pustet Ratisbona 1862 p. 30, en conformidad con la enmienda de 2008). Ningún texto español del *Misal Romano* (2018) se posee, reproduce ni parafrasea de cerca.

- **Antífona de entrada — Opción 1 (*Salve, sancta Parens*, Sedulio; cuerpo latino colacionado de dominio público, Mame 1922 p. 49* / artefacto p. 927):**
  `Salve, sancta Parens, enixa puerpera Regem, qui caelum terramque regit in saecula saeculorum.`
  *(Par alternativo [*Vel*] con la Opción 2; descripción española original sin traducir para la oración vocal ni reproducir el Misal español.)*
- **Antífona de entrada — Opción 2 (*Lux fulgebit hodie super nos*, `Is 9, 1. 5; Lc 1, 33` [cita actualizada en *Notitiae* 44 (2008), p. 370]; cuerpo latino colacionado de dominio público, Mame 1922 p. 21 / artefacto p. 135):**
  `Lux fulgebit hodie super nos, quia natus est nobis Dominus; et vocabitur admirabilis, Deus, Princeps pacis, Pater futuri saeculi: cuius regni non erit finis.`
  *(Versículos bíblicos subyacentes en Torres Amat con aviso de texto de estudio.)*
- **Gloria:** **Obligatorio** (solemnidad; IGMR 53).
- **Oración colecta — íncipit *Deus, qui salutis aeternae* (cuerpo latino colacionado de dominio público, Pustet 1862 p. 30 / artefacto p. 116, conforme al texto típico de 2008):**
  `Deus, qui salutis aeternae, beatae Mariae virginitate fecunda, humano generi praemia praestitisti, tribue, quaesumus, ut ipsam pro nobis intercedere sentiamus, per quam meruimus auctorem vitae suscipere, Dominum nostrum Iesum Christum, Filium tuum. Qui tecum.`
  *(Conclusión larga regida por IGMR 54; solo descripción española original, sin traducir para la oración vocal.)*
- **Profesión de fe (Credo):** **Obligatorio** (solemnidad; IGMR 68). **Secuencia:** No aplicable (IGMR 64).
- **Oración sobre las ofrendas (*Deus, qui bona cuncta inchoas*, IGMR 77) y Oración después de la Comunión (*Sumpsimus, Domine, laeti*, IGMR 89):** Sus íncipits constan en `propers.yaml`, pero ambas llevan `body_status = "removed"` en `postconciliar-proper-latin-provenance-v1.toml` (sin cuerpo latino de dominio público admitido); ningún texto del *Misal Romano* español se reproduce. No reconstruir ni importar las oraciones de la Misa de 1962.
- **Prefacio:** Prefacio I de Santa María Virgen (`postconciliar:preface:mary-1`, *Et te in sollemnitate*, PDF digital 2002 p. 111 / *Ordo Missae* pp. 311–346); texto exacto retenido.
- **Plegaria Eucarística:** Plegaria I (Canon Romano con *Communicantes* propio de la Octava de Navidad), II o III; Plegaria IV excluida (IGMR 365 d).
- **Antífona de la Comunión — íncipit indicativo *Iesus Christus heri et hodie* (`Heb 13, 8`):** Registrada en `propers.yaml` e indexada en el Antifonario ICEL 2010 (p. 22), pero **advertida expresamente en `propers.yaml` como no leída directamente sobre el Misal (pista aún sin colación)**; texto del Misal retenido; estudio en Torres Amat con aviso.
- **Bendición solemne facultativa:** Bendición n. 3 *Initio anni* (`postconciliar:2002:solemn-blessings:3`, artefacto p. 371; IGMR 90); texto retenido.

---

## 2. Límites abiertos de colación

1. Sin ejemplar local del *Misal Romano* español (2018) ni del impreso latino de 2008.
2. La Oración sobre las ofrendas (*Deus, qui bona cuncta inchoas*) y la Oración después de la Comunión (*Sumpsimus, Domine, laeti*) figuran con `body_status = "removed"` y no disponen de texto latino publicado localmente.
3. Conforme a `propers.yaml`, la Antífona de la Comunión (*Iesus Christus heri et hodie*, `Heb 13, 8`) no ha sido colacionada directamente sobre el Misal y conserva su estatus de pista sin colación; los textos íntegros del Prefacio I de la Santísima Virgen, el *Communicantes* de la Octava, la Bendición solemne n. 3 e IGMR 66, 305, 313 y 346 permanecen retenidos localmente.
