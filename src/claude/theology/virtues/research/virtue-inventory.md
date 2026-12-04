# Virtue Inventory

Every candidate virtue found in the controlling corpus, read in the corpus
itself on 2026-12-03: Aristotle, *Nicomachean Ethics*;
Augustine's treatments of faith, hope, charity, ordered love and the named
Christian virtues; and the *Summa theologiae* I–II 49–70, II–II 1–170 and
III 85, with III 90 for the boundary between the virtue of penance and the
sacrament. No modern list was used. The title of every article in these
questions was read, so that no virtue given a question of its own could be missed.
`source-audit.md` says which texts were read whole and which in part.

## Rules

1. **Counted.** A habit is counted when it is a principal virtue, or a subjective
   or potential part that Saint Thomas treats as distinct, or a virtue outside the
   parts-lists. Continence is counted because II–II 143 lists it as a potential
   part; shame is not, because II–II 143 lists it as an integral part. The count is 52. It is
   a count of taxonomic entries, not of coordinate habits: justice and its
   species are counted together.
2. **Nested.** Integral parts, acts, and second names for the same habit are
   recorded in the ledger below and treated under their parent.
3. **Residual rule.** A moral virtue is *remaining* when the corpus defines it
   as a virtue and neither Aristotle nor St Thomas places it among the parts
   of prudence, justice, fortitude or temperance. Two qualify: mercy, and the
   unnamed virtue of ordinary honours.
4. **Order.** Inventory order is reading order: faith, hope, charity; then each
   cardinal virtue with its subjective and potential parts in the order of
   II–II; then the remaining moral virtues; then understanding, science, wisdom
   and art. Prudence is counted once, among the cardinal virtues.
5. **Opposition.** Each side carries one of these types: extreme, contrary,
   unjust outcome, counterfeit, unnamed, not applicable, or none. The summaries
   in the sections leave out a side on which no vice is named, and the census keeps
   the type of every side.
6. **Wording.** The publication says "a kind of" for a subjective part and
   "joined to" for a potential part. Section `sec:parts` and the census explain
   both. This record keeps the technical words.

Loci without a title are to the *Summa theologiae*. Provenance names the
teachers in the corpus who treat the habit as a virtue. "Appendix treatment" is
the same for every counted entry: one row of the census, `appendices/91-census`.
The controlling dossier stands at the section label given.


## Theological virtues

| No. | Key | Virtue | Source term | Classification | Parent | Object | Act | Loci | Provenance | Defect side | Excess side | Section label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `faith` | Faith | fides | Theological virtue | — | God as the First Truth, on whose word everything else is believed (II–II 1.1) | To believe, which is to think with assent (II–II 2.1) | II–II 1–16 | Saint Paul; Augustine; Aquinas | Unbelief, with heresy and apostasy (contrary) | God cannot be believed too much (not applicable) | `sec:faith` |
| 2 | `hope` | Hope | spes | Theological virtue | — | God as our eternal happiness, hard to reach and possible by His help | To look for eternal life from God, leaning on His help | II–II 17–22 | Saint Paul; Augustine; Aquinas | Despair (contrary) | Presumption on God's mercy (counterfeit) | `sec:hope` |
| 3 | `charity` | Charity | caritas | Theological virtue | — | God, loved for His own sake as a friend, and in God our neighbour and ourselves | To love | II–II 23–46 | Saint Paul; Augustine; Aquinas | Hatred; sloth and envy; discord and its kin; scandal (contrary) | God cannot be loved too much (not applicable) | `sec:charity` |

## Prudence

| No. | Key | Virtue | Source term | Classification | Parent | Object | Act | Loci | Provenance | Defect side | Excess side | Section label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | `prudence` | Prudence | prudentia, *phronesis* | Cardinal virtue, intellectual in its seat and moral in its matter | — | What is to be done here and now for the good of the whole of life | To command what counsel has found and judgment has approved (II–II 47.8) | II–II 47–56; Ethics VI.5, VI.12–13 | Wisdom 8:7; Aristotle, *Ethics* VI; Augustine; II–II 47–56 | Imprudence, with precipitation, thoughtlessness, inconstancy and negligence (II–II 53–54) (contrary) | Prudence of the flesh, craftiness and undue solicitude (II–II 55) (counterfeit) | `sec:prudence` |
| 5 | `regnative` | Governing prudence | prudentia regnativa | Subjective part of prudence | prudence | The common good of a whole city or kingdom, as it is to be directed | To command a people for its common good | II–II 50.1 | Aristotle, *Ethics* VI.8; II–II 50.1 | The imprudence of a ruler (II–II 53.2) (unnamed) | None named by either teacher (none) | `sec:governing-prudence` |
| 6 | `political` | Political prudence | prudentia politica | Subjective part of prudence | prudence | The common good, as free subjects direct themselves towards it under authority | To direct oneself in obeying | II–II 50.2; 47.12 | Aristotle, *Ethics* VI.8; II–II 50.2 | The imprudence of a subject (II–II 53.2) (unnamed) | None named by either teacher (none) | `sec:political-prudence` |
| 7 | `domestic` | Domestic prudence | oeconomica | Subjective part of prudence | prudence | The good of a household | To order the life of a home to its common good | II–II 50.3 | Aristotle, *Ethics* VI.8; II–II 50.3 | The imprudence of the head of a household, who may run it for the sake of the money (II–II 53.2) (unnamed) | None named by either teacher (none) | `sec:domestic-prudence` |
| 8 | `military` | Military prudence | prudentia militaris | Subjective part of prudence | prudence | The defence of the community against those who attack it | To direct a defence | II–II 50.4 | II–II 50.4 | The imprudence of a commander (II–II 53.2) (unnamed) | None named by either teacher (none) | `sec:military-prudence` |
| 9 | `eubulia` | Good counsel | eubulia, *euboulia* | Potential part of prudence | prudence | The means to a good end, as they are being sought | To take counsel well | II–II 51.1–2; Ethics VI.9 | Aristotle, *Ethics* VI.9; II–II 51.1–2 | Precipitation (II–II 53.3) (contrary) | None named by either teacher (none) | `sec:good-counsel` |
| 10 | `synesis` | Good judgment | synesis, *synesis* | Potential part of prudence | prudence | What counsel has found, as it is to be judged by the common rules | To judge well in ordinary cases | II–II 51.3; Ethics VI.10 | Aristotle, *Ethics* VI.10; II–II 51.3 | Thoughtlessness (II–II 53.4) (contrary) | None named by either teacher (none) | `sec:good-judgment` |
| 11 | `gnome` | Judgment of exceptions | gnome, *gnome* | Potential part of prudence | prudence | Cases that the common rules do not cover | To judge them by higher principles | II–II 51.4; Ethics VI.11 | Aristotle, *Ethics* VI.11; II–II 51.4 | Thoughtlessness (II–II 53.2) (contrary) | None named by either teacher (none) | `sec:judgment-of-exceptions` |

## Justice

| No. | Key | Virtue | Source term | Classification | Parent | Object | Act | Loci | Provenance | Defect side | Excess side | Section label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | `justice` | Justice | iustitia, *dikaiosyne* | Cardinal virtue, moral, in the will | — | What is due to another person, according to equality (II–II 57.1; 58.8) | To render to each one his right (II–II 58.1; 58.11) | II–II 57–60; 79; Ethics V | Wisdom 8:7; Aristotle, *Ethics* V; Augustine; II–II 57–80 | To have less than one's due. The fault is in the one who wrongs him (unjust outcome) | Injustice: to take more good or less evil than one's due (II–II 59.1) (unjust outcome) | `sec:justice` |
| 13 | `legal` | Legal or general justice | iustitia legalis, iustitia generalis | General virtue, and a special virtue by its own object | justice | The common good (II–II 58.5–6) | To direct the acts of all the virtues to the common good | II–II 58.5–7; Ethics V.1 | Aristotle, *Ethics* V.1; II–II 58.5–7 | Contempt for the common good (II–II 59.1) (contrary) | None named by either teacher (none) | `sec:legal-justice` |
| 14 | `distributive` | Distributive justice | iustitia distributiva | Subjective part of justice | justice | Common goods and burdens, as they are shared among the members of a community | To share out what is common in proportion | II–II 61.1–2; 63; Ethics V.3 | Aristotle, *Ethics* V.3; II–II 61–63 | To receive less of what is common than one's place deserves (unjust outcome) | Respect of persons (II–II 63.1) (unjust outcome) | `sec:distributive-justice` |
| 15 | `commutative` | Commutative justice | iustitia commutativa | Subjective part of justice | justice | What passes between one private person and another | To make what is given equal to what is received; and, after a wrong, to restore | II–II 61–62; 64–78; Ethics V.4 | Aristotle, *Ethics* V.4; II–II 61–62; 64–78 | To lose life, goods or good name to another (unjust outcome) | Murder, injury, theft, robbery, unjust judgment, reviling, backbiting, cheating, usury (II–II 64–78) (unjust outcome) | `sec:commutative-justice` |
| 16 | `epieikeia` | Equity | epieikeia, *epieikeia* | Subjective part of justice, higher than legal justice | justice | What is just where the words of the law would work against its purpose (II–II 120.1) | To set aside the letter of the law and do what its maker intended | II–II 120; Ethics V.10 | Aristotle, *Ethics* V.10; II–II 120 | To insist on the letter of the law when it ought not to be followed (II–II 120.1, reply to the first objection) (unnamed) | None named by either teacher (none) | `sec:equity` |
| 17 | `penance` | Penance | poenitentia | Special virtue, part of justice and reckoned with commutative justice | justice | Past sin, as an offence against God to be made good (III 85.2) | To grieve for sin with the purpose of amending | III 85; 90 | III 85 | Impenitence (II–II 14.2) (contrary) | Excessive sorrow, which swallows up the penitent (II–II 35.1; 2 Corinthians 2:7) (unnamed) | `sec:penance` |
| 18 | `religion` | Religion | religio, latria | Potential part of justice; first among the moral virtues | justice | The worship due to God as the beginning of all things (II–II 81.3–5) | To honour God, inwardly by devotion and prayer, outwardly by adoration, sacrifice, vows and praise | II–II 81–100 | Cicero; Augustine; II–II 81–100 | Irreligion: tempting God, perjury, sacrilege, simony (II–II 97–100) (extreme) | Superstition: worship given to the wrong object or in a wrong way (II–II 92–96) (extreme) | `sec:religion` |
| 19 | `piety` | Piety | pietas | Potential part of justice | justice | What is due to parents and country as the sources of our life and upbringing (II–II 101.1–3) | To give them reverence and service | II–II 101; 122.5 | Cicero; II–II 101 | To neglect one's parents (II–II 101.4, on the contrary) (unnamed) | To serve one's parents at the cost of what is due to God (II–II 101.4) (unnamed) | `sec:piety` |
| 20 | `observance` | Observance | observantia | Potential part of justice | justice | What is due to those set over us in dignity (II–II 102.1) | To honour them and serve them | II–II 102 | Cicero; II–II 102 | None named by either teacher (none) | None named by either teacher (none) | `sec:observance` |
| 21 | `dulia` | Dulia | dulia | Species of observance | observance | The honour due to a created excellence, as of a servant to his lord (II–II 103.3–4) | To show reverence by words and signs | II–II 103 | II–II 103 | None named by either teacher (none) | None named by either teacher; honour proper to God, given to a creature, is idolatry against religion (none) | `sec:dulia` |
| 22 | `obedience` | Obedience | obedientia | Special virtue, a part of observance | observance | The command of a superior, spoken or understood (II–II 104.2) | To do promptly what is commanded because it is commanded | II–II 104 | Augustine, *City of God* XIV.12; Gregory; II–II 104 | Disobedience (II–II 105) (extreme) | Indiscreet obedience, which obeys even in what is unlawful (II–II 104.5, reply to the third objection) (extreme) | `sec:obedience` |
| 23 | `gratitude` | Gratitude | gratia, gratitudo | Potential part of justice | justice | What is due to a benefactor for a particular favour (II–II 106.1) | To acknowledge the favour, to give thanks, and to repay it in due time | II–II 106 | Cicero; Seneca; II–II 106 | Ingratitude (II–II 107.2) (extreme) | To thank for what deserves no thanks, or to repay too soon (II–II 106.4; 107.2) (unnamed) | `sec:gratitude` |
| 24 | `vengeance` | Vengeance | vindicatio | Potential part of justice | justice | Punishment due to a wrongdoer, as it removes harm (II–II 108.1–2) | To have wrong punished, for the sake of some good | II–II 108 | Cicero; II–II 108 | Remissness in punishing (II–II 108.2, reply to the third objection) (extreme) | Cruelty or savagery (II–II 108.2, reply to the third objection) (extreme) | `sec:vengeance` |
| 25 | `truth` | Truth or truthfulness | veritas, *aletheia* | Potential part of justice | justice | One's own life and mind, as they are shown to others (II–II 109.2–3) | To show oneself in word and deed as one is | II–II 109; Ethics IV.7 | Cicero; Aristotle, *Ethics* IV.7; II–II 109 | Irony, which says less than the truth about oneself (II–II 113) (extreme) | Boasting, which says more (II–II 112) (extreme) | `sec:truth` |
| 26 | `affability` | Affability or friendliness | affabilitas, amicitia, *philia* | Potential part of justice | justice | Becoming behaviour among those who live together (II–II 114.1) | To be pleasant to others in word and deed | II–II 114; Ethics IV.6 | Aristotle, *Ethics* IV.6; II–II 114 | Quarrelling (II–II 116) (extreme) | Flattery (II–II 115) (extreme) | `sec:affability` |
| 27 | `liberality` | Liberality | liberalitas, *eleutheriotes* | Potential part of justice | justice | Money, as it is loved and used (II–II 117.2–3) | To give freely and well | II–II 117; Ethics IV.1 | Aristotle, *Ethics* IV.1; Ambrose; II–II 117 | Covetousness (II–II 118) (extreme) | Prodigality (II–II 119) (extreme) | `sec:liberality` |

## Fortitude

| No. | Key | Virtue | Source term | Classification | Parent | Object | Act | Loci | Provenance | Defect side | Excess side | Section label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 28 | `fortitude` | Fortitude | fortitudo, *andreia* | Cardinal virtue, moral, in the irascible power | — | Fear and daring in danger of death (II–II 123.3–5) | To endure, and then to attack (II–II 123.6) | II–II 123–127; Ethics III.6–9 | Wisdom 8:7; Aristotle, *Ethics* III.6–9; Augustine; II–II 123–127 | Cowardice, which is too much fear (II–II 125) (extreme) | Fearlessness and daring (II–II 126–127) (extreme) | `sec:fortitude` |
| 29 | `magnanimity` | Magnanimity | magnanimitas, *megalopsychia* | Potential part of fortitude | fortitude | Great honours and great works (II–II 129.1–2) | To aim at great things that one is able to do | II–II 129; Ethics IV.3 | Aristotle, *Ethics* IV.3; II–II 129 | Pusillanimity (II–II 133) (extreme) | Presumption, ambition and vainglory (II–II 130–132) (extreme) | `sec:magnanimity` |
| 30 | `magnificence` | Magnificence | magnificentia, *megaloprepeia* | Potential part of fortitude | fortitude | Great expense on a great work (II–II 134.2–3) | To make something great, and spend what it requires | II–II 134; Ethics IV.2 | Aristotle, *Ethics* IV.2; II–II 134 | Meanness (II–II 135.1) (extreme) | Waste, *banausia* (II–II 135.2) (extreme) | `sec:magnificence` |
| 31 | `patience` | Patience | patientia | Potential part of fortitude | fortitude | Sorrow at present evils (II–II 136.1) | To bear evils without being broken by sadness | II–II 136; Augustine, On Patience | Augustine, *On Patience*; Gregory; II–II 136 | Impatience (II–II 136.5, second objection) (contrary) | To bear patiently the wrongs done to God (II–II 136.4, reply to the third objection) (unnamed) | `sec:patience` |
| 32 | `perseverance` | Perseverance | perseverantia | Potential part of fortitude | fortitude | The length of time a good work requires (II–II 137.1) | To continue in good as long as is necessary | II–II 137 | Cicero; Augustine; II–II 137 | Softness (II–II 138.1) (extreme) | Pertinacity (II–II 138.2) (extreme) | `sec:perseverance` |

## Temperance

| No. | Key | Virtue | Source term | Classification | Parent | Object | Act | Loci | Provenance | Defect side | Excess side | Section label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 33 | `temperance` | Temperance | temperantia, *sophrosyne* | Cardinal virtue, moral, in the concupiscible power | — | Desire for the pleasures of touch (II–II 141.3–4) | To use these pleasures as this life requires, and no more | II–II 141–142; Ethics III.10–12 | Wisdom 8:7; Aristotle, *Ethics* III.10–12; Augustine; II–II 141–142 | Insensibility (II–II 142.1) (extreme) | Intemperance (II–II 142.2–4) (extreme) | `sec:temperance` |
| 34 | `abstinence` | Abstinence | abstinentia | Subjective part of temperance | temperance | The pleasures of food (II–II 146) | To eat as reason requires. Fasting is its act | II–II 146–147 | II–II 146–147 | To choose to go without the food that nature needs (II–II 150.1, reply to the first objection) (unnamed) | Gluttony (II–II 148) (extreme) | `sec:abstinence` |
| 35 | `sobriety` | Sobriety | sobrietas | Subjective part of temperance | temperance | Intoxicating drink (II–II 149.1–2) | To drink in due measure, or not at all | II–II 149 | II–II 149 | To go without at serious injury to one's health (II–II 150.1, reply to the first objection) (unnamed) | Drunkenness (II–II 150) (extreme) | `sec:sobriety` |
| 36 | `chastity` | Chastity | castitas | Subjective part of temperance | temperance | Sexual pleasure (II–II 151.1–3) | To govern sexual desire according to reason and one's state of life | II–II 151 | Augustine; II–II 151 | Insensibility, as in one who refuses what marriage owes for no reason except dislike of the act. Someone who is ill or afraid, or has another good reason, may refuse, and to force a husband or wife is rape (II–II 153.3, reply to the third objection; *Catechism* 2356) (extreme) | Lust (II–II 153–154) (extreme) | `sec:chastity` |
| 37 | `virginity` | Virginity | virginitas | Special virtue, related to chastity as magnificence is to liberality | temperance | Freedom from all sexual pleasure, for the sake of the things of God (II–II 152.1–3) | To intend perpetual integrity for God | II–II 152; Augustine, Of Holy Virginity | Saint Paul; Augustine, *Of Holy Virginity*; II–II 152 | To break a vow of virginity (I–II 64.1, reply to the third objection) (unnamed) | To abstain out of superstition or vainglory (I–II 64.1, reply to the third objection) (unnamed) | `sec:virginity` |
| 38 | `continence` | Continence | continentia, *enkrateia* | Potential part of temperance; a virtue in the broad sense only | temperance | Strong and disordered desire for pleasures of touch (II–II 155.1–2) | To hold out against it by choice | II–II 155; Ethics VII.1–10 | Aristotle, *Ethics* VII.1–10; Augustine, *On Continence*; II–II 155 | Too little delight in bodily things (*Ethics* VII.9) (unnamed) | Incontinence (*Ethics* VII.9; II–II 156) (extreme) | `sec:continence` |
| 39 | `clemency` | Clemency | clementia | Potential part of temperance | temperance | Outward punishment, as it may be lessened (II–II 157.1) | To mitigate punishment when reason allows | II–II 157 | Seneca; II–II 157 | Remissness, which remits a punishment that justice requires (II–II 159.2, reply to the third objection) (extreme) | Cruelty, which punishes too much (II–II 159.1) (extreme) | `sec:clemency` |
| 40 | `meekness` | Meekness | mansuetudo, *praotes* | Potential part of temperance | temperance | Anger (II–II 157.1–2) | To be angry only as reason requires | II–II 157; Ethics IV.5 | Matthew 5:4; Aristotle, *Ethics* IV.5; II–II 157 | Want of anger where it is due (II–II 158.8; *Ethics* IV.5) (unnamed) | Anger, as a vice (II–II 158) (extreme) | `sec:meekness` |
| 41 | `modesty` | Modesty | modestia | Potential part of temperance, with four matters of its own | temperance | Desires and actions less difficult to govern than those of touch (II–II 160.1–2) | To keep measure in them | II–II 160 | Cicero; II–II 160 | The vices of defect opposed to its four kinds (none of its own) | The vices of excess opposed to its four kinds (none of its own) | `sec:modesty` |
| 42 | `humility` | Humility | humilitas | Potential part of temperance, under modesty | modesty | The hope of high things, as it is restrained (II–II 161.1–2) | To keep oneself in the place God has given, and not reach beyond it | II–II 161 | Matthew 11:29; Augustine; II–II 161 | Pusillanimity, as it clings to what is beneath us (II–II 162.1, reply to the third objection) (extreme) | Pride (II–II 162) (extreme) | `sec:humility` |
| 43 | `studiousness` | Studiousness | studiositas | Potential part of temperance, under modesty | modesty | The desire to know (II–II 166.1–2) | To seek knowledge with application and with measure | II–II 166 | Augustine; II–II 166 | Neglect of study (II–II 166.2, third objection and reply) (extreme) | Curiosity (II–II 167) (extreme) | `sec:studiousness` |
| 44 | `bearing` | Modesty of bearing | modestia, secundum quod consistit in exterioribus motibus | Potential part of temperance, under modesty | modesty | Outward movements and gestures (II–II 168.1) | To move and carry oneself as suits the person and the business | II–II 168.1 | Ambrose; II–II 168.1 | None named by either teacher (none) | None named by either teacher (none) | `sec:bearing` |
| 45 | `eutrapelia` | Good humour in play | *eutrapelia*, also in the Latin | Potential part of temperance, under modesty | modesty | Play and jest (II–II 168.2) | To amuse and be amused as is fitting | II–II 168.2–4; Ethics IV.8 | Aristotle, *Ethics* IV.8; II–II 168.2–4 | Boorishness (II–II 168.4) (extreme) | Buffoonery (II–II 168.3; *Ethics* IV.8) (extreme) | `sec:good-humour` |
| 46 | `dress` | Modesty of dress | modestia, secundum quod consistit in exteriori apparatu | Potential part of temperance, under modesty | modesty | Clothing and outward possessions (II–II 169.1) | To dress as suits one's state and the customs of the place | II–II 169 | 1 Timothy 2:9; II–II 169 | Neglect of dress, or vanity in neglect (II–II 169.1) (unnamed) | Excess in dress, from vainglory, love of comfort or too much care (II–II 169.1) (unnamed) | `sec:dress` |

## Remaining moral virtues

| No. | Key | Virtue | Source term | Classification | Parent | Object | Act | Loci | Provenance | Defect side | Excess side | Section label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 47 | `mercy` | Mercy | misericordia | Moral virtue, an inward effect of charity; no part of a cardinal virtue | charity | The misery of another person (II–II 30.1–3) | To grieve at another's misery and relieve it as reason directs | II–II 30; City of God IX.5 | Luke 6:36; Augustine, *City of God* IX.5; II–II 30 | Envy, which grieves at another's good (II–II 36.3, reply to the third objection); mercilessness (II–II 118.8) (contrary) | Pity that sets justice aside (II–II 30.3, reply to the first objection) (unnamed) | `sec:mercy` |
| 48 | `honours` | The unnamed virtue of ordinary honours | *philotimia*, when praised | Moral virtue, without a name of its own; no part of a cardinal virtue | — | Ordinary honours, as they are desired | To want such honour as is due, from the right source and in the right way | Ethics II.7, IV.4; I–II 60.5; II–II 129.2 | Aristotle, *Ethics* IV.4; I–II 60.5; II–II 129.2 | Want of ambition, *aphilotimia* (extreme) | Ambition, *philotimia* (extreme) | `sec:honours` |

## Remaining intellectual virtues

| No. | Key | Virtue | Source term | Classification | Parent | Object | Act | Loci | Provenance | Defect side | Excess side | Section label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 49 | `understanding` | Understanding | intellectus, *nous* | Intellectual virtue, speculative | — | First principles, known of themselves (I–II 57.2) | To see what needs no proof | I–II 57.2; Ethics VI.6 | Aristotle, *Ethics* VI.6; I–II 57.2 | To deny what is so (I–II 64.3) (contrary) | To affirm what is not so (I–II 64.3) (contrary) | `sec:understanding` |
| 50 | `science` | Science | scientia, *episteme* | Intellectual virtue, speculative | — | Conclusions proved from principles, in one field (I–II 57.2) | To demonstrate | I–II 57.2; Ethics VI.3 | Aristotle, *Ethics* VI.3; I–II 57.2 | To deny what is so (I–II 64.3) (contrary) | To affirm what is not so (I–II 64.3) (contrary) | `sec:science` |
| 51 | `wisdom` | Wisdom | sapientia, *sophia* | Intellectual virtue, speculative, the highest of them | — | The highest causes, and all things in their light (I–II 57.2; 66.5) | To judge and to set in order | I–II 57.2; 66.5; Ethics VI.7 | Aristotle, *Ethics* VI.7; I–II 57.2; 66.5 | To deny what is so (I–II 64.3) (contrary) | To affirm what is not so (I–II 64.3) (contrary) | `sec:wisdom` |
| 52 | `art` | Art | ars, *techne* | Intellectual virtue, practical | — | Things to be made (I–II 57.3) | To make well, by a true course of reasoning | I–II 57.3–4; Ethics VI.4 | Aristotle, *Ethics* VI.4; I–II 57.3–4 | Lack of art, which makes by a false course of reasoning (*Ethics* VI.4) (contrary) | None named by either teacher (none) | `sec:art` |

## Unresolved limits

- **Governing prudence.** The vice is stated only in general, as the species of imprudence answering to each species of prudence (II–II 53.2).
- **Political prudence.** Same limit as governing prudence.
- **Domestic prudence.** Same limit as governing prudence.
- **Military prudence.** Same limit as governing prudence; Aristotle does not name it as a species.
- **Equity.** A subjective part, yet set above legal justice as its higher rule (II–II 120.2).
- **Penance.** Called a part of justice and placed under commutative justice (III 85.3, reply 3); the kind of part is not specified, and it is justice only relatively, between a servant and his Lord.
- **Piety.** II–II 101 is followed by no question on a contrary vice.
- **Observance.** II–II 102–103 are followed by no question on a contrary vice.
- **Dulia.** Taken widely it covers piety and observance; taken strictly it is a species of observance (II–II 103.4). The strict sense is counted.
- **Obedience.** A special virtue (104.2), and included in observance (80, reply 3).
- **Patience.** Impatience is named in an objection (136.5), and is given no question of its own. The excess comes from an old homily, falsely ascribed to Chrysostom, that Saint Thomas quotes (136.4, reply 3), and from his own words on "unreasonable patience", from the same work (158.8, on the contrary).
- **Virginity.** The two extremes come from I–II 64.1, reply 3, not from II–II 152.
- **Continence.** Falls short of the full account of virtue (II–II 155.1); counted because it is named a potential part (143).
- **Clemency.** The sides are those of II–II 159.2, objections 1 and 3, which the replies leave standing. Vengeance has the same two vices on the same sides (108.2, reply 3).
- **Humility.** Pusillanimity is also the defect of magnanimity, in another sense of the word (162.1, reply 3).
- **Modesty.** A virtue and also the common name of its kinds; the opposites belong to the kinds.
- **Modesty of bearing.** No vice named in II–II 168.1.
- **Mercy.** St Thomas treats it as an inward effect of charity and calls it a moral virtue (30.3, reply 4). It is counted under the residual rule.
- **The unnamed virtue of ordinary honours.** Aristotle says that the mean has no name (IV.4). Saint Thomas says the same (II–II 129.2), and elsewhere uses Aristotle’s word for the extreme, philotimia (I–II 60.5).
- **Understanding.** The measure is truth; the two sides are falsehoods, not vices (I–II 64.3).
- **Science.** Same limit as understanding.
- **Wisdom.** Same limit as understanding.

## Ledger of nested, qualified and excluded candidates

| Candidate | Source term | What it is | Locus | Treated at |
|---|---|---|---|---|
| Memory, understanding, docility, shrewdness, reasoning, foresight, circumspection, caution | memoria, intellectus, docilitas, solertia, ratio, providentia, circumspectio, cautio | Integral parts of prudence: conditions of the act | II–II 48–49 | `sec:prudence` |
| The prudence by which each person rules himself | prudentia per quam aliquis regit seipsum | A kind of prudence, which keeps the simple name; treated under prudence itself and not counted again | II–II 47.11; 48 | `sec:ledger` |
| Legislative prudence | legispositiva | Contained in governing prudence | II–II 50.1, reply 3 | `sec:ledger` |
| To do good and to turn from evil | facere bonum, declinare a malo | Integral parts of justice | II–II 79.1 | `sec:justice` |
| Confidence and security | fiducia, securitas | Conditions belonging to magnanimity and to fortitude | II–II 128; 129.6–7 | `sec:magnanimity` |
| Longanimity | longanimitas | Shares in magnanimity and in patience; also a fruit of the Spirit | II–II 136.5 | `sec:patience` |
| Constancy | constantia | Belongs with perseverance | II–II 137.3 | `sec:perseverance` |
| Shame | verecundia, *aidos* | A praiseworthy passion; integral part of temperance | II–II 143; 144.1; Ethics IV.9 | `sec:temperance` |
| Love of what is honourable | honestas | Integral part of temperance; in itself the same as virtue | II–II 145 | `sec:temperance` |
| Purity | pudicitia | Listed beside chastity, and in itself the same virtue, as it regards the signs of sexual desire | II–II 143; 151.4 | `sec:chastity` |
| Widowhood and conjugal chastity | viduitas, castitas coniugalis | Chastity in a state of life | II–II 152.3, reply 5 | `sec:ledger` |
| Endurance | *karteria* | State that stands firm against pains, as continence does against pleasures | Ethics VII.1, VII.7; II–II 137.1, reply 1 | `sec:ledger` |
| Heroic virtue | *arete heroike* | The ordinary virtues in a more perfect mode | Ethics VII.1; I–II 54.3; 68.1, reply 1; II–II 159.2, reply 1; III 7.2, reply 2 | `sec:qualified` |
| Natural virtue | *physike arete* | An inborn inclination, without prudence | Ethics VI.13; I–II 65.1 | `sec:unity` |
| Cleverness | *deinotes* | Ability to find means to any end | Ethics VI.12 | `sec:prudence` |
| Happy conjecture | *eustochia* | A quick guess, without reasoning; shrewdness is a part of it | Ethics VI.9; II–II 49.4 | `sec:ledger` |
| Righteous indignation | *nemesis* | A passion, about the undeserved good fortune of others. It would be a virtue if it came from settled choice, but Scripture forbids it | Ethics II.7; II–II 30.3, reply 4; 36.2 | `sec:qualified` |
| Political, cleansing, cleansed and exemplar virtues | virtutes politicae, purgatoriae, purgati animi, exemplares | Stages of the same four virtues, from human life up to their pattern in God | I–II 61.5 | `sec:ledger` |
| Friendship | amicitia, *philia* | A relation that is a virtue or goes with virtue | Ethics VIII.1; II–II 23.3, reply 1 | `sec:qualified` |
| Synderesis | synderesis | The natural habit of the first principles of action | II–II 47.6, reply 1 | `sec:ledger` |
| Joy and peace | gaudium, pax | Acts or effects of charity; fruits | II–II 28.4; 29.4 | `sec:charity` |
| Beneficence, almsgiving, fraternal correction | beneficentia, eleemosyna, correctio fraterna | Acts of charity and mercy | II–II 31.4; 32.1; 33.1 | `sec:charity` |
| Devotion, prayer, adoration, sacrifice, vows, oaths, praise | devotio, oratio, adoratio, sacrificium, votum, iuramentum, laus | Acts of religion | II–II 82–91 | `sec:religion` |
| Sanctity | sanctitas | The same habit as religion, under another aspect | II–II 81.8 | `sec:religion` |
| Hyperdulia | hyperdulia | The highest kind of dulia, in the wide sense | II–II 103.4, reply 2 | `sec:dulia` |
| Particular justice | iustitia particularis | Justice towards individuals. Its two kinds are counted | II–II 58.7; 61.1 | `sec:ledger` |
| Severity | severitas | The part of legal justice that punishes as the law requires | II–II 157.2, reply 2 | `sec:clemency` |
| Judgment and restitution | iudicium, restitutio | Acts of justice | II–II 60; 62 | `sec:justice` |
| Martyrdom | martyrium | An act of fortitude, commanded by charity | II–II 124 | `sec:fortitude` |
| Fasting | ieiunium | An act of abstinence | II–II 147 | `sec:abstinence` |
| Simplicity | simplicitas | The same as truth, as it excludes doubleness | II–II 109.2, reply 4; 111.3, reply 2 | `sec:ledger` |
| Fidelity | fides, fidelitas | Keeping promises; contained in truth | II–II 80, reply 3; 110.3, reply 5 | `sec:truth` |
| Innocence, concord, affection, humanity | innocentia, concordia, affectus, humanitas | Macrobius's parts of justice, reduced to others | II–II 80, reply 2 | `sec:ledger` |
| Benignity, good grace, thanksgiving, fair exchange, lawgiving | benignitas, eugnomosyna, eucharistia, bona commutatio, legispositiva | Andronicus's parts of justice, reduced to others | II–II 80, reply 4 | `sec:ledger` |
| Forbearance, firmness, good courage, resolution, manliness, strenuousness | tolerantia, firmitas, eupsychia, lema, virilitas, andragathia | Macrobius's and Andronicus's parts of fortitude, reduced to Cicero's four | II–II 128, reply 6 | `sec:ledger` |
| Physics, dialectic, rhetoric | physica, dialectica, rhetorica | Parts of prudence only if the word is taken widely | II–II 48 | `sec:ledger` |
| Contentment, lowliness, moderation, simplicity in dress, refinement, method, gravity | per se sufficientia, parcitas, moderatio, simplicitas, ornatus, bona ordinatio, austeritas | Parts named by Macrobius and Andronicus, reduced to modesty | II–II 143; 168.1; 169.1 | `sec:ledger` |
| Wisdom, understanding, counsel, fortitude, knowledge, piety, fear | dona Spiritus Sancti | The seven gifts of the Holy Ghost | I–II 68 | `sec:qualified` |
| The beatitudes | beatitudines | Perfect acts of virtue, assigned to the gifts | I–II 69 | `sec:qualified` |
| The fruits of the Spirit | fructus | Virtuous acts in which one delights | I–II 70 | `sec:qualified` |
| Poverty, chastity and obedience as counsels | — | Means to perfection, professed in a state of life | I–II 108.4 | `sec:qualified` |
| Prophecy, tongues, miracles | gratiae gratis datae | Graces given for the good of others | I–II 111.1, 111.4 | `sec:ledger` |
| The sacrament of Penance | poenitentia | A sacrament, of which the acts of the virtue are a part | III 84; 90 | `sec:penance` |
| Love, desire, hope, anger, fear, pity as feelings | passiones | Passions: matter of the moral virtues | Ethics II.5; I–II 59 | `sec:virtue` |

Excluded as unsupported by the corpus: lists of "values", "strengths" or
"character traits" drawn from later handbooks; diligence, kindness and the other
members of the late list of seven virtues set against the seven capital vices,
where that list adds a habit the corpus does not define.
