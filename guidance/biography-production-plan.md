# Biography Production Plan

This is a maintainer audit ledger, not a catalog or publication commitment.
Rows record persons used as sources or material religious authorities who are
eligible for a source-first life under `guidance/biographies.md`. `pending`
creates no publication leaf, reader link, assignment, clearance, or promise.

## Audit boundary

Audited 2026-07-26 against all canonical work owners beneath
`src/sources/works/`, the complete GPT and Claude publication surfaces recorded
in `src/sources/inventories/publications-v1.toml` and
`claude-publications-v1.toml`, and named-authority searches across their tracked
TeX, Markdown, and TOML surfaces. Canonical source IDs are the reproducible
control; citation-only rows identify representative owning surfaces until the
person receives a canonical source identity.

The name search reviewed saint, blessed, pope, Father, Doctor, and common
patristic or scholastic name forms. It cannot discover an unnamed allusion,
prove that every honorific match denotes a source rather than a subject, or
disambiguate a person without manual reading. Corporate bodies, anonymous
works, Scripture's divine and angelic persons, and persons only narrated rather
than used as authorities are outside this ledger.

On 2026-12-16 a follow-up compared the 619 work-owner directories with
this ledger and searched the inventoried GPT and Claude surfaces of
2026-12-15 and 2026-12-14, plus Spanish Waves 6–8 and the two Escrivá
lives. The review focused on the new works' authorities and existing
citation-only entries. It added the two lives of Escrivá and identified
further authorities in the Marian, historical and doctrinal studies,
including Catherine Labouré, Gregory of Tours and John Duns Scotus.
Nine existing candidates now have canonical owner references. The ledger pairs the
namespaces of Augustine and of Eusebius. The search included Spanish forms
of titles. It does not establish the eligibility of every other owner.

## Existing biographies

| Person | Class | Status | Evidence |
| --- | --- | --- | --- |
| Saint Peter | Apostle | published | `biographies/saint-peter` |
| Saint Paul | Apostle | published | `biographies/saint-paul` |
| Tertullian | Father / theologian | published | `work.tertullian.*` and `biographies/tertullian` |
| Origen | Father / theologian | published | `work.origen.*`; `biographies/origen` |
| Saint Jerome | Father / Doctor | published | `work.jerome.*`; `biographies/saint-jerome` |
| Saint Ambrose of Milan | Father / Doctor | published | `work.ambrose.*`; `biographies/saint-ambrose-of-milan` |
| Saint John Chrysostom | Father / Doctor | published | `work.john-chrysostom.*`; `biographies/saint-john-chrysostom` |
| Saint Augustine of Hippo | Father / Doctor | published | `work.augustine.*`, `work.augustine-of-hippo.*` and `biographies/saint-augustine-of-hippo` |
| Pope Saint Gregory the Great | Father / Doctor / pope | published | `work.gregory-the-great.*`; `biographies/saint-gregory-the-great` |
| Saint John of Damascus | Father / Doctor | published | `work.john-of-damascus.*`; `biographies/saint-john-of-damascus` |
| Saint Thomas Aquinas | Doctor | published | `work.thomas-aquinas.*`; `biographies/saint-thomas-aquinas` |
| Saint Robert Bellarmine | Doctor | published | `work.robert-bellarmine.*`; `biographies/saint-robert-bellarmine` |
| Saint Josemaría Escrivá | priest / founder | published | `work.josemaria-escriva.*` and `biographies/saint-josemaria-escriva` in English and U.S. Spanish |

## Pending: canonical source identities

| Person | Class | Status | Canonical source owner |
| --- | --- | --- | --- |
| Abraham ibn Ezra | Jewish exegete | pending | `work.abraham-ibn-ezra.*` |
| Adrian Fortescue | theologian / liturgist | pending | `work.adrian-fortescue.*` |
| Saint Alphonsus Liguori | Doctor / founder | pending | `work.alphonsus-liguori.*` |
| Saint Anselm of Canterbury | Doctor | pending | `work.anselm-of-canterbury.*` |
| Saint Anthony of Padua | Doctor | pending | `work.anthony-of-padua.*` |
| Aristotle | major philosophical authority | pending | `work.aristotle.*` |
| Saint Athanasius of Alexandria | Father / Doctor | pending | `work.athanasius-of-alexandria.*` |
| Bahya ben Asher | Jewish exegete | pending | `work.bahya-ben-asher.*` |
| Saint Basil of Caesarea | Father / Doctor | pending | `work.basil-of-caesarea.*` |
| Saint Bede the Venerable | Father / Doctor | pending | `work.bede.*` |
| Saint Benedict of Nursia | founder / monastic legislator | pending | `work.benedict-of-nursia.*` |
| Pope Benedict XII | pope | pending | `work.benedict-xii.*` |
| Pope Benedict XIV | pope / canonist | pending | `work.benedict-xiv.*` |
| Pope Benedict XV | pope | pending | `work.benedict-xv.*` |
| Pope Benedict XVI | pope / theologian | pending | `work.benedict-xvi.*` |
| Saint Bernard of Clairvaux | Father / Doctor | pending | `work.bernard-of-clairvaux.*` |
| Saint Bonaventure | Doctor / theologian | pending | `work.bonaventure.*` |
| Caesarius of Heisterbach | Cistercian author | pending | `work.caesarius-of-heisterbach.*` |
| Saint Claude de la Colombière | saint / theologian | pending | `work.claude-de-la-colombiere.*` |
| Clement of Alexandria | theologian / exegete | pending | `work.clement-of-alexandria.*` |
| Pope Saint Clement I | Father / pope, traditional attribution | pending | `work.clement-of-rome.*` |
| Pope Clement XII | pope | pending | `work.clement-xii.*` |
| Cornelius a Lapide | theologian / exegete | pending | `work.cornelius-a-lapide.*` |
| Saint Cyprian of Carthage | Father | pending | `work.cyprian.*` |
| Saint Cyril of Alexandria | Father / Doctor | pending | `work.cyril-of-alexandria.*` |
| Saint Cyril of Jerusalem | Father / Doctor | pending | `work.cyril-of-jerusalem.*` |
| David Kimhi | Jewish exegete | pending | `work.david-kimhi.*` |
| Saint Ephrem the Syrian | Father / Doctor | pending | `work.ephrem-the-syrian.*` |
| Saint Epiphanius of Salamis | Father / bishop | pending | `work.epiphanius-of-salamis.*` |
| Eusebius of Caesarea | Father / historian | pending | `work.eusebius.*` and `work.eusebius-of-caesarea.*` |
| Pope Francis | pope | pending | `work.francis.*` |
| Saint Francis de Sales | Doctor / founder | pending | `work.francis-de-sales.*` |
| Galileo Galilei | consequential ecclesial-historical subject | pending | `work.galileo-galilei.*` |
| Dom Gaspar Lefebvre | monk / liturgist | pending | `work.gaspar-lefebvre.*` |
| George Leo Haydock | priest / exegete | pending | `work.george-leo-haydock.*` |
| Gratian | canonist / theologian | pending | `work.gratian.*` |
| Saint Gregory of Nazianzus | Father / Doctor | pending | `work.gregory-of-nazianzus.*` |
| Saint Gregory of Nyssa | Father | pending | `work.gregory-of-nyssa.*` |
| Saint Gregory of Tours | bishop / historian | pending | `work.gregory-of-tours.*` |
| Saint Gregory Palamas | theologian / bishop | pending | `work.gregory-palamas.*` |
| Saint Gregory the Wonderworker | bishop / disciple of Origen | pending | `work.gregory-thaumaturgus.*` |
| Saint Hesychius of Jerusalem | priest / exegete | pending | `work.hesychius-of-jerusalem.*` |
| Hezekiah ben Manoah | Jewish exegete | pending | `work.hezekiah-ben-manoah.*` |
| Saint Hildegard of Bingen | Doctor / abbess | pending | `work.hildegard-of-bingen.*` |
| Saint Ignatius of Antioch | Father | pending | `work.ignatius-of-antioch.*` |
| Saint Ignatius of Loyola | founder / spiritual writer | pending | `work.ignatius-of-loyola.*` |
| Saint Irenaeus of Lyon | Father / Doctor | pending | `work.irenaeus.*` |
| Isaac Abarbanel | Jewish exegete | pending | `work.isaac-abarbanel.*` |
| Saint Isidore of Seville | Father / Doctor | pending | `work.isidore.*` |
| Jacob ben Asher | Jewish legal authority | pending | `work.jacob-ben-asher.*` |
| Blessed Jacobus de Voragine | bishop / hagiographer | pending | `work.jacobus-de-voragine.*` |
| Jean-Baptiste Saint-Jure | priest / spiritual theologian | pending | `work.jean-baptiste-saint-jure.*` |
| Father Jean-Marie Aladel | confessor / Marian witness | pending | `work.jean-marie-aladel.*` |
| Jean-Pierre de Caussade | priest / spiritual theologian | pending | `work.jean-pierre-de-caussade.*` |
| John Calvin | Reformation theologian | pending | `work.john-calvin.*` |
| Saint John of the Cross | Doctor / founder | pending | `work.john-of-the-cross.*` |
| Blessed John Duns Scotus | theologian | pending | `work.john-duns-scotus.*` |
| Pope Saint John Paul II | pope / theologian | pending | `work.john-paul-ii.*` |
| Pope John XXII | pope | pending | `work.john-xxii.*` |
| Pope Saint John XXIII | pope | pending | `work.john-xxiii.*` |
| Flavius Josephus | Jewish historical authority | pending | `work.josephus.*` |
| Saint Justin Martyr | Father | pending | `work.justin-martyr.*` |
| Pope Saint Leo the Great | Father / Doctor / pope | pending | `work.leo-the-great.*` |
| Pope Leo XIII | pope / theologian | pending | `work.leo-xiii.*` |
| Pope Leo XIV | pope | pending | `work.leo-xiv.*` |
| Luis Laso de la Vega | priest / historical witness | pending | `work.luis-laso-de-la-vega.*` |
| Maimonides | Jewish theologian / legal authority | pending | `work.maimonides.*` |
| Malbim | Jewish exegete | pending | `work.malbim.*` |
| Martin Luther | Reformation theologian | pending | `work.martin-luther.*` |
| Saint Maximus of Turin | Father / bishop | pending | `work.maximus-of-turin.*` |
| Mélanie Calvat | consequential apparition-history subject | pending | `work.melanie-calvat.*` |
| Nachmanides | Jewish theologian / exegete | pending | `work.nachmanides.*` |
| Naftali Zvi Yehuda Berlin | Jewish exegete | pending | `work.naftali-zvi-yehuda-berlin.*` |
| Pope Saint Paul VI | pope | pending | `work.paul-vi.*` |
| Father Peter Pernin | priest / historical witness | pending | `work.peter-pernin.*` |
| Philo of Alexandria | Jewish philosophical exegete | pending | `work.philo.*` |
| Pope Pius V | pope / saint | pending | `work.pius-v.*` |
| Pope Pius IX | pope | pending | `work.pius-ix.*` |
| Pope Pius XI | pope | pending | `work.pius-xi.*` |
| Pope Pius XII | pope / theologian | pending | `work.pius-xii.*` |
| Plato | philosopher | pending | `work.plato.*` |
| Saint Possidius of Calama | saint / bishop / Father | pending | `work.possidius.*` |
| Rashi | Jewish exegete | pending | `work.rashi.*` |
| Regino of Prüm | abbot / canonist | pending | `work.regino-of-prum.*` |
| Rufinus of Aquileia | theologian / apologist | pending | `work.rufinus-of-aquileia.*` |
| Suetonius | consequential ancient historical authority | pending | `work.suetonius.*` |
| Sulpicius Severus | ecclesiastical historian | pending | `work.sulpicius-severus.*` |
| Saint Teresa of Ávila | Doctor / founder | pending | `work.teresa-of-avila.*` |
| Theodoret of Cyrus | bishop / historian | pending | `work.theodoret-of-cyrus.*` |
| Theophylact of Ohrid | theologian / exegete | pending | `work.theophylact-of-ohrid.*` |
| Tranquille de Saint-Remi | Capuchin / controversialist | pending | `work.tranquille-de-saint-remi.*` |
| Bishop William Bernard Ullathorne | bishop / theologian | pending | `work.william-bernard-ullathorne.*` |

## Pending: citation-only identities

These persons are used as named authorities in publication source surfaces but
do not yet have a canonical source owner. The paths are representative audit
anchors, not publication bindings.

| Person | Class | Status | Representative source surface |
| --- | --- | --- | --- |
| Pope Clement VIII | pope | pending | `src/gpt/liturgy/roman-rite/comparative/es-us/two-missals-one-sacrifice/sections/99-referencias.tex` |
| Pope Saint Cornelius | pope / martyr | pending | `src/gpt/history/es-us/catholic-exorcism/01-history-and-current-practice/sections/04-padres.tex` |
| Pope Saint Damasus I | pope | pending | `src/gpt/biographies/saint-jerome/research/source-audit.md` |
| Pope Saint Gelasius I | pope / Father | pending | `src/gpt/articles/canon-law/natural-positive-divine-human-law/sections/160-references.tex` |
| Pope Saint Innocent I | pope | pending | `src/gpt/theology/sacraments/sections/90-references.tex` |
| Pope Leo XII | pope | pending | `src/gpt/articles/es-us/faith/freemasonry-and-the-catholic-church/sections/04-historia.tex` |
| Pope Saint Martin I | pope / martyr | pending | `src/gpt/theology/mariology/marian-dogmas/sections/99-references.tex` |
| Pope Saint Siricius | pope | pending | `src/gpt/articles/canon-law/clerical-celibacy-chastity-and-continence/sections/140-references.tex` |
| Pope Saint Zosimus | pope | pending | `src/gpt/theology/heresies/heresies-in-catholic-history/research/source-audit.md` |
| Pope Honorius I | pope / consequential controversy | pending | `src/gpt/theology/heresies/heresies-in-catholic-history/sections/99-references.tex` |
| Pope Urban VIII | pope | pending | `src/gpt/liturgy/roman-rite/comparative/es-us/two-missals-one-sacrifice/sections/99-referencias.tex` |
| Pope Vigilius | pope / consequential controversy | pending | `src/claude/articles/faith/four-last-things-03-hell/research/source-audit.md` |
| Pope Pius VII | pope | pending | `src/gpt/articles/es-us/faith/freemasonry-and-the-catholic-church/sections/04-historia.tex` |
| Pope Saint Pius X | pope | pending | `src/gpt/theology/es-us/heresies/heresies-in-catholic-history/sections/80-razon-y-revelacion.tex` |
| Pope Sixtus IV | pope / theologian | pending | `src/claude/theology/mariology/marian-dogmas/sections/99-references.tex` |
| Pope Sixtus V | pope | pending | `src/claude/biographies/saint-robert-bellarmine/sections/50-legation-vulgate.tex` |
| Saint Germanus of Constantinople | patriarch / homilist | pending | `src/gpt/theology/es-us/mariology/ark-of-the-covenant/sections/99-referencias.tex` |
| John the Deacon of Rome (Johannes Hymmonides) | hagiographer | pending | `src/gpt/biographies/es-us/saint-gregory-the-great/sections/99-fuentes.tex` |
| Saint Proclus of Constantinople | patriarch / homilist | pending | `src/gpt/theology/es-us/mariology/ark-of-the-covenant/sections/99-referencias.tex` |
| Blessed Álvaro del Portillo | bishop / successor of Escrivá | pending | `src/gpt/biographies/saint-josemaria-escriva/sections/99-references.tex` |
| Blessed Guadalupe Ortiz de Landázuri | lay member of Opus Dei / correspondent | pending | `src/gpt/biographies/saint-josemaria-escriva/sections/99-references.tex` |
| Saint Aloysius Gonzaga | saint | pending | `src/claude/biographies/saint-robert-bellarmine/research/chronology.md` |
| Saint Catherine Labouré | saint / apparition witness | pending | `src/gpt/theology/es-us/mariology/rue-du-bac/research/source-audit.md` |
| Archbishop Marcel Lefebvre | bishop / founder | pending | `src/gpt/history/es-us/traditional-priestly-institutes/01-sspx/sections/99-referencias.tex` |
| Maximin Giraud | apparition witness | pending | `src/gpt/theology/es-us/mariology/la-salette/sections/99-referencias.tex` |
| Philibert de Bruillard | bishop / judgment on La Salette | pending | `src/gpt/theology/es-us/mariology/la-salette/sections/99-referencias.tex` |
| Paulinus of Milan | deacon / biographer of Ambrose | pending | `src/gpt/biographies/es-us/saint-ambrose-of-milan/sections/99-fuentes.tex` |
| Saint Philastrius of Brescia | bishop / heresiologist | pending | `src/gpt/theology/es-us/heresies/heresies-in-catholic-history/sections/96-censo.tex` |
| Justinian I | emperor / edict on Origen | pending | `src/gpt/biographies/es-us/origen/sections/99-fuentes.tex` |
| Palladius of Helenopolis | bishop / biographer of Chrysostom | pending | `src/gpt/biographies/es-us/saint-john-chrysostom/sections/99-fuentes.tex` |
| Socrates of Constantinople | ecclesiastical historian | pending | `src/gpt/biographies/es-us/saint-john-chrysostom/sections/99-fuentes.tex` |
| Sozomen | ecclesiastical historian | pending | `src/gpt/biographies/es-us/saint-john-chrysostom/sections/99-fuentes.tex` |
| Saint Bernadette Soubirous | saint / apparition witness | pending | `src/gpt/theology/mariology` |

## Reviewed exclusions

| Person or class | Status | Reason |
| --- | --- | --- |
| Modern translators, editors, and reference compilers | excluded | Bibliographic assistance alone is not biographical eligibility. |
| Local clergy named only in parish administration | excluded | Narrative officeholders, not sources or material authorities. |
| Councils, dicasteries, dioceses, conferences, editions, and anonymous corpora | excluded | Corporate or anonymous identities are not persons. |
| Biblical persons other than Peter and Paul | excluded | Mere appearance in Scripture or narrative is not use of that person as a source; add a row when a person is actually invoked as an authority. |
| Secular witnesses and historians used only for incidental facts | excluded | No material religious or ecclesial authority in the repository's use. |
| Urbain Grandier | excluded | The [Loudun history](../src/gpt/history/es-us/catholic-exorcism/01-history-and-current-practice/research/source-audit.md) identifies a defense on his behalf. It does not establish his authorship or use him as a religious authority. |
