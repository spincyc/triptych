# Auditoría de fuentes y derechos — *Los novísimos, I: En tus manos*

- **Documento:** `articles/es-us/faith/four-last-things-01-death`
- **Fecha de auditoría:** 2026-12-15 (revisada tras la lectura ciega independiente)
- **Principio rector:** Toda cita literal en español procede exclusivamente de (a) la Biblia en dominio público de Félix Torres Amat (Barcelona, 1883–1884) inspeccionada en disco, (b) el original castellano en dominio público de fray Luis de León (ed. 1922) inspeccionado en disco, o (c) traducciones propias directas del latín o del griego efectuadas sobre artefactos rastreados en `src/sources/works/`. Ninguna cita pasa por una traducción inglesa.

## 1. Testigos cotejados contra impresos históricos (`states = ["cataloged", "acquired", "inspected", "verified"]`)

Solo cinco artefactos de la biblioteca cuentan con colación expresa contra sus impresos históricos documentada en su manifiesto `artifact.toml` y reciben estado `verified` (`verified_on = "2026-12-15"`):

1. `artifact.catholic-church.missale-romanum.rome-faletti-varisco-1570.canon-missae-checked-latin-67cc0088` — Canon de la Misa (*Memento etiam*, p. 285); dominio público.
2. `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.gap-campaign-20261114-lent-holyweek-latin` — Introito del Miércoles de Ceniza (*Misereris omnium*, `ash-wednesday--entrance-antiphon`); dominio público.
3. `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.ordinary-dead-preface-latin-20261112` — *Praefatio pro Defunctis* (p. 339); dominio público.
4. `artifact.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam.all-souls-twelve-bodies-la-checked-4a41c7e8` — Colecta *Fidelium Deus* (citada en traducción propia) y secuencia *Dies irae* (expuesta en referencia litúrgica); dominio público.
5. `artifact.ambrose.de-paradiso.2014-leipzig-schenkl.lemma-and-sections-6a1aac1e` — San Ambrosio, *De paradiso* IX, 45 (CSEL 32/1, colación contra impresos); licencia `CC BY-SA 4.0` (Universidad de Leipzig / Jouve).

## 2. Testigos inspeccionados en disco sin colación fotográfica propia (`states = ["cataloged", "acquired", "inspected"]`)

Todos los artefactos electrónicos, OCR o transcripciones web sin colación propia frente a imágenes de imprenta se vinculan honestamente en estado `inspected` (sin `verified_on`), con su `source_fingerprint` exacto:

- **Sagrada Escritura (26 libros de Torres Amat, 1883–1884):** `verse-text-01-genesis`, `verse-text-12-2-reyes` y `verse-text-17-tobias` hasta `verse-text-73-apocalipsis` (transcripción electrónica de Emendatio bajo dedicación `CC0 1.0`). No se vincula `scan-collation-f5fb50f1`. Se señala explícitamente en `Alcance` y `Referencias` que es texto bíblico de estudio y no el texto proclamado en la Misa.
- **Controles bíblicos en latín y griego (7 artefactos):**
  - *Vulgata Clementina* (5 archivos `.tsv` en texto plano rastreados en disco: `verse-text-01-genesis-aef47948`, `verse-text-21-psalms-d20e21f8`, `verse-text-49-luke-28ae5d9a`, `verse-text-52-romans-b5092f0e` y `verse-text-65-hebrews-86bab25c`; dominio público). No se vincula el ZIP binario no hidratado `ebible-usfm-0ed518ec`.
  - *SBL Greek New Testament* v1.2 (`luke-main-102d65ec`, `revelation-main-61419de7`; `© 2010` Society of Biblical Literature y Logos Bible Software; distribuida por Faithlife bajo licencia `CC BY 4.0`).
- **Liturgia latina histórica en OCR sin colación fotográfica propia (1 artefacto):** Solesmes, *A Manual of Gregorian Chant* (1903, `ia-djvu-text-87fc2361`, dominio público). Límite de colación: capa OCR DjVuTXT sin cotejo página por página contra las imágenes del impreso; los dos breves fragmentos de Completas (*Salva nos* y *Visita, quaesumus*) se verificaron en su lectura latina conocida y se ofrecen únicamente como traducción analítica de estudio.
- **Concilios y Magisterio histórico en transcripción web latina (2 artefactos):**
  - Concilio Lateranense IV, *Firmiter credimus*, DS 801 (`firmiter-historical-latin-3b8bac5a`, dominio público).
  - San Pío X, *Divino afflatu* (1911, `latin-text-525d6d3f3816`, dominio público).
- **Padres de la Iglesia en latín y griego (12 artefactos):**
  - San Agustín: *De civitate Dei* (`csel40-1-tei`, CSEL 40/1, Universidad de Leipzig, `CC BY-SA 4.0`); *De Genesi ad litteram* (`degenesi-latin-text-ec363ece`, PL 34, dominio público); *In Iohannis Evangelium Tractatus* 37, 9 (`complete-normalized-7305191e`, PL 35 vía Sophia Scriptura, `CC BY-SA 4.0`); *Enarrationes in Psalmos* 38, 7 y 40, 1 (`wikisource-part-4-latin-text`, PL 36, dominio público).
  - San Ambrosio: *Expositio Evangelii secundum Lucam* X, 126–127 (`complete-normalized-de3e03d6`, CSEL 32/4 vía Sophia Scriptura, `CC BY-SA 4.0`).
  - San Juan Crisóstomo: *Homilía 3 sobre Filipenses* (`complete-greek-homilies-35d0918c`, PG 62), *Homilía 6 sobre 1 Tesalonicenses* (`eleven-homilies-2c29c23e`, PG 62) y *Homilías 4 y 17 sobre Hebreos* (`complete-discourses-e39141b2`, PG 63), todos en dominio público (Migne Reading Room).
  - San Cirilo de Jerusalén: *Catequesis mistagógica II*, 6 (`complete-greek-json-165ed5d1`, PG 33 vía Sophia Scriptura, `CC0 1.0`; se tradujo solo la cláusula limpia previa al corte OCR).
  - San León Magno: *Sermones* LIV, 1 (col. 319) y LXXI, 2 (cols. 387–388) (`ia-djvu-text-581056f8`, PL 54, Garnier 1881, dominio público). Límite de colación: capa OCR DjVuTXT sin colación fotográfica propia contra los facsímiles del tomo impreso, inspeccionada directamente en los dos párrafos traducidos.
  - San Gregorio Magno: *Homilía 13 sobre los Evangelios*, 3 (`complete-extracted-text-dc25dd69`, PL 76 vía Wikisource, `CC BY-SA 3.0`, con crédito a Mizardellorsa).
  - San Beda el Venerable: *Super Epistolas Catholicas Expositio*, sobre Sant 5, 14–15 (`james-anointing-latin-518d4e8f`, PL 93, dominio público).
- **Santo Tomás de Aquino en latín (3 artefactos):** *De ente et essentia* cap. IV (`oee-historical-latin-aa6b1de0`), *Summa theologiae* II–II q. 124 (`sth3123-text-01ed4140`) y III q. 84 (`sth4084-text-98b85191`), textos latinos históricos del Corpus Thomisticum (dominio público).
- **Clásico español en OCR sin colación fotográfica propia (1 artefacto):** Fray Luis de León, *De los nombres de Cristo*, libro III, «Hijo de Dios», pp. 32–33 (`ia-ocr-vol-3-54c92be7`, Madrid: La Lectura, 1922, dominio público en EE. UU.). Límite de colación: capa OCR DjVuTXT sin cotejo fotográfico propio contra las imágenes del tomo impreso; la cita se verificó íntegramente en su ortografía de 1922 dentro del archivo rastreado.

## 3. Fuentes catalogadas exclusivamente en rol bibliográfico (`states = ["cataloged"]`)

Veinticinco registros no ingleses (`edition.*` / `work.*`) se vinculan estrictamente como `bibliographic` o `textual-control` sin `verified_on` ni `source_fingerprint`, ya sea porque su texto está protegido por derechos de autor contemporáneos o porque la biblioteca local no alberga su original latino, griego, francés o italiano en texto verificable:

- **Magisterio, liturgia y derecho canónico contemporáneo o catalogado:** *Missale Romanum* (1962), *Rituale Romanum* (1952), Denzinger (Vienne DS 902 y Lateranense V DS 1440), *Benedictus Deus* (DS 1000–1002), *Laetentur caeli* (DS 1304–1306), Concilio de Trento (Ses. V y XIV), *Catecismo Romano* (1566), *Munificentissimus Deus* (1950), *Gaudium et spes* § 18 (1965), *Laudis canticum* (1970), *Sacram unctionem infirmorum* (1972), *CIC* (1983), *CEC* (1997) y *Enchiridion Indulgentiarum* (1999). Ninguna obra protegida contemporánea se reproduce literalmente.
- **Padres y autores espirituales expuestos en síntesis narrativa/doctrinal sin citas mediadas por el inglés:** San Cipriano (*De mortalitate*), san Atanasio (*De Incarnatione Verbi*), san Ambrosio (*De excessu fratris Satyri*), san Agustín (*Confesiones* IX), san Juan Damasceno (*De fide orthodoxa* II, 4), santo Tomás de Aquino (*ST* I, I–II y III qq. 50 y 52, junto con la *reportatio* de *Super I ad Corinthios*, cap. 15, lect. 2), san Roberto Belarmino (*Explanatio in Psalmos*, 1611), san Francisco de Sales (*Introducción a la vida devota* I, 13) y san Alfonso María de Ligorio (*Apparecchio alla morte* IV–V). Asimismo, san Ignacio de Antioquía (*Ad Romanos* 4–7), la tradición medieval del *Ars moriendi* (Gerson, *Tractatus*, san Anselmo), *De arte bene moriendi* de Belarmino y la instrucción *Ad resurgendum cum Christo* (2016) figuran en *Referencias* en exposición doctrinal sin citas literales ni artefacto local.

## 4. Cumplimiento de atribuciones de licencias abiertas

Todas las licencias abiertas (`CC0 1.0`, `CC BY 4.0`, `CC BY-SA 3.0`, `CC BY-SA 4.0`) figuran con los créditos exactos de sus manifiestos —incluido el aviso de derechos `© 2010` de SBLGNT— y las direcciones completas (`\url{...}`) en `sections/95-referencias.tex`, con `\usepackage{xurl}` cargado en `format.tex` para impedir desbordes tipográficos.
