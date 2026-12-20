# Propietario verificado del formulario del Misal — La Inmaculada Concepción de la Bienaventurada Virgen María (`PC-G03`)

- **Identificador del formulario compartido:** `pc-g03-immaculate-conception-of-the-blessed-virgin-mary` (`PC-G03`, clave del calendario `immaculate-conception-blessed-virgin-mary`, registro singular `pc-12-08`, fecha fija `12-08`)
- **Rito y familia de edición:** Rito romano, forma posconciliar (*Missale Romanum*, *editio typica tertia* 2002 / *reimpressio emendata* 2008; *Misal Romano, tercera edición* para las diócesis de los Estados Unidos de América, español [`roman-missal-es-us-2018`], confirmado el 1 de julio de 2016, Prot. n. 170/14; obligatorio desde el 2 de diciembre de 2018)
- **Título litúrgico:** *In Conceptione Immaculata Beatae Mariae Virginis* / **La Inmaculada Concepción de la Bienaventurada Virgen María** (8 de diciembre)
- **Grado litúrgico:** Solemnidad de la Bienaventurada Virgen María inscrita en el Calendario Romano General — Tabla de los días litúrgicos, Parte I, n. 3 (*Normae universales de anno liturgico et de calendario* [NUALC], n. 59; *Calendarium Romanum* 1969, p. 32). Prevalece sobre las ferias de Adviento hasta el 16 de diciembre (n. 13), memorias y fiestas; cede únicamente ante los nn. 1–2 (en particular cuando el 8 de diciembre coincide con el II Domingo de Adviento, caso en el cual la solemnidad se traslada conforme a NUALC nn. 5 y 60).
- **Color litúrgico:** Sin verificación local extraída en `src/sources/` (IGMR 346 no está extraído en `src/sources/`; se mantiene este límite documental explícito).
- **Uso compartido por ciclos:** Formulario único del Misal y lecturas invariables en los años A, B y C (`PC-G03-ABC`, Leccionario n. 689). Sin misa propia de vigilia.
- **Integridad del texto señalado:** `rights-limited`
- **Fecha de colación:** 2026-12-20 (sobre testigos rastreados en `src/sources/` y `src/sources/inventories/liturgical-spanish-us-rights-v1.toml`).

---

## 1. Ediciones rectoras, testigos y régimen de derechos

- **Edición típica latina (2008):** `edition.catholic-church.missale-romanum.vatican-typica-tertia-reimpressio-emendata-2008` (no obra copia impresa local de las páginas del 8 de diciembre; *Notitiae* 44 [2008] controla las variaciones del *Ordo Missae*).
- **Testigo digital latino secundario (2002) y Biblia Clerus:** `secondary-digital-pdf-0b458944` (pp. 529–530) y `bibliaclerus-glt-427df2b2` (`glt.htm#y1`); comparaciones verificadas `reader-20261124-immaculate-conception-blessed-virgin-mary-c` y `-p`.
- **Misal Romano en español (EE. UU., 2018):** `src/sources/inventories/liturgical-spanish-us-rights-v1.toml` (fila `misal-romano-spanish-us-2018`). No se posee ejemplar local ni permiso de reproducción; **no se reproduce ni parafrasea de cerca ningún texto español del Misal ni del Leccionario mexicano**.
- **Testigos latinos colacionados de dominio público (`postconciliar-proper-latin-provenance-v1.toml`, líneas 7502–7555):** Tours Mame 1922 pp. 493 y 495 (`immaculate-conception-four-propers-la-checked-18084e74`, proyección editorial `immaculate-conception-collect` y `immaculate-conception-postcommunion`), Pustet 1862 pp. 55 y 180 para las conclusiones, e IGMR latina nn. 53, 54, 68, 77, 89, 355.

---

## 2. Unidades propias del Misal

- **Antífona de entrada (`Is 61, 10`):** Nombramiento estructural verificado (`propers.yaml`, Antifonario ICEL 2010 p. 149); texto latino de 2002/2008 y texto español del Misal retenidos. Se ofrece `Is 61, 10` desde Torres Amat (dominio público) con aviso de texto de estudio.
- **Acto penitencial:** Formas A, B o C (*Ordo Missae* nn. 3–6); la aspersión dominical (GIRM 51) no aplica fuera de domingo.
- **Gloria:** **Obligatorio** por ser solemnidad, incluso dentro del Tiempo de Adviento (IGMR 53).
- **Oración colecta (cuerpo latino colacionado de dominio público, admitido):**
  `Deus, qui per immaculatam Virginis Conceptionem dignum Filio tuo habitaculum praeparasti: quaesumus; ut, qui ex morte eiusdem Filii tui praevisa eam ab omni labe praeservasti, nos quoque mundos eius intercessione ad te pervenire concedas. Per Dominum.`
  *(SHA-256 `1f26799217c5c979c8d481951b7cd18bd460fa7b602f9c3159aa5d90560566e5`; Mame 1922 p. 493; conclusión larga IGMR 54. Se presenta el latín con descripción española original, sin traducir para la oración vocal ni parafrasear el Misal español.)*
- **Secuencia:** No aplicable (GIRM 64).
- **Profesión de fe (Credo):** **Obligatorio** en las solemnidades (IGMR 68).
- **Oración sobre las ofrendas:** Retenida (`held-unpublished` / `rights-withheld`); conclusión breve (IGMR 77). No reconstruir ni importar la Secreta de 1962 (*Salutarem hostiam*).
- **Prefacio propio:** Prefacio propio de la Inmaculada Concepción (`postconciliar:2002:preface-index:c-1-iii`, `Index praefationum C-1-III`, cuerpo impreso p. 879); texto latino y español retenidos.
- **Plegaria Eucarística:** Elección abierta entre las Plegarias Eucarísticas I (Canon Romano, sin *Communicantes* propio), II o III; la Plegaria IV queda excluida por existir prefacio propio (GIRM 365(d)).
- **Antífona de la Comunión:** Composición no citada bíblicamente (`witness-gap` / `rights-withheld`, Antifonario ICEL 2010 p. 149); no inventar cita ni importar *Gloriosa dicta sunt* de 1962.
- **Oración después de la Comunión (cuerpo latino colacionado de dominio público, admitido):**
  `Sacramenta quae sumpsimus, Domine Deus noster: illius in nobis culpae vulnera reparent; a qua immaculatam beatae Mariae Conceptionem singulariter praeservasti. Per Christum.`
  *(SHA-256 `42432ca1a4a403105efbbf036857577860b40db1ad856cd0ea83b44ff39716bb`; Mame 1922 p. 495; conclusión breve IGMR 89. Se acompaña únicamente de descripción española original.)*
- **Bendición solemne facultativa:** *De beata Maria Virgine* (`postconciliar:2002:solemn-blessings:15`, p. 376; GIRM 90); texto retenido.

---

## 3. Límites abiertos de colación

1. No obran copias locales del *Misal Romano* español (2018) ni de la reimpresión latina de 2008; tampoco está almacenada localmente la página en español `bible.usccb.org/es` del 8 de diciembre de 2026 (las lecturas invariables de OLM n. 689 se verifican localmente y se mantiene el aviso sobre el salmo responsorial del Leccionario mexicano).
2. Permanecen retenidos los textos de la Oración sobre las ofrendas, el Prefacio propio, la Antífona de la Comunión, la Bendición solemne n. 15 e IGMR 66, 305, 313 y 346.
