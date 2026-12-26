# Doubts: Rabanus on Esther

Unit ids in this file and in `misprints.json` are those of `units.json`. Ids in square brackets are the smaller pieces in `work/segments.json`.

## How the rows are cut
- Each of the 15 rows in `Esth.yaml` shows a whole passage, that is a chapter of his work (148 to 2,113 Latin words, up to 19 verses). No row carries a shorter Latin piece or an id. So one unit is one passage, every link is `whole`, and `rows` gives the place in the list `fragments`, counted from 0 (`Esth.yaml#0` to `#14`).
- A reader of one verse therefore gets a whole chapter. `work/segments.json` divides Latin and English together at his own lemmas into 74 pieces, each with its verses and its offsets in the passage text, in case the rows are to be made finer.

## Rows and verses
- No row stands on a verse that contradicts its Latin. Inside the ranges these verses have no comment of their own: 3:3–5, 3:14, 9:7–9.
- 6:14–7:10 (`#10`): the comment on the gibbet of fifty cubits [7-9-2] also explains 5:14, where no row of his stands.
- 8:1–14 (`#11`): he applies Esth 13:9 [8-14]. It is a quotation, not a comment on chapter 13.
- He passes over 1:20–22, 4:3–14, 4:17, 5:9–13 and everything after 10:3.

## Parts no row shows
- The preface to the empress Judith (`passages/preface.toml`), translated here as unit `preface`. It explains the whole book (Esther the Church, Aman iniquity), so it belongs at 1:1. It also says why he leaves the Greek additions unexpounded, which belongs at 10:4.
- The fourteen chapter headings of the source text. They are in no passage and are not translated.

## Places where the sense is uncertain (the English follows the print unless said otherwise)
- 1-1 "regnavit quoque post Darium patruum suum": taken of the Artaxerxes of Eusebius.
- 1-2 [1-8] "ne ex latere jubeantur et mala": perhaps *juventur* (helped). English "commanded along with them on the side".
- 1-2 [1-8] "uniuscujusque qualitatem conforment verbi praedicationi": perhaps the reverse, the preaching fitted to the person. English "match the condition of each with the preaching".
- 1-2 [1-3] "Saulis blasphemiam", after Peter's denial: Saul who became Paul, not the king. Name kept.
- 1-2 [1-6] "carbasini": the Douay has "green". He explains the colour as like gold, so the English has "flaxen". So also "fine linen" for *byssinis* and "emerald and Parian stone" for *smaragdino et pario*.
- 1-9 [1-9] "cultu observantiam legis exhibuit ... in qua divinitus potentiae suae notitiam tribuens": the subject is lost, perhaps *Divinitas*. English supplies "God".
- 1-9 [1-12] "per legem atque prophetam": English "the law and the prophets".
- 2-1 [2-11] "in cura Dei": perhaps *cultura* (worship). English "the care of God".
- 2-21 [2-21] "per Dei indicium": perhaps *judicium*. English "by God's disclosure".
- 4-1 [4-1] Ps 144:18–19: the print closes the quotation too early, before "In veritate". The English puts the quotation marks round the whole.
- 6-1 [6-1] "non est in illo est et fuit, sed est semper in illo est": not the wording of 2 Cor 1:19. He builds on it (God has no past), so it is translated as it stands.
- 8-1 [8-14] "Susis equitatio vel referens": perhaps *revertens* (returning). English "bringing back".
- 8-15 [8-15] "hyacinthinis videlicet et aereis": *aeriis*, sky colour, as the Vulgate has it. English so.
- 8-15 [9-5] "reatum crucis Christi ... juste inferni cruciatum sustinere": two objects without a link. English "bear the guilt ... in the torment of hell".
- 9-17 [9-17] "Adar unus apud omnes interfectionis fuit": the Vulgate has *primus*. English follows him, "the one day".
- 9-17 [9-17-2] "nec ultro aliqua succedit tristitia": read as *ultra*, "any more".

## Wrong or incomplete references in Migne
Kept as printed, except Mt 29, which does not exist (see `misprints.json`).

| Unit | Printed | The words are |
|---|---|---|
| 1-2 | 2 Cor 7 | 2 Cor 6:14–15 |
| 1-2 | Ps 9 | Ps 9:9 joined with Ps 95:13 |
| 1-9 | 2 Cor 3 | Eph 3:8 |
| 3-1 | Ps 112 | Ps 137:6; Job 12:16; Ps 7:17; Prov 11:6, 8 |
| 9-17 | 1 Cor 16 | 1 Cor 15:51–52 |
| 9-17 | Prov 11 | Prov 11:6 and 26:27 |
| 9-17 | Prov 16 | only the first sentence is Prov 16:33; then Jer 10:23, Rom 9:16, Ps 134:6 |

## Plain slips of the print, mended without a note
aurcis (aureis), Et sit ibi (Et si tibi), ornaret naret, Cunctique que, notra, factem (faciem), adjuvent cum and videret cum (eum), typici (typice), expieverunt (expleverunt), Susceperuntuque, cunctaque quae, quod signum (quo signum), in sacramenta (in sacramento), stray or missing quotation marks.
