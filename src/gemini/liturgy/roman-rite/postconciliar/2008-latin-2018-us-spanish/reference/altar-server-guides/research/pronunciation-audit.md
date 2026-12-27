# Auditoría de pronunciación y dicción litúrgica — Guías para monaguillos del Rito Romano posconciliar (latín de 2008 / español EE. UU. de 2018)

## Alcance de la guía de dicción

En las parroquias de los Estados Unidos que celebran el Rito Romano posconciliar en lengua española, la asamblea y los monaguillos rezan las respuestas en español según el *Misal Romano, tercera edición* para las diócesis de los Estados Unidos (2018, Prot. n. 170/14) o la hoja parroquial aprobada, con participación ocasional en diálogos o cantos antiguos del Ordinario en latín (*Kyrie*, *Gloria*, *Credo*, *Sanctus*, *Agnus Dei*, *Dominus vobiscum*, *Ite, missa est*). Esta auditoría separa:

1. **Normas de dicción en español en el presbiterio:** orientación pastoral sin reproducir literalmente ningún texto protegido del *Misal Romano* (2018) ni del *Leccionario* mexicano;
2. **Pronunciación eclesiástica romana del latín adaptada para hispanohablantes:** verificación integral de las 13 entradas latinas antiguas inalteradas registradas en `shared/cue-reference.tex` (`\RegisterPCLatin`), cotejadas contra testigos anteriores a 1931 de dominio público (`pustet-ratisbon-1862`, `1889-tournai-desclee-leo-xiii-recognitum`, `1922-tours-mame-editio-quarta-iuxta-typicam`).

## Normas de dicción en español en el presbiterio

1. **Al unísono con la asamblea (IGMR 42, 100):** A diferencia de la Misa rezada de 1962 donde los monaguillos sostienen solos los diálogos, en el rito posconciliar los monaguillos rezan en voz clara y serena *junto con toda la asamblea*, sin adelantarse al cantor ni apresurar la cadencia comunitaria.
2. **Postura vocal limpia:** Mantengan el mentón nivelado, la espalda recta, las manos juntas a la altura del pecho y la vista hacia el altar, el ambón o la sede presidencial para proyectar con claridad natural sin gritar ni murmurar.
3. **Límite entre oración presidencial y respuesta común:** Los monaguillos nunca rezan en voz alta las oraciones presidenciales propias del sacerdote (Colecta, Oración sobre las ofrendas, Plegaria Eucarística, Oración después de la Comunión) ni los anuncios propios del diácono (evangelio, intenciones de la Oración universal, invitación a la paz, despedida).
4. **Registro estadounidense (`ustedes`):** Toda la guía y el ensayo emplean el español litúrgico aprobado en los Estados Unidos con el pronombre `ustedes` y sus formas verbales correspondientes, evitando formas peninsulares de segunda persona plural.

## Reglas de pronunciación eclesiástica romana para hispanohablantes

Toda guía fonética de `shared/cue-reference.tex` usa ortografía española transparente y sílaba tónica en **MAYÚSCULAS** con tilde ortográfica cuando corresponde, **sin** ninguna convención fonética ni dígrafos vocálicos o consonánticos propios del inglés.

| Grafía latina | Sonido romano | Equivalencia para hispanohablantes | Advertencia específica para hablantes de español |
| --- | --- | --- | --- |
| `a, e, i, o, u` | vocales puras | `a, e, i, o, u` (y `y` = `i`) | Ventaja natural del español; no reducir vocales átonas ni diptongar. |
| `ae`, `oe` | `/e/` | `e` pura (`SÉ-ku-la`) | Nunca leer como dos vocales separadas (`*sa-e-ku-la`). |
| `c` ante `e, i, ae, oe` | `/tʃ/` | `ch` (`sa-kri-FÍ-chi-um`) | Evitar la `s` hispanoamericana y la `z` peninsular (`*sa-kri-fí-si-um`). |
| `cc` ante `e, i` | `/t.tʃ/` | `t-ch` (`ÉT-che`) | Articular `t-ch` geminada (`ÉT-che`, sin introducir una `k` española ni leer `*é-se`). |
| `sc`, `xc` ante `e, i` | `/ʃ/`, `/kʃ/` | `sh` / `ksh` (`su-SHÍ-pi-at`, `ek-SHÉL-sis`) | Evitar pronunciar `*su-sí-pi-at` o `*ek-sél-sis`. |
| `ch` | `/k/` | `k` (`KRÍS-te`) | Nunca leer como `ch` española (`*CHRÍS-te`). |
| `g` ante `e, i` | `/dʒ/` | `y` enfática suave (como `y` inicial firme) | Nunca pronunciar con la jota velar española `/x/`. |
| `gn` | `/ɲ/` | `ñ` (`DÍ-ñum`, `Á-ñus`) | Coincide exactamente con la `ñ` española; evitar leer `g-n` separadas. |
| `ti` + vocal (no tras `s, t, x`) | `/tsi/` | `tsi` (`GRÁ-tsi-as`) | Articular la `t` inicial antes de `si` (`GRÁ-tsi-as`, no `*grá-si-as`). |
| `i` / `j` ante vocal | `/j/` | `y` suave (`YÚS-tum`) | Evitar la jota velar española (`/x/`, `*jús-tum`). |
| `s-` inicial ante consonante | `/sC/` | `sp-` directa (`SPÍ-ri-tu`) | **Error frecuente:** evitar añadir `e-` protética (`*e-SPÍ-ri-tu`). |
| `x` | `/ks/` | `ks` (`paks`) | Mantener oclusiva + fricativa limpias. |
| `h` | muda | muda (`a-BÉ-mus`) | Igual que en español (solo `mihi`/`nihil` llevarían `k` en otros textos). |
| `ll`, `ss` dobles | `/l.l/`, `/s.s/` | consonante doble sostenida | En `Alleluia`, articular `l-l` alveolar separada (`al-le-LÚ-ya`), nunca el dígrafo español `ll` (`/ʝ/` o `/ʎ/`); en `missa`, sostener ligeramente la `s`. |
| Acento en `Amen` y `eleison` | `/ˈa.men/`, `/eˈle.i.son/` | `Á-men`, `e-LÉ-i-son` | En latín eclesiástico `Á-men` es grave (no agudo como *amén*), y `e-i` en `e-LÉ-i-son` se pronuncia en dos vocales claras. |

## Auditoría completa de las 20 señales en `shared/cue-reference.tex`

De las 20 señales (`PC01`–`PC20`), **13** contienen diálogos o íncipits latinos antiguos inalterados con guía fonética romana para hispanohablantes (`PC02`, `PC03`, `PC04`, `PC05`, `PC07`, `PC09`, `PC14`, `PC15`, `PC16`, `PC17`, `PC18`, `PC19`, `PC20`), y **7** son momentos silenciosos o exclusivos del *Misal Romano* / *Leccionario* parroquial (`PC01`, `PC06`, `PC08`, `PC10`, `PC11`, `PC12`, `PC13`, marcados con `---` en `\RegisterPCLatin`).

| ID | Texto latino antiguo (`shared/cue-reference.tex`) | Guía fonética romana verificada (`\PCSound`) | AFI amplio (norma romana) | Verificación y notas para hispanohablantes |
| --- | --- | --- | --- | --- |
| PC02 | `In nomine Patris, et Filii, et Spiritus Sancti.` `Amen.` / `Dominus vobiscum.` `Et cum spiritu tuo.` | `in NÓ-mi-ne PÁ-tris, et FÍ-li-i, et SPÍ-ri-tus SÁNK-ti. Á-men / DÓ-mi-nus vo-BÍS-kum --- et kum SPÍ-ri-tu TÚ-o.` | `/in ˈno.mi.ne ˈpa.tris et ˈfi.li.i et ˈspi.ri.tus ˈsaŋk.ti ˈa.men/` ; `/ˈdo.mi.nus voˈbis.kum et kum ˈspi.ri.tu ˈtu.o/` | Correcto. Evitar `*e-SPÍ-ri-tus` / `*e-SPÍ-ri-tu`; acento grave en `Á-men`. |
| PC03 | `Kyrie, eleison.` `Kyrie, eleison.` / `Christe, eleison.` `Christe, eleison.` | `KÍ-ri-e e-LÉ-i-son / KRÍS-te e-LÉ-i-son.` | `/ˈki.ri.e eˈle.i.son/` ; `/ˈkri.ste eˈle.i.son/` | Correcto. `y` = `i`; `ch` = `k`; mantener hiato claro en `e-LÉ-i-son` (no diptongar). |
| PC04 | `Gloria in excelsis Deo...` | `GLÓ-ri-a in ek-SHÉL-sis DÉ-o...` | `/ˈɡlo.ri.a in ekˈʃel.sis ˈde.o/` | Correcto. `xc` ante `e` = `ksh` (`ek-SHÉL-sis`). |
| PC05 | `Oremus.` ... `Amen.` | `o-RÉ-mus ... Á-men.` | `/oˈre.mus ... ˈa.men/` | Correcto. Acento grave en `Á-men`. |
| PC07 | `Dominus vobiscum.` `Et cum spiritu tuo.` | `DÓ-mi-nus vo-BÍS-kum --- et kum SPÍ-ri-tu TÚ-o.` | `/ˈdo.mi.nus voˈbis.kum et kum ˈspi.ri.tu ˈtu.o/` | Correcto. Coincide exactamente con `PC02`; sin `e-` protética en `SPÍ-ri-tu`. |
| PC09 | `Credo in unum Deum... Et incarnatus est...` | `KRÉ-do in Ú-num DÉ-um ... et in-kar-NÁ-tus est...` | `/ˈkre.do in ˈu.num ˈde.um ... et in.karˈna.tus est/` | Correcto. Vocales puras; `c` ante `a` = `k`. |
| PC14 | `Orate, fratres...` `Suscipiat Dominus sacrificium de manibus tuis...` | `o-RÁ-te, FRÁ-tres --- su-SHÍ-pi-at DÓ-mi-nus sa-kri-FÍ-chi-um de MÁ-ni-bus TÚ-is...` | `/oˈra.te ˈfra.tres suˈʃi.pi.at ˈdo.mi.nus sa.kriˈfi.tʃi.um de ˈma.ni.bus ˈtu.is/` | Correcto. `sc` ante `i` = `sh`; `c` ante `i` = `ch` (`sa-kri-FÍ-chi-um`). |
| PC15 | `Sursum corda.` `Habemus ad Dominum.` / `Gratias agamus...` `Dignum et iustum est.` / `Sanctus...` | `SÚR-sum KÓR-da --- a-BÉ-mus ad DÓ-mi-num / GRÁ-tsi-as a-GÁ-mus --- DÍ-ñum et YÚS-tum est / SÁNK-tus...` | `/ˈsur.sum ˈkor.da aˈbe.mus ad ˈdo.mi.num/` ; `/ˈɡra.tsi.as aˈɡa.mus ˈdi.ɲum et ˈju.stum est/` ; `/ˈsaŋk.tus/` | Correcto. `h` muda; `ti` + vocal = `tsi`; `gn` = `ñ`; `iu` = `yu` (nunca jota); `c` ante `t` = `k`. |
| PC16 | `Per ipsum... per omnia saecula saeculorum.` `Amen.` | `per ÍP-sum ... per ÓM-ni-a SÉ-ku-la se-ku-LÓ-rum --- Á-men.` | `/per ˈip.sum ... per ˈom.ni.a ˈse.ku.la se.kuˈlo.rum ˈa.men/` | Correcto. Dígrafo `ae` = `e` pura en ambas palabras (`SÉ-ku-la`, `se-ku-LÓ-rum`). |
| PC17 | `Pater noster...` / `Pax Domini sit semper vobiscum.` `Et cum spiritu tuo.` / `Agnus Dei...` | `PÁ-ter NÓS-ter... / paks DÓ-mi-ni sit SÉM-per vo-BÍS-kum --- et kum SPÍ-ri-tu TÚ-o / Á-ñus DÉ-i...` | `/ˈpa.ter ˈno.ster/` ; `/paks ˈdo.mi.ni sit ˈsem.per voˈbis.kum et kum ˈspi.ri.tu ˈtu.o/` ; `/ˈa.ɲus ˈde.i/` | Correcto. `x` = `ks` (`paks`); `gn` = `ñ` (`Á-ñus`); sin `e-` protética en `SPÍ-ri-tu`. |
| PC18 | `Ecce Agnus Dei...` `Domine, non sum dignus...` | `ÉT-che Á-ñus DÉ-i --- DÓ-mi-ne, non sum DÍ-ñus...` | `/ˈet.tʃe ˈa.ɲus ˈde.i ˈdo.mi.ne non sum ˈdi.ɲus/` | Correcto. `cc` ante `e` = `t-ch` geminada (`ÉT-che`, sin introducir una `k` española); `gn` = `ñ` (`Á-ñus`, `DÍ-ñus`). |
| PC19 | `Oremus.` ... `Amen.` | `o-RÉ-mus ... Á-men.` | `/oˈre.mus ... ˈa.men/` | Correcto. Coincide exactamente con `PC05`. |
| PC20 | `Ite, missa est.` `Deo gratias.` | `Í-te, MÍS-sa est --- DÉ-o GRÁ-tsi-as.` | `/ˈi.te ˈmis.sa est ˈde.o ˈɡra.tsi.as/` | Correcto. Doble `ss` sostenida (`MÍS-sa`), tilde tónica uniforme en `DÉ-o` (como en `PC04`) y `ti` + vocal = `tsi` (`GRÁ-tsi-as`). |

## Resultado de la auditoría

- **Conformidad fonética:** Las 13 cadenas de `\RegisterPCLatin` en `shared/cue-reference.tex` aplican de forma coherente la norma eclesiástica romana adaptada a la ortografía española (incluidas la geminación `t-ch` en `ÉT-che` [`PC18`], la doble `ss` en `MÍS-sa` y la tilde gráfica uniforme en `DÉ-o` [`PC20`]), con cero residuos de fonética inglesa y cero textos litúrgicos protegidos.
- **Uniformidad verificada:** Todas las entradas latinas verificadas mantienen coherencia plena entre la tabla normativa, el AFI romano y las guías `\PCSound` de `shared/cue-reference.tex`, sin defectos pendientes.
