# Alcance del tratado: *La ciudad de los espíritus invisibles* (`theology/es-us/angelology`)

## Propósito y audiencia
Tratado sistemático, patrístico y de referencia de Google Gemini sobre la angelología católica redactado originalmente en español estadounidense (`es-US`, trato de *ustedes*), en paridad sustantiva con la arquitectura de trece capítulos y once apéndices del tratado inglés `theology/angelology`, pero compuesto íntegramente desde fuentes primarias españolas, latinas y griegas sin mediación de traducciones inglesas.

## Arquitectura verificada
- **13 secciones de cuerpo (`sections/01-*.tex` a `13-*.tex`):**
  1. `01-scripture-and-faith.tex` — Sagrada Escritura (AT y NT) y regla de la fe (Lateranense IV, DS 800; notas teológicas).
  2. `02-pre-christian-continuities.tex` — Antiguo Oriente Próximo, zoroastrismo, judaísmo del Segundo Templo y platonismo (san Agustín, *La ciudad de Dios* VIII–X).
  3. `03-patristic-witness.tex` — Padres apostólicos, apologistas, siglo IV oriental y occidental, san Agustín, san León Magno, san Gregorio Magno y san Juan Damasceno.
  4. `04-celestial-hierarchy.tex` — Exposición íntegra capítulo por capítulo (I–XV, PG 3, cols. 119–340) de *La jerarquía celeste* del Pseudo-Dionisio Areopagita.
  5. `05-st-nature-qq50-53.tex` — *ST* I, qq. 50–53 (14 artículos): sustancia, cuerpos asumidos, lugar y movimiento local.
  6. `06-st-knowledge-qq54-58.tex` — *ST* I, qq. 54–58 (23 artículos): potencia intelectiva, especies connaturales, conocimiento de Dios, singulares, futuros, secretos del corazón y conocimiento matutino/vespertino.
  7. `07-st-will-grace-qq59-62.tex` — *ST* I, qq. 59–62 (22 artículos): voluntad, amor natural a Dios, creación simultánea, gracia y libertad en la gloria.
  8. `08-st-fall-qq63-64.tex` — *ST* I, qq. 63–64 (13 artículos): pecado de los ángeles, caída en el segundo instante y obstinación irrevocable de los demonios.
  9. `09-st-hierarchy-qq106-109.tex` — *ST* I, qq. 106–109 (21 artículos): iluminación, habla angélica, nueve coros en tres jerarquías y ordenamiento demoníaco.
  10. `10-st-ministry-qq110-114.tex` — *ST* I, qq. 110–114 (25 artículos): gobierno de los cuerpos, acción sobre el hombre, misión, custodia personal y tentación.
  11. `11-christ-mary-angels.tex` — Cristo Cabeza de los ángeles (*ST* III, q. 8, a. 4) y María Reina de los ángeles (*ST* III, q. 30; san Bernardo).
  12. `12-schools-and-byzantine.tex` — San Buenaventura, beato Juan Duns Escoto, Francisco Suárez, Oriente bizantino (Nicea II, san Teodoro Estudita, palamismo) y Magisterio moderno (Vaticano I a CCDD 2001/CDF 2010).
  13. `13-liturgy-devotion-saints.tex` — Misa romana, Canon (*Supplices te rogamus*), calendario litúrgico, colectas latinas recibidas, antífona de 1893 (*ASS* 26, p. 183) y los santos (Bernardo, Teresa de Jesús, Francisco de Sales, Alfonso María de Ligorio, Teresa de Lisieux).
- **11 apéndices (`appendices/01-*.tex` a `99-references.tex`):** órdenes y clasificaciones, continuidades precristianas, censo íntegro de los 118 artículos tomistas (proyección 1 a 1 de `research/question-inventory.md`), paralelos en santo Tomás, concordancia dionisiana, cronología magisterial (`chronology-display`), calendario y nombres canónicos, demonología comparada, glosario técnico, alcance (`scope-appendix`) y `Referencias` (`references`).

## Reglas editoriales y de testigos
- Cero bloques `\begin{quote}` o proxies ingleses; todas las citas textuales en bloque usan `\begin{spanishwitness}{<Etiqueta>}{<clave>}` respaldados en `research/renderings.toml`.
- Cero formas de *vosotros* en prosa propia ni en traducciones propias (`own-rendering`).
- Oraciones litúrgicas y devocionales recibidas impresas literalmente en latín verificado con comentario doctrinal en español.
